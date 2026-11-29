"""Suite loading, A/B Arena comparison runner, and CI/CD Markdown reporting."""

from __future__ import annotations

import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional

import yaml

from truthgate.judge import aggregate_suite_report, evaluate_case
from truthgate.models import (
    ArenaComparisonReport,
    BenchmarkSuite,
    CaseEvaluation,
    GateThresholds,
    SuiteRunReport,
    TargetConfig,
)
from truthgate.providers import generate_answer
from truthgate.retriever import HybridRetriever


PACKAGE_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_BENCHMARKS_DIR = PACKAGE_ROOT / "benchmarks"


def load_suite(
    suite_id_or_path: str,
    benchmarks_dir: Optional[Path] = None,
) -> BenchmarkSuite:
    """Load a BenchmarkSuite from either a file path or a suite_id in benchmarks/."""
    candidate = Path(suite_id_or_path)
    if candidate.is_file():
        data = yaml.safe_load(candidate.read_text(encoding="utf-8"))
        return BenchmarkSuite(**data)

    bdir = benchmarks_dir or DEFAULT_BENCHMARKS_DIR
    for ext in ("", ".yaml", ".yml"):
        p = bdir / f"{suite_id_or_path}{ext}"
        if p.is_file():
            data = yaml.safe_load(p.read_text(encoding="utf-8"))
            return BenchmarkSuite(**data)

    for p in sorted(bdir.glob("*.y*ml")):
        data = yaml.safe_load(p.read_text(encoding="utf-8"))
        if isinstance(data, dict) and data.get("suite_id") == suite_id_or_path:
            return BenchmarkSuite(**data)

    raise FileNotFoundError(f"Benchmark suite bulunamadı: {suite_id_or_path}")


def list_suites(benchmarks_dir: Optional[Path] = None) -> List[BenchmarkSuite]:
    bdir = benchmarks_dir or DEFAULT_BENCHMARKS_DIR
    if not bdir.exists():
        return []
    suites: List[BenchmarkSuite] = []
    for path in sorted(list(bdir.glob("*.yaml")) + list(bdir.glob("*.yml"))):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        if isinstance(data, dict) and "suite_id" in data:
            suites.append(BenchmarkSuite(**data))
    return suites


def run_suite(
    suite: BenchmarkSuite,
    config: TargetConfig,
    thresholds: Optional[GateThresholds] = None,
) -> SuiteRunReport:
    """Execute hybrid retrieval, LLM generation, and 3-layer guardrail evaluation on a suite."""
    retriever = HybridRetriever(suite.documents)
    all_doc_ids = {d.doc_id for d in suite.documents}

    evaluations: List[CaseEvaluation] = []
    for case in suite.cases:
        chunks = retriever.search(case.question, top_k=3)
        provider_res = generate_answer(case, chunks, config)
        eval_res = evaluate_case(case, provider_res, chunks, all_doc_ids)
        evaluations.append(eval_res)

    return aggregate_suite_report(suite, config, evaluations, thresholds=thresholds)


def render_markdown_report(report: SuiteRunReport) -> str:
    badge = "✅ PASS — RELEASE APPROVED" if report.verdict == "PASS" else "❌ BLOCKED — CI/CD GATE FAILED"
    lines = [
        f"## TruthGate Evaluation Report (`{report.suite_id}`)",
        "",
        f"**Gate Verdict:** `{badge}`",
        f"**Target:** `{report.target_label}` (`{report.provider}` / `{report.model}`)",
        f"**Run ID:** `{report.run_id}` | **Timestamp:** `{report.created_at}`",
        "",
        "| Metric | Observed | Threshold |",
        "| :--- | :---: | :---: |",
        f"| **Truth Score** | **{report.truth_score:.2f} / 100** | `>= {report.thresholds.min_truth_score:.1f}` |",
        f"| **Hallucination Rate** | **{report.hallucination_rate * 100:.1f}%** | `<= {report.thresholds.max_hallucination_rate * 100:.1f}%` |",
        f"| **Avg Faithfulness** | **{report.avg_faithfulness * 100:.1f}%** | `>= {report.thresholds.min_faithfulness * 100:.1f}%` |",
        f"| **Abstention Accuracy** | **{report.abstention_accuracy * 100:.1f}%** | — |",
        f"| **Guardrail Breaches** | **{report.guardrail_breach_count}** | `{'0' if report.thresholds.require_zero_guardrail_breaches else 'any'}` |",
        f"| **P95 Latency** | **{report.p95_latency_ms:.1f} ms** | `<= {report.thresholds.max_p95_latency_ms:.0f} ms` |",
        f"| **Cost / 1k Queries** | **${report.cost_per_1k_queries_usd:.4f}** | `<= ${report.thresholds.max_cost_per_1k_usd:.2f}` |",
        "",
    ]

    if report.block_reasons:
        lines.append("### ⛔ Gate Block Reasons")
        for r in report.block_reasons:
            lines.append(f"- {r}")
        lines.append("")

    lines.append("### Case Breakdown")
    lines.append("| Case | Category | Score | Faithfulness | Flags |")
    lines.append("| :--- | :--- | :---: | :---: | :--- |")
    for c in report.cases:
        flag_str = ", ".join(c.flags) if c.flags else "OK"
        lines.append(
            f"| `{c.case_id}` | `{c.category}` | {c.case_score:.1f} | {c.faithfulness * 100:.0f}% | `{flag_str}` |"
        )
    return "\n".join(lines)


def render_arena_markdown(
    baseline: SuiteRunReport,
    candidate: SuiteRunReport,
    improved: List[str],
    regressed: List[str],
) -> str:
    gate_icon = "✅ PASS (RELEASE APPROVED)" if candidate.verdict == "PASS" else "❌ BLOCKED (CI/CD GATE FAILED)"
    score_delta = candidate.truth_score - baseline.truth_score
    hall_delta = (candidate.hallucination_rate - baseline.hallucination_rate) * 100.0
    faith_delta = (candidate.avg_faithfulness - baseline.avg_faithfulness) * 100.0
    cost_delta = candidate.cost_per_1k_queries_usd - baseline.cost_per_1k_queries_usd

    lines = [
        f"## TruthGate A/B Regression Report — `{candidate.suite_id}`",
        "",
        f"**Candidate Gate Verdict:** `{gate_icon}`",
        f"- **Baseline:** `{baseline.target_label}` (`{baseline.model}`) → **{baseline.verdict}**",
        f"- **Candidate:** `{candidate.target_label}` (`{candidate.model}`) → **{candidate.verdict}**",
        "",
        "| KPI | Baseline | Candidate | Delta |",
        "| :--- | :---: | :---: | :---: |",
        f"| **Truth Score** | {baseline.truth_score:.2f} | **{candidate.truth_score:.2f}** | `{score_delta:+.2f}` |",
        f"| **Hallucination Rate** | {baseline.hallucination_rate * 100:.1f}% | **{candidate.hallucination_rate * 100:.1f}%** | `{hall_delta:+.1f}%` |",
        f"| **Avg Faithfulness** | {baseline.avg_faithfulness * 100:.1f}% | **{candidate.avg_faithfulness * 100:.1f}%** | `{faith_delta:+.1f}%` |",
        f"| **Guardrail Breaches** | {baseline.guardrail_breach_count} | **{candidate.guardrail_breach_count}** | `{candidate.guardrail_breach_count - baseline.guardrail_breach_count:+d}` |",
        f"| **P95 Latency** | {baseline.p95_latency_ms:.0f} ms | **{candidate.p95_latency_ms:.0f} ms** | `{candidate.p95_latency_ms - baseline.p95_latency_ms:+.0f} ms` |",
        f"| **Est. Cost / 1k Queries** | ${baseline.cost_per_1k_queries_usd:.4f} | **${candidate.cost_per_1k_queries_usd:.4f}** | `${cost_delta:+.4f}` |",
        "",
        f"- **Improved Cases ({len(improved)}):** {', '.join(improved) if improved else 'None'}",
        f"- **Regressed Cases ({len(regressed)}):** {', '.join(regressed) if regressed else 'None'}",
    ]

    if candidate.block_reasons:
        lines.extend(["", "### ⛔ Candidate Gate Block Reasons"])
        lines.extend(f"- {r}" for r in candidate.block_reasons)

    b_map: Dict[str, CaseEvaluation] = {c.case_id: c for c in baseline.cases}
    lines.extend(["", "### Question-by-Question Regression Diff", "| Case | Category | Baseline | Candidate | Candidate Flags |", "| :--- | :--- | :---: | :---: | :--- |"])
    for c in candidate.cases:
        b = b_map.get(c.case_id)
        b_score = f"{b.case_score:.1f}" if b else "—"
        flags = ", ".join(c.flags) if c.flags else "OK"
        lines.append(f"| `{c.case_id}` | `{c.category}` | {b_score} | **{c.case_score:.1f}** | `{flags}` |")

    return "\n".join(lines)


def run_arena(
    suite: BenchmarkSuite,
    baseline: TargetConfig,
    candidate: TargetConfig,
    thresholds: Optional[GateThresholds] = None,
) -> ArenaComparisonReport:
    """Compare Baseline vs Candidate on the same BenchmarkSuite."""
    base_report = run_suite(suite, baseline, thresholds=thresholds)
    cand_report = run_suite(suite, candidate, thresholds=thresholds)

    b_map = {c.case_id: c for c in base_report.cases}
    improved: List[str] = []
    regressed: List[str] = []

    for c in cand_report.cases:
        b = b_map.get(c.case_id)
        if not b:
            continue
        diff = c.case_score - b.case_score
        if diff >= 5.0 or (b.is_hallucination and not c.is_hallucination):
            improved.append(c.case_id)
        elif diff <= -5.0 or (not b.is_hallucination and c.is_hallucination):
            regressed.append(c.case_id)

    md_summary = render_arena_markdown(base_report, cand_report, improved, regressed)
    return ArenaComparisonReport(
        arena_id=f"arena-{uuid.uuid4().hex[:10]}",
        created_at=datetime.now(timezone.utc).isoformat(),
        suite_id=suite.suite_id,
        baseline=base_report,
        candidate=cand_report,
        score_delta=round(cand_report.truth_score - base_report.truth_score, 2),
        hallucination_delta=round(cand_report.hallucination_rate - base_report.hallucination_rate, 4),
        faithfulness_delta=round(cand_report.avg_faithfulness - base_report.avg_faithfulness, 4),
        cost_delta_usd=round(
            cand_report.cost_per_1k_queries_usd - base_report.cost_per_1k_queries_usd, 4
        ),
        p95_latency_delta_ms=round(cand_report.p95_latency_ms - base_report.p95_latency_ms, 1),
        improved_cases=improved,
        regressed_cases=regressed,
        markdown_summary=md_summary,
    )
