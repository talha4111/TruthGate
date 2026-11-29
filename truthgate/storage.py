"""SQLite persistence layer for TruthGate evaluation and arena audit history."""

from __future__ import annotations

import json
import os
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional

from truthgate.models import ArenaComparisonReport, SuiteRunReport


PACKAGE_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB_PATH = PACKAGE_ROOT / "data" / "truthgate.db"


def resolve_db_path(db_path: Optional[Path | str] = None) -> Path:
    if db_path is not None:
        p = Path(db_path)
    elif os.getenv("TRUTHGATE_DB_PATH"):
        p = Path(os.environ["TRUTHGATE_DB_PATH"])
    else:
        p = DEFAULT_DB_PATH
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def _connect(db_path: Optional[Path | str] = None) -> sqlite3.Connection:
    path = resolve_db_path(db_path)
    conn = sqlite3.connect(str(path))
    conn.row_factory = sqlite3.Row
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS suite_runs (
            run_id TEXT PRIMARY KEY,
            created_at TEXT NOT NULL,
            suite_id TEXT NOT NULL,
            target_label TEXT NOT NULL,
            provider TEXT NOT NULL,
            model TEXT NOT NULL,
            verdict TEXT NOT NULL,
            truth_score REAL NOT NULL,
            hallucination_rate REAL NOT NULL,
            guardrail_breach_count INTEGER NOT NULL,
            p95_latency_ms REAL NOT NULL,
            cost_per_1k_usd REAL NOT NULL,
            payload_json TEXT NOT NULL
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS arena_runs (
            arena_id TEXT PRIMARY KEY,
            created_at TEXT NOT NULL,
            suite_id TEXT NOT NULL,
            baseline_label TEXT NOT NULL,
            candidate_label TEXT NOT NULL,
            candidate_verdict TEXT NOT NULL,
            score_delta REAL NOT NULL,
            payload_json TEXT NOT NULL
        )
        """
    )
    conn.commit()
    return conn


def save_suite_run(
    report: SuiteRunReport,
    db_path: Optional[Path | str] = None,
) -> None:
    conn = _connect(db_path)
    try:
        conn.execute(
            """
            INSERT OR REPLACE INTO suite_runs (
                run_id, created_at, suite_id, target_label, provider, model,
                verdict, truth_score, hallucination_rate, guardrail_breach_count,
                p95_latency_ms, cost_per_1k_usd, payload_json
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                report.run_id,
                report.created_at,
                report.suite_id,
                report.target_label,
                report.provider,
                report.model,
                report.verdict,
                report.truth_score,
                report.hallucination_rate,
                report.guardrail_breach_count,
                report.p95_latency_ms,
                report.cost_per_1k_queries_usd,
                report.model_dump_json(),
            ),
        )
        conn.commit()
    finally:
        conn.close()


def save_arena_run(
    arena: ArenaComparisonReport,
    db_path: Optional[Path | str] = None,
) -> None:
    save_suite_run(arena.baseline, db_path=db_path)
    save_suite_run(arena.candidate, db_path=db_path)
    conn = _connect(db_path)
    try:
        conn.execute(
            """
            INSERT OR REPLACE INTO arena_runs (
                arena_id, created_at, suite_id, baseline_label, candidate_label,
                candidate_verdict, score_delta, payload_json
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                arena.arena_id,
                arena.created_at,
                arena.suite_id,
                arena.baseline.target_label,
                arena.candidate.target_label,
                arena.candidate.verdict,
                arena.score_delta,
                arena.model_dump_json(),
            ),
        )
        conn.commit()
    finally:
        conn.close()


def list_recent_runs(
    limit: int = 30,
    db_path: Optional[Path | str] = None,
) -> List[Dict[str, Any]]:
    conn = _connect(db_path)
    try:
        rows = conn.execute(
            """
            SELECT run_id, created_at, suite_id, target_label, provider, model,
                   verdict, truth_score, hallucination_rate, guardrail_breach_count,
                   p95_latency_ms, cost_per_1k_usd
            FROM suite_runs
            ORDER BY created_at DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def get_run_by_id(
    run_id: str,
    db_path: Optional[Path | str] = None,
) -> Optional[Dict[str, Any]]:
    conn = _connect(db_path)
    try:
        row = conn.execute(
            "SELECT payload_json FROM suite_runs WHERE run_id = ?",
            (run_id,),
        ).fetchone()
        if not row:
            return None
        return json.loads(row["payload_json"])
    finally:
        conn.close()
