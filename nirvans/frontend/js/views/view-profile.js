/* ============================================================================
   view-profile.js — Learner Profile View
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

  V.profile = {
    title: "My Profile",
    subtitle: "The inputs the AI uses to infer your competencies — keep them current",
    async render(el, isActive) {
      function renderForm(fw, prof) {
        const o = prof.official;
        const trainings = o.trainings || [];

        el.innerHTML = `
      <div class="grid g-2-1">
        <div class="card">
          <div class="card-head"><div><h3>Service particulars</h3>
            <p>Designation, tenure, qualification and assignment all feed the competency
               inference engine.</p></div></div>
          <div class="grid g-2">
            <label class="field"><span>Job role (competency framework)</span>
              <select id="role_id">${fw.roles.map(r =>
                `<option value="${esc(r.id)}" ${r.id === o.role_id ? "selected" : ""}>${esc(r.name)}</option>`).join("")}</select></label>
            <label class="field"><span>Department / Division</span>
              <select id="department">${fw.departments.map(d =>
                `<option ${d === o.department ? "selected" : ""}>${esc(d)}</option>`).join("")}</select></label>
            <label class="field"><span>Location</span>
              <input type="text" id="location" value="${esc(o.location || "")}"></label>
            <label class="field"><span>Preferred language</span>
              <select id="preferred_language">${["English", "Hindi", "Bengali", "Tamil", "Telugu", "Marathi"]
                .map(l => `<option ${l === o.preferred_language ? "selected" : ""}>${l}</option>`).join("")}</select></label>
            <label class="field"><span>Total service (years)</span>
              <input type="number" id="years_experience" value="${o.years_experience || 0}" min="0" max="45" step="1"></label>
            <label class="field"><span>Years in current role</span>
              <input type="number" id="years_in_role" value="${o.years_in_role || 0}" min="0" max="45" step="1"></label>
            <label class="field"><span>Highest qualification</span>
              <input type="text" id="qualification" value="${esc(o.qualification || "")}"
                placeholder="e.g. M.Sc Statistics"></label>
            <label class="field"><span>Specialisation</span>
              <input type="text" id="specialisation" value="${esc(o.specialisation || "")}"
                placeholder="e.g. sampling theory"></label>
          </div>
          <label class="field"><span>Current assignment (free text — the engine reads this semantically)</span>
            <textarea id="current_assignment" rows="3">${esc(o.current_assignment || "")}</textarea>
            <div class="hint">Describe what you actually work on. The profiler matches this text
              against the competency framework, so specific wording gives a better profile.</div></label>
          <button class="btn primary" id="save">Save and re-run analysis</button>
        </div>

        <div class="card">
          <div class="card-head"><div><h3>Inferred profile</h3>
            <p>Overall ${fmt.n(prof.overall_score, 2)} / 5</p></div></div>
          ${App.chart_radar(DOM_ORDER.map(d => ({ label: DOM_SHORT[d], colour: App.DOMAIN_COLOUR[d] })),
            [{ name: "Inferred", values: DOM_ORDER.map(d => prof.domain_summary[d]), colour: "#4F8CFF" }],
            { size: 270 })}
          <div class="divider"></div>
          <div class="small muted">Evidence on file</div>
          <div class="row tight mt-s">
            <span class="badge">${trainings.length} trainings</span>
            <span class="badge">${Object.keys(o.assessment_scores || {}).length} assessed competencies</span>
            <span class="badge">${Object.keys(o.self_assessment || {}).length} self-ratings</span>
          </div>
        </div>
      </div>

      <div class="card mt">
        <div class="card-head"><div><h3>Training history</h3>
          <p>Completed programmes raise your modelled competency levels, decayed by age —
             technical skills decay faster than statistical ones.</p></div></div>
        ${trainings.length ? `<div class="table-wrap"><table class="tbl">
          <thead><tr><th>Programme</th><th>Course ID</th><th class="num">Year</th></tr></thead>
          <tbody>${trainings.map(t => `<tr>
            <td>${esc(t.title || t.course_id)}</td>
            <td class="mono muted">${esc(t.course_id || "—")}</td>
            <td class="num tabular">${t.year || "—"}</td></tr>`).join("")}
          </tbody></table></div>` : App.empty("📄", "No training records",
            "Complete a course from your learning path and it will be recorded here.")}
      </div>

      <div class="card mt">
        <div class="card-head"><div><h3>Self-assessment</h3>
          <p>Optional. Self-ratings are blended, not trusted outright — objective assessment
             scores always override them.</p></div></div>
        <div class="grid g-2" id="sa">
          ${fw.competencies.filter(c => ["TEC-PYTHON", "TEC-R", "TEC-SQL", "TEC-ML", "TEC-GIS",
            "TEC-VIZ", "STA-SAMPLING", "STA-SURVEY-DESIGN", "GOV-CYBER", "GOV-PRIVACY",
            "BEH-LEADERSHIP", "BEH-COMMUNICATION"].includes(c.id)).map(c => `
            <label class="field"><span>${esc(c.name)}</span>
              <select data-sa="${esc(c.id)}">
                <option value="">— not rated —</option>
                ${[0, 1, 2, 3, 4, 5].map(l => `<option value="${l}"
                  ${String(o.self_assessment[c.id]) === String(l) ? "selected" : ""}>
                  ${l} · ${esc(App.levelLabel(l))}</option>`).join("")}
              </select></label>`).join("")}
        </div>
      </div>`;

      App.$("#save").onclick = async () => {
        const btn = App.$("#save");
        btn.disabled = true; btn.innerHTML = '<span class="spinner"></span> Re-running…';
        const body = {};
        ["role_id", "department", "location", "preferred_language", "qualification",
         "specialisation", "current_assignment"].forEach(k => body[k] = App.$("#" + k).value);
        ["years_experience", "years_in_role"].forEach(k => body[k] = +App.$("#" + k).value);
        const sa = {};
        App.$$("[data-sa]", el).forEach(s => { if (s.value !== "") sa[s.getAttribute("data-sa")] = +s.value; });
        body.self_assessment = sa;
        try {
          await api.put("/api/me/profile", body);
          App.toast("Profile saved — competency analysis re-run.", "ok");
          App.go("dashboard");
        } catch (e) {
          App.toast(e.message, "err");
        } finally { btn.disabled = false; btn.textContent = "Save and re-run analysis"; }
      };
      if (App.fx) App.fx.refresh(el);
    }

    if (App.cache && App.cache.framework && App.cache.prof) {
      renderForm(App.cache.framework, App.cache.prof);
      Promise.all([api.get("/api/framework"), api.get("/api/me/profile")]).then(([fw, prof]) => {
        if (isActive && !isActive()) return;
        App.cache = { ...(App.cache || {}), framework: fw, prof: prof };
      }).catch(() => {});
      return;
    }

    el.innerHTML = App.loading();
    try {
      const [fw, prof] = await Promise.all([api.get("/api/framework"), api.get("/api/me/profile")]);
      if (isActive && !isActive()) return;
      App.cache = { ...(App.cache || {}), framework: fw, prof: prof };
      renderForm(fw, prof);
    } catch (e) {
      if (isActive && !isActive()) return;
      el.innerHTML = App.empty("⚠️", "Could not load profile", e.message);
    }
  }
};

})(window.App);
