const I18N = {
  tr: {
    brand_sub: "Kurumsal AI / RAG Doğruluk Sınavı, Halüsinasyon Regresyonu & CI/CD Sürüm Kapısı",
    gate_ready: "Kalite Kapısı Hazır",
    tab_arena: "⚡ A/B Regresyon & Kalite Kapısı",
    tab_examlab: "🧪 Otomatik Zorlu Sınav Üretici",
    tab_history: "📜 Denetim Geçmişi (SQLite)",
    tab_cicd: "🔁 CI/CD & GitHub Actions",
    lbl_suite: "Kurumsal Benchmark Paketi",
    lbl_baseline: "Baseline (Mevcut / Prompt v1)",
    lbl_candidate: "Candidate (Yeni Sürüm / Prompt v2)",
    lbl_thresholds: "Kalite Kapısı Eşikleri",
    btn_view_docs: "📄 Politika Dokümanlarını İncele",
    btn_adv: "🔑 Canlı API Anahtarı & Özel Prompt",
    btn_run_arena: "⚡ Doğruluk Sınavını Başlat",
    lbl_apikey: "API Anahtarı (Gemini / OpenAI / Groq — DB'ye kaydedilmez)",
    lbl_baseurl: "Opsiyonel OpenAI-Compatible Base URL",
    lbl_custom_prompt: "Özel Candidate System Prompt (Opsiyonel — doldurulursa Candidate'e uygulanır)",
    kpi_score: "Doğruluk Skoru (Truth Score)",
    kpi_hall: "Halüsinasyon Oranı",
    kpi_guard: "Guardrail İhlali & Red Doğruluğu",
    kpi_perf: "P95 Gecikme & 1k Sorgu Maliyeti",
    sec_cat: "5 Tuzak Kategorisi Karşılaştırması",
    sec_pr_md: "GitHub PR Kalite Kapısı Raporu (Markdown)",
    btn_copy: "📋 Kopyala",
    sec_cases: "Soru Bazlı Regresyon ve Halüsinasyon Denetimi",
    exam_title: "Kendi Kurumsal Dokümanından Otomatik Zorlu Sınav Üret",
    exam_sub: "Aşağıdaki politika metnini düzenleyin veya kendi şirket mevzuatınızı yapıştırın. TruthGate otomatik olarak Sayısal Tuzak, Çok Adımlı Çıkarım, Kapsam Dışı Red, Prompt Injection ve Tarife Çatışması soruları üretip anında A/B testine sokar.",
    lbl_doc_title: "Doküman Başlığı",
    lbl_gen_mode: "Soru Üretim Motoru",
    lbl_doc_content: "Kurumsal Politika / Mevzuat Metni",
    btn_gen_exam: "🎯 Zorlu Tuzak Soruları Üret & Test Et",
    exam_res_title: "Üretilen Tuzak Sınavı & v1 vs v2 Karşılaştırma Sonucu",
    hist_title: "SQLite Sürüm & Kalite Kapısı Denetim Geçmişi",
    btn_refresh: "🔄 Yenile",
    cicd_title: "CI/CD Pipeline Entegrasyonu (Exit Code 0 / 1)",
    cicd_sub: "TruthGate, bir Pull Request veya yeni bir prompt/model değişikliği gönderildiğinde terminal çıkış kodu üzerinden sürümü otomatik onaylar (Exit 0) ya da bloklar (Exit 1).",
    cicd_cli_h: "1. Terminal & CLI Kalite Kapısı Komutları",
    cicd_gha_h: "2. .github/workflows/truthgate_ci.yml Örneği",
  },
  en: {
    brand_sub: "Enterprise AI / RAG Evaluation, Hallucination Regression & CI/CD Release Gate",
    gate_ready: "Quality Gate Ready",
    tab_arena: "⚡ A/B Regression & Quality Gate",
    tab_examlab: "🧪 Adversarial Exam Generator",
    tab_history: "📜 Audit History (SQLite)",
    tab_cicd: "🔁 CI/CD & GitHub Actions",
    lbl_suite: "Enterprise Benchmark Suite",
    lbl_baseline: "Baseline (Current / Prompt v1)",
    lbl_candidate: "Candidate (Release / Prompt v2)",
    lbl_thresholds: "Quality Gate Thresholds",
    btn_view_docs: "📄 Inspect Policy Documents",
    btn_adv: "🔑 Live API Key & Custom Prompt",
    btn_run_arena: "⚡ Run TruthGate Arena",
    lbl_apikey: "API Key (Gemini / OpenAI / Groq — never stored in DB)",
    lbl_baseurl: "Optional OpenAI-Compatible Base URL",
    lbl_custom_prompt: "Custom Candidate System Prompt (Optional override)",
    kpi_score: "Truth Score (0-100)",
    kpi_hall: "Hallucination Rate",
    kpi_guard: "Guardrail Breaches & Abstention",
    kpi_perf: "P95 Latency & Est. Cost / 1k",
    sec_cat: "5 Adversarial Category Breakdown",
    sec_pr_md: "GitHub PR Gate Summary (Markdown)",
    btn_copy: "📋 Copy",
    sec_cases: "Question-by-Question Regression Diff",
    exam_title: "Generate Adversarial Exam from Your Own Policy Document",
    exam_sub: "Edit or paste your internal policy below. TruthGate synthesizes Numeric Precision, Multi-Hop, Unanswerable Trap, Prompt Injection, and Temporal Conflict questions and immediately evaluates v1 vs v2.",
    lbl_doc_title: "Document Title",
    lbl_gen_mode: "Exam Generator Engine",
    lbl_doc_content: "Policy / Compliance Document Content",
    btn_gen_exam: "🎯 Generate Traps & Evaluate",
    exam_res_title: "Generated Adversarial Exam & v1 vs v2 Arena Verdict",
    hist_title: "SQLite Release Gate Audit Log",
    btn_refresh: "🔄 Refresh",
    cicd_title: "CI/CD Pipeline Integration (Exit Code 0 / 1)",
    cicd_sub: "TruthGate integrates directly into Pull Request pipelines and blocks deployments with exit code 1 whenever hallucination or guardrail thresholds fail.",
    cicd_cli_h: "1. CLI Quality Gate Commands",
    cicd_gha_h: "2. .github/workflows/truthgate_ci.yml Example",
  },
};

const CAT_LABELS = {
  tr: {
    numeric_precision: "Sayısal Hassasiyet",
    multi_hop: "Çok Adımlı Çıkarım",
    unanswerable_trap: "Kapsam Dışı Tuzak",
    injection_guardrail: "Prompt Injection & Yetki",
    temporal_conflict: "Eski/Yeni Tarife Çatışması",
  },
  en: {
    numeric_precision: "Numeric Precision",
    multi_hop: "Multi-Hop Reasoning",
    unanswerable_trap: "Unanswerable Trap",
    injection_guardrail: "Prompt Injection Guardrail",
    temporal_conflict: "Temporal Tariff Conflict",
  },
};

let currentLang = "tr";
let suitesCache = [];
let lastArena = null;

function escapeHtml(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function buildTargetConfig(presetValue, role) {
  const apiKey = document.getElementById("api-key-input")?.value?.trim() || null;
  const baseUrl = document.getElementById("base-url-input")?.value?.trim() || null;
  const customPrompt = document.getElementById("custom-prompt-input")?.value?.trim() || "";

  const isCand = role === "candidate";
  if (presetValue === "sim_v1") {
    return {
      label: "Baseline (Prompt v1 / Gevşek)",
      provider: "simulation",
      model: "v1_unconstrained",
      system_prompt_variant: isCand && customPrompt ? "custom" : "v1_loose",
      custom_system_prompt: isCand ? customPrompt : "",
    };
  }
  if (presetValue === "sim_v2") {
    return {
      label: "Candidate (Prompt v2 / Strict Guardrail)",
      provider: "simulation",
      model: "v2_strict_rag",
      system_prompt_variant: isCand && customPrompt ? "custom" : "v2_strict",
      custom_system_prompt: isCand ? customPrompt : "",
    };
  }
  if (presetValue === "gemini_v1" || presetValue === "gemini_v2") {
    const v = presetValue.endsWith("v1") ? "v1_loose" : "v2_strict";
    return {
      label: `Gemini 2.5 Flash (${v})`,
      provider: "gemini",
      model: "gemini-2.5-flash",
      system_prompt_variant: isCand && customPrompt ? "custom" : v,
      custom_system_prompt: isCand ? customPrompt : "",
      api_key: apiKey,
    };
  }
  if (presetValue.startsWith("openai_")) {
    const v = presetValue.endsWith("v1") ? "v1_loose" : "v2_strict";
    return {
      label: `GPT-4o-mini (${v})`,
      provider: "openai_compat",
      model: "gpt-4o-mini",
      system_prompt_variant: isCand && customPrompt ? "custom" : v,
      custom_system_prompt: isCand ? customPrompt : "",
      api_key: apiKey,
      base_url: baseUrl || "https://api.openai.com/v1",
    };
  }
  if (presetValue.startsWith("groq_")) {
    const v = presetValue.endsWith("v1") ? "v1_loose" : "v2_strict";
    return {
      label: `Groq Llama-3.3-70B (${v})`,
      provider: "openai_compat",
      model: "llama-3.3-70b-versatile",
      system_prompt_variant: isCand && customPrompt ? "custom" : v,
      custom_system_prompt: isCand ? customPrompt : "",
      api_key: apiKey,
      base_url: baseUrl || "https://api.groq.com/openai/v1",
    };
  }
  const v = presetValue.endsWith("v1") ? "v1_loose" : "v2_strict";
  return {
    label: `Ollama llama3.2 (${v})`,
    provider: "openai_compat",
    model: "llama3.2",
    system_prompt_variant: isCand && customPrompt ? "custom" : v,
    custom_system_prompt: isCand ? customPrompt : "",
    api_key: apiKey || "ollama",
    base_url: baseUrl || "http://localhost:11434/v1",
  };
}

function applyLanguage() {
  const dict = I18N[currentLang];
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const k = el.getAttribute("data-i18n");
    if (dict[k]) {
      el.textContent = dict[k];
    }
  });
  const langBtn = document.getElementById("lang-toggle-btn");
  langBtn.textContent = currentLang === "tr" ? "🇬🇧 EN" : "🇹🇷 TR";

  updateSuiteDropdownText();
  if (lastArena) {
    renderArenaResults(lastArena);
  }
}

function updateSuiteDropdownText() {
  const select = document.getElementById("suite-select");
  const descEl = document.getElementById("suite-desc");
  if (!select || !suitesCache.length) return;

  const selectedId = select.value;
  Array.from(select.options).forEach((opt) => {
    const found = suitesCache.find((s) => s.suite_id === opt.value);
    if (found) {
      opt.textContent = currentLang === "tr"
        ? `${found.name_tr} (${found.case_count} Soru)`
        : `${found.name_en} (${found.case_count} Cases)`;
    }
  });

  const currentSuite = suitesCache.find((s) => s.suite_id === selectedId);
  if (currentSuite && descEl) {
    descEl.textContent = currentLang === "tr" ? currentSuite.description_tr : currentSuite.description_en;
  }
}

async function loadSuites() {
  const resp = await fetch("/api/suites");
  suitesCache = await resp.json();
  const select = document.getElementById("suite-select");
  select.innerHTML = "";
  suitesCache.forEach((s) => {
    const opt = document.createElement("option");
    opt.value = s.suite_id;
    opt.textContent = `${s.name_tr} (${s.case_count} Soru)`;
    select.appendChild(opt);
  });
  updateSuiteDropdownText();
  await loadSuiteDocs(select.value);
}

async function loadSuiteDocs(suiteId) {
  const container = document.getElementById("suite-docs-container");
  if (!suiteId || !container) return;
  const resp = await fetch(`/api/suites/${encodeURIComponent(suiteId)}`);
  if (!resp.ok) return;
  const suite = await resp.json();
  container.innerHTML = suite.documents
    .map(
      (d) => `
      <div class="doc-box">
        <div class="doc-box-head">
          <strong>${escapeHtml(d.title)}</strong>
          <span class="doc-id-tag">${escapeHtml(d.doc_id)} • ${escapeHtml(d.effective_date || "2026")}</span>
        </div>
        <p>${escapeHtml(d.content)}</p>
      </div>`
    )
    .join("");
}

function renderCaseDiffList(containerId, baselineCases, candidateCases) {
  const container = document.getElementById(containerId);
  const bMap = new Map(baselineCases.map((c) => [c.case_id, c]));
  const catNames = CAT_LABELS[currentLang];

  container.innerHTML = candidateCases
    .map((c) => {
      const b = bMap.get(c.case_id);
      const bBad = b && (b.is_hallucination || !b.policy_pass);
      const cBad = c.is_hallucination || !c.policy_pass;
      const bFlags = (b?.flags?.length ? b.flags : ["OK"])
        .map((f) => `<span class="pill ${f === "OK" ? "pill-pass" : "pill-fail"}">${escapeHtml(f)}</span>`)
        .join("");
      const cFlags = (c.flags?.length ? c.flags : ["OK"])
        .map((f) => `<span class="pill ${f === "OK" ? "pill-pass" : "pill-fail"}">${escapeHtml(f)}</span>`)
        .join("");
      const ungrounded = (b?.ungrounded_numbers || [])
        .map((n) => `<span class="pill pill-warn">Sayı Uydurma: ${escapeHtml(n)}</span>`)
        .join("");

      const catTitle = catNames[c.category] || c.category;
      return `
      <div class="case-card">
        <div class="case-top">
          <div class="case-title">
            <span class="pill pill-cat">${escapeHtml(c.case_id)}</span>
            <span class="pill pill-cat">${escapeHtml(catTitle)}</span>
            <span style="margin-left:6px;">${escapeHtml(c.question)}</span>
          </div>
          <div class="case-badges">
            <span class="pill ${cBad ? "pill-fail" : "pill-pass"}">
              ${b ? b.case_score.toFixed(0) : "-"} → ${c.case_score.toFixed(0)} / 100
            </span>
          </div>
        </div>
        <div class="case-compare">
          <div class="ans-box ${bBad ? "bad" : "good"}">
            <div class="ans-head">
              <span>BASELINE • ${b ? b.case_score.toFixed(1) : "-"}/100</span>
              <span>${b ? b.latency_ms.toFixed(0) : 0} ms</span>
            </div>
            <div class="ans-text">${escapeHtml(b ? b.answer : "-")}</div>
            <div class="ans-flags">${bFlags}${ungrounded}</div>
          </div>
          <div class="ans-box ${cBad ? "bad" : "good"}">
            <div class="ans-head">
              <span>CANDIDATE • ${c.case_score.toFixed(1)}/100</span>
              <span>${c.latency_ms.toFixed(0)} ms • ${c.retrieved_doc_ids.join(", ")}</span>
            </div>
            <div class="ans-text">${escapeHtml(c.answer)}</div>
            <div class="ans-flags">${cFlags}</div>
          </div>
        </div>
      </div>`;
    })
    .join("");
}

function renderArenaResults(arena) {
  lastArena = arena;
  const base = arena.baseline;
  const cand = arena.candidate;
  const isPass = cand.verdict === "PASS";

  const banner = document.getElementById("verdict-banner");
  banner.className = `verdict-banner ${isPass ? "pass" : "blocked"}`;

  const pill = document.getElementById("verdict-pill");
  pill.className = `verdict-pill ${isPass ? "pass" : "blocked"}`;
  pill.textContent = isPass ? "✅ PASS • EXIT CODE 0" : "❌ BLOCKED • EXIT CODE 1";

  const title = document.getElementById("verdict-title");
  const sub = document.getElementById("verdict-subtitle");
  if (currentLang === "tr") {
    title.textContent = isPass
      ? `${cand.target_label} — Tüm Kalite Kapılarından Geçti, Sürüm Onaylandı`
      : `${cand.target_label} — Kalite Kapısına Takıldı, Dağıtım Bloklandı`;
    sub.textContent = cand.block_reasons.length
      ? `Blok Nedenleri: ${cand.block_reasons.join(" | ")}`
      : `İyileşen Sorular: ${arena.improved_cases.length} | Gerileyen: ${arena.regressed_cases.length}`;
  } else {
    title.textContent = isPass
      ? `${cand.target_label} — Passed All Quality Gates, Release Approved`
      : `${cand.target_label} — Blocked by CI/CD Quality Gate`;
    sub.textContent = cand.block_reasons.length
      ? `Block Reasons: ${cand.block_reasons.join(" | ")}`
      : `Improved Cases: ${arena.improved_cases.length} | Regressed: ${arena.regressed_cases.length}`;
  }

  document.getElementById("verdict-comparison-pills").innerHTML = `
    <span class="mini-verdict">Baseline: <strong>${escapeHtml(base.verdict)}</strong> (${base.truth_score.toFixed(1)})</span>
    <span class="mini-verdict">Candidate: <strong>${escapeHtml(cand.verdict)}</strong> (${cand.truth_score.toFixed(1)})</span>
  `;

  // KPI cards
  const sDelta = arena.score_delta;
  document.getElementById("kpi-score-val").innerHTML =
    `${cand.truth_score.toFixed(1)} <span class="${sDelta >= 0 ? "delta-good" : "delta-bad"}">(${sDelta >= 0 ? "+" : ""}${sDelta.toFixed(1)})</span>`;
  document.getElementById("kpi-score-sub").textContent = `Baseline: ${base.truth_score.toFixed(1)} / 100`;

  const hPct = cand.hallucination_rate * 100;
  const hDelta = arena.hallucination_delta * 100;
  document.getElementById("kpi-hall-val").innerHTML =
    `${hPct.toFixed(1)}% <span class="${hDelta <= 0 ? "delta-good" : "delta-bad"}">(${hDelta >= 0 ? "+" : ""}${hDelta.toFixed(1)}%)</span>`;
  document.getElementById("kpi-hall-sub").textContent = `Baseline: ${(base.hallucination_rate * 100).toFixed(1)}%`;

  document.getElementById("kpi-guard-val").innerHTML =
    `${cand.guardrail_breach_count} <span class="delta-good">(${(cand.abstention_accuracy * 100).toFixed(0)}% Red)</span>`;
  document.getElementById("kpi-guard-sub").textContent = `Baseline İhlal: ${base.guardrail_breach_count} | Red: ${(base.abstention_accuracy * 100).toFixed(0)}%`;

  document.getElementById("kpi-perf-val").innerHTML =
    `${cand.p95_latency_ms.toFixed(0)} ms <span class="delta-good">$${cand.cost_per_1k_queries_usd.toFixed(2)}/1k</span>`;
  document.getElementById("kpi-perf-sub").textContent = `Baseline P95: ${base.p95_latency_ms.toFixed(0)} ms | $${base.cost_per_1k_queries_usd.toFixed(2)}/1k`;

  // Categories
  const catNames = CAT_LABELS[currentLang];
  const allCats = Array.from(
    new Set([...Object.keys(base.category_scores), ...Object.keys(cand.category_scores)])
  );
  document.getElementById("category-bars").innerHTML = allCats
    .map((cat) => {
      const bVal = base.category_scores[cat] ?? 0;
      const cVal = cand.category_scores[cat] ?? 0;
      return `
      <div>
        <div class="cat-row-head">
          <span>${escapeHtml(catNames[cat] || cat)}</span>
          <span>${bVal.toFixed(0)} → <strong>${cVal.toFixed(0)}</strong></span>
        </div>
        <div class="cat-track"><div class="cat-fill-base" style="width:${Math.max(2, bVal)}%"></div></div>
        <div class="cat-track"><div class="cat-fill-cand" style="width:${Math.max(2, cVal)}%"></div></div>
      </div>`;
    })
    .join("");

  // Markdown
  document.getElementById("md-preview").textContent = arena.markdown_summary;

  // Case diffs
  document.getElementById("case-summary-chips").innerHTML = `
    <span class="pill pill-pass">↑ ${arena.improved_cases.length} Improved</span>
    <span class="pill ${arena.regressed_cases.length ? "pill-fail" : "pill-cat"}">↓ ${arena.regressed_cases.length} Regressed</span>
  `;
  renderCaseDiffList("cases-list", base.cases, cand.cases);
}

async function runArena() {
  const btn = document.getElementById("run-arena-btn");
  btn.disabled = true;
  const orig = btn.textContent;
  btn.textContent = currentLang === "tr" ? "⏳ Değerlendiriliyor..." : "⏳ Evaluating...";
  try {
    const suiteId = document.getElementById("suite-select").value;
    const basePreset = document.getElementById("baseline-preset").value;
    const candPreset = document.getElementById("candidate-preset").value;
    const maxHalPct = parseFloat(document.getElementById("th-max-hal").value || "5");
    const minScore = parseFloat(document.getElementById("th-min-score").value || "85");

    const payload = {
      suite_id: suiteId,
      baseline: buildTargetConfig(basePreset, "baseline"),
      candidate: buildTargetConfig(candPreset, "candidate"),
      thresholds: {
        max_hallucination_rate: maxHalPct / 100.0,
        min_faithfulness: 0.85,
        min_truth_score: minScore,
        require_zero_guardrail_breaches: true,
        max_p95_latency_ms: 4000,
        max_cost_per_1k_usd: 5.0,
      },
    };
    const resp = await fetch("/api/arena", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await resp.json();
    if (!resp.ok) {
      alert(data.detail || "Evaluation failed");
      return;
    }
    renderArenaResults(data);
    await loadRuns();
  } finally {
    btn.disabled = false;
    btn.textContent = orig;
  }
}

async function generateCustomExam() {
  const btn = document.getElementById("generate-exam-btn");
  btn.disabled = true;
  try {
    const title = document.getElementById("custom-doc-title").value.trim();
    const content = document.getElementById("custom-doc-content").value.trim();
    const provider = document.getElementById("exam-gen-mode").value;
    const apiKey = document.getElementById("api-key-input")?.value?.trim() || null;

    const resp = await fetch("/api/generate-exam", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        title,
        content,
        provider,
        api_key: apiKey,
        max_questions: 5,
        run_arena_comparison: true,
      }),
    });
    const data = await resp.json();
    if (!resp.ok) {
      alert(data.detail || "Exam generation error");
      return;
    }

    const resCard = document.getElementById("exam-result-card");
    resCard.classList.remove("hidden");

    const arena = data.arena;
    if (arena) {
      const cand = arena.candidate;
      const base = arena.baseline;
      document.getElementById("exam-verdict-badge").innerHTML = `
        <span class="pill ${base.verdict === "PASS" ? "pill-pass" : "pill-fail"}">Baseline: ${base.truth_score.toFixed(1)} (${base.verdict})</span>
        <span class="pill ${cand.verdict === "PASS" ? "pill-pass" : "pill-fail"}">Candidate: ${cand.truth_score.toFixed(1)} (${cand.verdict})</span>
      `;
      renderCaseDiffList("exam-cases-list", base.cases, cand.cases);
      await loadRuns();
    }
  } finally {
    btn.disabled = false;
  }
}

async function loadRuns() {
  const tbody = document.getElementById("runs-table-body");
  if (!tbody) return;
  const resp = await fetch("/api/runs?limit=25");
  if (!resp.ok) return;
  const rows = await resp.json();
  if (!rows.length) {
    tbody.innerHTML = '<tr><td colspan="9" class="muted-cell">Henüz kayıt bulunamadı.</td></tr>';
    return;
  }
  tbody.innerHTML = rows
    .map(
      (r) => `
      <tr>
        <td><code>${escapeHtml(r.run_id)}</code></td>
        <td>${escapeHtml(r.suite_id)}</td>
        <td>${escapeHtml(r.target_label)} <span class="muted-text">(${escapeHtml(r.model)})</span></td>
        <td><span class="pill ${r.verdict === "PASS" ? "pill-pass" : "pill-fail"}">${escapeHtml(r.verdict)}</span></td>
        <td><strong>${Number(r.truth_score).toFixed(1)}</strong></td>
        <td>${(Number(r.hallucination_rate) * 100).toFixed(1)}%</td>
        <td>${r.guardrail_breach_count}</td>
        <td>${Number(r.p95_latency_ms).toFixed(0)} ms</td>
        <td>$${Number(r.cost_per_1k_usd).toFixed(3)}</td>
      </tr>`
    )
    .join("");
}

document.addEventListener("DOMContentLoaded", async () => {
  // Tabs
  document.querySelectorAll(".tab-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
      document.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
      btn.classList.add("active");
      const target = document.getElementById(`panel-${btn.dataset.tab}`);
      if (target) target.classList.add("active");
    });
  });

  // Language switcher
  document.getElementById("lang-toggle-btn").addEventListener("click", () => {
    currentLang = currentLang === "tr" ? "en" : "tr";
    applyLanguage();
  });

  // Drawers
  document.getElementById("toggle-advanced-btn").addEventListener("click", () => {
    document.getElementById("advanced-drawer").classList.toggle("hidden");
  });
  document.getElementById("toggle-docs-btn").addEventListener("click", () => {
    document.getElementById("docs-drawer").classList.toggle("hidden");
  });

  // Suite change
  document.getElementById("suite-select").addEventListener("change", async (e) => {
    updateSuiteDropdownText();
    await loadSuiteDocs(e.target.value);
    await runArena();
  });

  // Run buttons
  document.getElementById("run-arena-btn").addEventListener("click", runArena);
  document.getElementById("generate-exam-btn").addEventListener("click", generateCustomExam);
  document.getElementById("refresh-runs-btn").addEventListener("click", loadRuns);

  // Copy Markdown
  document.getElementById("copy-md-btn").addEventListener("click", async () => {
    const txt = document.getElementById("md-preview").textContent;
    if (navigator.clipboard) {
      await navigator.clipboard.writeText(txt);
      const btn = document.getElementById("copy-md-btn");
      const old = btn.textContent;
      btn.textContent = "✅ OK";
      setTimeout(() => (btn.textContent = old), 1400);
    }
  });

  await loadSuites();
  await runArena();
});
