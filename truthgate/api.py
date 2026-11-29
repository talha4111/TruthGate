"""FastAPI REST API & static Web Dashboard server for TruthGate."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from truthgate import __version__
from truthgate.arena import list_suites, load_suite, run_arena, run_suite
from truthgate.exam_generator import generate_adversarial_exam
from truthgate.models import (
    ArenaComparisonReport,
    ArenaRequest,
    BenchmarkSuite,
    GateThresholds,
    GenerateExamRequest,
    PolicyDocument,
    RunRequest,
    SuiteRunReport,
    TargetConfig,
)
from truthgate.storage import get_run_by_id, list_recent_runs, save_arena_run, save_suite_run


WEB_DIR = Path(__file__).resolve().parent / "web"

app = FastAPI(
    title="TruthGate — Enterprise AI/RAG Hallucination Regression & Quality Gate",
    version=__version__,
)

if WEB_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(WEB_DIR)), name="static")


@app.get("/", include_in_schema=False)
def serve_index() -> FileResponse:
    index_path = WEB_DIR / "index.html"
    if not index_path.is_file():
        raise HTTPException(status_code=404, detail="Web UI assets not found.")
    return FileResponse(str(index_path))


@app.get("/api/health")
def health() -> Dict[str, str]:
    return {"status": "ok", "version": __version__}


@app.get("/api/suites")
def get_suites() -> List[Dict[str, Any]]:
    suites = list_suites()
    return [
        {
            "suite_id": s.suite_id,
            "name_tr": s.name_tr,
            "name_en": s.name_en,
            "domain": s.domain,
            "description_tr": s.description_tr,
            "description_en": s.description_en,
            "doc_count": len(s.documents),
            "case_count": len(s.cases),
            "thresholds": s.thresholds.model_dump(),
        }
        for s in suites
    ]


@app.get("/api/suites/{suite_id}", response_model=BenchmarkSuite)
def get_suite_detail(suite_id: str) -> BenchmarkSuite:
    try:
        return load_suite(suite_id)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.post("/api/run", response_model=SuiteRunReport)
def execute_run(req: RunRequest) -> SuiteRunReport:
    try:
        suite = load_suite(req.suite_id)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    try:
        report = run_suite(suite, req.target, thresholds=req.thresholds)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc

    save_suite_run(report)
    return report


@app.post("/api/arena", response_model=ArenaComparisonReport)
def execute_arena(req: ArenaRequest) -> ArenaComparisonReport:
    try:
        suite = load_suite(req.suite_id)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    try:
        arena = run_arena(suite, req.baseline, req.candidate, thresholds=req.thresholds)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc

    save_arena_run(arena)
    return arena


@app.post("/api/generate-exam")
def execute_generate_exam(req: GenerateExamRequest) -> Dict[str, Any]:
    if not req.content.strip():
        raise HTTPException(status_code=400, detail="Doküman içeriği boş olamaz.")

    doc = PolicyDocument(
        doc_id=req.doc_id.strip() or "DOC-CUSTOM-1",
        title=req.title.strip() or "Özel Politika Dokümanı",
        effective_date=req.effective_date.strip() or "2026-01-01",
        content=req.content.strip(),
    )
    cases = generate_adversarial_exam(
        [doc],
        max_questions=req.max_questions,
        provider=req.provider,
        api_key=req.api_key,
    )
    custom_suite = BenchmarkSuite(
        suite_id="custom_synthetic",
        name_tr=f"Sentetik Sınav: {doc.title}",
        name_en=f"Synthetic Exam: {doc.title}",
        domain="Custom Policy",
        description_tr="Dokümandan otomatik üretilen 5 kategorili zorlu doğrulama sınavı.",
        description_en="Auto-generated 5-category adversarial exam from policy text.",
        thresholds=GateThresholds(),
        documents=[doc],
        cases=cases,
    )

    arena_report = None
    if req.run_arena_comparison:
        baseline = req.baseline or TargetConfig(
            label="Baseline (Prompt v1 / Gevşek)",
            provider="simulation",
            model="v1_unconstrained",
            system_prompt_variant="v1_loose",
        )
        candidate = req.candidate or TargetConfig(
            label="Candidate (Prompt v2 / Strict Guardrail)",
            provider="simulation",
            model="v2_strict_rag",
            system_prompt_variant="v2_strict",
        )
        arena_report = run_arena(custom_suite, baseline, candidate)
        save_arena_run(arena_report)

    return {
        "suite": custom_suite.model_dump(),
        "cases": [c.model_dump() for c in cases],
        "arena": arena_report.model_dump() if arena_report else None,
    }


@app.get("/api/runs")
def fetch_runs(limit: int = 30) -> List[Dict[str, Any]]:
    return list_recent_runs(limit=limit)


@app.get("/api/runs/{run_id}")
def fetch_run_detail(run_id: str) -> Dict[str, Any]:
    data = get_run_by_id(run_id)
    if data is None:
        raise HTTPException(status_code=404, detail=f"Run bulunamadı: {run_id}")
    return data
