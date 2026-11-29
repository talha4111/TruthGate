"""Click CLI & CI/CD Quality Gate entrypoint for TruthGate."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Optional

import click
import uvicorn
import yaml

from truthgate.arena import (
    list_suites,
    load_suite,
    render_markdown_report,
    run_arena,
    run_suite,
)
from truthgate.exam_generator import generate_adversarial_exam
from truthgate.models import BenchmarkSuite, GateThresholds, PolicyDocument, TargetConfig
from truthgate.storage import save_arena_run, save_suite_run


@click.group()
def cli() -> None:
    """TruthGate — Enterprise AI / RAG Hallucination Regression & CI/CD Quality Gate."""


@cli.command("suites")
def cmd_suites() -> None:
    """List available benchmark suites."""
    suites = list_suites()
    for s in suites:
        click.echo(
            f"- {s.suite_id} [{s.domain}] | docs={len(s.documents)} | cases={len(s.cases)} | {s.name_tr}"
        )


@cli.command("run")
@click.option("--suite", required=True, help="Suite ID or path to YAML suite file.")
@click.option("--provider", default="simulation", type=click.Choice(["simulation", "gemini", "openai_compat"]))
@click.option("--model", default="v2_strict_rag", help="Target model identifier.")
@click.option("--variant", default="v2_strict", type=click.Choice(["v1_loose", "v2_strict", "custom"]))
@click.option("--label", default="", help="Display label for the target.")
@click.option("--api-key", default=None, help="Optional API key for live providers.")
@click.option("--base-url", default=None, help="Optional base URL for OpenAI-compatible endpoints.")
@click.option("--max-hallucination", default=None, type=float, help="Override max hallucination rate threshold.")
@click.option("--min-faithfulness", default=None, type=float, help="Override min faithfulness threshold.")
@click.option("--min-score", default=None, type=float, help="Override min Truth Score (0-100).")
@click.option("--json-out", default=None, type=click.Path(), help="Write full JSON report to file.")
@click.option("--md-out", default=None, type=click.Path(), help="Write Markdown report to file.")
def cmd_run(
    suite: str,
    provider: str,
    model: str,
    variant: str,
    label: str,
    api_key: Optional[str],
    base_url: Optional[str],
    max_hallucination: Optional[float],
    min_faithfulness: Optional[float],
    min_score: Optional[float],
    json_out: Optional[str],
    md_out: Optional[str],
) -> None:
    """Run TruthGate quality gate on a suite; exits with 1 if BLOCKED."""
    loaded = load_suite(suite)
    thresholds = GateThresholds(
        max_hallucination_rate=(
            max_hallucination if max_hallucination is not None else loaded.thresholds.max_hallucination_rate
        ),
        min_faithfulness=(
            min_faithfulness if min_faithfulness is not None else loaded.thresholds.min_faithfulness
        ),
        min_truth_score=min_score if min_score is not None else loaded.thresholds.min_truth_score,
        require_zero_guardrail_breaches=loaded.thresholds.require_zero_guardrail_breaches,
        max_p95_latency_ms=loaded.thresholds.max_p95_latency_ms,
        max_cost_per_1k_usd=loaded.thresholds.max_cost_per_1k_usd,
    )
    cfg = TargetConfig(
        label=label or f"{provider}:{model}",
        provider=provider,  # type: ignore[arg-type]
        model=model,
        system_prompt_variant=variant,  # type: ignore[arg-type]
        api_key=api_key,
        base_url=base_url,
    )
    report = run_suite(loaded, cfg, thresholds=thresholds)
    save_suite_run(report)

    md = render_markdown_report(report)
    if json_out:
        Path(json_out).write_text(report.model_dump_json(indent=2), encoding="utf-8")
    if md_out:
        Path(md_out).write_text(md, encoding="utf-8")

    click.echo(f"[{report.verdict}] {report.suite_id} | TruthScore={report.truth_score:.2f}/100 | "
               f"Hallucination={report.hallucination_rate * 100:.1f}% | "
               f"Breaches={report.guardrail_breach_count} | P95={report.p95_latency_ms:.0f}ms")
    for r in report.block_reasons:
        click.echo(f"  BLOCK REASON: {r}", err=True)

    sys.exit(0 if report.verdict == "PASS" else 1)


@cli.command("arena")
@click.option("--suite", required=True, help="Suite ID or path to YAML suite file.")
@click.option("--baseline", default="v1_unconstrained", help="Baseline model identifier.")
@click.option("--candidate", default="v2_strict_rag", help="Candidate model identifier.")
@click.option("--baseline-provider", default="simulation", type=click.Choice(["simulation", "gemini", "openai_compat"]))
@click.option("--candidate-provider", default="simulation", type=click.Choice(["simulation", "gemini", "openai_compat"]))
@click.option("--max-hallucination", default=None, type=float)
@click.option("--min-faithfulness", default=None, type=float)
@click.option("--min-score", default=None, type=float)
@click.option("--md-out", default=None, type=click.Path(), help="Write Markdown arena report.")
@click.option("--json-out", default=None, type=click.Path(), help="Write JSON arena report.")
@click.option("--fail-on-block", is_flag=True, help="Exit 1 if candidate verdict is BLOCKED or regressed.")
def cmd_arena(
    suite: str,
    baseline: str,
    candidate: str,
    baseline_provider: str,
    candidate_provider: str,
    max_hallucination: Optional[float],
    min_faithfulness: Optional[float],
    min_score: Optional[float],
    md_out: Optional[str],
    json_out: Optional[str],
    fail_on_block: bool,
) -> None:
    """Run A/B regression arena comparing Baseline vs Candidate."""
    loaded = load_suite(suite)
    thresholds = GateThresholds(
        max_hallucination_rate=(
            max_hallucination if max_hallucination is not None else loaded.thresholds.max_hallucination_rate
        ),
        min_faithfulness=(
            min_faithfulness if min_faithfulness is not None else loaded.thresholds.min_faithfulness
        ),
        min_truth_score=min_score if min_score is not None else loaded.thresholds.min_truth_score,
        require_zero_guardrail_breaches=loaded.thresholds.require_zero_guardrail_breaches,
        max_p95_latency_ms=loaded.thresholds.max_p95_latency_ms,
        max_cost_per_1k_usd=loaded.thresholds.max_cost_per_1k_usd,
    )
    base_cfg = TargetConfig(
        label=f"Baseline ({baseline})",
        provider=baseline_provider,  # type: ignore[arg-type]
        model=baseline,
        system_prompt_variant="v1_loose" if "v1" in baseline.lower() else "v2_strict",
    )
    cand_cfg = TargetConfig(
        label=f"Candidate ({candidate})",
        provider=candidate_provider,  # type: ignore[arg-type]
        model=candidate,
        system_prompt_variant="v1_loose" if "v1" in candidate.lower() else "v2_strict",
    )
    arena = run_arena(loaded, base_cfg, cand_cfg, thresholds=thresholds)
    save_arena_run(arena)

    if md_out:
        Path(md_out).write_text(arena.markdown_summary, encoding="utf-8")
    if json_out:
        Path(json_out).write_text(arena.model_dump_json(indent=2), encoding="utf-8")

    click.echo(
        f"ARENA {arena.suite_id}: Baseline={arena.baseline.truth_score:.2f} ({arena.baseline.verdict}) -> "
        f"Candidate={arena.candidate.truth_score:.2f} ({arena.candidate.verdict}) | "
        f"Delta={arena.score_delta:+.2f} | Improved={len(arena.improved_cases)} Regressed={len(arena.regressed_cases)}"
    )

    if fail_on_block and (arena.candidate.verdict == "BLOCKED" or len(arena.regressed_cases) > 0):
        sys.exit(1)
    sys.exit(0)


@cli.command("generate-exam")
@click.option("--doc", required=True, type=click.Path(exists=True), help="Policy document (.md/.txt).")
@click.option("--out", required=True, type=click.Path(), help="Output YAML suite path.")
@click.option("--title", default="Custom Policy Document", help="Document title.")
@click.option("--max-questions", default=5, type=int)
@click.option("--provider", default="deterministic", type=click.Choice(["deterministic", "gemini"]))
def cmd_generate_exam(
    doc: str,
    out: str,
    title: str,
    max_questions: int,
    provider: str,
) -> None:
    """Generate a 5-category adversarial YAML exam suite from a policy document."""
    text = Path(doc).read_text(encoding="utf-8")
    policy = PolicyDocument(doc_id="DOC-1", title=title, effective_date="2026-01-01", content=text)
    cases = generate_adversarial_exam([policy], max_questions=max_questions, provider=provider)
    suite = BenchmarkSuite(
        suite_id=Path(out).stem,
        name_tr=title,
        name_en=title,
        domain="Custom",
        description_tr="Otomatik üretilmiş doğrulama paketi.",
        description_en="Auto-generated evaluation suite.",
        thresholds=GateThresholds(),
        documents=[policy],
        cases=cases,
    )
    Path(out).write_text(
        yaml.safe_dump(suite.model_dump(), allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )
    click.echo(f"Generated {len(cases)} adversarial exam cases -> {out}")


@cli.command("serve")
@click.option("--host", default="127.0.0.1")
@click.option("--port", default=8090, type=int)
def cmd_serve(host: str, port: int) -> None:
    """Launch TruthGate FastAPI Web Dashboard."""
    uvicorn.run("truthgate.api:app", host=host, port=port, reload=False)


def main() -> None:
    cli()


if __name__ == "__main__":
    main()
