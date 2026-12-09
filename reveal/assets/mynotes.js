/* MET995 "My notes": a student's own text boxes on the slides.
   Switch on with the ✎ button (top right) or the N key, then click a slide to add a box.
   Notes are kept in this browser only (localStorage), one entry per deck, keyed by slide title
   so that they survive slides being added or reordered. Nothing is sent anywhere. */
(function () {
  const deck = (location.pathname.split("/").pop() || "index.html").replace(/\.html$/, "");
  const KEY = "met995-notes:" + deck;
  const SKIP = "a, button, input, select, textarea, canvas, iframe, video, [class*='struct-3d'], .igv-embed, summary, label, .gw-embed, .widget, .widget-repl, .widget-anim, .repl-bar, .mynote";
  let store = {};
  try { store = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { store = {}; }
  let saveFailed = false;
  const save = () => {
    for (const k of Object.keys(store)) if (!store[k].length) delete store[k];
    try { localStorage.setItem(KEY, JSON.stringify(store)); saveFailed = false; } catch (e) { saveFailed = true; }
    refreshBar();
  };

  // slide key = its title; a repeated title gets " (2)", " (3)" in deck order
  const keys = new Map(), titles = new Map();
  function indexSlides() {
    const seen = {};
    Reveal.getSlides().forEach((s, i) => {
      const h = s.querySelector("h1, h2, h3");
      let t = "";
      if (h) { const c = h.cloneNode(true); c.querySelectorAll(".timer, .mynote").forEach((n) => n.remove()); t = c.textContent.replace(/\s+/g, " ").trim(); }
      if (!t) t = "Slide " + (i + 1);
      seen[t] = (seen[t] || 0) + 1;
      const k = seen[t] > 1 ? `${t} (${seen[t]})` : t;
      keys.set(s, k); titles.set(k, i + 1);
    });
  }

  let on = false, wasEditing = false, bar, hint;
  const scale = () => Reveal.getScale() || 1;
  const uid = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 6);

  function draw(slide, note, focus) {
    const el = document.createElement("div");
    el.className = "mynote"; el.dataset.id = note.id;
    el.style.left = note.x + "px"; el.style.top = note.y + "px"; if (note.w) el.style.width = note.w + "px";
    el.innerHTML = `<div class="mynote-bar"><span class="mynote-grip" title="Drag to move">⠿ my note</span><button type="button" title="Delete this note" aria-label="Delete this note">×</button></div><div class="mynote-text" contenteditable="true" spellcheck="true"></div>`;
    const text = el.querySelector(".mynote-text"), grip = el.querySelector(".mynote-grip");
    text.innerText = note.text || "";
    const list = () => (store[keys.get(slide)] ||= []);
    const commit = () => {
      note.text = text.innerText.replace(/\n+$/, "");
      const l = list(); if (!l.includes(note)) l.push(note);
      save();
    };
    const remove = () => { const l = list(), i = l.indexOf(note); if (i >= 0) l.splice(i, 1); el.remove(); save(); };
    text.addEventListener("input", commit);
    text.addEventListener("blur", () => { if (!text.innerText.trim()) remove(); });
    text.addEventListener("paste", (e) => { e.preventDefault(); document.execCommand("insertText", false, (e.clipboardData || window.clipboardData).getData("text/plain")); });
    // keep Reveal's shortcuts (arrows, space, s, f, …) out of the way while typing
    for (const t of ["keydown", "keyup", "keypress"]) text.addEventListener(t, (e) => { if (e.key === "Escape") text.blur(); e.stopPropagation(); });
    el.querySelector("button").addEventListener("click", (e) => { e.stopPropagation(); remove(); });
    grip.addEventListener("pointerdown", (e) => {
      e.preventDefault(); grip.setPointerCapture(e.pointerId);
      const sx = e.clientX, sy = e.clientY, x0 = note.x, y0 = note.y;
      const move = (m) => { note.x = Math.round(x0 + (m.clientX - sx) / scale()); note.y = Math.round(y0 + (m.clientY - sy) / scale()); el.style.left = note.x + "px"; el.style.top = note.y + "px"; };
      const up = () => { grip.removeEventListener("pointermove", move); grip.removeEventListener("pointerup", up); grip.removeEventListener("pointercancel", up); if (text.innerText.trim()) commit(); };
      grip.addEventListener("pointermove", move); grip.addEventListener("pointerup", up); grip.addEventListener("pointercancel", up);
    });
    new ResizeObserver(() => { const w = Math.round(el.offsetWidth); if (w && note.w !== w && el.style.width) { note.w = w; if (note.text) save(); } }).observe(el);
    el.addEventListener("pointerup", () => { if (el.style.width) { note.w = Math.round(el.offsetWidth); if (note.text) save(); } });
    slide.appendChild(el);
    if (focus) text.focus();
    return el;
  }

  function render(slide) {
    if (!slide) return;
    slide.querySelectorAll(":scope > .mynote").forEach((n) => n.remove());
    (store[keys.get(slide)] || []).forEach((n) => draw(slide, n));
  }

  function onClick(e) {
    if (!on || e.button !== 0 || e.altKey || e.metaKey || e.ctrlKey) return;
    const slide = Reveal.getCurrentSlide();
    if (!slide || e.target.closest(SKIP) || e.target.closest(".mynotes-bar, .controls, .deck-footer, .slide-number")) return;
    if (wasEditing) return; // the first click outside a note only finishes it
    if (String(window.getSelection())) return;
    const r = slide.getBoundingClientRect(), s = scale();
    const x = Math.round((e.clientX - r.left) / s), y = Math.round((e.clientY - r.top) / s) - 30;
    if (x < 0 || x > Reveal.getConfig().width || y < -30 || y > Reveal.getConfig().height) return;
    draw(slide, { id: uid(), x: Math.min(x, Reveal.getConfig().width - 260), y: Math.max(0, y), w: 0, text: "" }, true);
  }

  function download() {
    const order = Object.keys(store).filter((k) => store[k].length).sort((a, b) => (titles.get(a) || 1e9) - (titles.get(b) || 1e9));
    const title = document.title, lines = [`# My notes: ${title}`, ""];
    for (const k of order) {
      lines.push(titles.has(k) ? `## ${titles.get(k)}. ${k}` : `## ${k} (slide no longer in the deck)`, "");
      [...store[k]].sort((a, b) => a.y - b.y || a.x - b.x).forEach((n) => lines.push(...n.text.split("\n").map((l, i) => (i ? "  " : "- ") + l), ""));
    }
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([lines.join("\n")], { type: "text/markdown" }));
    a.download = `${deck}_my_notes.md`; document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 2000);
  }

  function refreshBar() {
    if (!bar) return;
    const slide = Reveal.getCurrentSlide(), here = (store[keys.get(slide)] || []).length, total = Object.values(store).reduce((n, l) => n + l.length, 0);
    bar.classList.toggle("on", on);
    bar.querySelector('[data-a="toggle"]').setAttribute("aria-pressed", on);
    bar.querySelector('[data-a="toggle"]').textContent = on ? "✎ Notes: on" : total ? `✎ Notes (${total})` : "✎ Notes";
    bar.querySelector('[data-a="clear"]').disabled = !here;
    bar.querySelector('[data-a="save"]').disabled = !total;
    const all = bar.querySelector('[data-a="clear-all"]');
    all.hidden = !Reveal.isFirstSlide(); all.disabled = !total;
    hint.textContent = saveFailed ? "Could not save: this browser is blocking storage" : "Click the slide to add a note · saved in this browser only";
    hint.classList.toggle("warn", saveFailed);
  }

  function toggle(v) {
    on = v ?? !on;
    document.documentElement.classList.toggle("mynotes-on", on);
    if (!on) document.activeElement?.blur?.();
    refreshBar();
  }

  function init() {
    indexSlides();
    bar = document.createElement("div");
    bar.className = "mynotes-bar";
    bar.innerHTML = `<button type="button" data-a="toggle" title="Add your own notes to the slides (N)">✎ Notes</button>
      <span class="mynotes-tools"><button type="button" data-a="clear" title="Remove your notes from this slide">Clear slide</button>
      <button type="button" data-a="clear-all" title="Remove all your notes from this deck" hidden>Clear all</button>
      <button type="button" data-a="save" title="Download all your notes for this deck as a text file">Download</button>
      <span class="mynotes-hint"></span></span>`;
    hint = bar.querySelector(".mynotes-hint");
    document.querySelector(".reveal").appendChild(bar);
    bar.addEventListener("click", (e) => {
      const a = e.target.closest("button")?.dataset.a; if (!a) return;
      const slide = Reveal.getCurrentSlide();
      if (a === "toggle") toggle();
      if (a === "clear") { delete store[keys.get(slide)]; save(); render(slide); }
      if (a === "clear-all" && confirm("Remove ALL your notes from every slide of this deck? This cannot be undone.")) { store = {}; save(); Reveal.getSlides().forEach(render); }
      if (a === "save") download();
    });
    document.querySelector(".reveal").addEventListener("pointerdown", () => { wasEditing = !!document.activeElement?.classList.contains("mynote-text"); }, true);
    document.querySelector(".reveal").addEventListener("click", onClick);
    Reveal.addKeyBinding({ keyCode: 78, key: "N", description: "My notes: add text to the slides" }, () => toggle());
    Reveal.on("slidechanged", (e) => { render(e.currentSlide); refreshBar(); });
    Reveal.getSlides().forEach(render);
    refreshBar();
  }
  if (!window.Reveal) return;
  if (Reveal.isReady && Reveal.isReady()) init(); else Reveal.on("ready", init);
})();
