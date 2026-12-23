/* ============================================================================
   app.js — shell, hash router, login screen.
   ========================================================================== */

(function (App) {
  "use strict";
  const esc = App.esc;

  const NAV = [
    { group: "My development", items: [
      { id: "dashboard",  icon: "◎", label: "Dashboard" },
      { id: "gaps",       icon: "▤", label: "Skill Gaps" },
      { id: "path",       icon: "↗", label: "Learning Path" },
      { id: "learning",   icon: "▶", label: "My Learning" }
    ]},
    { group: "Learn", items: [
      { id: "catalogue",  icon: "⌕", label: "Course Catalogue" },
      { id: "assess",     icon: "✎", label: "Assessments", pill: "AI" },
      { id: "assistant",  icon: "✦", label: "Assistant", pill: "AI" }
    ]},
    { group: "Account", items: [
      { id: "profile",    icon: "☰", label: "My Profile" }
    ]},
    { group: "Administration", admin: true, items: [
      { id: "admin",        icon: "▦", label: "Workforce Overview" },
      { id: "competencies", icon: "≡", label: "Competency Map" },
      { id: "forecast",     icon: "◈", label: "Skill Forecast", pill: "AI" },
      { id: "capacity",     icon: "◱", label: "Capacity Plan" },
      { id: "officials",    icon: "☷", label: "Officials Register" },
      { id: "system",       icon: "⚙", label: "System & Audit" }
    ]}
  ];

  const ADMIN_ROUTES = new Set(["admin", "competencies", "forecast", "capacity",
                                "officials", "system"]);

  App.go = function (route) {
    location.hash = "#/" + route;
  };

  App.actions["go"] = (el) => App.go(el.getAttribute("data-route"));

  App.actions["logout"] = async () => {
    try { await App.api.post("/api/auth/logout"); } catch (e) {}
    App.auth.clear();
    location.hash = "#/login";
    location.reload();
  };

  /* ------------------------------------------------------------------ login */

  function renderLogin() {
    document.body.innerHTML = `
    <div class="login-wrap"><div class="field-grid"></div><div class="login">
      <div class="pitch">
        <div class="row tight mb-s">
          <div class="chakra" style="width:30px;height:30px;border:2.5px solid #f0a04b;
            border-radius:50%;position:relative"></div>
          <b style="color:#fff;font-size:1.05rem;letter-spacing:-.02em">Nirvana</b>
        </div>
        <h1>AI Skill Intelligence &amp; Learning Platform</h1>
        <div class="lead">Competency assessment, automated skill-gap analysis and personalised
          learning pathways for officials of India's Official Statistical System — integrated
          with iGOT Karmayogi and the NSSTA TPAC training calendar.</div>
        <ul>
          <li><span class="tick">✓</span><span><b>Automatic competency profiling</b> from
            designation, tenure, qualifications, assignment and training history</span></li>
          <li><span class="tick">✓</span><span><b>Skill-gap analysis</b> against the competency
            framework for your role — and the next one up</span></li>
          <li><span class="tick">✓</span><span><b>Personalised pathways</b> sequenced and
            de-duplicated from the iGOT and TPAC catalogues</span></li>
          <li><span class="tick">✓</span><span><b>AI assessment engine</b> that writes MCQs from
            any document you upload and grades them with explanations</span></li>
          <li><span class="tick">✓</span><span><b>Predictive workforce analytics</b> for
            administrators planning capacity building</span></li>
        </ul>
      </div>
      <div class="form">
        <h2>Sign in</h2>
        <p class="small muted">Single Sign-On is stubbed for the demo. Use a credential below.</p>
        <form id="loginform" class="mt">
          <label class="field"><span>Email or employee code</span>
            <input type="text" id="identifier" autocomplete="username" required
              value="learner@mospi.gov.in"></label>
          <label class="field"><span>Password</span>
            <input type="password" id="password" autocomplete="current-password" required
              value="learner123"></label>
          <div id="err" class="small" style="color:var(--danger);min-height:18px"></div>
          <button class="btn primary block" type="submit" id="submit" data-magnetic data-cursor-label="GO">Sign in</button>
        </form>
        <div class="demo-cred">
          <div class="r"><span>Learner (Senior Statistical Officer)</span>
            <b>learner@mospi.gov.in / learner123</b></div>
          <div class="r"><span>Administrator (Director)</span>
            <b>admin@mospi.gov.in / admin123</b></div>
          <div class="row tight mt-s">
            <button class="btn sm" id="asLearner">Use learner</button>
            <button class="btn sm" id="asAdmin">Use admin</button>
          </div>
        </div>
        <button type="button" class="btn sm light block mt-s" id="loginWifiQr" style="font-size:12px;display:flex;align-items:center;justify-content:center;gap:6px">
          📱 <span>Connect from Phone / Wi-Fi (Scan QR)</span>
        </button>
      </div>
    </div></div>`;

    const set = (u, p) => {
      App.$("#identifier").value = u; App.$("#password").value = p;
    };
    App.$("#asLearner").onclick = () => set("learner@mospi.gov.in", "learner123");
    App.$("#asAdmin").onclick = () => set("admin@mospi.gov.in", "admin123");
    if (App.$("#loginWifiQr")) App.$("#loginWifiQr").onclick = () => App.showQrModal();

    App.$("#loginform").onsubmit = async (ev) => {
      ev.preventDefault();
      const btn = App.$("#submit");
      btn.disabled = true; btn.innerHTML = '<span class="spinner"></span> Signing in…';
      App.$("#err").textContent = "";
      try {
        const res = await App.api.post("/api/auth/login", {
          identifier: App.$("#identifier").value.trim(),
          password: App.$("#password").value
        });
        App.auth.set(res.token, res.user);
        location.hash = res.user.is_admin ? "#/admin" : "#/dashboard";
        boot();
      } catch (e) {
        App.$("#err").textContent = e.message;
        btn.disabled = false; btn.textContent = "Sign in";
      }
    };
  }

  /* ------------------------------------------------------------------ shell */

  function renderShell() {
    const u = App.auth.user || {};
    const nav = NAV.filter(g => !g.admin || u.is_admin).map(g => `
      <div class="nav-group"><div class="label">${esc(App.t(g.group))}</div>
        ${g.items.map(i => `<a href="#/${i.id}" data-route="${i.id}">
          <span class="ico">${i.icon}</span>${esc(App.t(i.label))}
          ${i.pill ? `<span class="pill">${esc(i.pill)}</span>` : ""}</a>`).join("")}
      </div>`).join("");

    const isHi = App.lang === "hi";

    document.body.innerHTML = `
    <div class="app">
      <aside class="sidebar">
        <div class="brand">
          <div class="mark"><span class="chakra"></span> Nirvana</div>
          <div class="tag">AI Skill Intelligence Platform<br><b>MoSPI (DIID)</b> · Team Nirvans · SIH 2026</div>
        </div>
        <nav class="nav">${nav}</nav>
        <div class="sidebar-foot">
          <div class="who">${esc(u.name || "")}</div>
          <div class="role">${esc(u.role_name || "")}${u.is_admin ? " · Administrator" : ""}</div>
          <button class="btn sm light block" data-act="logout">${esc(App.t("Sign out"))}</button>
        </div>
      </aside>
      <main class="main">
        <div class="topbar">
          <div><h1 id="ptitle">…</h1><div class="sub" id="psub"></div></div>
          <div class="spacer"></div>
          <div class="row tight">
            <button class="btn sm light" id="btnWifiQr" title="Show Wi-Fi QR Code for Mobile Access" style="padding:4px 10px;font-size:11px;font-weight:600;display:inline-flex;align-items:center;gap:4px">
              📱 <span>Mobile Wi-Fi</span>
            </button>
            <span class="badge igot" title="Integrated with iGOT Karmayogi Framework">🏛️ iGOT Karmayogi Sync</span>
            <span class="badge ok" title="SIH 2026 Problem Statement 26101: Capacity building in Official Statistics">🇮🇳 SIH26101</span>
            <div class="btn-group" style="display:inline-flex;border:1px solid var(--line);border-radius:6px;overflow:hidden;margin-left:6px">
              <button class="btn sm ${!isHi ? 'primary' : 'light'}" data-act="set-lang" data-lang="en" style="padding:4px 8px;font-size:11px">EN</button>
              <button class="btn sm ${isHi ? 'primary' : 'light'}" data-act="set-lang" data-lang="hi" style="padding:4px 8px;font-size:11px">हिंदी</button>
            </div>
          </div>
        </div>
        <div class="content" id="view"></div>
      </main>
    </div>`;

    const b = App.$("#btnWifiQr");
    if (b) b.onclick = () => App.showQrModal();
  }

  App.showQrModal = async function() {
    let net = { ip: location.hostname, port: location.port || 5000, url: location.origin, is_lan: false, qr_image: "/wifi_qr.png" };
    try {
      const res = await App.api.get("/api/system/network");
      if (res && res.url) net = res;
    } catch (e) {}

    const modalHtml = `
    <div class="modal-backdrop" id="qrModalBackdrop" style="position:fixed;inset:0;background:rgba(10,16,30,0.85);backdrop-filter:blur(8px);z-index:9999;display:flex;align-items:center;justify-content:center;padding:20px">
      <div class="card" style="max-width:420px;width:100%;text-align:center;position:relative;box-shadow:0 25px 50px -12px rgba(0,0,0,0.6);border:1px solid var(--primary)">
        <button class="btn sm light" id="closeQrModal" style="position:absolute;top:14px;right:14px;border-radius:50%;width:32px;height:32px;padding:0;display:flex;align-items:center;justify-content:center">✕</button>
        <div style="font-size:1.8rem;margin-bottom:6px">📱</div>
        <h2 style="margin:0 0 6px 0;font-size:1.25rem">Connect Mobile Device</h2>
        <p class="small muted" style="margin:0 0 14px 0">Connect your smartphone or tablet to the same Wi-Fi router or hotspot, then scan this QR code with your camera:</p>
        
        <div style="background:#ffffff;padding:14px;border-radius:12px;display:inline-block;margin:0 auto 14px auto;box-shadow:0 4px 14px rgba(0,0,0,0.15)">
          <img id="wifiQrImg" src="${net.qr_image}?t=${Date.now()}" alt="Wi-Fi QR Code" style="width:210px;height:210px;display:block;image-rendering:pixelated">
          <div id="wifiQrMissing" class="small" style="display:none;width:210px;color:#334155;padding:20px 6px">QR image not generated yet. Run <b>Show_WiFi_QR.bat</b> (needs <code>pip install qrcode[pil]</code>) or just open the link below on your phone.</div>
        </div>

        <div style="background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:10px 14px;margin-bottom:14px;text-align:left">
          <div class="row between tight">
            <span class="small muted">Live Access URL:</span>
            <span class="badge ok small">${net.is_lan ? "Wi-Fi LAN" : "Active Host"}</span>
          </div>
          <div style="font-family:var(--font-mono);font-size:13px;font-weight:600;color:var(--primary);margin-top:4px;word-break:break-all">${esc(net.url)}</div>
        </div>

        <div class="row tight" style="justify-content:center">
          <button class="btn primary sm" id="copyWifiUrl" style="padding:6px 14px">📋 Copy Link</button>
          <button class="btn sm light" id="closeQrModalBtn" style="padding:6px 14px">Close</button>
        </div>
      </div>
    </div>`;

    const existing = document.getElementById("qrModalBackdrop");
    if (existing) existing.remove();
    document.body.insertAdjacentHTML("beforeend", modalHtml);

    const close = () => {
      const el = document.getElementById("qrModalBackdrop");
      if (el) el.remove();
    };
    const qrImg = document.getElementById("wifiQrImg");
    qrImg.addEventListener("error", () => {
      qrImg.style.display = "none";
      document.getElementById("wifiQrMissing").style.display = "block";
    });
    document.getElementById("closeQrModal").onclick = close;
    document.getElementById("closeQrModalBtn").onclick = close;
    document.getElementById("qrModalBackdrop").onclick = (e) => {
      if (e.target.id === "qrModalBackdrop") close();
    };
    document.getElementById("copyWifiUrl").onclick = () => {
      navigator.clipboard.writeText(net.url).then(() => {
        const btn = document.getElementById("copyWifiUrl");
        btn.textContent = "✓ Copied!";
        setTimeout(() => { if (btn) btn.textContent = "📋 Copy Link"; }, 2000);
      });
    };
  };

  App.renderShell = renderShell;

  /* ----------------------------------------------------------------- router */

  let currentRenderToken = 0;

  App.render = async function () {
    const thisToken = ++currentRenderToken;
    const hash = (location.hash || "#/dashboard").replace(/^#\/?/, "") || "dashboard";
    const route = hash.split("/")[0];
    const u = App.auth.user || {};

    if (ADMIN_ROUTES.has(route) && !u.is_admin) { App.go("dashboard"); return; }
    const view = App.views[route];
    if (!view) { App.go(u.is_admin ? "admin" : "dashboard"); return; }

    App.$$(".nav a").forEach(a => a.classList.toggle("active",
      a.getAttribute("data-route") === route));
    App.$("#ptitle").textContent = App.t(view.title);
    App.$("#psub").textContent = App.t(view.subtitle) || view.subtitle || "";

    const el = App.$("#view");
    el.setAttribute("data-route", route);
    el.setAttribute("data-render-token", String(thisToken));

    const isActive = () => thisToken === currentRenderToken;

    el.innerHTML = App.loading();
    try {
      await view.render(el, isActive);
    } catch (e) {
      if (!isActive()) return;
      console.error(e);
      el.innerHTML = App.empty("⚠️", "Could not load this view", e.message);
      App.toast(e.message, "err");
    }
    if (!isActive()) return;
    // Views render as HTML strings, so the effects layer re-scans after each swap.
    if (App.fx) App.fx.refresh(el);
    window.scrollTo(0, 0);
  };

  /* ----------------------------------------------------------------- preload */

  App.preload = async function () {
    if (!App.auth.token) return;
    try {
      const [prof, gaps, path, enr, cat, fw] = await Promise.all([
        App.api.get("/api/me/profile"),
        App.api.get("/api/me/gaps"),
        App.api.get("/api/me/path"),
        App.api.get("/api/me/enrolments"),
        App.api.get("/api/catalogue"),
        App.api.get("/api/framework")
      ]);
      App.cache = {
        ...(App.cache || {}),
        prof, gaps, path, enr,
        catalogue: cat,
        enrolments: enr,
        framework: fw
      };
    } catch (e) {
      // Background non-blocking warmup failure is harmless
    }
  };

  /* ------------------------------------------------------------------- boot */

  async function boot() {
    if (!App.auth.token) { renderLogin(); return; }
    try {
      const me = await App.api.get("/api/me");
      App.auth.set(App.auth.token, me);
    } catch (e) {
      App.auth.clear(); renderLogin(); return;
    }
    renderShell();
    if (!location.hash || location.hash === "#/login") {
      location.hash = App.auth.user.is_admin ? "#/admin" : "#/dashboard";
    }
    // Trigger non-blocking pre-warm across all core learner datasets
    App.preload();
    App.render();
  }

  window.addEventListener("hashchange", () => {
    if (!App.auth.token) { renderLogin(); return; }
    if (!App.$(".app")) { renderShell(); }
    App.render();
  });

  App.auth.load();
  document.addEventListener("DOMContentLoaded", boot);
  if (document.readyState !== "loading") boot();

})(window.App);
