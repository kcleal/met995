/* MET995 GW views: embeds the course copy of GW (reveal/gw/) and switches between the
 * prepared views in bundle/views.json.
 *
 * In a slide:  <div class="gw-embed" data-set="short"></div>
 *              <div class="gw-embed" data-views="kras,smad4" data-view="kras"></div>
 *              <div class="gw-embed" data-set="short" data-addtracks="repeats"></div>
 * data-addtracks puts a "+ track" button in the bar for each named track of views.json, so a
 * student can switch an annotation track on for themselves.
 * The viewer starts when its slide is shown and is destroyed when the slide is left, so a
 * deck holds at most one GW (~13 MB of WebAssembly, plus memory) at a time.
 * Files come from the course site; once fetched with "Fetch bundle" (index.html) the
 * service worker (sw.js) serves them from the browser cache.
 */
import { createViewer } from "../gw/embed.js";

const ROOT = new URL("../", import.meta.url);
let viewsJson;
export function loadViews() {
  viewsJson ||= fetch(new URL("bundle/views.json", ROOT)).then((r) => {
    if (!r.ok) throw new Error("bundle/views.json: HTTP " + r.status);
    return r.json();
  });
  return viewsJson;
}
const abs = (path) => new URL(path, ROOT).href;

/** Apply a view to a ready viewer: files, tracks, panes, then the view's commands. */
export async function applyView(viewer, config, id) {
  const view = config.views[id];
  if (!view) throw new Error("Unknown GW view: " + id);
  let state = (await viewer.snapshot())?.shared || {};
  for (let i = (state.alignments || []).length - 1; i >= 0; i--) await viewer.command("rm bam" + i);
  for (let i = (state.regions || []).length - 1; i >= 1; i--) await viewer.command("rm " + i);
  for (const command of config.reset || []) await viewer.command(command);
  // Tracks persist between views; open the ones this view needs that are not open yet
  state = (await viewer.snapshot())?.shared || {};
  for (const key of view.tracks || []) {
    const track = config.tracks[key];
    if (!(state.tracks || []).includes(track.name)) await viewer.loadTrack(abs(track.file), { name: track.name });
  }
  for (const [file, name] of view.bams || []) await viewer.load(abs(file), { name });
  const [first, ...others] = view.regions;
  await viewer.navigate(first);
  for (const region of others) await viewer.command("add " + region);
  for (const command of view.commands || []) await viewer.command(command);
}

/** Drag the grip under the viewer to change its height; arrow keys and double-click also work. */
export function makeResizable(el, grip, frame) {
  if (!grip) return;
  const scale = () => (window.Reveal?.getScale?.() || 1);
  // On a slide, a viewer made taller than the slide turns the slide into a scrolling box (with a
  // visible scrollbar, since the wheel over GW itself zooms the reads).
  const sec = window.Reveal ? el.closest("section") : null;
  const fit = () => { if (sec) { sec.classList.toggle("gw-scroll", sec.scrollHeight > (Reveal.getConfig().height || 720) + 2); if (!sec.classList.contains("gw-scroll")) sec.scrollTop = 0; } };
  const setHeight = (h) => { el.style.height = Math.max(240, Math.round(h)) + "px"; el.style.flex = "none"; fit(); };
  grip.addEventListener("pointerdown", (e) => {
    e.preventDefault();
    const startY = e.clientY, startH = el.getBoundingClientRect().height / scale();
    grip.setPointerCapture(e.pointerId);
    // The viewer is an iframe: without this it would swallow the pointer as soon as it is crossed
    frame.style.pointerEvents = "none";
    // The viewer may grow past the window: holding the grip at the bottom edge keeps growing it and
    // scrolls the page (or the slide) along; at the top edge it shrinks again.
    let lastY = startY, extra = 0, raf = null;
    const apply = () => setHeight(startH + (lastY - startY + extra) / scale());
    const edge = () => {
      const top = sec ? sec.scrollTop : window.scrollY;
      const step = lastY > window.innerHeight - 28 ? 16 : lastY < 28 && top > 0 ? -16 : 0;
      if (step) { extra += step; apply(); if (sec) sec.scrollTop += step / scale(); else window.scrollBy(0, step); }
      raf = requestAnimationFrame(edge);
    };
    raf = requestAnimationFrame(edge);
    const move = (m) => { lastY = m.clientY; apply(); };
    const up = () => { if (raf) cancelAnimationFrame(raf); frame.style.pointerEvents = ""; grip.removeEventListener("pointermove", move); grip.removeEventListener("pointerup", up); grip.removeEventListener("pointercancel", up); };
    grip.addEventListener("pointermove", move); grip.addEventListener("pointerup", up); grip.addEventListener("pointercancel", up);
  });
  grip.addEventListener("keydown", (e) => {
    if (e.key !== "ArrowUp" && e.key !== "ArrowDown") return;
    e.preventDefault(); e.stopPropagation();
    setHeight(el.getBoundingClientRect().height / scale() + (e.key === "ArrowDown" ? 40 : -40));
  });
  grip.addEventListener("dblclick", () => { el.style.height = ""; el.style.flex = ""; fit(); });
}

/** Mount a GW with a row of view buttons inside el. Returns {destroy, show(id)}. */
export async function mountGw(el, { views, initial, onNote, addTracks } = {}) {
  const config = await loadViews();
  const ids = views || config.sets[el.dataset.set] || Object.keys(config.views);
  el.classList.add("gw-mounted");
  el.innerHTML = `<div class="gw-bar"></div><div class="gw-frame"><div class="gw-status">Starting GW…</div></div><div class="gw-grip" role="separator" aria-orientation="horizontal" aria-label="Drag to resize the viewer" tabindex="0" title="Drag to resize (double-click to reset)"></div><div class="gw-note"></div>`;
  const bar = el.querySelector(".gw-bar"), frame = el.querySelector(".gw-frame"), status = el.querySelector(".gw-status"), note = el.querySelector(".gw-note");
  const buttons = ids.map((id) => {
    const b = document.createElement("button");
    b.type = "button"; b.textContent = config.views[id].label; b.dataset.view = id;
    bar.append(b);
    return b;
  });
  // Optional annotation tracks the student can add: loaded once, then kept across views
  const trackButtons = (addTracks || []).filter((key) => config.tracks[key]).map((key) => {
    const b = document.createElement("button");
    b.type = "button"; b.className = "gw-track"; b.dataset.track = key; b.textContent = "+ " + config.tracks[key].name;
    b.title = "Add the " + config.tracks[key].name + " track";
    bar.append(b);
    return b;
  });
  const open = document.createElement("a");
  open.className = "gw-open"; open.target = "_blank"; open.textContent = "Open full screen ↗";
  bar.append(open);

  // Light slides (the footer button in a deck) show GW in its IGV theme; dark slides keep the view set's own theme
  const gwTheme = () => (document.documentElement.dataset.theme === "light" ? "igv" : config.theme || "dark");
  const viewer = createViewer(frame, { params: { genome: config.genome, theme: gwTheme() } });
  const onTheme = () => { viewer.command("theme " + gwTheme()).catch(() => {}); };
  window.addEventListener("met995-theme", onTheme);
  makeResizable(el, el.querySelector(".gw-grip"), frame);
  let current, busy = Promise.resolve(), destroyed = false;
  async function show(id) {
    current = id;
    buttons.forEach((b) => b.classList.toggle("active", b.dataset.view === id));
    open.href = new URL(`genome-explorer.html?view=${id}`, ROOT).href;
    note.textContent = config.views[id].note || "";
    onNote?.(config.views[id]);
    status.textContent = "Loading " + config.views[id].label + "…"; status.hidden = false;
    busy = busy.then(async () => {
      if (destroyed || current !== id) return;
      try { await viewer.ready; await applyView(viewer, config, id); if (current === id) status.hidden = true; }
      catch (error) { if (!destroyed) { status.textContent = error.message; status.hidden = false; } }
    });
    return busy;
  }
  async function addTrack(key) {
    const track = config.tracks[key];
    busy = busy.then(async () => {
      if (destroyed) return;
      try {
        await viewer.ready;
        const state = (await viewer.snapshot())?.shared || {};
        if (!(state.tracks || []).includes(track.name)) await viewer.loadTrack(abs(track.file), { name: track.name });
      } catch (error) { if (!destroyed) { status.textContent = error.message; status.hidden = false; } }
    });
    return busy;
  }
  // A track button shows as on while its track is open (a view may also open it)
  const syncTracks = async () => {
    if (!trackButtons.length || destroyed) return;
    const state = (await viewer.snapshot().catch(() => null))?.shared || {};
    trackButtons.forEach((b) => { const on = (state.tracks || []).includes(config.tracks[b.dataset.track].name); b.classList.toggle("active", on); b.textContent = (on ? "✓ " : "+ ") + config.tracks[b.dataset.track].name; });
  };
  bar.addEventListener("click", (e) => {
    const b = e.target.closest("button"); if (!b) return;
    if (b.dataset.view) show(b.dataset.view).then(syncTracks);
    else if (b.dataset.track) addTrack(b.dataset.track).then(syncTracks);
  });
  // Keys typed in the bar must not turn the slide
  bar.addEventListener("keydown", (e) => e.stopPropagation());
  viewer.ready.catch((error) => { status.textContent = error.message; });
  show(initial && ids.includes(initial) ? initial : ids[0]).then(syncTracks);
  return {
    show,
    async destroy() { destroyed = true; window.removeEventListener("met995-theme", onTheme); await viewer.destroy(); el.innerHTML = ""; el.classList.remove("gw-mounted"); },
  };
}

// ---------- reveal.js integration ----------
function revealIntegration() {
  const live = new Map(); // element -> mounted viewer
  function enter(slide) {
    slide?.querySelectorAll(".gw-embed").forEach((el) => {
      if (live.has(el)) return;
      const ids = el.dataset.views ? el.dataset.views.split(",").map((s) => s.trim()) : undefined;
      const addTracks = el.dataset.addtracks ? el.dataset.addtracks.split(",").map((s) => s.trim()) : undefined;
      live.set(el, mountGw(el, { views: ids, initial: el.dataset.view, addTracks }).catch((error) => {
        el.innerHTML = `<div class="gw-status">GW could not start: ${error.message}</div>`;
      }));
    });
  }
  function leave(slide) {
    slide?.querySelectorAll(".gw-embed").forEach((el) => {
      const mounted = live.get(el);
      live.delete(el);
      mounted?.then((m) => m?.destroy());
    });
  }
  const start = () => enter(Reveal.getCurrentSlide());
  if (Reveal.isReady()) start(); else Reveal.on("ready", start);
  Reveal.on("slidechanged", (e) => { leave(e.previousSlide); enter(e.currentSlide); });
}
if (window.Reveal) revealIntegration();

// ---------- service worker: serves the cached teaching bundle ----------
if ("serviceWorker" in navigator && location.protocol !== "file:") {
  navigator.serviceWorker.register(new URL("sw.js", ROOT), { scope: ROOT.pathname }).catch(() => {});
}
