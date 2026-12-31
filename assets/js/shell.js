// shani.dev/shell — the Shani Shell page.
// 1. "Make it yours": the page takes the accent you pick, as the shell does
//    (kept for the visit in sessionStorage, nothing sent anywhere).
// 2. The tour's clips loop on their own unless the reader asked for less
//    motion: then they wait, paused, for the play button.
// 3. Any framed picture opens at full size in a dialog: click, Enter or
//    Space on it; Esc, the close button or a click outside closes it.
(() => {
  "use strict";
  const page = document.body;
  const swatches = Array.from(document.querySelectorAll(".sh-swatches [data-accent]"));

  function pick(button, focus) {
    page.style.setProperty("--accent", button.dataset.accent);
    for (const b of swatches) {
      const on = b === button;
      b.setAttribute("aria-checked", on ? "true" : "false");
      b.tabIndex = on ? 0 : -1;
    }
    if (focus) button.focus();
    try { sessionStorage.setItem("sh-accent", button.getAttribute("aria-label")); } catch (e) { /* private mode */ }
  }

  if (swatches.length) {
    swatches.forEach((b, i) => {
      b.addEventListener("click", () => pick(b, false));
      // a radio group: the arrows move the pick, Tab leaves the group
      b.addEventListener("keydown", (ev) => {
        const step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[ev.key];
        if (!step) return;
        ev.preventDefault();
        pick(swatches[(i + step + swatches.length) % swatches.length], true);
      });
    });
    let kept = null;
    try { kept = sessionStorage.getItem("sh-accent"); } catch (e) { /* private mode */ }
    pick(swatches.find((b) => b.getAttribute("aria-label") === kept) || swatches[0], false);
  }

  const reduce = matchMedia("(prefers-reduced-motion: reduce)");
  function syncMotion() {
    for (const v of document.querySelectorAll(".sh-tour video")) {
      if (reduce.matches) { v.removeAttribute("autoplay"); v.pause(); }
    }
  }
  syncMotion();
  reduce.addEventListener("change", syncMotion);

  const zoom = document.getElementById("sh-zoom");
  if (zoom) {
    const big = zoom.querySelector("img");
    const cap = zoom.querySelector(".sh-zoom-cap");
    document.querySelectorAll(".sh-frame img, .sh-hero-shot img").forEach((img, i) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "sh-zoomable";
      // a short name, and the picture's own words as its description
      img.id ||= "sh-pic-" + i;
      b.setAttribute("aria-label", "Show at full size");
      b.setAttribute("aria-describedby", img.id);
      img.replaceWith(b);
      b.append(img);
      b.addEventListener("click", () => {
        big.src = img.currentSrc || img.src;
        big.alt = "";  // the caption above says what it shows
        cap.textContent = img.alt;
        zoom.showModal();
      });
    });
    // light dismiss where closedby="any" is not known yet: a click on the
    // backdrop lands on the dialog itself, outside its box
    if (!("closedBy" in HTMLDialogElement.prototype)) {
      zoom.addEventListener("click", (ev) => {
        if (ev.target !== zoom) return;
        const r = zoom.getBoundingClientRect();
        const inside = r.top <= ev.clientY && ev.clientY <= r.bottom && r.left <= ev.clientX && ev.clientX <= r.right;
        if (!inside) zoom.close();
      });
    }
    zoom.addEventListener("close", () => big.removeAttribute("src"));
  }
})();
