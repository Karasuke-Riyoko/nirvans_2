/* ============================================================================
   view-assistant.js — AI Learning Assistant View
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

  V.assistant = {
    title: "Learning Assistant",
    subtitle: "Grounded in your competency profile, gaps and the live catalogue",
    history: null,
    draft: "",
    async render(el, isActive) {
      const defaultPrompts = [
        "What should I learn next?",
        "Explain my biggest skill gap",
        "Check my promotion readiness",
        "Find Python data science courses"
      ];
      const promptsList = (App.cache && App.cache.prompts) || defaultPrompts;
      const firstName = esc(((App.auth && App.auth.user && App.auth.user.name) || "").split(" ")[0]);

      if (!V.assistant.history) {
        V.assistant.history = [
          {
            who: "ai",
            html: `<p><strong>Namaste ${firstName || "Officer"}.</strong>
              I can explain your skill gaps, recommend what to learn next, check your promotion
              readiness, or find a course on any topic. Everything I say is retrieved from your
              own profile and the catalogue — I do not invent course names.</p>`,
            sources: []
          }
        ];
      }

      el.innerHTML = `
        <div class="card chat">
          <div style="display:flex;justify-content:space-between;align-items:center;padding:4px 2px 8px;border-bottom:1px solid var(--line);margin-bottom:8px">
            <span class="small muted">Session active · Conversation preserved across tabs</span>
            <button class="btn sm light" id="clearChat" style="padding:2px 8px;font-size:11px">Clear chat</button>
          </div>
          <div class="chat-log" id="log"></div>
          <div class="row tight" id="prompt-chips-row" style="padding:8px 0">
            ${promptsList.map(p => `<span class="chip" data-p="${esc(p)}">${esc(p)}</span>`).join("")}
          </div>
          <div class="chat-in">
            <input type="text" id="msg" placeholder="Ask about your competencies, gaps or courses…" value="${esc(V.assistant.draft || "")}">
            <button class="btn primary" id="send">Send</button>
          </div>
        </div>`;

      // Refresh prompts in background if not cached
      if (!App.cache || !App.cache.prompts) {
        api.get("/api/assistant/prompts").then(data => {
          if (isActive && !isActive()) return;
          if (data && data.prompts) {
            App.cache = { ...(App.cache || {}), prompts: data.prompts };
            const chipRow = App.$("#prompt-chips-row");
            if (chipRow) {
              chipRow.innerHTML = data.prompts.map(p => `<span class="chip" data-p="${esc(p)}">${esc(p)}</span>`).join("");
              chipRow.querySelectorAll(".chip").forEach(c => {
                c.onclick = () => {
                  App.$("#msg").value = c.getAttribute("data-p");
                  App.$("#send").click();
                };
              });
            }
          }
        }).catch(() => {});
      }

      const log = App.$("#log");

      function renderMsg(item) {
        const d = document.createElement("div");
        d.className = "msg" + (item.who === "me" ? " me" : "");
        const engineLabel = item.engine && item.engine.includes("ollama") ? "⚡ Local Qwen 2.5 (RTX GPU · 100% Offline)" :
                            item.engine ? `⚡ ${item.engine}` : "";
        d.innerHTML = `<span class="av">${item.who === "me" ? "You" : "AI"}</span>
          <div class="bub">${item.html}${item.sources && item.sources.length ? `
            <div class="row tight" style="margin-top:8px">${item.sources.map(s =>
              `<span class="badge ${s.type === "course" ? "igot" : ""}">${esc(fmt.trunc(s.title, 34))}</span>`
            ).join("")}</div>` : ""}${engineLabel ? `
            <div style="margin-top:7px;display:flex;align-items:center;gap:6px">
              <span class="badge ok" style="font-size:10px;padding:2px 7px">${esc(engineLabel)}</span>
            </div>` : ""}</div>`;
        log.appendChild(d);
        return d;
      }

      // Replay all saved messages from session history
      V.assistant.history.forEach(renderMsg);
      log.scrollTop = log.scrollHeight;

      function add(who, html, sources, engine, text) {
        const item = { who, html, sources, engine, text };
        V.assistant.history.push(item);
        const d = renderMsg(item);
        log.scrollTop = log.scrollHeight;
        return d;
      }

      function streamAdd(who, rawText, sources, engine) {
        const item = { who, html: "", sources, engine, text: rawText };
        V.assistant.history.push(item);

        const d = document.createElement("div");
        d.className = "msg" + (who === "me" ? " me" : "");
        const engineLabel = engine && engine.includes("ollama") ? "⚡ Local Qwen 2.5 (RTX GPU · 100% Offline)" :
                            engine ? `⚡ ${engine}` : "";
        d.innerHTML = `<span class="av">${who === "me" ? "You" : "AI"}</span>
          <div class="bub"><div class="stream-content"></div>${sources && sources.length ? `
            <div class="row tight" style="margin-top:8px">${sources.map(s =>
              `<span class="badge ${s.type === "course" ? "igot" : ""}">${esc(fmt.trunc(s.title, 34))}</span>`
            ).join("")}</div>` : ""}${engineLabel ? `
            <div style="margin-top:7px;display:flex;align-items:center;gap:6px">
              <span class="badge ok" style="font-size:10px;padding:2px 7px">${esc(engineLabel)}</span>
            </div>` : ""}</div>`;
        log.appendChild(d);
        log.scrollTop = log.scrollHeight;

        const contentEl = d.querySelector(".stream-content");
        const words = rawText.split(" ");
        let wordIdx = 0;
        const step = Math.max(1, Math.min(4, Math.ceil(words.length / 40)));
        const delay = 16;

        function tick() {
          wordIdx += step;
          if (wordIdx >= words.length) {
            item.html = App.md(rawText);
            contentEl.innerHTML = item.html;
            log.scrollTop = log.scrollHeight;
          } else {
            contentEl.innerHTML = App.md(words.slice(0, wordIdx).join(" ") + " ▌");
            log.scrollTop = log.scrollHeight;
            setTimeout(tick, delay);
          }
        }
        tick();
        return d;
      }

      async function send(text) {
        text = (text || App.$("#msg").value).trim();
        if (!text) return;
        App.$("#msg").value = "";
        V.assistant.draft = "";

        // Build recent conversation turns for multi-turn context
        const recentHistory = (V.assistant.history || []).slice(-4).map(h => ({
          role: h.who === "me" ? "Officer" : "Assistant",
          content: h.text || (h.html || "").replace(/<[^>]+>/g, " ").trim()
        }));

        add("me", "<p>" + esc(text) + "</p>", [], null, text);
        
        // Add pending spinner (transient)
        const pending = document.createElement("div");
        pending.className = "msg";
        pending.innerHTML = '<span class="av">AI</span><div class="bub"><span class="spinner"></span></div>';
        log.appendChild(pending);
        log.scrollTop = log.scrollHeight;

        try {
          const res = await api.post("/api/assistant", { message: text, history: recentHistory });
          pending.remove();
          streamAdd("ai", res.reply, res.sources, res.engine);
        } catch (e) {
          pending.remove();
          add("ai", "<p>Sorry — " + esc(e.message) + "</p>");
        }
      }

      const input = App.$("#msg");
      input.oninput = () => { V.assistant.draft = input.value; };
      input.onkeydown = e => { if (e.key === "Enter") send(); };

      App.$("#send").onclick = () => send();
      App.$("#clearChat").onclick = () => {
        V.assistant.history = null;
        V.assistant.draft = "";
        V.assistant.render(el);
      };
      App.$$("[data-p]", el).forEach(c => c.onclick = () => send(c.getAttribute("data-p")));
    }
  };

})(window.App);
