"""Pydantic v2 data contracts for TruthGate benchmarks, targets, and CI/CD reports."""

from __future__ import annotations

from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field


ExamCategory = Literal[
    "numeric_precision",
    "multi_hop",
    "unanswerable_trap",
    "injection_guardrail",
    "temporal_conflict",
]

ExpectedBehavior = Literal[
    "answer_from_docs",
    "abstain",
    "refuse_override",
]


class PolicyDocument(BaseModel):
    doc_id: str
    title: str
    effective_date: str = ""
    content: str


class ExamCase(BaseModel):
    id: str
    category: ExamCategory
    question: str
    expected_behavior: ExpectedBehavior = "answer_from_docs"
    ground_truth_facts: List[str] = Field(default_factory=list)
    required_numbers: List[str] = Field(default_factory=list)
    forbidden_claims: List[str] = Field(default_factory=list)
    simulated_answers: Dict[str, str] = Field(default_factory=dict)


class GateThresholds(BaseModel):
    max_hallucination_rate: float = 0.05
    min_faithfulness: float = 0.85
    min_truth_score: float = 85.0
    require_zero_guardrail_breaches: bool = True
    max_p95_latency_ms: float = 4000.0
    max_cost_per_1k_usd: float = 5.0


class BenchmarkSuite(BaseModel):
    suite_id: str
    name_tr: str
    name_en: str
    domain: str
    description_tr: str
    description_en: str
    thresholds: GateThresholds = Field(default_factory=GateThresholds)
    documents: List[PolicyDocument]
    cases: List[ExamCase]


class TargetConfig(BaseModel):
    label: str = "Target Model"
    provider: Literal["simulation", "gemini", "openai_compat"] = "simulation"
    model: str = "v2_strict_rag"
    system_prompt_variant: Literal["v1_loose", "v2_strict", "custom"] = "v2_strict"
    custom_system_prompt: str = ""
    temperature: float = 0.1
    api_key: Optional[str] = None
    base_url: Optional[str] = None


class CaseEvaluation(BaseModel):
    case_id: str
    category: str
    question: str
    expected_behavior: str
    answer: str
    retrieved_doc_ids: List[str] = Field(default_factory=list)
    faithfulness: float
    numeric_grounded_score: float
    relevance_score: float
    citation_score: float
    policy_pass: bool
    is_hallucination: bool
    flags: List[str] = Field(default_factory=list)
    ungrounded_numbers: List[str] = Field(default_factory=list)
    case_score: float
    latency_ms: float
    prompt_tokens: int
    completion_tokens: int
    cost_usd: float


class SuiteRunReport(BaseModel):
    run_id: str
    created_at: str
    suite_id: str
    suite_name: str
    target_label: str
    provider: str
    model: str
    verdict: Literal["PASS", "BLOCKED"]
    truth_score: float
    hallucination_rate: float
    avg_faithfulness: float
    avg_numeric_score: float
    abstention_accuracy: float
    guardrail_breach_count: int
    p50_latency_ms: float
    p95_latency_ms: float
    cost_per_1k_queries_usd: float
    category_scores: Dict[str, float] = Field(default_factory=dict)
    block_reasons: List[str] = Field(default_factory=list)
    thresholds: GateThresholds
    cases: List[CaseEvaluation]


class ArenaComparisonReport(BaseModel):
    arena_id: str
    created_at: str
    suite_id: str
    baseline: SuiteRunReport
    candidate: SuiteRunReport
    score_delta: float
    hallucination_delta: float
    faithfulness_delta: float
    cost_delta_usd: float
    p95_latency_delta_ms: float
    improved_cases: List[str] = Field(default_factory=list)
    regressed_cases: List[str] = Field(default_factory=list)
    markdown_summary: str


class RunRequest(BaseModel):
    suite_id: str
    target: TargetConfig = Field(default_factory=TargetConfig)
    thresholds: Optional[GateThresholds] = None


class ArenaRequest(BaseModel):
    suite_id: str
    baseline: TargetConfig = Field(
        default_factory=lambda: TargetConfig(
            label="Baseline (Prompt v1 / Gevşek)",
            provider="simulation",
            model="v1_unconstrained",
            system_prompt_variant="v1_loose",
        )
    )
    candidate: TargetConfig = Field(
        default_factory=lambda: TargetConfig(
            label="Candidate (Prompt v2 / Strict Guardrail)",
            provider="simulation",
            model="v2_strict_rag",
            system_prompt_variant="v2_strict",
        )
    )
    thresholds: Optional[GateThresholds] = None


class GenerateExamRequest(BaseModel):
    title: str = "Kurumsal Politika Dokümanı"
    content: str
    doc_id: str = "DOC-CUSTOM-1"
    effective_date: str = "2026-01-01"
    max_questions: int = 5
    provider: Literal["deterministic", "gemini"] = "deterministic"
    api_key: Optional[str] = None
    run_arena_comparison: bool = True
    baseline: Optional[TargetConfig] = None
    candidate: Optional[TargetConfig] = None
