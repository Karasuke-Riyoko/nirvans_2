/* ============================================================================
   view-dashboard.js — Dashboard View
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

  V.dashboard = {
    title: "My Competency Dashboard",
    subtitle: "AI-inferred competency profile, skill gaps and readiness",
    async render(el, isActive) {
      function renderUI(prof, gaps, path, enr) {
        const ds = prof.domain_summary;
        const dg = gaps.domain_gaps;
        const axes = DOM_ORDER.map(d => ({ label: DOM_SHORT[d], colour: App.DOMAIN_COLOUR[d] }));
        const radar = App.chart_radar(axes, [
          { name: "Your level", values: DOM_ORDER.map(d => ds[d]), colour: "#4F8CFF" },
          { name: "Role target", values: DOM_ORDER.map(d => dg[d].avg_target), colour: "#FBBF24", dash: true }
        ], { size: 330 });

        const completedHours = (enr.enrolments || [])
          .filter(e => e.status === "completed").reduce((a, e) => a + (e.hours || 0), 0);
        const inProgress = (enr.enrolments || []).filter(e => e.status === "in_progress");

        const sev = gaps.severity_counts;

        el.innerHTML = `
      <div class="grid g-4 mb">
        <div class="card">
          <div class="stat"><span class="k"><span style="color:var(--accent)">🎯</span> Role readiness</span>
            <span class="v" style="color:${App.readinessColour(gaps.role_readiness)}">
              ${fmt.n(gaps.role_readiness, 1)}<small>%</small></span>
            <span class="d">against ${esc(gaps.role_name)}</span></div>
          <div class="bar mt-s"><i style="width:${gaps.role_readiness}%;
            background:${App.readinessColour(gaps.role_readiness)}"></i></div>
        </div>
        <div class="card">
          <div class="stat"><span class="k"><span style="color:var(--violet)">🚀</span> Promotion readiness</span>
            <span class="v" style="color:${App.readinessColour(gaps.promotion_readiness || 0)}">
              ${gaps.promotion_readiness == null ? "—" : fmt.n(gaps.promotion_readiness, 1) + "<small>%</small>"}</span>
            <span class="d">${gaps.next_roles.length ? "for " + esc(gaps.next_roles[0].name) : "top of ladder"}</span></div>
          <div class="bar mt-s"><i style="width:${gaps.promotion_readiness || 0}%;
            background:${App.readinessColour(gaps.promotion_readiness || 0)}"></i></div>
        </div>
        <div class="card">
          <div class="stat"><span class="k"><span style="color:var(--warn)">⚡</span> Open skill gaps</span>
            <span class="v" style="color:${sev.critical > 0 ? 'var(--danger)' : 'var(--ink)'}">${sev.critical + sev.high + sev.moderate}</span>
            <span class="d">${sev.critical ? `<b style="color:var(--danger)">${sev.critical} critical</b>` : "0 critical"} · ${sev.high} high · ${sev.moderate} mod</span></div>
          <div class="bar mt-s" style="display:flex;gap:2px;background:rgba(255,255,255,0.05)">
            ${sev.critical ? `<i style="width:${(sev.critical / (sev.critical + sev.high + sev.moderate || 1)) * 100}%;background:var(--danger);box-shadow:0 0 8px var(--danger)"></i>` : ""}
            ${sev.high ? `<i style="width:${(sev.high / (sev.critical + sev.high + sev.moderate || 1)) * 100}%;background:var(--warn);box-shadow:0 0 8px var(--warn)"></i>` : ""}
            ${sev.moderate ? `<i style="width:${(sev.moderate / (sev.critical + sev.high + sev.moderate || 1)) * 100}%;background:var(--accent);box-shadow:0 0 8px var(--accent)"></i>` : ""}
          </div>
        </div>
        <div class="card">
          <div class="stat"><span class="k"><span style="color:var(--ok)">⏱️</span> Learning logged</span>
            <span class="v" style="color:var(--ok)">${fmt.i(completedHours)}<small> h</small></span>
            <span class="d">${enr.enrolments.filter(e => e.status === "completed").length} completed ·
              ${inProgress.length} in progress</span></div>
          <div class="bar mt-s"><i style="width:${Math.min(100, (completedHours / 40) * 100)}%;background:var(--ok);box-shadow:0 0 8px var(--ok)"></i></div>
        </div>
      </div>

      <div class="grid g-2-1 mb">
        <div class="card">
          <div class="card-head"><div><h3>Competency profile vs role requirement</h3>
            <p>Averaged across each competency domain. Solid = your inferred level,
               dashed = what ${esc(gaps.role_name)} requires.</p></div></div>
          <div class="grid g-2" style="align-items:center">
            ${radar}
            <div>${App.chart_gapbars(DOM_ORDER.map(d => ({
              label: DOM_SHORT[d] + "  (" + dg[d].open_gaps + " open)",
              current: ds[d], target: dg[d].avg_target, colour: App.DOMAIN_COLOUR[d]
            })), {})}
            <div class="small muted mt-s">Orange marker = target level.
              Profile computed in ${prof.compute_ms} ms from ${esc(prof.official.trainings.length)}
              training records, qualifications, assignment text and assessment results.</div></div>
          </div>
        </div>

        <div class="card">
          <div class="card-head"><div><h3>Projected impact</h3>
            <p>If you complete your recommended pathway</p></div></div>
          <div class="center">
            ${App.chart_ring(path.projected_readiness, { size: 152, caption: "PROJECTED",
              ghost: path.current_readiness })}
            <div class="mt-s"><span class="badge ok">+${fmt.n(path.readiness_uplift, 1)} points</span></div>
            <div class="small muted mt-s">${path.course_count} courses ·
              ${fmt.i(path.total_hours)} hours · about ${path.estimated_weeks} weeks
              at 6 h/week</div>
            <button class="btn primary block mt" data-act="go" data-route="path" data-cursor-label="OPEN">
              View my learning path →</button>
          </div>
        </div>
      </div>

      <div class="grid g-2">
        <div class="card">
          <div class="card-head"><div><h3>Priority skill gaps</h3>
            <p>Ranked by shortfall × criticality × departmental priority</p></div>
            <div class="spacer"></div>
            <button class="btn sm ghost" data-act="go" data-route="gaps">All gaps →</button></div>
          ${gaps.top_gaps.slice(0, 6).map(g => `
            <div style="margin-bottom:13px">
              <div class="row" style="justify-content:space-between;gap:8px">
                <span style="font-weight:600;font-size:.86rem">${esc(g.competency)}</span>
                <span class="badge ${esc(g.severity)}">${esc(g.severity)}</span>
              </div>
              <div class="row" style="justify-content:space-between;margin-top:5px">
                ${App.levelTrack(g.current_level, g.target_level)}
                <span class="small muted tabular">${fmt.n(g.current_level, 1)} → ${g.target_level}
                  · ${esc(App.levelLabel(g.target_level))}</span>
              </div>
            </div>`).join("")}
        </div>

        <div class="card">
          <div class="card-head"><div><h3>Top recommendations</h3>
            <p>From iGOT Karmayogi and the NSSTA TPAC calendar</p></div>
            <div class="spacer"></div>
            <button class="btn sm ghost" data-act="go" data-route="path">More →</button></div>
          ${path.stages.flatMap(s => s.items).slice(0, 3).map(i => `
            <div style="padding:11px 0;border-bottom:1px solid var(--border)">
              <div class="row" style="justify-content:space-between;gap:8px">
                <b style="font-size:.87rem">${esc(i.course.title)}</b>
                <span class="match nowrap">${fmt.n(i.match_percent, 0)}%</span></div>
              <div class="row tight mt-s">${courseBadges(i.course)}</div>
              <div class="small muted" style="margin-top:6px">${esc(i.reason)}</div>
            </div>`).join("")}
          ${gaps.strengths.length ? `<div class="mt">
            <div class="small muted mb-s"><b>Your strengths</b></div>
            <div class="row tight">${gaps.strengths.slice(0, 5).map(s =>
              `<span class="badge met">${esc(s.competency)} · ${fmt.n(s.current_level, 1)}</span>`).join("")}</div>
          </div>` : ""}
        </div>
      </div>`;
      }

      if (App.cache && App.cache.prof && App.cache.gaps && App.cache.path && App.cache.enr) {
        renderUI(App.cache.prof, App.cache.gaps, App.cache.path, App.cache.enr);
        // Silently revalidate in background
        Promise.all([
          api.get("/api/me/profile"), api.get("/api/me/gaps"),
          api.get("/api/me/path"), api.get("/api/me/enrolments")
        ]).then(([prof, gaps, path, enr]) => {
          App.cache = { ...(App.cache || {}), prof, gaps, path, enr };
        }).catch(() => {});
        return;
      }

      el.innerHTML = App.loading("Profiling competencies and computing gaps…");
      const [prof, gaps, path, enr] = await Promise.all([
        api.get("/api/me/profile"), api.get("/api/me/gaps"),
        api.get("/api/me/path"), api.get("/api/me/enrolments")
      ]);
      if (isActive && !isActive()) return;
      App.cache = { ...(App.cache || {}), prof, gaps, path, enr };
      renderUI(prof, gaps, path, enr);
    }
  };

})(window.App);
