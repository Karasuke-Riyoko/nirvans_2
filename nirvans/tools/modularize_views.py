#!/usr/bin/env python3
"""
Splits frontend/js/views-learner.js into modular view components in frontend/js/views/.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

LEARNER_JS = os.path.join(ROOT, "frontend", "js", "views-learner.js")
VIEWS_DIR = os.path.join(ROOT, "frontend", "js", "views")
os.makedirs(VIEWS_DIR, exist_ok=True)

with open(LEARNER_JS, "r", encoding="utf-8") as f:
    full = f.read()

# 1. common.js:
# Course card, course badges, DOM_ORDER, DOM_SHORT, actions: enrol, progress, course-detail
common_chunk = '''/* ============================================================================
   common.js — Shared helpers & UI components for officer-facing views.
   ========================================================================== */

(function (App) {
  "use strict";
  const esc = App.esc, fmt = App.fmt;
  App.views = App.views || {};

  App.DOM_ORDER = ["statistical", "technical", "governance", "behavioural"];
  App.DOM_SHORT = {
    statistical: "Statistical",
    technical: "Technical",
    governance: "Governance",
    behavioural: "Behavioural"
  };

  function courseBadges(c) {
    return `<span class="badge ${c.source === "igot" ? "igot" : "tpac"}">${esc(c.source_label)}</span>
            <span class="badge">${esc(c.level)}</span>
            <span class="badge">${esc(fmt.hours(c.duration_hours))}</span>
            <span class="badge">${esc(c.modality)}</span>
            <span class="badge">★ ${esc(c.rating)}</span>`;
  }

  function courseCard(item, opts) {
    opts = opts || {};
    const c = item.course || item;
    const match = item.match_percent;
    const covers = (item.covers || []).slice(0, 3);
    return `<div class="course">
      <div class="row" style="justify-content:space-between;align-items:flex-start;gap:10px">
        <div class="t">${opts.seq ? '<span class="badge accent">' + opts.seq + "</span> " : ""}${esc(c.title)}</div>
        ${match != null ? `<div class="match nowrap">${fmt.n(match, 0)}%</div>` : ""}
      </div>
      <div class="meta">${courseBadges(c)}</div>
      <div class="desc">${esc(fmt.trunc(c.description, 210))}</div>
      ${item.reason ? `<div class="why">${esc(item.reason)}</div>` : ""}
      ${covers.length ? `<div class="row tight">${covers.map(x =>
        `<span class="badge ${esc(x.severity)}">${esc(x.competency)} +${fmt.n(x.closes, 1)}</span>`).join("")}</div>` : ""}
      <div class="row" style="justify-content:space-between;margin-top:auto;padding-top:6px">
        <span class="small muted">${esc(c.provider)}</span>
        <span class="row tight">
          <button class="btn sm" data-act="course-detail" data-id="${esc(c.id)}">Details</button>
          ${opts.enrolled ? '<span class="badge ok">Enrolled</span>'
            : `<button class="btn sm primary" data-act="enrol" data-id="${esc(c.id)}" data-cursor-label="ENROL">Enrol</button>`}
        </span>
      </div>
    </div>`;
  }
  App.courseCard = courseCard;
  App.courseBadges = courseBadges;

  App.actions = App.actions || {};

  App.actions["enrol"] = async (el) => {
    el.disabled = true; el.textContent = "…";
    try {
      const res = await App.api.post("/api/me/enrol", { course_id: el.getAttribute("data-id") });
      App.toast(res.message || "Enrolled.", "ok");
      el.outerHTML = '<span class="badge ok">Enrolled</span>';
    } catch (e) { App.toast(e.message, "err"); el.disabled = false; el.textContent = "Enrol"; }
  };

  App.actions["progress"] = async (el) => {
    el.disabled = true;
    try {
      await App.api.post(`/api/me/enrolments/${el.getAttribute("data-id")}/progress`,
                         { progress: +el.getAttribute("data-p") });
      App.toast("Progress updated — competency profile refreshed.", "ok");
      App.render();
    } catch (e) { App.toast(e.message, "err"); el.disabled = false; }
  };

  App.actions["course-detail"] = async (el) => {
    const id = el.getAttribute("data-id");
    try {
      const d = await App.api.get("/api/catalogue/" + encodeURIComponent(id));
      const c = d.course;
      alert(`${c.title}\\n\\n${c.provider} · ${c.level} · ${c.duration_hours} h · ${c.modality}\\n` +
            `Languages: ${c.languages.join(", ")}\\n\\n${c.description}\\n\\n` +
            `Competencies delivered:\\n` +
            d.competencies.map(x => `  • ${x.competency} → level ${x.level}`).join("\\n") +
            `\\n\\n${c.url}`);
    } catch (e) { App.toast(e.message, "err"); }
  };

})(window.App);
'''

with open(os.path.join(VIEWS_DIR, "common.js"), "w", encoding="utf-8") as f:
    f.write(common_chunk)
print("Created common.js")

# View sections
sections = [
    ("view-dashboard.js", "Dashboard View", "  V.dashboard = {", "  /* =====================================================================\n     Skill gaps"),
    ("view-gaps.js", "Skill Gap Analysis View", "  V.gaps = {", "  /* =====================================================================\n     Learning path"),
    ("view-path.js", "Learning Path View", "  V.path = {", "  /* =====================================================================\n     Catalogue"),
    ("view-catalogue.js", "Course Catalogue View", "  V.catalogue = {", "  /* =====================================================================\n     My learning"),
    ("view-learning.js", "Enrolments & Progress View", "  V.learning = {", "  /* =====================================================================\n     Curated Auto-Generated Training Notes"),
    ("view-assess.js", "AI Assessment Engine View", "  /* =====================================================================\n     Curated Auto-Generated Training Notes", "  /* =====================================================================\n     Assistant"),
    ("view-assistant.js", "AI Learning Assistant View", "  V.assistant = {", "  /* =====================================================================\n     Profile"),
    ("view-profile.js", "Learner Profile View", "  V.profile = {", "  /* ------------------------------------------------------------- actions */")
]

for filename, title, start_str, end_str in sections:
    s_idx = full.find(start_str)
    e_idx = full.find(end_str)
    chunk = full[s_idx:e_idx].rstrip()

    content = f"""/* ============================================================================
   {filename} — {title}
   ========================================================================== */

(function (App) {{
  "use strict";
  const esc = App.esc, fmt = App.fmt, api = App.api;
  const V = App.views = App.views || {{}};
  const DOM_ORDER = App.DOM_ORDER || ["statistical", "technical", "governance", "behavioural"];
  const DOM_SHORT = App.DOM_SHORT || {{
    statistical: "Statistical",
    technical: "Technical",
    governance: "Governance",
    behavioural: "Behavioural"
  }};
  const courseCard = App.courseCard, courseBadges = App.courseBadges;

{chunk}

}})(window.App);
"""
    target_path = os.path.join(VIEWS_DIR, filename)
    with open(target_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Created {filename} ({len(content)} bytes)")

print("All modular view components generated successfully.")
