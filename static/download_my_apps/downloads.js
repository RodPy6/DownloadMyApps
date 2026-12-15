/* Download my apps: turns the OS lists into tabs and opens the visitor's own system first.
   Without this file the lists simply show one under the other. */
(function () {
  "use strict";
  var store = document.querySelector("[data-dma]");
  if (!store) return;

  // the browser warning: "Got it" hides it for good in this browser
  var KEY = "dma-warn-dismissed", warnBox = store.querySelector("[data-dma-warn]");
  if (warnBox) {
    var gone = false;
    try { gone = localStorage.getItem(KEY) === "1"; } catch (e) {}
    if (gone) warnBox.hidden = true;
    var ok = warnBox.querySelector("[data-dma-warn-ok]");
    if (ok) ok.addEventListener("click", function () {
      try { localStorage.setItem(KEY, "1"); } catch (e) {}
      var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
      if (reduce) { warnBox.hidden = true; return; }
      warnBox.classList.add("is-leaving");
      setTimeout(function () { warnBox.hidden = true; }, 300);
    });
  }
  var bar = store.querySelector("[data-dma-tabs]");
  var tabs = [].slice.call(bar.querySelectorAll(".dma-tab"));
  var panels = [].slice.call(store.querySelectorAll(".dma-panel"));

  function myOS() {
    var p = ((navigator.userAgentData && navigator.userAgentData.platform) || navigator.platform || "") + " " + navigator.userAgent;
    if (/Android/i.test(p)) return "Android";
    if (/iPhone|iPad|iPod/i.test(p) || (/Mac/i.test(p) && navigator.maxTouchPoints > 1)) return "iOS";   // an iPad says "Mac" but has a touch screen
    if (/Mac/i.test(p)) return "MacOS";
    if (/Win/i.test(p)) return "Windows";
    if (/Linux|X11|CrOS/i.test(p)) return "Linux";
    return "";
  }

  function pick(i, focus) {
    tabs.forEach(function (t, j) {
      var on = i === j;
      t.setAttribute("aria-selected", on ? "true" : "false");
      t.tabIndex = on ? 0 : -1;
      panels[j].hidden = !on;
    });
    bar.style.setProperty("--at", i);
    if (focus) tabs[i].focus();
    try { sessionStorage.setItem("dma-os", tabs[i].dataset.os); } catch (e) {}
  }

  bar.style.setProperty("--n", tabs.length);
  bar.hidden = false;
  store.classList.add("is-tabbed");

  var mine = myOS(), start = -1, saved = "";
  try { saved = sessionStorage.getItem("dma-os") || ""; } catch (e) {}
  tabs.forEach(function (t, i) {
    if (t.dataset.os === mine) t.querySelector(".dma-tab__you").hidden = false;
  });
  [saved, mine].some(function (os) {
    tabs.some(function (t, i) { if (os && t.dataset.os === os && +t.dataset.count > 0) { start = i; return true; } });
    return start >= 0;
  });
  if (start < 0) tabs.some(function (t, i) { if (+t.dataset.count > 0) { start = i; return true; } });
  pick(Math.max(start, 0));

  tabs.forEach(function (t, i) {
    t.addEventListener("click", function () { pick(i); });
    t.addEventListener("keydown", function (e) {
      var k = e.key, n = tabs.length;
      if (k === "ArrowRight" || k === "ArrowLeft" || k === "Home" || k === "End") {
        e.preventDefault();
        pick(k === "Home" ? 0 : k === "End" ? n - 1 : (i + (k === "ArrowRight" ? 1 : -1) + n) % n, true);
      }
    });
  });

  // the glow on a card follows the pointer; "Download" plays the arrow-into-tray once
  store.addEventListener("pointermove", function (e) {
    var c = e.target.closest && e.target.closest(".dma-card");
    if (!c) return;
    var r = c.getBoundingClientRect();
    c.style.setProperty("--mx", (e.clientX - r.left) + "px");
    c.style.setProperty("--my", (e.clientY - r.top) + "px");
  });
  store.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-dma-get]");
    if (!b) return;
    b.classList.remove("is-getting"); void b.offsetWidth; b.classList.add("is-getting");
    setTimeout(function () { b.classList.remove("is-getting"); }, 1300);
  });
})();
