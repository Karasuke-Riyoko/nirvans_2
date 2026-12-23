/* ============================================================================
   view-assess.js — AI Assessment Engine View
   ========================================================================== */

(function (App) {
  "use strict";
  const esc = App.esc, fmt = App.fmt, api = App.api;
  const V = App.views = App.views || {};
  const DOM_ORDER = App.DOM_ORDER || ["statistical", "technical", "governance", "behavioural"];
  const DOM_SHORT = App.DOM_SHORT || {
    statistical: "Statistical",
    technical: "Technical",
    governance: "Governance",
    behavioural: "Behavioural"
  };
  const courseCard = App.courseCard, courseBadges = App.courseBadges;

  /* =====================================================================
     Curated Auto-Generated Training Notes (5 distinct statistical domains)
     ===================================================================== */

  const SAMPLE_NOTES = [
    {
      id: "data-quality",
      title: "Data Quality Assurance in Official Statistics",
      shortTitle: "Data Quality Assurance",
      category: "Statistical Standards & Metadata",
      badgeClass: "accent",
      icon: "📊",
      description: "NQAF quality dimensions, editing, imputation, outlier handling, and CV thresholds.",
      text: `Data Quality Assurance in Official Statistics — Training Note

The National Quality Assurance Framework is the reference document that defines quality dimensions for Indian official statistics. Relevance is the degree to which statistics meet the current and potential needs of users. Accuracy is the closeness between an estimated value and the true population value it is intended to measure.

Timeliness refers to the length of time between the reference period of the data and the date of release. Punctuality is the gap between the actual release date and the date announced in the advance release calendar. Coherence is the degree to which statistics can be reliably combined with other statistical information within a broad analytical framework and over time.

Data editing is the process of detecting and correcting errors in collected data before estimation. Imputation is the replacement of a missing or inconsistent value with a substitute value derived from other observations or from a model. Selective editing prioritises the records whose correction would most change the published aggregate, so scarce scrutiny effort is spent where it matters.

An outlier is an observation that is numerically distant from the rest of the data and which may indicate either a genuine extreme value or a reporting error. The influence of an outlier on an estimate depends on both its distance from the centre of the distribution and its survey weight. Winsorisation is a treatment that caps extreme values at a chosen threshold rather than deleting them.

A quality report documents the methodology, the known limitations and the estimated errors of a statistical product. Sampling error arises because only a subset of the population is observed, and it is quantified by the standard error and the coefficient of variation. Non-sampling error includes coverage error, measurement error, processing error and non-response error, and it is generally harder to quantify than sampling error.

Coverage error occurs when the sampling frame does not perfectly correspond to the target population. Measurement error is the difference between the value recorded and the true value for the responding unit. Processing error is introduced during data entry, coding, editing or tabulation after collection.

The coefficient of variation is the ratio of the standard error to the estimate, expressed as a percentage. A commonly used release threshold is 20 per cent, above which an estimate is flagged as unreliable for publication. Metadata should accompany every release so that users can judge fitness for purpose independently.`
    },
    {
      id: "sampling-methods",
      title: "Sample Survey Design & Estimation Techniques",
      shortTitle: "Sample Survey Design",
      category: "Survey Methodology & Sampling",
      badgeClass: "moderate",
      icon: "📐",
      description: "NSS framework, stratified multi-stage sampling, PPS selection, calibration, and design effect.",
      text: `Sample Survey Design & Estimation Techniques — Training Note

The National Sample Survey is the premier multi-subject household survey operation in Indian official statistics. Survey sampling is the process of selecting an optimal representative subset of units from a designated population to infer characteristics of the whole universe. A comprehensive sampling frame lists all eligible operational units from which sample units are systematically drawn.

Stratification is the division of the target population into homogeneous subgroups called strata before sample selection. The principal advantage of stratification is that it substantially reduces the sampling variance of the estimator when strata are internally homogeneous and mutually distinct. In the standard NSS multi-stage design, first stage units are census villages in the rural sector and Urban Frame Survey blocks in the urban sector.

Probability proportional to size selection ensures that the chance of drawing any primary unit is directly proportional to a reliable measure of its size, such as household count or census population. Systematic sampling selects every kth unit from an ordered roster following a random start. The design weight represents the reciprocal of the selection probability and is applied to inflate sample observations to population totals.

Non-response occurs when a selected household cannot be contacted or declines participation. Non-response bias emerges whenever non-responding units differ systematically from cooperating respondents. Calibration weighting adjusts design weights to force weighted survey totals to match established external population benchmarks.

Cluster sampling introduces intra-cluster correlation among neighbouring units, typically inflating variance relative to simple random sampling of identical size, a penalty quantified by the design effect. Small area estimation models, including the Fay-Herriot area-level framework, combine direct sample estimates with administrative records to produce reliable statistics for micro-domains.`
    },
    {
      id: "national-accounts",
      title: "National Accounts & GDP Estimation Framework",
      shortTitle: "National Accounts & GDP",
      category: "Macroeconomic Statistics",
      badgeClass: "ok",
      icon: "📈",
      description: "SNA 2008 standards, GVA at basic prices, constant prices, GDP deflator, and double deflation.",
      text: `National Accounts & GDP Estimation Framework — Training Note

The compilation of National Accounts in India aligns with the United Nations System of National Accounts standard. Gross Domestic Product measures the total monetary value of all final goods and services produced within economic boundaries over a specified accounting period. Gross Value Added quantifies industry-specific contribution by subtracting intermediate consumption from total gross output.

Gross Value Added is measured at basic prices, incorporating net production taxes after deducting production subsidies. Adding product taxes and subtracting product subsidies from aggregate basic GVA yields Gross Domestic Product at market prices. National accounts are compiled both at current prices and at constant base-year prices to isolate authentic volume expansion from price inflation.

The GDP deflator is the comprehensive implicit price index derived as the ratio of nominal GDP to real GDP. Constant price series undergo periodic base-year revisions to reflect evolving industrial technology, emergent economic activities, and updated relative price structures. Double deflation separately deflates gross output and intermediate consumption by their respective specific price indices, preventing distortion in measured productivity.

In the institutional framework, formal corporate activity is measured through statutory financial filings in the Ministry of Corporate Affairs database. The unorganised and informal sectors are estimated using benchmark enterprise surveys, labor input indicators, and value-added ratios. Supply and Use Tables provide the overarching accounting matrix to reconcile product flows and guarantee statistical coherence across production and expenditure approaches.`
    },
    {
      id: "cpi-inflation",
      title: "Consumer Price Index (CPI) & Inflation Measurement",
      shortTitle: "CPI & Price Statistics",
      category: "Price Statistics & Indices",
      badgeClass: "high",
      icon: "🏷️",
      description: "Laspeyres formula, item basket weighting, geometric mean Jevons indices, and core inflation.",
      text: `Consumer Price Index & Inflation Measurement — Training Note

The Consumer Price Index measures changes over time in the general price level of a representative basket of goods and services purchased by target households. India compiles distinct indices for Rural, Urban, and Combined populations, anchored on consumption expenditure patterns established through nationwide Household Consumer Expenditure Surveys.

Index compilation follows the modified Laspeyres index methodology, maintaining fixed consumption expenditure weights from the benchmark base period. At the elementary aggregate level, price quotations collected across diverse market centers are synthesized using the geometric mean Jevons formulation to minimise the upward substitution bias common in simple arithmetic averages.

Headline inflation reflects the year-on-year percentage change in the headline All-India CPI Combined index. Core inflation excludes volatile food and energy sub-groups to track persistent underlying inflationary momentum across manufactured products and services. When designated brand varieties become permanently unavailable in local markets, chained imputation procedures replace missing quotations using comparable substitute items.

Periodic revision of the CPI series updates the commodity basket to reflect emergent digital consumer electronics, changing lifestyle habits, and modern educational expenditures. Rigorous quality control checks scrutinise price quotations against historical volatility envelopes, ensuring reliable index compilation for monetary policy formulation.`
    },
    {
      id: "data-governance",
      title: "Data Governance, Privacy & Security in Official Statistics",
      shortTitle: "Governance & Data Privacy",
      category: "Governance, Security & Privacy",
      badgeClass: "critical",
      icon: "🛡️",
      description: "DPDP compliance, microdata anonymisation, k-anonymity, differential privacy, and SDMX protocols.",
      text: `Data Governance, Privacy & Security in Official Statistics — Training Note

Modern statistical infrastructure demands robust data governance frameworks to ensure statistical confidentiality, institutional integrity, and compliance with statutory data protection mandates. The Digital Personal Data Protection Act establishes comprehensive legal principles governing the lawful processing, minimization, and safeguarding of personal microdata across government platforms.

Statistical confidentiality ensures that microdata acquired under official statistical statutes cannot be utilised for legal enforcement, taxation assessments, or administrative investigations against responding entities. Microdata anonymisation applies statistical disclosure control techniques to prevent identity and attribute re-identification in publicly disseminated research files.

Key disclosure limitation methods include k-anonymity, which requires every combination of indirect identifiers to be indistinguishable among at least k records in the file, and differential privacy, which injects mathematically calibrated noise into query outputs to guarantee individual record privacy. Access to confidential microdata is strictly governed by Role-Based Access Control and secure virtual data centers.

Complete audit logging preserves verifiable provenance of data transformations from initial collection through tabulation. Metadata harmonisation based on the Statistical Data and Metadata eXchange international standard guarantees semantic interoperability across ministries while enforcing fine-grained data classification and encryption standards.`
    }
  ];

  const SAMPLE_TEXT = SAMPLE_NOTES[0].text;

  /* =====================================================================
     Assessments — the intelligent assessment engine
     ===================================================================== */

  V.assess = {
    title: "AI Assessment Engine",
    subtitle: "Generate MCQs and quizzes from any learning material, with instant evaluation",
    async render(el, isActive) {
      let currentMode = "sample"; // "sample" | "doc"
      let selectedSampleIdx = 0;
      const health = (App.cache && App.cache.health) || {
        llm: { enabled: true, provider: "ollama", note: "Local Ollama LLM active on RTX 4060 GPU." }
      };
      const past = (App.cache && App.cache.pastAssessments) || { assessments: [] };

      el.innerHTML = `
      <div class="grid g-1-2 mb">
        <div class="card">
          <div class="card-head"><div><h3>1 · Provide material</h3>
            <p>Upload a document or select an auto-generated training note. Nothing is sent outside this server.</p></div></div>

          <div class="source-mode-bar mb">
            <div class="source-mode-tabs" role="tablist">
              <button type="button" class="source-tab active" id="tab-sample" data-mode="sample">
                <span>📝</span> <b>Auto-Generated Notes & Text</b>
              </button>
              <button type="button" class="source-tab" id="tab-doc" data-mode="doc">
                <span>📄</span> <b>Upload Document (PDF / DOCX)</b>
              </button>
            </div>
            <div class="active-source-indicator" id="active-source-ind">
              <span class="pulse-dot"></span>
              <span id="active-source-text">Active Source: Auto-Generated Note — <b>${esc(SAMPLE_NOTES[0].title)}</b></span>
            </div>
          </div>

          <!-- Section: Auto-Generated Notes & Pasted Text -->
          <div id="panel-sample" class="source-panel">
            <label class="field">
              <span style="display:flex;justify-content:space-between;align-items:center">
                <span>Select Auto-Generated Training Note</span>
                <span class="badge ${SAMPLE_NOTES[0].badgeClass}" id="sample-category-badge">${esc(SAMPLE_NOTES[0].category)}</span>
              </span>
              <select id="sample-select">
                ${SAMPLE_NOTES.map((s, idx) => `<option value="${idx}">${idx + 1}. ${esc(s.title)}</option>`).join("")}
              </select>
            </label>

            <div class="sample-chips-row mb-s">
              ${SAMPLE_NOTES.map((s, idx) => `
                <button type="button" class="sample-chip ${idx === 0 ? "active" : ""}" data-sample-idx="${idx}">
                  <span>${s.icon}</span> ${esc(s.shortTitle)}
                </button>
              `).join("")}
            </div>

            <div class="sample-desc-box mb-s" id="sample-desc">
              ${esc(SAMPLE_NOTES[0].description)}
            </div>

            <label class="field">
              <span style="display:flex;justify-content:space-between;align-items:center">
                <span>Training note text (editable)</span>
                <span class="small muted" id="word-count">${SAMPLE_NOTES[0].text.trim().split(/\s+/).filter(Boolean).length} words</span>
              </span>
              <textarea id="text" rows="7" placeholder="Paste or edit the training material…">${esc(SAMPLE_NOTES[0].text)}</textarea>
            </label>
          </div>

          <!-- Section: Upload Document -->
          <div id="panel-doc" class="source-panel" style="display:none">
            <label class="field"><span>Upload learning material</span>
              <input type="file" id="file" accept=".txt,.md,.docx,.pptx,.pdf,.html,.csv">
              <div class="hint">Supported: .docx, .pptx, .pdf, .txt, .md, .html, .csv — max 8 MB.
                DOCX and PPTX are parsed natively; PDF needs pypdf installed.</div>
            </label>

            <div id="file-card" class="file-preview-card mt-s" style="display:none">
              <div class="row tight" style="align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px">
                <div class="row tight" style="align-items:center">
                  <span style="font-size:1.2rem">📄</span>
                  <div>
                    <div id="file-card-name" style="font-weight:600;font-size:0.85rem"></div>
                    <div class="small muted" id="file-card-size"></div>
                  </div>
                </div>
                <div class="row tight">
                  <button type="button" class="btn sm light" id="btn-view-file" title="Preview attached document in viewer">
                    👁️ View Document
                  </button>
                  <button type="button" class="btn sm ghost text-danger" id="btn-clear-file" title="Remove attached document">
                    ✕ Remove file
                  </button>
                </div>
              </div>
            </div>
          </div>

          <div class="row mt">
            <label class="field" style="flex:1;margin:0"><span>${esc(App.t("Questions", "Questions"))}</span>
              <input type="number" id="count" value="5" min="3" max="25">
              <div class="small muted" style="font-size:10px;margin-top:2px;opacity:0.85">3–5 recommended for rapid generation</div>
            </label>
            <label class="field" style="flex:1;margin:0"><span>${esc(App.t("Difficulty", "Difficulty"))}</span>
              <select id="difficulty">
                <option value="mixed">Mixed</option><option value="easy">Easy</option>
                <option value="medium">Medium</option><option value="hard">Hard</option>
              </select></label>
            <label class="field" style="flex:1;margin:0"><span>${esc(App.t("Language / भाषा", "Language / भाषा"))}</span>
              <select id="language">
                <option value="en">English</option>
                <option value="hi">हिंदी (Hindi)</option>
                <option value="bilingual">द्विभाषी (Bilingual: English + हिंदी)</option>
              </select></label>
          </div>

          <button class="btn primary block mt" id="gen" data-magnetic data-cursor-label="RUN">${esc(App.t("Generate assessment", "Generate assessment"))}</button>

          <div class="demo-cred mt">
            <div class="row" style="justify-content:space-between">
              <b>Generation engine</b>
              <span class="badge ${health.llm.enabled ? "ok" : ""}" id="engine-badge">${esc(health.llm.provider)}</span>
            </div>
            <div class="small muted" style="margin-top:4px" id="engine-note">${esc(health.llm.note)}</div>
          </div>
        </div>

        <div class="card" id="quiz">
          ${App.empty("🧠", "No assessment generated yet",
            "The engine segments your material, mines key concepts, builds questions with plausible distractors, and grades with explanations.")}
        </div>
      </div>

      <div id="past-assessments-wrap"></div>`;

      function renderPastList(pastData) {
        const wrap = App.$("#past-assessments-wrap");
        if (!wrap) return;
        if (!pastData || !pastData.assessments || !pastData.assessments.length) {
          wrap.innerHTML = "";
          return;
        }
        wrap.innerHTML = `<div class="card">
          <div class="card-head"><div><h3>Previous assessments</h3>
            <p>Scores feed back into your competency profile automatically — click any past quiz to resume or review</p></div></div>
          <div class="table-wrap"><table class="tbl"><thead><tr>
            <th>Title</th><th>Source</th><th>Engine</th><th class="num">Score</th><th>Taken</th><th style="min-width:210px">Actions</th>
          </tr></thead><tbody>${pastData.assessments.map(a => `<tr>
            <td><b>${esc(a.title || "Untitled")}</b></td>
            <td class="small muted">${esc(fmt.trunc(a.source_name, 36))}</td>
            <td><span class="badge">${esc(a.engine)}</span></td>
            <td class="num tabular">${a.score == null ? "—" : `<b style="color:${
              a.score >= 70 ? "var(--ok)" : "var(--warn)"}">${fmt.n(a.score, 0)}%</b>`}</td>
            <td class="small">${fmt.date(a.created_at)}</td>
            <td class="nowrap">
              <div style="display:flex;gap:5px;align-items:center;flex-wrap:wrap">
                ${a.score == null
                  ? `<button class="btn sm primary" data-act="open-past" data-id="${a.id}">Resume →</button>`
                  : `<button class="btn sm light" data-act="open-past" data-id="${a.id}">Review (${fmt.n(a.score, 0)}%) →</button>`}
                <button class="btn sm light" data-act="export-past-docx" data-id="${a.id}" data-title="${esc(a.title || 'assessment')}" title="Export Question Paper as Microsoft Word (.docx)">📄 DOCX</button>
                <button class="btn sm light" data-act="print-past-paper" data-id="${a.id}" title="Print Question Paper">🖨️ Print</button>
              </div>
            </td></tr>`).join("")}
          </tbody></table></div></div>`;
      }

      if (past.assessments.length) {
        renderPastList(past);
      }

      // Revalidate health and previous assessments in background
      Promise.all([
        api.get("/api/health"),
        api.get("/api/assessments")
      ]).then(([h, p]) => {
        if (isActive && !isActive()) return;
        App.cache = { ...(App.cache || {}), health: h, pastAssessments: p };
        const b = App.$("#engine-badge");
        const n = App.$("#engine-note");
        if (b) {
          b.className = `badge ${h.llm && h.llm.enabled ? "ok" : ""}`;
          b.textContent = (h.llm && h.llm.provider) || "ollama";
        }
        if (n && h.llm) n.textContent = h.llm.note || "";
        renderPastList(p);
      }).catch(() => {});

      function saveActiveState(state) {
        App.activeAssessment = state;
        try {
          if (state) {
            sessionStorage.setItem("nirvans_active_assessment", JSON.stringify(state));
          } else {
            sessionStorage.removeItem("nirvans_active_assessment");
          }
        } catch (e) {}
      }

      function getActiveState() {
        if (App.activeAssessment) return App.activeAssessment;
        try {
          const s = sessionStorage.getItem("nirvans_active_assessment");
          if (s) return JSON.parse(s);
        } catch (e) {}
        return null;
      }

      function setMode(mode) {
        currentMode = mode;
        const tabSample = App.$("#tab-sample");
        const tabDoc = App.$("#tab-doc");
        const panelSample = App.$("#panel-sample");
        const panelDoc = App.$("#panel-doc");

        if (mode === "sample") {
          tabSample.classList.add("active");
          tabDoc.classList.remove("active");
          panelSample.style.display = "block";
          panelDoc.style.display = "none";
          updateSampleIndicator();
        } else {
          tabDoc.classList.add("active");
          tabSample.classList.remove("active");
          panelDoc.style.display = "block";
          panelSample.style.display = "none";
          updateDocIndicator();
        }
      }

      function updateSampleIndicator() {
        const text = App.$("#text").value.trim();
        const curSample = SAMPLE_NOTES[selectedSampleIdx];
        const isCurSample = text === curSample.text.trim();
        const activeTextEl = App.$("#active-source-text");
        if (isCurSample) {
          activeTextEl.innerHTML = `Active Source: Auto-Generated Note — <b>${esc(curSample.title)}</b>`;
        } else {
          const w = text.split(/\s+/).filter(Boolean).length;
          activeTextEl.innerHTML = `Active Source: Custom / Edited Note (<b>${w} words</b>)`;
        }
      }

      function updateDocIndicator() {
        const file = App.$("#file").files[0];
        const activeTextEl = App.$("#active-source-text");
        if (file) {
          activeTextEl.innerHTML = `Active Source: Uploaded Document — <b>${esc(file.name)}</b>`;
        } else {
          activeTextEl.innerHTML = `Active Source: Document Upload (<b>no file selected yet</b>)`;
        }
      }

      function loadSample(idx) {
        selectedSampleIdx = idx;
        const s = SAMPLE_NOTES[idx];
        App.$("#sample-select").value = String(idx);
        App.$("#text").value = s.text;
        App.$("#sample-category-badge").textContent = s.category;
        App.$("#sample-category-badge").className = `badge ${s.badgeClass}`;
        App.$("#sample-desc").textContent = s.description;
        const words = s.text.trim().split(/\s+/).filter(Boolean).length;
        App.$("#word-count").textContent = `${words} words`;

        App.$$(".sample-chip").forEach((chip, i) => {
          chip.classList.toggle("active", i === idx);
        });

        setMode("sample");
        App.toast(`Loaded: ${s.title}`, "ok");
      }

      App.$("#tab-sample").onclick = () => setMode("sample");
      App.$("#tab-doc").onclick = () => setMode("doc");

      App.$("#sample-select").onchange = (e) => {
        loadSample(+e.target.value);
      };

      App.$$(".sample-chip").forEach(chip => {
        chip.onclick = () => {
          const idx = +chip.getAttribute("data-sample-idx");
          loadSample(idx);
        };
      });

      App.$("#text").oninput = () => {
        const words = App.$("#text").value.trim().split(/\s+/).filter(Boolean).length;
        App.$("#word-count").textContent = `${words} words`;
        updateSampleIndicator();
      };

      App.$("#file").onchange = () => {
        const file = App.$("#file").files[0];
        if (file) {
          App.$("#file-card").style.display = "block";
          App.$("#file-card-name").textContent = file.name;
          App.$("#file-card-size").textContent = `${(file.size / 1024).toFixed(1)} KB`;
          setMode("doc");
          App.toast(`Document "${file.name}" ready for assessment.`, "ok");
        } else {
          App.$("#file-card").style.display = "none";
          updateDocIndicator();
        }
      };

      App.$("#btn-clear-file").onclick = () => {
        App.$("#file").value = "";
        App.$("#file-card").style.display = "none";
        setMode("sample");
        App.toast("Attached file cleared. Active source switched to auto-generated note.", "ok");
      };

      App.$("#btn-view-file").onclick = () => {
        const file = App.$("#file").files[0];
        if (!file) {
          App.toast("No file attached to view.", "warn");
          return;
        }
        let modal = App.$("#doc-preview-modal");
        if (modal) modal.remove();

        modal = document.createElement("div");
        modal.id = "doc-preview-modal";
        modal.style.cssText = "position:fixed;inset:0;background:rgba(8,12,20,0.92);z-index:9999;display:flex;align-items:center;justify-content:center;backdrop-filter:blur(8px);padding:16px";

        const fileName = file.name || "Document";
        const fileExt = fileName.includes(".") ? "." + fileName.split(".").pop().toLowerCase() : "";
        const isPdf = file.type === "application/pdf" || fileExt === ".pdf";
        const isOfficeDoc = [".docx", ".pptx", ".xlsx", ".doc", ".ppt"].includes(fileExt);
        const fileUrl = URL.createObjectURL(file);
        const fileSizeKb = (file.size / 1024).toFixed(1);

        modal.innerHTML = `
          <div style="background:var(--card,#11192e);border:1px solid var(--line-strong,rgba(255,255,255,0.18));border-radius:14px;width:94%;max-width:1080px;height:90vh;display:flex;flex-direction:column;overflow:hidden;box-shadow:0 25px 50px -12px rgba(0,0,0,0.85)">
            <div style="padding:12px 20px;border-bottom:1px solid var(--line,rgba(255,255,255,0.08));display:flex;align-items:center;justify-content:space-between;background:var(--raised,#0d1322)">
              <div style="display:flex;align-items:center;gap:12px">
                <span style="font-size:24px">${isPdf ? '📑' : isOfficeDoc ? '📘' : '📄'}</span>
                <div>
                  <div style="font-weight:700;font-size:1.05rem;color:var(--ink,#fff);max-width:550px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${esc(fileName)}</div>
                  <div class="small muted">${fileSizeKb} KB · ${isPdf ? 'In-App PDF Viewer & Reference' : isOfficeDoc ? 'Microsoft Office Document' : 'Document Reference'}</div>
                </div>
              </div>
              <div class="row tight" style="gap:8px">
                <a href="${fileUrl}" target="_blank" rel="noopener noreferrer" class="btn sm light" title="Open in dedicated browser tab">↗ Open Tab</a>
                <a href="${fileUrl}" download="${esc(fileName)}" class="btn sm light" title="Download copy">⬇ Download</a>
                <button class="btn sm ghost text-muted" id="btn-close-modal" style="font-size:18px;padding:4px 12px;line-height:1">✕</button>
              </div>
            </div>
            <div style="flex:1;background:#0f172a;position:relative;overflow:hidden;display:flex;flex-direction:column">
              ${isPdf ? `
                <object data="${fileUrl}#toolbar=1&navpanes=1" type="application/pdf" style="width:100%;height:100%;border:none">
                  <iframe src="${fileUrl}#toolbar=1" style="width:100%;height:100%;border:none">
                    <div style="padding:40px;text-align:center;color:#94a3b8">
                      <p>Your browser could not embed this PDF preview directly.</p>
                      <a href="${fileUrl}" target="_blank" class="btn primary mt-s">↗ Open PDF in Dedicated Tab</a>
                    </div>
                  </iframe>
                </object>
              ` : isOfficeDoc ? `
                <div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:40px;text-align:center;color:#e2e8f0">
                  <div style="font-size:54px;margin-bottom:12px">📘</div>
                  <h3 style="margin-bottom:8px">${esc(fileName)}</h3>
                  <p class="muted" style="max-width:520px;line-height:1.6;font-size:13.5px">
                    Microsoft Office document (.${fileExt.slice(1).toUpperCase()}) attached.
                    Nirvana's backend parser extracts all headings, paragraphs, and tables natively without external dependencies to build competency assessments.
                  </p>
                  <div class="row mt" style="gap:12px">
                    <a href="${fileUrl}" download="${esc(fileName)}" class="btn light">⬇ Save Local Copy</a>
                  </div>
                </div>
              ` : `
                <div style="padding:22px;color:#cbd5e1;font-family:ui-monospace,monospace;font-size:12.5px;height:100%;overflow:auto;white-space:pre-wrap;line-height:1.6" id="doc-raw-text">Loading document preview…</div>
              `}
            </div>
          </div>
        `;

        document.body.appendChild(modal);

        App.$("#btn-close-modal", modal).onclick = () => modal.remove();
        modal.onclick = (e) => {
          if (e.target === modal) modal.remove();
        };

        const escHandler = (e) => {
          if (e.key === "Escape") {
            modal.remove();
            document.removeEventListener("keydown", escHandler);
          }
        };
        document.addEventListener("keydown", escHandler);

        if (!isPdf && !isOfficeDoc) {
          const reader = new FileReader();
          reader.onload = (e) => {
            const textEl = App.$("#doc-raw-text", modal);
            if (textEl) textEl.textContent = e.target.result;
          };
          reader.readAsText(file);
        }
      };

      V.assess.loadAssessment = function (d) {
        if (d.result) {
          renderQuiz(d, {});
          showResult(d.result, App.$("#quiz"), d);
          saveActiveState({ type: "result", data: d, responses: {}, result: d.result });
        } else {
          renderQuiz(d, {});
          saveActiveState({ type: "quiz", data: d, responses: {} });
        }
      };

      App.actions["open-past"] = async (btn) => {
        const aid = btn.getAttribute("data-id");
        const originalText = btn.textContent;
        btn.disabled = true;
        btn.innerHTML = '<span class="spinner"></span> Loading…';
        try {
          const d = await api.get(`/api/assessments/${aid}`);
          if (V.assess && V.assess.loadAssessment) {
            V.assess.loadAssessment(d);
          }
          const qz = App.$("#quiz");
          if (qz) qz.scrollIntoView({ behavior: "smooth", block: "start" });
          App.toast(`Loaded: ${d.title}`, "ok");
        } catch (e) {
          App.toast(`Could not open assessment: ${e.message}`, "err");
        } finally {
          btn.disabled = false;
          btn.textContent = originalText;
        }
      };

      App.actions["print-evaluation"] = () => {
        const saved = (typeof getActiveState === "function" ? getActiveState() : null) || App.activeAssessment;
        const res = V.assess.lastResult || (saved && saved.result);
        const curData = V.assess.lastData || (saved && saved.data) || {};
        if (!res) {
          window.print();
          return;
        }
        const u = (App.auth && App.auth.user) || {};
        const printWin = window.open("", "_blank", "width=920,height=850");
        if (!printWin) {
          window.print();
          return;
        }
        const compRows = (res.by_competency || []).map(c => `
        <tr>
          <td><b>${esc(c.competency)}</b></td>
          <td>${Math.round(c.percent)}%</td>
          <td><span class="badge ${c.percent >= 70 ? 'badge-ok' : 'badge-warn'}">${c.percent >= 70 ? 'Proficient' : 'Gap Identified'}</span></td>
        </tr>
      `).join("");
        const html = `<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>Official Competency Evaluation Report · Nirvana MoSPI</title>
  <style>
    body { font-family: 'Segoe UI', -apple-system, system-ui, Roboto, sans-serif; margin: 35px; color: #0f172a; line-height: 1.5; font-size: 13px; background: #fff; }
    .header { border-bottom: 2px solid #0284c7; padding-bottom: 14px; margin-bottom: 20px; display: flex; justify-content: space-between; align-items: center; }
    .logo { font-size: 18px; font-weight: 800; color: #0369a1; }
    .logo small { font-size: 11px; color: #64748b; font-weight: normal; display: block; margin-top: 2px; }
    .report-badge { background: #e0f2fe; color: #0369a1; padding: 5px 12px; border-radius: 6px; font-size: 11px; font-weight: 700; text-transform: uppercase; }
    .title { font-size: 16px; font-weight: 700; margin: 0 0 4px 0; color: #0f172a; }
    .meta-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px 16px; margin: 16px 0; }
    .meta-item b { color: #475569; font-size: 11px; text-transform: uppercase; display: block; margin-bottom: 2px; }
    .score-card { background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 8px; padding: 14px 18px; margin: 18px 0; display: flex; align-items: center; gap: 24px; }
    .score-num { font-size: 38px; font-weight: 800; color: #15803d; }
    .score-label { font-size: 14px; font-weight: 700; color: #166534; }
    .tbl { width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 12px; }
    .tbl th, .tbl td { border: 1px solid #cbd5e1; padding: 8px 10px; text-align: left; }
    .tbl th { background: #f1f5f9; font-weight: 600; color: #334155; }
    .badge { display: inline-block; padding: 2px 7px; border-radius: 4px; font-size: 11px; font-weight: 600; }
    .badge-ok { background: #dcfce7; color: #166534; }
    .badge-warn { background: #fee2e2; color: #991b1b; }
    .footer { margin-top: 35px; border-top: 1px solid #e2e8f0; padding-top: 14px; font-size: 11px; color: #64748b; display: flex; justify-content: space-between; }
    .sign-block { display: flex; justify-content: space-between; margin-top: 40px; padding: 0 20px; }
    .sign-col { text-align: center; border-top: 1px dashed #94a3b8; width: 200px; padding-top: 6px; font-size: 11px; color: #475569; }
    @media print {
      body { margin: 15px; }
      .no-print { display: none !important; }
    }
  </style>
</head>
<body>
  <div class="header">
    <div class="logo">
      🇮🇳 Government of India · MoSPI (DIID)
      <small>National Statistical Systems Capacity Building Framework · Nirvana AI Intelligence (Team Nirvans)</small>
    </div>
    <div class="report-badge">Official Evaluation Report</div>
  </div>

  <div class="title">Competency Assessment Certificate &amp; Performance Signal</div>
  <div style="font-size:12px;color:#64748b">Verified under iGOT Karmayogi &amp; NSSTA Statistical Competency Matrix</div>

  <div class="meta-grid">
    <div class="meta-item"><b>Candidate Name:</b> ${esc(u.name || "Official Learner")}</div>
    <div class="meta-item"><b>Designation:</b> ${esc(u.role_name || u.designation || "Senior Statistical Officer")}</div>
    <div class="meta-item"><b>Department / Division:</b> ${esc(u.department || "Field Operations Division")}</div>
    <div class="meta-item"><b>Assessment Source:</b> ${esc(curData.title || curData.source || "Evaluation Document")}</div>
    <div class="meta-item"><b>Evaluation Date:</b> ${new Date().toLocaleDateString("en-IN", { day: '2-digit', month: 'short', year: 'numeric' })}</div>
    <div class="meta-item"><b>Evaluation Engine:</b> ${esc(curData.engine || "Nirvana Assessment Engine")} (Grounded)</div>
  </div>

  <div class="score-card">
    <div class="score-num">${Math.round(res.score_percent)}%</div>
    <div>
      <div class="score-label">${res.score_percent >= 70 ? "Competency Benchmark Satisfied (Verified Proficient)" : "Foundational Revision Required (Learning Pathway Assigned)"}</div>
      <div style="font-size:12px;color:#475569;margin-top:3px">${res.correct} of ${res.total} Questions Answered Correctly</div>
    </div>
  </div>

  <h4 style="margin:20px 0 6px">Measured Competency Signals (Written Directly to Officer Profile)</h4>
  <table class="tbl">
    <thead>
      <tr><th>Competency Domain</th><th>Score</th><th>Evaluated Status</th></tr>
    </thead>
    <tbody>
      ${compRows || '<tr><td colspan="3" style="color:#64748b;text-align:center">General Statistical Knowledge Verified</td></tr>'}
    </tbody>
  </table>

  <h4 style="margin:22px 0 6px">Evaluation Summary &amp; Question Evidence</h4>
  <table class="tbl">
    <thead>
      <tr><th style="width:40px">#</th><th>Question &amp; Bloom Taxonomy</th><th style="width:120px">Your Response</th><th style="width:120px">Key Verdict</th></tr>
    </thead>
    <tbody>
      ${res.evaluations.map((e, idx) => `
        <tr>
          <td><b>Q${idx + 1}</b></td>
          <td>
            <div style="font-weight:600">${esc(e.stem || "")}</div>
            <div style="font-size:11px;color:#64748b;margin-top:2px">Bloom: <b>${esc(e.bloom || "Apply")}</b> · Difficulty: ${esc(e.difficulty || "Medium")}</div>
            <div style="font-size:11px;color:#475569;margin-top:4px;background:#f8fafc;padding:4px 6px;border-radius:4px;border-left:2px solid ${e.is_correct ? '#16a34a' : '#ea580c'}">${esc(e.explanation || "")}</div>
          </td>
          <td><span class="badge ${e.is_correct ? 'badge-ok' : 'badge-warn'}">${esc(e.selected_text || "Unanswered")}</span></td>
          <td><b>${e.is_correct ? '<span style="color:#16a34a">✓ Correct</span>' : '<span style="color:#dc2626">✗ Incorrect</span>'}</b></td>
        </tr>
      `).join("")}
    </tbody>
  </table>

  <div class="sign-block">
    <div class="sign-col">Competency Evaluator (AI System)</div>
    <div class="sign-col">Cadre Training Authority / NSSTA</div>
  </div>

  <div class="footer">
    <div>Evaluation UID: NIRVANA-EVAL-${Date.now().toString(36).toUpperCase()}</div>
    <div>Ministry of Statistics &amp; Programme Implementation · Government of India</div>
  </div>

  <div class="no-print" style="margin-top:25px;text-align:center">
    <button id="nv-print-btn" style="background:#0284c7;color:#fff;border:none;padding:10px 22px;border-radius:6px;font-weight:700;font-size:13px;cursor:pointer">🖨️ Print / Save as PDF</button>
  </div>
</body>
</html>`;
        printWin.document.open();
        printWin.document.write(html);
        printWin.document.close();
        wirePrintWindow(printWin);
      };

      // The popup inherits this page's Content-Security-Policy, which blocks inline
      // <script> and onclick="" — so the print button and auto-print are wired from here.
      function wirePrintWindow(win) {
        try {
          const b = win.document.getElementById("nv-print-btn");
          if (b) b.addEventListener("click", () => win.print());
          win.focus();
          setTimeout(() => { try { win.print(); } catch (e) {} }, 400);
        } catch (e) {}
      }

      function printQuestionPaper(data, withAnswers = false) {
        data = data || (typeof getActiveState === "function" ? (getActiveState() && getActiveState().data) : null) || (App.activeAssessment && App.activeAssessment.data) || {};
        const u = (App.auth && App.auth.user) || {};
        const printWin = window.open("", "_blank", "width=920,height=850");
        if (!printWin) {
          App.toast("Please allow popups to open print preview.", "warn");
          return;
        }
        const cleanTitle = esc(data.title || "Statistical Competency Assessment");
        const cleanSource = esc(data.source_name || data.source || "Official Statistical Training Material");
        const candidateName = esc(u.name || "Official Learner");
        const designation = esc(u.role_name || u.designation || "Senior Statistical Officer");
        const questions = data.questions || [];

        const html = `<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>${cleanTitle} · Question Paper</title>
  <style>
    body { font-family: 'Segoe UI', -apple-system, system-ui, Roboto, sans-serif; margin: 40px; color: #0f172a; line-height: 1.5; font-size: 13px; background: #fff; }
    .header { border-bottom: 2px solid #0284c7; padding-bottom: 12px; margin-bottom: 18px; display: flex; justify-content: space-between; align-items: center; }
    .logo { font-size: 17px; font-weight: 800; color: #0369a1; }
    .logo small { font-size: 11px; color: #64748b; font-weight: normal; display: block; margin-top: 2px; }
    .badge { background: #e0f2fe; color: #0369a1; padding: 4px 10px; border-radius: 6px; font-size: 11px; font-weight: 700; text-transform: uppercase; }
    .title { font-size: 18px; font-weight: 700; margin: 0 0 6px 0; color: #0f172a; }
    .meta-tbl { width: 100%; border-collapse: collapse; margin: 14px 0 20px; font-size: 12px; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; }
    .meta-tbl td { padding: 8px 12px; border: 1px solid #e2e8f0; }
    .meta-tbl b { color: #475569; font-size: 11px; text-transform: uppercase; }
    .instr { background: #f1f5f9; border-left: 3px solid #0284c7; padding: 10px 14px; margin: 16px 0; font-size: 12px; color: #334155; border-radius: 0 6px 6px 0; }
    .q-box { margin-bottom: 22px; page-break-inside: avoid; }
    .q-head { font-weight: 700; font-size: 13.5px; color: #0369a1; margin-bottom: 4px; }
    .q-meta { font-size: 11px; color: #64748b; font-weight: normal; margin-left: 6px; }
    .q-stem { font-size: 13.5px; font-weight: 600; color: #0f172a; margin-bottom: 8px; }
    .opts { margin-left: 18px; }
    .opt { margin-bottom: 5px; font-size: 13px; color: #1e293b; display: flex; align-items: flex-start; gap: 8px; }
    .box { display: inline-block; width: 15px; height: 15px; border: 1.5px solid #64748b; border-radius: 3px; margin-top: 2px; flex-shrink: 0; }
    .key-sec { margin-top: 35px; border-top: 2px dashed #94a3b8; padding-top: 20px; page-break-before: always; }
    .footer { margin-top: 40px; border-top: 1px solid #e2e8f0; padding-top: 12px; font-size: 11px; color: #64748b; display: flex; justify-content: space-between; }
    .sign-row { display: flex; justify-content: space-between; margin-top: 50px; padding: 0 30px; }
    .sign-box { text-align: center; border-top: 1px dashed #64748b; width: 220px; padding-top: 6px; font-size: 11px; color: #475569; }
    @media print {
      body { margin: 15px; }
      .no-print { display: none !important; }
    }
  </style>
</head>
<body>
  <div class="header">
    <div class="logo">
      🇮🇳 Government of India · MoSPI (DIID)
      <small>National Statistical Systems Capacity Building Framework · Nirvana Platform</small>
    </div>
    <div class="badge">Question Paper / Assignment</div>
  </div>

  <div class="title">${cleanTitle}</div>
  <div style="font-size:12px;color:#64748b">Verified Official Competency Assessment Document</div>

  <table class="meta-tbl">
    <tr>
      <td><b>Candidate:</b> ${candidateName}</td>
      <td><b>Designation:</b> ${designation}</td>
    </tr>
    <tr>
      <td><b>Source Material:</b> ${cleanSource}</td>
      <td><b>Date:</b> ${new Date().toLocaleDateString("en-IN", { day: '2-digit', month: 'short', year: 'numeric' })}</td>
    </tr>
    <tr>
      <td><b>Total Questions:</b> ${questions.length} Questions</td>
      <td><b>Max Marks:</b> 100% (Benchmark: 70%)</td>
    </tr>
  </table>

  <div class="instr">
    <b>Instructions:</b> Read each question carefully. Mark your response clearly in the box [  ] adjacent to each option. Submissions on the digital platform automatically sync competency growth into your official NSSTA / iGOT Karmayogi profile.
  </div>

  ${questions.map((q, idx) => `
    <div class="q-box">
      <div class="q-head">
        Question ${idx + 1}
        <span class="q-meta">[${esc(q.difficulty || "Medium")} · Bloom: ${esc(q.bloom || "Apply")} · ${esc((q.competencies && q.competencies[0] && q.competencies[0].competency) || "Statistical Competency")}]</span>
      </div>
      <div class="q-stem">${esc(q.stem || "")}</div>
      <div class="opts">
        ${(q.options || []).map((opt, oi) => `
          <div class="opt">
            <span class="box"></span>
            <span><b>${String.fromCharCode(65 + oi)}.</b> ${esc(opt)}</span>
          </div>
        `).join("")}
      </div>
    </div>
  `).join("")}

  ${withAnswers ? `
    <div class="key-sec">
      <h3 style="color:#15803d;margin:0 0 4px">Official Answer Key &amp; Explanations</h3>
      <div style="font-size:12px;color:#64748b;margin-bottom:16px">Ground truth rationale verified by MoSPI AI Evaluation Engine</div>
      ${questions.map((q, idx) => `
        <div style="margin-bottom:14px;padding:8px 12px;background:#f8fafc;border-radius:6px;border-left:3px solid #15803d">
          <b>Q${idx + 1}: ${esc(q.stem || "")}</b>
          <div style="color:#166534;font-size:12px;margin:3px 0"><b>Correct Answer:</b> Option ${q.answer_index != null ? String.fromCharCode(65 + q.answer_index) : ""} (${esc(q.answer || (q.options && q.options[q.answer_index]) || "")})</div>
          <div style="color:#475569;font-size:11.5px;font-style:italic">${esc(q.explanation || "")}</div>
        </div>
      `).join("")}
    </div>
  ` : ""}

  <div class="sign-row">
    <div class="sign-box">Candidate Signature</div>
    <div class="sign-box">Authorized Cadre Evaluator (MoSPI / NSSTA)</div>
  </div>

  <div class="footer">
    <div>Doc Ref: NIRVANA-QP-${Date.now().toString(36).toUpperCase()}</div>
    <div>Ministry of Statistics &amp; Programme Implementation · Government of India</div>
  </div>

  <div class="no-print" style="margin-top:25px;text-align:center">
    <button id="nv-print-btn" style="background:#0284c7;color:#fff;border:none;padding:10px 22px;border-radius:6px;font-weight:700;font-size:13px;cursor:pointer">🖨️ Print / Save as PDF</button>
  </div>
</body>
</html>`;

        printWin.document.open();
        printWin.document.write(html);
        printWin.document.close();
        wirePrintWindow(printWin);
      }

      async function exportDocxAction(data, withAnswers = false) {
        data = data || (typeof getActiveState === "function" ? (getActiveState() && getActiveState().data) : null) || (App.activeAssessment && App.activeAssessment.data) || {};
        const aid = data.assessment_id || data.id;
        const token = (App.auth && App.auth.token) || "";

        try {
          App.toast("Generating Word document (.docx)…", "ok");
          let resp;
          if (aid) {
            resp = await fetch(`/api/assessments/${aid}/export-docx?with_answers=${withAnswers ? 1 : 0}`, {
              headers: { "Authorization": `Bearer ${token}` }
            });
          } else {
            resp = await fetch("/api/assessments/export-docx", {
              method: "POST",
              headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
              },
              body: JSON.stringify({
                title: data.title || "Statistical Competency Assessment",
                questions: data.questions || [],
                source_name: data.source_name || data.source || "Training Material",
                meta: data.meta || {},
                result: data.result || null,
                include_answers: withAnswers
              })
            });
          }
          if (!resp.ok) throw new Error(`Could not generate Word document (Status ${resp.status})`);
          const blob = await resp.blob();
          const url = URL.createObjectURL(blob);
          const a = document.createElement("a");
          a.href = url;
          const cleanName = (data.title || `assessment_${aid || "quiz"}`)
            .replace(/[^a-zA-Z0-9_\u0900-\u097F\s-]/g, "_")
            .replace(/\s+/g, "_")
            .slice(0, 60);
          a.download = `${cleanName}${withAnswers ? "_with_answers" : ""}.docx`;
          document.body.appendChild(a);
          a.click();
          a.remove();
          setTimeout(() => URL.revokeObjectURL(url), 6000);
          App.toast("Word (.docx) downloaded successfully!", "ok");
        } catch (e) {
          App.toast(`Export error: ${e.message}`, "err");
        }
      }

      App.actions["print-quiz-paper"] = () => printQuestionPaper(null, false);
      App.actions["export-quiz-docx"] = () => exportDocxAction(null, false);
      App.actions["export-result-docx"] = () => {
        const saved = (typeof getActiveState === "function" ? getActiveState() : null) || App.activeAssessment;
        const curData = V.assess.lastData || (saved && saved.data) || {};
        const res = V.assess.lastResult || (saved && saved.result);
        exportDocxAction({ ...curData, result: res }, true);
      };
      App.actions["print-result-paper"] = () => {
        const saved = (typeof getActiveState === "function" ? getActiveState() : null) || App.activeAssessment;
        const curData = V.assess.lastData || (saved && saved.data) || {};
        printQuestionPaper(curData, true);
      };
      App.actions["export-past-docx"] = (btn) => {
        const aid = btn.getAttribute("data-id");
        const title = btn.getAttribute("data-title") || "assessment";
        exportDocxAction({ id: aid, title }, false);
      };
      App.actions["print-past-paper"] = async (btn) => {
        const aid = btn.getAttribute("data-id");
        const orig = btn.innerHTML;
        btn.disabled = true;
        btn.innerHTML = '<span class="spinner"></span>';
        try {
          const d = await api.get(`/api/assessments/${aid}`);
          printQuestionPaper(d, d.result != null);
        } catch (e) {
          App.toast(`Could not load assessment for printing: ${e.message}`, "err");
        } finally {
          btn.disabled = false;
          btn.innerHTML = orig;
        }
      };

      App.$("#gen").onclick = async () => {
        const btn = App.$("#gen");
        const lang = App.$("#language").value;
        let count = +App.$("#count").value || 5;
        if (count > 25) {
          count = 25;
          App.$("#count").value = "25";
          App.toast("Capped to 25 questions for optimal AI depth and speed.", "warn");
        } else if (count < 3) {
          count = 3;
          App.$("#count").value = "3";
        }
        const difficulty = App.$("#difficulty").value;

        btn.disabled = true;
        btn.innerHTML = `<span class="spinner"></span> ${esc(App.t("Generating…", "Generating…"))}`;
        App.$("#quiz").innerHTML = App.loading("Extracting concepts and writing questions…");

        try {
          let data;
          if (currentMode === "doc") {
            const file = App.$("#file").files[0];
            if (!file) {
              App.toast("Please select a document file (.docx, .pdf, etc.) or switch to Auto-Generated Notes.", "err");
              btn.disabled = false;
              btn.textContent = App.t("Generate assessment", "Generate assessment");
              App.$("#quiz").innerHTML = App.empty("🧠", "No assessment generated yet",
                "Select a file or switch to Auto-Generated Notes to generate questions.");
              return;
            }
            const fd = new FormData();
            fd.append("file", file);
            fd.append("count", count);
            fd.append("difficulty", difficulty);
            fd.append("language", lang);
            fd.append("title", file.name);
            data = await api.upload("/api/assessments/generate", fd);
          } else {
            const text = App.$("#text").value.trim();
            if (text.split(/\s+/).filter(Boolean).length < 30) {
              App.toast("Please ensure the training text contains at least ~30 words.", "err");
              btn.disabled = false;
              btn.textContent = App.t("Generate assessment", "Generate assessment");
              App.$("#quiz").innerHTML = App.empty("🧠", "No assessment generated yet",
                "Provide at least ~30 words of material to generate questions.");
              return;
            }

            const curSample = SAMPLE_NOTES[selectedSampleIdx];
            const isCurSample = text === curSample.text.trim();
            const noteTitle = isCurSample ? curSample.title : "Quiz from training material";

            data = await api.post("/api/assessments/generate", {
              text,
              count,
              difficulty,
              language: lang,
              title: noteTitle,
              source_name: noteTitle
            });
          }
          saveActiveState({ type: "quiz", data, responses: {} });
          renderQuiz(data);
        } catch (e) {
          App.$("#quiz").innerHTML = App.empty("⚠️", "Could not generate", e.message);
          App.toast(e.message, "err");
        } finally {
          btn.disabled = false;
          btn.textContent = App.t("Generate assessment", "Generate assessment");
        }
      };

      function renderQuiz(data, initialResponses = {}) {
        const responses = Object.assign({}, initialResponses);
        const box = App.$("#quiz");
        box.innerHTML = `
          <div class="card-head">
            <div>
              <h3>2 · ${esc(App.t("Answer the questions", "Answer the questions"))}</h3>
              <p>${data.questions.length} questions generated from
                 ${fmt.i(data.words_analysed || data.meta?.words_analysed || 0)} words / ${data.sentences_analysed || data.meta?.sentences_analysed || 0} usable sentences</p>
            </div>
            <div class="spacer"></div>
            <div class="row tight" style="flex-wrap:wrap;gap:6px">
              <span class="badge ${data.score != null ? 'ok' : 'accent'}">${data.score != null ? 'Completed' : 'In Progress'}</span>
              <button class="btn sm light" data-act="export-quiz-docx" title="Download Question Paper as Microsoft Word (.docx) file">📄 Export DOCX</button>
              <button class="btn sm light" data-act="print-quiz-paper" title="Print or Save Question Paper as PDF">🖨️ Print Paper</button>
              <button class="btn sm ghost text-muted" id="btn-discard-quiz" title="Clear current quiz" style="padding:3px 8px;font-size:11px">✕ Clear</button>
            </div>
          </div>
          ${data.warning ? `<div class="why mb">${esc(data.warning)}</div>` : ""}
          <div class="row tight mb">
            ${Object.entries(data.difficulty_mix || data.meta?.difficulty_mix || {}).filter(([, v]) => v)
              .map(([k, v]) => `<span class="badge">${v} ${esc(k)}</span>`).join("")}
            ${(data.competencies || data.meta?.competencies || []).slice(0, 3).map(c =>
              `<span class="badge accent">${esc(c.competency)}</span>`).join("")}
          </div>
          <div id="qs">${data.questions.map((q, qi) => `
            <div class="q" data-q="${esc(q.id)}">
              <div class="row tight mb-s">
                <span class="badge">Q${qi + 1}</span>
                <span class="badge ${q.difficulty === "Hard" ? "high" : q.difficulty === "Medium" ? "moderate" : "met"}">
                  ${esc(q.difficulty)}</span>
                <span class="badge">${esc(q.bloom)}</span>
                ${(q.competencies || []).slice(0, 1).map(c =>
                  `<span class="badge accent">${esc(c.competency)}</span>`).join("")}
              </div>
              <div class="stem">${esc(q.stem)}</div>
              ${q.options.map((o, oi) => `
                <div class="opt ${responses[q.id] === oi ? 'sel' : ''}" data-q="${esc(q.id)}" data-o="${oi}">
                  <span class="k">${String.fromCharCode(65 + oi)}</span>
                  <span>${esc(o)}</span></div>`).join("")}
              <div class="expl" style="display:none"></div>
            </div>`).join("")}</div>
          <button class="btn primary block mt" id="submit" data-magnetic data-cursor-label="GRADE">${esc(App.t("Submit for instant evaluation", "Submit for instant evaluation"))}</button>`;

        App.$("#btn-discard-quiz").onclick = () => {
          saveActiveState(null);
          box.innerHTML = App.empty("🧠", "No assessment generated yet",
            "The engine segments your material, mines key concepts, builds questions with plausible distractors, and grades with explanations.");
          App.toast("Active quiz cleared.", "ok");
        };

        App.$$(".opt", box).forEach(o => o.onclick = () => {
          const qid = o.getAttribute("data-q");
          App.$$(`.opt[data-q="${qid}"]`, box).forEach(x => x.classList.remove("sel"));
          o.classList.add("sel");
          responses[qid] = +o.getAttribute("data-o");
          saveActiveState({ type: "quiz", data, responses });
        });

        App.$("#submit").onclick = async () => {
          if (Object.keys(responses).length < data.questions.length) {
            if (!confirm("Some questions are unanswered. Submit anyway?")) return;
          }
          const btn = App.$("#submit");
          btn.disabled = true; btn.innerHTML = `<span class="spinner"></span> ${esc(App.t("Evaluating…", "Evaluating…"))}`;
          try {
            const res = await api.post(`/api/assessments/${data.assessment_id || data.id}/submit`, { responses });
            App.cache = null;
            saveActiveState({ type: "result", data, responses, result: res });
            showResult(res, box, data);
            api.get("/api/assessments").then(p => {
              renderPastList(p);
            }).catch(() => {});
          } catch (e) {
            App.toast(e.message, "err");
            btn.disabled = false;
            btn.textContent = App.t("Submit for instant evaluation", "Submit for instant evaluation");
          }
        };
      }

      function showResult(res, box, optData) {
        V.assess.lastResult = res;
        V.assess.lastData = optData || (typeof data !== 'undefined' ? data : null) || (getActiveState() && getActiveState().data) || {};
        res.questions.forEach(q => {
          const qEl = App.$(`.q[data-q="${q.id}"]`, box);
          if (!qEl) return;
          App.$$(".opt", qEl).forEach(o => {
            const oi = +o.getAttribute("data-o");
            o.classList.remove("sel");
            o.style.pointerEvents = "none";
            if (oi === q.answer_index) o.classList.add("right");
            else if (oi === q.chosen_index) o.classList.add("wrong");
          });
          const ex = App.$(".expl", qEl);
          ex.style.display = "block";
          ex.innerHTML = `<b style="color:${q.correct ? "var(--ok)" : "var(--danger)"}">
            ${q.correct ? "✓ Correct" : "✗ Incorrect"}</b> — ${esc(q.explanation)}`;
        });

        const head = document.createElement("div");
        head.className = "card mb";
        head.style.borderColor = "var(--primary-2)";
        head.innerHTML = `
          <div class="row" style="gap:22px;align-items:center;flex-wrap:wrap">
            ${App.chart_ring(res.score_percent, { size: 128, caption: "SCORE" })}
            <div style="flex:1;min-width:240px">
              <h3>${esc(res.verdict)} — ${res.correct} of ${res.total} correct</h3>
              <p class="small" style="margin-top:6px">${esc(res.feedback)}</p>
              <div class="row tight">
                ${Object.entries(res.by_difficulty).map(([k, v]) =>
                  `<span class="badge">${esc(k)}: ${v.correct}/${v.total}</span>`).join("")}
              </div>
              ${res.by_competency.length ? `<div class="mt-s">
                <div class="small muted mb-s"><b>Measured competency signal
                  — written back to your profile</b></div>
                ${App.chart_hbar(res.by_competency.slice(0, 4).map(c => ({
                  label: c.competency, value: c.percent, max: 100,
                  display: fmt.n(c.percent, 0) + "%",
                  colour: c.percent >= 70 ? "var(--ok)" : "var(--warn)"
                })), { decimals: 0 })}</div>` : ""}
              <div class="row tight mt-s" style="flex-wrap:wrap;gap:8px">
                <button class="btn primary" data-act="go" data-route="dashboard">
                  See updated competency profile →</button>
                <button class="btn light" data-act="print-evaluation">
                  🖨️ Print Evaluation Certificate</button>
                <button class="btn light" data-act="export-result-docx" title="Download Question Paper & Answer Key as Word .docx">
                  📄 Export DOCX (with Key)</button>
                <button class="btn light" data-act="print-result-paper" title="Print Question Paper & Answer Key">
                  🖨️ Print Question Paper</button>
                <button class="btn light" id="btn-take-new">
                  ➕ Start Fresh Quiz</button>
              </div>
            </div>
          </div>`;
        box.insertBefore(head, box.firstChild.nextSibling);
        if (App.$("#submit", box)) App.$("#submit", box).remove();
        App.$("#btn-take-new", head).onclick = () => {
          saveActiveState(null);
          box.innerHTML = App.empty("🧠", "No assessment generated yet",
            "The engine segments your material, mines key concepts, builds questions with plausible distractors, and grades with explanations.");
          App.toast("Ready to generate a new quiz.", "ok");
        };
        head.scrollIntoView({ behavior: "smooth", block: "center" });
        App.toast(`Scored ${fmt.n(res.score_percent, 0)}% — profile updated.`, "ok");
      }

      // Clean initial state: do not automatically pre-render stale assessments on entry.
      // Learners can resume or review any past quiz by clicking 'Resume Quiz →' or 'Review' in the Previous assessments table below.


    }
  };

})(window.App);
