/* ============================================================================
   view-gaps.js — Skill Gap Analysis View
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

  V.gaps = {
    title: "Competency Gap Analysis",
    subtitle: "Identified gaps between current proficiency and target levels for your role",
    async render(el, isActive) {
      function setupUI(gaps, prof) {
        const byId = {}; prof.profile.forEach(p => byId[p.competency_id] = p);

      let filter = "all", domain = "all";

      function rows() {
        return gaps.gaps.filter(g => {
          if (domain !== "all" && g.domain !== domain) return false;
          if (filter === "open") return g.gap > 0.25;
          if (filter === "critical") return g.severity === "critical" || g.severity === "high";
          if (filter === "met") return g.severity === "met";
          return true;
        });
      }

      function draw() {
        const list = rows();
        App.$("#gapbody").innerHTML = list.length ? list.map(g => {
          const p = byId[g.competency_id] || {};
          return `<tr>
            <td>
              <div style="font-weight:600">${esc(g.competency)}</div>
              <div class="row tight" style="margin-top:3px">
                <span class="badge" style="border-color:${App.DOMAIN_COLOUR[g.domain]};
                  color:${App.DOMAIN_COLOUR[g.domain]}">${esc(DOM_SHORT[g.domain])}</span>
                ${g.is_critical_for_role ? '<span class="badge critical">role-critical</span>' : ""}
                ${g.is_department_priority ? '<span class="badge accent">division priority</span>' : ""}
                ${g.is_emerging ? '<span class="badge">emerging tech</span>' : ""}
              </div>
              <details class="drill"><summary>Why this score?</summary>
                ${(p.evidence || []).length ? (p.evidence || []).map(e =>
                  `<div class="ev ${esc(e.source)}"><span class="src">${esc(e.source)}</span> —
                   ${esc(e.text)}</div>`).join("")
                  : '<div class="ev">Inferred from role tenure only — take an assessment to raise confidence.</div>'}
                <div class="small muted" style="margin-top:5px">
                  Confidence ${fmt.pct((p.confidence || 0) * 100, 0)} ·
                  priority score ${fmt.n(g.priority_score, 1)}</div>
              </details>
            </td>
            <td>${App.levelTrack(g.current_level, g.target_level)}</td>
            <td class="num tabular">${fmt.n(g.current_level, 1)}</td>
            <td class="num tabular">${g.target_level}</td>
            <td class="num tabular"><b style="color:${g.gap > 0.25 ? "var(--warn)" : "var(--ok)"}">
              ${g.gap > 0.25 ? "−" + fmt.n(g.gap, 1) : "met"}</b></td>
            <td class="num tabular">${g.future_gap > 0.25 ? "−" + fmt.n(g.future_gap, 1) : "—"}</td>
            <td><span class="badge ${esc(g.severity)}">${esc(g.severity)}</span></td>
          </tr>`;
        }).join("") : '<tr><td colspan="7" class="empty">No competencies match this filter.</td></tr>';
        App.$("#gapcount").textContent = list.length + " of " + gaps.gaps.length;
      }

      el.innerHTML = `
        <div class="grid g-4 mb">
          ${["critical", "high", "moderate", "met"].map(s => `
            <div class="card"><div class="stat">
              <span class="k">${esc(s)} gaps</span>
              <span class="v">${gaps.severity_counts[s] || 0}</span>
              <span class="d">${s === "met" ? "at or above target" : "below role requirement"}</span>
            </div></div>`).join("")}
        </div>

        <div class="card pad-0">
          <div style="padding:16px 18px" class="row">
            <div><h3>Competency-by-competency assessment</h3>
              <p class="small muted" style="margin:3px 0 0">
                Current level is inferred by the AI profiler; target comes from the competency
                framework for ${esc(gaps.role_name)}. "Next role" shows the shortfall against
                ${gaps.next_roles.length ? esc(gaps.next_roles[0].name) : "the next grade"}.</p></div>
            <div class="spacer"></div>
            <span class="small muted" id="gapcount"></span>
          </div>
          <div style="padding:0 18px 14px" class="row tight">
            <span class="small muted">Show:</span>
            ${[["all", "All"], ["open", "Open gaps"], ["critical", "Critical & high"], ["met", "Already met"]]
              .map(([k, l]) => `<span class="chip ${k === "all" ? "on" : ""}" data-f="${k}">${l}</span>`).join("")}
            <span class="small muted" style="margin-left:12px">Domain:</span>
            <span class="chip on" data-d="all">All</span>
            ${DOM_ORDER.map(d => `<span class="chip" data-d="${d}">${DOM_SHORT[d]}</span>`).join("")}
          </div>
          <div class="table-wrap">
            <table class="tbl"><thead><tr>
              <th style="width:38%">Competency</th><th>Level</th>
              <th class="num">Current</th><th class="num">Target</th>
              <th class="num">Gap</th><th class="num">Next role</th><th>Severity</th>
            </tr></thead><tbody id="gapbody"></tbody></table>
          </div>
        </div>`;

      App.$$("[data-f]", el).forEach(c => c.onclick = () => {
        filter = c.getAttribute("data-f");
        App.$$("[data-f]", el).forEach(x => x.classList.toggle("on", x === c));
        draw();
      });
      App.$$("[data-d]", el).forEach(c => c.onclick = () => {
        domain = c.getAttribute("data-d");
        App.$$("[data-d]", el).forEach(x => x.classList.toggle("on", x === c));
        draw();
      });
        draw();
      }

      if (App.cache && App.cache.gaps && App.cache.prof) {
        setupUI(App.cache.gaps, App.cache.prof);
        Promise.all([api.get("/api/me/gaps"), api.get("/api/me/profile")]).then(([g, p]) => {
          App.cache = { ...(App.cache || {}), gaps: g, prof: p };
        }).catch(() => {});
        return;
      }

      el.innerHTML = App.loading("Analysing gaps…");
      const [gaps, prof] = await Promise.all([api.get("/api/me/gaps"), api.get("/api/me/profile")]);
      if (isActive && !isActive()) return;
      App.cache = { ...(App.cache || {}), gaps, prof };
      setupUI(gaps, prof);
    }
  };

})(window.App);
