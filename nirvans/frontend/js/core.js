/* ============================================================================
   core.js — API client, DOM helpers, formatting, toasts.
   No framework. Loaded first; everything else hangs off window.App.
   ========================================================================== */

window.App = window.App || {};

(function (App) {
  "use strict";

  /* ------------------------------------------------------------------ auth */

  const TOKEN_KEY = "nirvans.token";
  const USER_KEY = "nirvans.user";

  App.auth = {
    token: null,
    user: null,
    load() {
      try {
        this.token = sessionStorage.getItem(TOKEN_KEY);
        const u = sessionStorage.getItem(USER_KEY);
        this.user = u ? JSON.parse(u) : null;
      } catch (e) { this.token = null; this.user = null; }
      return this.token;
    },
    set(token, user) {
      this.token = token; this.user = user;
      try {
        sessionStorage.setItem(TOKEN_KEY, token);
        sessionStorage.setItem(USER_KEY, JSON.stringify(user));
      } catch (e) { /* private mode — session still works in memory */ }
    },
    clear() {
      this.token = null; this.user = null;
      try { sessionStorage.removeItem(TOKEN_KEY); sessionStorage.removeItem(USER_KEY); }
      catch (e) {}
    }
  };

  /* ------------------------------------------------------------------- api */

  async function request(path, opts = {}) {
    const headers = Object.assign({}, opts.headers || {});
    if (App.auth.token) headers["Authorization"] = "Bearer " + App.auth.token;
    if (opts.body && !(opts.body instanceof FormData)) {
      headers["Content-Type"] = "application/json";
      opts.body = JSON.stringify(opts.body);
    }
    const res = await fetch(path, Object.assign({}, opts, { headers }));
    let data = null;
    const ct = res.headers.get("content-type") || "";
    if (ct.includes("application/json")) { try { data = await res.json(); } catch (e) {} }
    if (!res.ok) {
      const msg = (data && data.error) || `Request failed (${res.status})`;
      if (res.status === 401 && App.auth.token) { App.auth.clear(); location.hash = "#/login"; }
      const err = new Error(msg); err.status = res.status; err.data = data;
      throw err;
    }
    return data;
  }

  App.api = {
    get:  (p)      => request(p),
    post: (p, b)   => request(p, { method: "POST", body: b || {} }),
    put:  (p, b)   => request(p, { method: "PUT", body: b || {} }),
    upload: (p, fd) => request(p, { method: "POST", body: fd })
  };

  /* --------------------------------------------------------------- helpers */

  App.esc = function (s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  };

  /* Very small markdown subset for assistant replies: **bold**, - lists, line breaks. */
  App.md = function (s) {
    const lines = String(s || "").split("\n");
    let out = "", inList = false;
    for (const raw of lines) {
      let line = App.esc(raw.trim());
      line = line.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
      if (/^[-*]\s+/.test(line)) {
        if (!inList) { out += "<ul>"; inList = true; }
        out += "<li>" + line.replace(/^[-*]\s+/, "") + "</li>";
      } else if (/^\d+\.\s+/.test(line)) {
        if (!inList) { out += "<ul>"; inList = true; }
        out += "<li>" + line.replace(/^\d+\.\s+/, "") + "</li>";
      } else {
        if (inList) { out += "</ul>"; inList = false; }
        if (line) out += "<p>" + line + "</p>";
      }
    }
    if (inList) out += "</ul>";
    return out;
  };

  App.fmt = {
    n: (v, d = 1) => (v === null || v === undefined || isNaN(v)) ? "—" : Number(v).toFixed(d),
    i: (v) => (v === null || v === undefined || isNaN(v)) ? "—" : Math.round(v).toLocaleString("en-IN"),
    pct: (v, d = 1) => (v === null || v === undefined || isNaN(v)) ? "—" : Number(v).toFixed(d) + "%",
    date: (s) => { if (!s) return "—"; const d = new Date(s);
                   return isNaN(d) ? "—" : d.toLocaleDateString("en-IN",
                     { day: "2-digit", month: "short", year: "numeric" }); },
    hours: (h) => !h ? "0 h" : (h >= 1 ? Math.round(h) + " h" : h.toFixed(1) + " h"),
    trunc: (s, n) => { s = String(s || ""); return s.length > n ? s.slice(0, n - 1) + "…" : s; }
  };

  App.readinessColour = function (pct) {
    if (pct >= 85) return "#34D399";
    if (pct >= 65) return "#4F8CFF";
    if (pct >= 50) return "#FBBF24";
    return "#FB7185";
  };

  App.levelLabel = function (lvl) {
    const names = ["None", "Awareness", "Working", "Practitioner", "Advanced", "Expert"];
    return names[Math.max(0, Math.min(5, Math.round(lvl)))] || "None";
  };

  /* Level track: filled squares up to `cur`, outlined square at the target. */
  App.levelTrack = function (cur, target) {
    let h = '<div class="lvl-track" title="Current ' + App.fmt.n(cur, 1) +
            ' / target ' + target + '">';
    for (let i = 1; i <= 5; i++) {
      const on = cur >= i - 0.25;
      const tgt = Math.round(target) === i && !on;
      h += '<i class="' + (on ? "on" : tgt ? "tgt" : "") + '"></i>';
    }
    return h + "</div>";
  };

  /* --------------------------------------------------------------- toasts */

  App.toast = function (msg, kind) {
    let wrap = document.querySelector(".toast-wrap");
    if (!wrap) {
      wrap = document.createElement("div");
      wrap.className = "toast-wrap";
      document.body.appendChild(wrap);
    }
    const el = document.createElement("div");
    el.className = "toast" + (kind ? " " + kind : "");
    el.textContent = msg;
    wrap.appendChild(el);
    setTimeout(() => { el.style.opacity = "0"; el.style.transition = "opacity .3s"; }, 3200);
    setTimeout(() => el.remove(), 3600);
  };

  /* --------------------------------------------------------------- DOM ops */

  App.$ = (sel, root) => (root || document).querySelector(sel);
  App.$$ = (sel, root) => Array.prototype.slice.call((root || document).querySelectorAll(sel));

  App.loading = (label) =>
    '<div class="loading"><span class="spinner"></span> ' +
    App.esc(label || "Computing…") + "</div>";

  App.empty = (icon, title, sub) =>
    '<div class="empty"><div class="big">' + App.esc(icon) + "</div><div><strong>" +
    App.esc(title) + "</strong></div>" +
    (sub ? '<div class="small mt-s">' + App.esc(sub) + "</div>" : "") + "</div>";

  /* Delegated click handling keeps every view free of manual listener cleanup. */
  App.actions = {};
  document.addEventListener("click", function (ev) {
    const el = ev.target.closest("[data-act]");
    if (!el) return;
    const fn = App.actions[el.getAttribute("data-act")];
    if (fn) { ev.preventDefault(); fn(el, ev); }
  });

  App.DOMAIN_COLOUR = {
    statistical: "#4F8CFF", technical: "#22D3EE",
    governance: "#FBBF24", behavioural: "#8B5CF6"
  };

  /* ------------------------------------------------------------- i18n / Hindi */
  App.lang = localStorage.getItem("nirvans.lang") || "en";

  const DICT_HI = {
    // Navigation Groups
    "My development": "मेरा विकास (My Development)",
    "Learn": "अधिगम (Learn)",
    "Account": "खाता (Account)",
    "Administration": "प्रशासन (Administration)",

    // Navigation Items & View Titles
    "Dashboard": "डैशबोर्ड (Dashboard)",
    "Skill Gaps": "कौशल अंतराल (Skill Gaps)",
    "Learning Path": "अधिगम पथ (Learning Path)",
    "My Learning": "मेरा अधिगम (My Learning)",
    "Course Catalogue": "पाठ्यक्रम सूची (Courses)",
    "Assessments": "मूल्यांकन एवं क्विज़ (Assessments)",
    "Assistant": "एआई सहायक (AI Assistant)",
    "My Profile": "मेरी प्रोफ़ाइल (Profile)",
    "Workforce Overview": "कार्यबल अवलोकन (Workforce)",
    "Competency Map": "दक्षता मानचित्र (Competency Map)",
    "Skill Forecast": "कौशल पूर्वानुमान (Forecast)",
    "Capacity Plan": "क्षमता निर्माण योजना (Capacity)",
    "Officials Register": "अधिकारी पंजी (Officials)",
    "System & Audit": "प्रणाली एवं ऑडिट (System)",

    // Subtitles
    "Personalised competency profile, active skill gaps and recommended learning":
      "व्यक्तिगत दक्षता प्रोफ़ाइल, सक्रिय कौशल अंतराल और अनुशंसित अधिगम",
    "Prioritised competency gaps evaluated against your role profile and career pathway":
      "आपकी पद प्रोफ़ाइल और करियर पथ के आधार पर मूल्यांकित कौशल अंतराल",
    "Goal-oriented learning roadmap generated for your current and next target roles":
      "आपके वर्तमान और अगले लक्षित पदों के लिए लक्ष्य-उन्मुख शिक्षण रोडमैप",
    "Your enrolments, course progress, and competency impact":
      "आपके नामांकन, पाठ्यक्रम प्रगति और दक्षता प्रभाव",
    "iGOT Karmayogi courses matched to statistical, technical, governance and behavioural competencies":
      "सांख्यिकीय, तकनीकी, प्रशासनिक और व्यवहार संबंधी दक्षताओं से जुड़े iGOT कर्मयोगी पाठ्यक्रम",
    "Autonomous assessment engine — upload or paste any training note to generate evaluated multiple-choice questions with full explanations":
      "स्वायत्त मूल्यांकन इंजन — पूर्ण स्पष्टीकरण के साथ बहुविकल्पीय प्रश्न उत्पन्न करने हेतु प्रशिक्षण सामग्री अपलोड या पेस्ट करें",
    "Grounded conversational assistant for courses, competencies and learning pathways":
      "पाठ्यक्रमों, दक्षताओं और शिक्षण पथों के लिए प्रामाणिक संवादात्मक सहायक",
    "Official record, qualifications, career history and target roles":
      "अधिकारिक रिकॉर्ड, योग्यताएं, करियर इतिहास और लक्षित पद",
    "Ministry-wide competency health, role readiness and capacity bottlenecks across 72 officials":
      "72 अधिकारियों में मंत्रालय-व्यापी दक्षता स्वास्थ्य, पद तत्परता और क्षमता अंतराल",
    "Official statistical competency framework with role assignments and iGOT course mappings":
      "आधिकारिक सांख्यिकी दक्षता ढांचा, पद आवंटन और iGOT पाठ्यक्रम मैपिंग",
    "Predictive competency demand driven by new survey rounds, census cycles, and statistical modernisation":
      "नए सर्वेक्षण दौरों, जनगणना चक्रों और सांख्यिकीय आधुनिकीकरण द्वारा संचालित दक्षता मांग",
    "Targeted training interventions to close the highest-risk competency shortfalls":
      "उच्चतम जोखिम वाली दक्षता कमियों को पूरा करने के लिए लक्षित प्रशिक्षण योजना",
    "Directory of all officials in the cadre with competency scores and readiness":
      "दक्षता स्कोर और तत्परता के साथ कैडर के सभी अधिकारियों की सूची",
    "Diagnostic health, audit trail and external integrations":
      "प्रणाली स्वास्थ्य, ऑडिट ट्रेल और बाह्य एकीकरण",

    // Action Labels & Badges
    "Role readiness": "पद तत्परता (Role Readiness)",
    "Promotion readiness": "पदोन्नति तत्परता (Promotion Readiness)",
    "Open skill gaps": "सक्रिय कौशल अंतराल (Skill Gaps)",
    "Generate AI Quiz": "एआई क्विज़ बनाएं (Generate Quiz)",
    "Upload Training Material": "प्रशिक्षण सामग्री अपलोड करें",
    "Select Language": "भाषा चुनें (Language)",
    "English": "English",
    "Hindi": "हिंदी (Hindi)",
    "Bilingual": "द्विभाषी (Bilingual)",
    "Sign in": "साइन इन करें (Sign In)",
    "Sign out": "लॉग आउट (Sign Out)",
    "Generate assessment": "मूल्यांकन तैयार करें (Generate Assessment)",
    "Generating…": "तैयार किया जा रहा है… (Generating…)",
    "Answer the questions": "प्रश्नों के उत्तर दें (Answer Questions)",
    "Submit for instant evaluation": "तत्काल मूल्यांकन हेतु जमा करें",
    "Evaluating…": "मूल्यांकन जारी है… (Evaluating…)",
    "Questions": "प्रश्न संख्या (Questions)",
    "Difficulty": "कठिनाई (Difficulty)",
    "Language / भाषा": "भाषा / Language",
    "Enrol": "नामांकन करें (Enrol)",
    "Enrolled": "नामांकित (Enrolled)",
  };

  App.t = function (key, fallback) {
    if (App.lang === "hi" && DICT_HI[key]) return DICT_HI[key];
    return fallback || key;
  };

  App.setLang = function (lang) {
    App.lang = lang;
    try { localStorage.setItem("nirvans.lang", lang); } catch (e) {}
    if (App.renderShell) App.renderShell();
    if (App.render) App.render();
  };

  App.actions["set-lang"] = (el) => {
    const l = el.getAttribute("data-lang");
    App.setLang(l);
  };

})(window.App);

