/* ============================================================================
   view-learning.js — Enrolments & Progress View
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

  V.learning = {
    title: "My Learning",
    subtitle: "Enrolments, progress and completion — synced with iGOT Karmayogi",
    async render(el, isActive) {
      function renderRows(rows) {
        if (!rows.length) {
          el.innerHTML = App.empty("📚", "No enrolments yet",
            "Enrol from your learning path and progress will appear here.");
          return;
        }
        const group = s => rows.filter(r => r.status === s);
        const section = (title, list, colour) => !list.length ? "" : `
          <div class="stage-head"><h2>${esc(title)}</h2>
            <span class="badge">${list.length}</span><span class="line"></span></div>
          <div class="card pad-0"><div class="table-wrap"><table class="tbl">
            <thead><tr><th style="width:42%">Course</th><th>Source</th><th style="width:22%">Progress</th>
              <th class="num">Hours</th><th>Enrolled</th><th></th></tr></thead><tbody>
            ${list.map(r => `<tr>
              <td><b>${esc(r.course ? r.course.title : r.course_id)}</b>
                <div class="small muted">${esc(r.course ? r.course.level + " · " + r.course.modality : "")}</div></td>
              <td><span class="badge ${r.course && r.course.source === "igot" ? "igot" : "tpac"}">
                ${esc(r.course ? r.course.source_label : r.source)}</span></td>
              <td><div class="bar"><i style="width:${r.progress}%;background:${colour}"></i></div>
                <div class="small muted tabular" style="margin-top:3px">${fmt.n(r.progress, 0)}%</div></td>
              <td class="num tabular">${fmt.n(r.hours, 1)}</td>
              <td class="small">${fmt.date(r.enrolled_on)}</td>
              <td class="nowrap">${r.status === "completed" ? '<span class="badge met">done</span>'
                : `<button class="btn sm" data-act="progress" data-id="${r.id}" data-p="${Math.min(100, r.progress + 25)}">
                     +25%</button>
                   <button class="btn sm primary" data-act="progress" data-id="${r.id}" data-p="100">
                     Complete</button>`}</td>
            </tr>`).join("")}
          </tbody></table></div></div>`;

        el.innerHTML = `
          <div class="grid g-3 mb">
            <div class="card"><div class="stat"><span class="k">Completed</span>
              <span class="v">${group("completed").length}</span></div></div>
            <div class="card"><div class="stat"><span class="k">In progress</span>
              <span class="v">${group("in_progress").length}</span></div></div>
            <div class="card"><div class="stat"><span class="k">Hours logged</span>
              <span class="v">${fmt.i(rows.reduce((a, r) => a + (r.hours || 0), 0))}</span></div></div>
          </div>
          ${section("In progress", group("in_progress"), "var(--primary-2)")}
          ${section("Not started", group("enrolled"), "var(--muted)")}
          ${section("Completed", group("completed"), "var(--ok)")}`;

        if (App.fx) App.fx.refresh(el);
      }

      if (App.cache && App.cache.enrolments && App.cache.enrolments.enrolments) {
        renderRows(App.cache.enrolments.enrolments);
        api.get("/api/me/enrolments").then(data => {
          if (isActive && !isActive()) return;
          App.cache = { ...(App.cache || {}), enrolments: data };
        }).catch(() => {});
        return;
      }

      el.innerHTML = App.loading();
      try {
        const data = await api.get("/api/me/enrolments");
        if (isActive && !isActive()) return;
        App.cache = { ...(App.cache || {}), enrolments: data };
        renderRows(data.enrolments);
      } catch (e) {
        if (isActive && !isActive()) return;
        el.innerHTML = App.empty("⚠️", "Could not load enrolments", e.message);
      }
    }
  };

})(window.App);
