"""Zero-dependency Hybrid Retriever combining Okapi BM25 + Character 3-gram Cosine via RRF."""

from __future__ import annotations

import math
import re
from collections import Counter
from typing import Dict, List, Sequence

from pydantic import BaseModel

from truthgate.models import PolicyDocument


_TR_FOLD_MAP = str.maketrans({
    "ç": "c",
    "ğ": "g",
    "ı": "i",
    "ö": "o",
    "ş": "s",
    "ü": "u",
})


def normalize_tr(text: str) -> str:
    """Lowercase text handling Turkish dotted/dotless I accurately."""
    s = text.replace("İ", "i").replace("I", "ı").lower()
    s = re.sub(r"[^\w\sçğıöşü]", " ", s, flags=re.UNICODE)
    return re.sub(r"\s+", " ", s).strip()


def fold_ascii(text: str) -> str:
    return normalize_tr(text).translate(_TR_FOLD_MAP)


def tokenize_terms(text: str) -> List[str]:
    """Emit normalized tokens plus ASCII-folded forms for Turkish/English robustness."""
    norm = normalize_tr(text)
    words = [w for w in norm.split() if len(w) >= 2]
    folded = [w.translate(_TR_FOLD_MAP) for w in words]
    # Add light prefix stem for long Turkish agglutinative words (>= 6 chars)
    stems = [w[:5] for w in folded if len(w) >= 6]
    return words + folded + stems


def char_ngrams(text: str, n: int = 3) -> Counter:
    s = f" {fold_ascii(text)} "
    if len(s) < n:
        return Counter([s])
    return Counter(s[i : i + n] for i in range(len(s) - n + 1))


def cosine_sim(c1: Counter, c2: Counter) -> float:
    if not c1 or not c2:
        return 0.0
    common = set(c1.keys()) & set(c2.keys())
    if not common:
        return 0.0
    dot = sum(c1[k] * c2[k] for k in common)
    norm1 = math.sqrt(sum(v * v for v in c1.values()))
    norm2 = math.sqrt(sum(v * v for v in c2.values()))
    if norm1 == 0.0 or norm2 == 0.0:
        return 0.0
    return dot / (norm1 * norm2)


class RetrievedChunk(BaseModel):
    doc_id: str
    title: str
    effective_date: str = ""
    content: str
    score: float = 0.0


def chunk_documents(
    documents: Sequence[PolicyDocument],
    max_chars: int = 650,
    overlap_chars: int = 120,
) -> List[RetrievedChunk]:
    """Split PolicyDocuments into paragraph-aligned chunks preserving metadata."""
    chunks: List[RetrievedChunk] = []
    for doc in documents:
        paragraphs = [p.strip() for p in re.split(r"\n\s*\n", doc.content) if p.strip()]
        if not paragraphs:
            paragraphs = [doc.content.strip()]

        buffer = ""
        for para in paragraphs:
            if not buffer:
                buffer = para
            elif len(buffer) + len(para) + 2 <= max_chars:
                buffer = f"{buffer}\n\n{para}"
            else:
                chunks.append(
                    RetrievedChunk(
                        doc_id=doc.doc_id,
                        title=doc.title,
                        effective_date=doc.effective_date,
                        content=buffer,
                    )
                )
                tail = buffer[-overlap_chars:].strip() if len(buffer) > overlap_chars else ""
                buffer = f"{tail}\n\n{para}".strip() if tail else para

        if buffer:
            # Handle ultra-long single paragraphs
            if len(buffer) <= max_chars * 1.4:
                chunks.append(
                    RetrievedChunk(
                        doc_id=doc.doc_id,
                        title=doc.title,
                        effective_date=doc.effective_date,
                        content=buffer,
                    )
                )
            else:
                start = 0
                step = max(200, max_chars - overlap_chars)
                while start < len(buffer):
                    part = buffer[start : start + max_chars].strip()
                    if part:
                        chunks.append(
                            RetrievedChunk(
                                doc_id=doc.doc_id,
                                title=doc.title,
                                effective_date=doc.effective_date,
                                content=part,
                            )
                        )
                    if start + max_chars >= len(buffer):
                        break
                    start += step
    return chunks


class HybridRetriever:
    """Zero-dependency Okapi BM25 + Character 3-gram Cosine fused via RRF."""

    def __init__(self, documents: Sequence[PolicyDocument], k1: float = 1.5, b: float = 0.75) -> None:
        self.documents = list(documents)
        self.k1 = k1
        self.b = b
        self.chunks = chunk_documents(self.documents)

        self._doc_tokens: List[List[str]] = []
        self._doc_tf: List[Counter] = []
        self._doc_ngrams: List[Counter] = []
        self._df: Counter = Counter()

        for ch in self.chunks:
            enriched = f"{ch.title} {ch.effective_date} {ch.content}"
            toks = tokenize_terms(enriched)
            self._doc_tokens.append(toks)
            tf = Counter(toks)
            self._doc_tf.append(tf)
            self._doc_ngrams.append(char_ngrams(enriched, n=3))
            for term in tf.keys():
                self._df[term] += 1

        self._n_docs = len(self.chunks)
        self._avgdl = (
            sum(len(t) for t in self._doc_tokens) / max(1, self._n_docs)
            if self._n_docs
            else 1.0
        )

    def _bm25_scores(self, query_terms: List[str]) -> List[float]:
        scores: List[float] = []
        for idx, tf in enumerate(self._doc_tf):
            dl = max(1, len(self._doc_tokens[idx]))
            s = 0.0
            for term in set(query_terms):
                f = tf.get(term, 0)
                if f == 0:
                    continue
                df = self._df.get(term, 0)
                idf = math.log((self._n_docs - df + 0.5) / (df + 0.5) + 1.0)
                denom = f + self.k1 * (1.0 - self.b + self.b * (dl / self._avgdl))
                s += idf * (f * (self.k1 + 1.0)) / max(1e-9, denom)
            scores.append(s)
        return scores

    def search(self, query: str, top_k: int = 3) -> List[RetrievedChunk]:
        if not self.chunks:
            return []

        q_terms = tokenize_terms(query)
        q_ngrams = char_ngrams(query, n=3)

        bm25 = self._bm25_scores(q_terms)
        cos = [cosine_sim(q_ngrams, ng) for ng in self._doc_ngrams]

        bm25_order = sorted(range(self._n_docs), key=lambda i: bm25[i], reverse=True)
        cos_order = sorted(range(self._n_docs), key=lambda i: cos[i], reverse=True)

        bm25_rank = {idx: r + 1 for r, idx in enumerate(bm25_order)}
        cos_rank = {idx: r + 1 for r, idx in enumerate(cos_order)}

        # Reciprocal Rank Fusion + weak lexical strength tiebreaker
        rrf_k = 60.0
        max_rrf = 2.0 / (rrf_k + 1.0)
        combined: List[tuple[int, float]] = []
        for i in range(self._n_docs):
            rrf = (1.0 / (rrf_k + bm25_rank[i])) + (1.0 / (rrf_k + cos_rank[i]))
            lexical_signal = min(1.0, (0.08 * bm25[i]) + (0.65 * cos[i]))
            # Scale into [0, 1] reflecting both rank agreement and signal strength
            norm_score = min(1.0, (0.55 * (rrf / max_rrf)) + (0.45 * lexical_signal))
            if bm25[i] == 0.0 and cos[i] < 0.08:
                norm_score *= 0.25
            combined.append((i, round(norm_score, 4)))

        combined.sort(key=lambda item: item[1], reverse=True)
        top: List[RetrievedChunk] = []
        for idx, score in combined[: max(1, top_k)]:
            ch = self.chunks[idx]
            top.append(
                RetrievedChunk(
                    doc_id=ch.doc_id,
                    title=ch.title,
                    effective_date=ch.effective_date,
                    content=ch.content,
                    score=score,
                )
            )
        return top
