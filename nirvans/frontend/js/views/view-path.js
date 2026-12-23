/* ============================================================================
   view-path.js — Learning Path View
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

  V.path = {
    title: "Personalised Learning Pathway",
    subtitle: "Sequenced recommendations targeted at your highest-impact skill gaps",
    async render(el, isActive) {
      function renderUI(path, recos, enr) {
        const enrolled = new Set((enr.enrolments || []).map(e => e.course_id));
        const inPath = new Set(path.stages.flatMap(s => s.items.map(i => i.course_id)));

        el.innerHTML = `
        <div class="grid g-4 mb">
          <div class="card"><div class="stat"><span class="k">Courses</span>
            <span class="v">${path.course_count}</span>
            <span class="d">${path.igot_count} iGOT · ${path.tpac_count} NSSTA TPAC</span></div></div>
          <div class="card"><div class="stat"><span class="k">Total effort</span>
            <span class="v">${fmt.i(path.total_hours)}<small> h</small></span>
            <span class="d">≈ ${path.estimated_weeks} weeks at 6 h/week</span></div></div>
          <div class="card"><div class="stat"><span class="k">Readiness now</span>
            <span class="v">${fmt.n(path.current_readiness, 1)}<small>%</small></span>
            <span class="d">against your current role</span></div></div>
          <div class="card"><div class="stat"><span class="k">After completion</span>
            <span class="v" style="color:var(--ok)">${fmt.n(path.projected_readiness, 1)}<small>%</small></span>
            <span class="d">+${fmt.n(path.readiness_uplift, 1)} points projected</span></div></div>
        </div>

        ${path.stages.map((stage, si) => `
          <div class="stage-head">
            <span class="n">${si + 1}</span>
            <h2>${esc(stage.stage)}</h2>
            <span class="badge">${stage.items.length} course${stage.items.length === 1 ? "" : "s"}</span>
            <span class="badge">${fmt.i(stage.items.reduce((a, i) => a + i.course.duration_hours, 0))} h</span>
            <span class="line"></span>
          </div>
          <div class="grid g-3">
            ${stage.items.map(i => courseCard(i, { seq: i.sequence, enrolled: enrolled.has(i.course_id) })).join("")}
          </div>`).join("")}

        <div class="stage-head"><span class="n">+</span><h2>Other strong matches</h2>
          <span class="small muted">Ranked but not in the sequenced path — usually because
            another course already closes the same gap</span><span class="line"></span></div>
        <div class="grid g-3">
          ${recos.recommendations.filter(r => !inPath.has(r.course_id)).slice(0, 6)
            .map(r => courseCard(r, { enrolled: enrolled.has(r.course_id) })).join("")}
        </div>`;
      }

      if (App.cache && App.cache.path && App.cache.recos && App.cache.enr) {
        renderUI(App.cache.path, App.cache.recos, App.cache.enr);
        Promise.all([
          api.get("/api/me/path"), api.get("/api/me/recommendations?limit=18"),
          api.get("/api/me/enrolments")
        ]).then(([path, recos, enr]) => {
          App.cache = { ...(App.cache || {}), path, recos, enr };
        }).catch(() => {});
        return;
      }

      el.innerHTML = App.loading("Building your pathway…");
      const [path, recos, enr] = await Promise.all([
        api.get("/api/me/path"), api.get("/api/me/recommendations?limit=18"),
        api.get("/api/me/enrolments")
      ]);
      if (isActive && !isActive()) return;
      App.cache = { ...(App.cache || {}), path, recos, enr };
      renderUI(path, recos, enr);
    }
  };

})(window.App);
