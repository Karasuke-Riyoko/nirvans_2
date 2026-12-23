/* ============================================================================
   fx.js — cursor, motion and micro-interactions.

   Everything here is progressive enhancement: strip this file out and the
   platform still works exactly the same, it just stops being fun. That matters
   for a government deployment, where the first question is what happens when
   something is disabled.

   All pointer effects gate on a fine pointer AND prefers-reduced-motion, so
   touch devices and motion-sensitive users get the same layout doing no extra
   work at all.
   ========================================================================== */

(function (App) {
  "use strict";

  var fine = false;
  var reduced = false;
  var layer = null;

  /* State classes live on <html>, alongside the effects layer — a class on <body>
     could not style a sibling of <body>. */
  function root() { return document.documentElement; }

  function detect() {
    if (!window.matchMedia) return;
    fine = window.matchMedia("(pointer: fine)").matches;
    reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  }

  /* ---------------------------------------------------------------- cursor */

  function initCursor() {
    if (!fine || reduced) return;

    // Deliberately no cursor replacement: the OS pointer stays visible and keeps
    // all of its affordances. This only adds a trailing halo, an offset label,
    // and the ambient light — decoration around the real cursor, not instead of it.
    var ring = document.createElement("div");
    ring.className = "cursor-ring";
    var tag = document.createElement("div");
    tag.className = "cursor-tag";
    var amb = document.createElement("div");
    amb.className = "pointer-ambience";

    // Mounted on <html>, not <body>. The router rewrites document.body.innerHTML
    // on every view change, which would silently delete these nodes — the exact
    // bug that left the page with no cursor at all.
    layer = document.createElement("div");
    layer.className = "fx-layer";
    layer.appendChild(amb);
    layer.appendChild(ring);
    layer.appendChild(tag);
    document.documentElement.appendChild(layer);

    var tx = -200, ty = -200;   // true pointer
    var rx = -200, ry = -200;   // ring, eased so it arrives a beat later
    var gx = -200, gy = -200;   // tag, eased a little faster than the ring

    (function frame() {
      rx += (tx - rx) * 0.16;
      ry += (ty - ry) * 0.16;
      gx += (tx - gx) * 0.30;
      gy += (ty - gy) * 0.30;
      ring.style.transform = "translate(" + rx.toFixed(1) + "px," + ry.toFixed(1) + "px) translate(-50%,-50%)";
      tag.style.left = gx.toFixed(1) + "px";
      tag.style.top = gy.toFixed(1) + "px";
      requestAnimationFrame(frame);
    })();

    var ambRaf = 0;
    document.addEventListener("mousemove", function (e) {
      tx = e.clientX; ty = e.clientY;
      if (!root().classList.contains("cur-on")) root().classList.add("cur-on");
      if (!ambRaf) {
        ambRaf = requestAnimationFrame(function () {
          document.documentElement.style.setProperty("--pointer-x", tx + "px");
          document.documentElement.style.setProperty("--pointer-y", ty + "px");
          ambRaf = 0;
        });
      }
    }, { passive: true });

    // Elements opt in declaratively: data-cursor-label shows a pill beside the
    // pointer, anything clickable widens the ring. No per-view wiring.
    document.addEventListener("mouseover", function (e) {
      var t = e.target;
      if (!(t instanceof Element)) return;

      var labelled = t.closest("[data-cursor-label]");
      if (labelled) {
        tag.textContent = labelled.getAttribute("data-cursor-label") || "";
        root().classList.add("cur-label");
        root().classList.remove("cur-hover");
        return;
      }
      root().classList.remove("cur-label");
      var hot = t.closest("a, button, .chip, .opt, .card.hover, .course, [role='button']");
      root().classList.toggle("cur-hover", !!hot);
    }, { passive: true });

    document.addEventListener("mousedown", function () { root().classList.add("cur-down"); });
    document.addEventListener("mouseup", function () { root().classList.remove("cur-down"); });
    document.addEventListener("mouseleave", function () { root().classList.remove("cur-on"); });
    document.addEventListener("mouseenter", function () { root().classList.add("cur-on"); });
  }

  /* -------------------------------------------------------------- magnetic */

  function bindMagnetic(el) {
    if (!fine || reduced || el.__mag) return;
    el.__mag = true;
    var x = 0, y = 0, cx = 0, cy = 0, raf = 0;

    function loop() {
      cx += (x - cx) * 0.18;
      cy += (y - cy) * 0.18;
      el.style.transform = "translate(" + cx.toFixed(2) + "px," + cy.toFixed(2) + "px)";
      if (Math.abs(x - cx) > 0.1 || Math.abs(y - cy) > 0.1) raf = requestAnimationFrame(loop);
      else raf = 0;
    }
    function kick() { if (!raf) raf = requestAnimationFrame(loop); }

    el.addEventListener("mousemove", function (e) {
      var r = el.getBoundingClientRect();
      var reach = Math.max(r.width, r.height) / 2 + 70;
      var dx = e.clientX - (r.left + r.width / 2);
      var dy = e.clientY - (r.top + r.height / 2);
      var d = Math.hypot(dx, dy);
      if (d > reach) { x = 0; y = 0; kick(); return; }
      var falloff = 1 - d / reach;
      x = (dx / reach) * 34 * falloff;
      y = (dy / reach) * 34 * falloff;
      kick();
    });
    el.addEventListener("mouseleave", function () { x = 0; y = 0; kick(); });
  }

  /* -------------------------------------------------------------- spotlight */

  function bindSpotlight(el) {
    if (!fine || reduced || el.__spot) return;
    el.__spot = true;
    el.addEventListener("mousemove", function (e) {
      var r = el.getBoundingClientRect();
      el.style.setProperty("--mx", ((e.clientX - r.left) / r.width * 100).toFixed(1) + "%");
      el.style.setProperty("--my", ((e.clientY - r.top) / r.height * 100).toFixed(1) + "%");
    });
  }

  /* ----------------------------------------------------------- reveal & bars */

  var observer = null;

  function ensureObserver() {
    if (observer || !("IntersectionObserver" in window)) return;
    observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("in");
        observer.unobserve(entry.target);
      });
    }, { rootMargin: "-40px 0px", threshold: 0.05 });
  }

  function bindReveal(el, index) {
    if (el.__rev) return;
    el.__rev = true;
    if (reduced || !observer) { el.classList.add("in"); return; }
    el.style.transitionDelay = Math.min(index * 45, 320) + "ms";
    observer.observe(el);
  }

  /** Bars render with an inline width; move it aside so the CSS transition runs. */
  function bindBar(el) {
    if (el.__bar) return;
    el.__bar = true;
    var target = el.style.width;
    if (!target) return;
    if (reduced) return;
    el.style.width = "0%";
    requestAnimationFrame(function () {
      requestAnimationFrame(function () { el.style.width = target; });
    });
  }

  /** Count a number up once, easing out, so figures land instead of appearing. */
  function bindCount(el) {
    if (el.__count) return;
    el.__count = true;
    var target = parseFloat(el.getAttribute("data-count"));
    if (isNaN(target)) return;
    var decimals = parseInt(el.getAttribute("data-decimals") || "0", 10);
    var suffix = el.getAttribute("data-suffix") || "";
    if (reduced) { el.textContent = target.toFixed(decimals) + suffix; return; }

    var start = 0;
    var duration = 1100;
    function tick(now) {
      if (!start) start = now;
      var t = Math.min(1, (now - start) / duration);
      var eased = t === 1 ? 1 : 1 - Math.pow(2, -10 * t);
      var value = target * eased;
      el.textContent =
        (decimals ? value.toFixed(decimals) : Math.round(value).toLocaleString("en-IN")) + suffix;
      if (t < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }

  /* ---------------------------------------------------------------- public */

  /** Re-scan after every view render. Elements are marked so this is idempotent. */
  function refresh(root) {
    root = root || document;
    ensureObserver();
    if (layer && !layer.isConnected) document.documentElement.appendChild(layer);
    var i = 0;
    Array.prototype.forEach.call(root.querySelectorAll(".card, .course"), function (el) {
      if (el.classList.contains("card")) el.classList.add("spot");
      bindSpotlight(el);
      bindReveal(el, i++);
    });
    Array.prototype.forEach.call(root.querySelectorAll("[data-magnetic]"), bindMagnetic);
    Array.prototype.forEach.call(root.querySelectorAll(".bar > i"), bindBar);
    Array.prototype.forEach.call(root.querySelectorAll("[data-count]"), bindCount);
    Array.prototype.forEach.call(root.querySelectorAll(".reveal"), function (el) {
      bindReveal(el, i++);
    });
  }

  App.fx = { refresh: refresh, get fine() { return fine; }, get reduced() { return reduced; } };

  detect();
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initCursor);
  } else {
    initCursor();
  }
})(window.App = window.App || {});
