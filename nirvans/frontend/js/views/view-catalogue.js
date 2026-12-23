/* ============================================================================
   view-catalogue.js — Course Catalogue View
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

  V.catalogue = {
    title: "Course Catalogue",
    subtitle: "Semantic search across iGOT Karmayogi and NSSTA TPAC programmes",
    async render(el, isActive) {
      el.innerHTML = `
        <div class="card mb">
          <div class="row">
            <input type="search" id="q" placeholder="Search by topic, skill or need — e.g. 'estimating district level poverty' or 'protecting respondent data'" style="flex:1">
            <button class="btn primary" id="go">Search</button>
          </div>
          <div class="row tight mt-s">
            <span class="small muted">Source:</span>
            <span class="chip on" data-s="">All</span>
            <span class="chip" data-s="igot">iGOT Karmayogi</span>
            <span class="chip" data-s="nssta_tpac">NSSTA TPAC</span>
            <span class="small muted" style="margin-left:12px">Level:</span>
            <span class="chip on" data-l="">All</span>
            ${["Foundation", "Intermediate", "Advanced"].map(l =>
              `<span class="chip" data-l="${l}">${l}</span>`).join("")}
          </div>
          <div class="hint">Search is semantic, not keyword matching — describe the problem you
            are trying to solve and the engine will find courses whose content is closest in
            meaning.</div>
        </div>
        <div id="status" class="small muted mb"></div>
        <div id="results" class="grid g-3"></div>`;

      let source = "", level = "";
      let enrolled = new Set(
        ((App.cache && App.cache.enrolments && App.cache.enrolments.enrolments) || [])
          .map(e => e.course_id)
      );

      // Render cached results immediately if available (0ms instant presentation)
      if (App.cache && App.cache.catalogue) {
        renderCourses(App.cache.catalogue.courses, App.cache.catalogue.igot_status, "");
      } else {
        App.$("#results").innerHTML = App.loading("Loading catalogue…");
      }

      function renderCourses(courses, igot_status, q) {
        const resultsEl = App.$("#results");
        const statusEl = App.$("#status");
        if (!resultsEl || !statusEl) return;

        let filtered = courses;
        if (source) filtered = filtered.filter(c => c.source === source);
        if (level) filtered = filtered.filter(c => c.level === level);

        const mode = (igot_status && igot_status.mode) || "synced";
        statusEl.innerHTML = `${filtered.length} course${filtered.length === 1 ? "" : "s"}` +
          (q ? ` matching “${esc(q)}”, ranked by semantic similarity` : " in the catalogue") +
          ` · <span class="badge">${esc(mode)} mode</span>`;

        resultsEl.innerHTML = filtered.length
          ? filtered.map(c => courseCard(c, { enrolled: enrolled.has(c.id) })).join("")
          : App.empty("🔍", "Nothing matched", "Try describing the task rather than naming a tool.");

        if (App.fx) App.fx.refresh(resultsEl);
      }

      async function run() {
        const qInput = App.$("#q");
        if (!qInput) return;
        const q = qInput.value.trim();

        // Fast path: if no text query and we have cache, filter in 0ms locally
        if (!q && App.cache && App.cache.catalogue) {
          renderCourses(App.cache.catalogue.courses, App.cache.catalogue.igot_status, "");
          return;
        }

        const resultsEl = App.$("#results");
        if (resultsEl) resultsEl.innerHTML = App.loading("Searching…");

        const p = new URLSearchParams();
        if (q) p.set("q", q);
        if (source) p.set("source", source);
        if (level) p.set("level", level);

        try {
          const data = await api.get("/api/catalogue?" + p.toString());
          if (isActive && !isActive()) return;
          if (!q) {
            App.cache = { ...(App.cache || {}), catalogue: data };
          }
          renderCourses(data.courses, data.igot_status, q);
        } catch (e) {
          if (isActive && !isActive()) return;
          if (resultsEl) resultsEl.innerHTML = App.empty("⚠️", "Search failed", e.message);
        }
      }

      // Revalidate enrolments & catalogue silently in background
      Promise.all([
        api.get("/api/me/enrolments"),
        api.get("/api/catalogue")
      ]).then(([enrData, catData]) => {
        if (isActive && !isActive()) return;
        enrolled = new Set((enrData.enrolments || []).map(e => e.course_id));
        App.cache = {
          ...(App.cache || {}),
          enrolments: enrData,
          catalogue: catData
        };
        const currentQ = App.$("#q") ? App.$("#q").value.trim() : "";
        if (!currentQ) {
          renderCourses(catData.courses, catData.igot_status, "");
        }
      }).catch(() => {});

      const goBtn = App.$("#go");
      if (goBtn) goBtn.onclick = run;
      const qInput = App.$("#q");
      if (qInput) qInput.onkeydown = e => { if (e.key === "Enter") run(); };

      App.$$("[data-s]", el).forEach(c => c.onclick = () => {
        source = c.getAttribute("data-s");
        App.$$("[data-s]", el).forEach(x => x.classList.toggle("on", x === c));
        run();
      });
      App.$$("[data-l]", el).forEach(c => c.onclick = () => {
        level = c.getAttribute("data-l");
        App.$$("[data-l]", el).forEach(x => x.classList.toggle("on", x === c));
        run();
      });

      if (!App.cache || !App.cache.catalogue) {
        run();
      }
    }
  };

})(window.App);
