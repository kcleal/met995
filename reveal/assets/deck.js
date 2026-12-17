/* MET995 deck runtime: reveal init, IGV embeds, charts, widgets, practical timers. */
(function () {
  "use strict";

  // ---------- light / dark slides: the button beside the home link; the choice is kept in this browser ----------
  document.querySelector(".deck-theme")?.addEventListener("click", (ev) => {
    const light = document.documentElement.dataset.theme !== "light";
    if (light) document.documentElement.dataset.theme = "light"; else delete document.documentElement.dataset.theme;
    try { localStorage.setItem("met995-theme", light ? "light" : "dark"); } catch (e) {}
    window.dispatchEvent(new CustomEvent("met995-theme", { detail: light ? "light" : "dark" }));
    ev.currentTarget.blur();
  });

  // ---------- 1000 Genomes high-coverage CEU trio (GRCh38, public, CORS-enabled S3) ----------
  const S3 = "https://1000genomes.s3.amazonaws.com/1000G_2504_high_coverage/";
  const SAMPLES = {
    NA12878: { path: "data/ERR3239334/NA12878.final.cram", role: "daughter", blind: "Sample A" },
    NA12891: { path: "additional_698_related/data/ERR3989341/NA12891.final.cram", role: "father", blind: "Sample B" },
    NA12892: { path: "additional_698_related/data/ERR3989342/NA12892.final.cram", role: "mother", blind: "Sample C" },
  };

  function igvConfig(locus, ids, blind, trackHeight) {
    const tracks = ids.map((id) => {
      const s = SAMPLES[id];
      return {
        name: blind ? s.blind : `${id} (${s.role})`,
        type: "alignment", format: "cram",
        url: S3 + s.path, indexURL: S3 + s.path + ".crai",
        height: trackHeight, displayMode: "SQUISHED",
      };
    });
    return { genome: "hg38", locus, tracks, showCenterGuide: true };
  }
  window.MET995 = { igvConfig, SAMPLES };

  // Opened from disk (file://), browsers block GW's module scripts, data and WebAssembly.
  window.MET995_FILE_NOTICE = function (where) {
    var page = location.pathname.split("/").pop() + location.search + location.hash;
    return '<div class="gw-file-notice"><b>GW needs this site to be served, not opened as a file.</b> ' +
      'Run <code>python3 lectures_kez/src/serve.py</code> and open ' +
      '<a href="http://localhost:8765/' + page + '">http://localhost:8765/' + page + '</a>, ' +
      'or use the course website.' + (where ? ' ' + where : '') + '</div>';
  };

  function initIgv(slide) {
    slide.querySelectorAll(".igv-embed:not([data-ready])").forEach((el) => {
      el.dataset.ready = "1";
      const ids = (el.dataset.samples || "NA12878").split(",").map((s) => s.trim());
      const h = Number(el.dataset.trackHeight || (ids.length > 1 ? 110 : 260));
      el.innerHTML = '<div class="igv-loading">Loading reads from the 1000 Genomes Project…</div>';
      igv.createBrowser(el, igvConfig(el.dataset.locus, ids, el.dataset.blind === "true", h))
        .then(() => el.querySelector(".igv-loading")?.remove())
        .catch((e) => { el.innerHTML = `<div class="igv-loading">IGV could not load (${e}). Use the full-screen link instead.</div>`; });
    });
  }

  // ---------- practical timers ----------
  function initTimers(slide) {
    slide.querySelectorAll(".timer:not([data-ready])").forEach((el) => {
      el.dataset.ready = "1";
      let total = Number(el.dataset.min || 25) * 60, left = total, handle = null;
      const fmt = (s) => `${String(Math.floor(s / 60)).padStart(2, "0")}:${String(s % 60).padStart(2, "0")}`;
      const draw = () => { el.textContent = (handle ? "⏸ " : "▶ ") + fmt(left); };
      draw();
      el.title = "Click to start/pause, double-click to reset";
      el.addEventListener("click", (ev) => {
        ev.stopPropagation();
        if (handle) { clearInterval(handle); handle = null; el.classList.remove("running"); draw(); return; }
        el.classList.add("running");
        handle = setInterval(() => {
          left = Math.max(0, left - 1); draw();
          if (!left) { clearInterval(handle); handle = null; el.classList.remove("running"); el.classList.add("done"); el.textContent = "Time!"; }
        }, 1000);
        draw();
      });
      el.addEventListener("dblclick", (ev) => { ev.stopPropagation(); clearInterval(handle); handle = null; left = total; el.className = "timer"; draw(); });
    });
  }

  // ---------- sequence widget: reverse complement + translation ----------
  const CODE = (() => {
    const b = "TCAG", aa = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG";
    const m = {}; let i = 0;
    for (const x of b) for (const y of b) for (const z of b) m[x + y + z] = aa[i++];
    return m;
  })();
  const comp = { A: "T", T: "A", G: "C", C: "G", N: "N" };
  const clean = (s) => s.toUpperCase().replace(/U/g, "T").replace(/[^ACGTN]/g, "");
  const revcomp = (s) => s.split("").reverse().map((c) => comp[c] || "N").join("");
  const translate = (s, f) => { let p = ""; for (let i = f; i + 3 <= s.length; i += 3) p += CODE[s.slice(i, i + 3)] || "X"; return p; };

  function initSeqWidget(el) {
    const start = el.dataset.seq || "GAATTCAATAAACT";
    el.innerHTML = `
      <div class="row"><label>Your sequence (5'→3')</label><input type="text" value="${start}"></div>
      <div class="cols"><div>
        <div class="lbl">Complement (3'→5')</div><div class="out" data-o="c"></div>
        <div class="lbl" style="margin-top:.4em">Reverse complement (5'→3')</div><div class="out" data-o="rc"></div>
        <div class="lbl" style="margin-top:.4em">Length · GC content</div><div class="out" data-o="gc"></div>
      </div><div>
        <div class="lbl">Translation, frame +1</div><div class="out" data-o="f0"></div>
        <div class="lbl" style="margin-top:.4em">Frame +2</div><div class="out" data-o="f1"></div>
        <div class="lbl" style="margin-top:.4em">Frame +3</div><div class="out" data-o="f2"></div>
      </div></div>`;
    const input = el.querySelector("input");
    const o = (k) => el.querySelector(`[data-o="${k}"]`);
    const update = () => {
      const s = clean(input.value);
      o("c").textContent = s.split("").map((c) => comp[c] || "N").join("");
      o("rc").textContent = revcomp(s);
      const gc = s.length ? ((s.match(/[GC]/g) || []).length / s.length * 100).toFixed(1) : "0";
      o("gc").textContent = `${s.length} bp · ${gc}% GC`;
      [0, 1, 2].forEach((f) => (o("f" + f).textContent = translate(s, f) || "—"));
    };
    input.addEventListener("input", update);
    input.addEventListener("keydown", (e) => e.stopPropagation());
    update();
  }

  function initCodonTable(el) {
    const b = "TCAG";
    let h = '<table class="codons"><tr><th></th>' + [...b].map((x) => `<th>${x}</th>`).join("") + "</tr>";
    for (const x of b) {
      h += `<tr><th>${x}</th>`;
      for (const y of b) {
        h += "<td>" + [...b].map((z) => {
          const c = x + y + z, a = CODE[c];
          const cls = a === "*" ? "stop" : c === "ATG" ? "start" : "";
          return `<span class="${cls}">${c} ${a === "*" ? "Stop" : a}</span>`;
        }).join("<br>") + "</td>";
      }
      h += "</tr>";
    }
    el.innerHTML = h + "</table>";
    el.querySelectorAll("span.stop,span.start").forEach((s) => { s.style.fontWeight = 700; s.style.color = s.classList.contains("stop") ? "#f0a08b" : "#8fd3cf"; });
  }

  // ---------- Hardy-Weinberg widget ----------
  function initHwe(el) {
    el.innerHTML = `
      <div class="row"><label>Frequency of allele <b>a</b> (q) = <span data-o="q"></span> &nbsp;·&nbsp; allele A (p) = <span data-o="p"></span></label>
      <input type="range" min="0" max="1" step="0.005" value="${el.dataset.q || 0.2}"></div>
      <div class="bars"><div class="bar" data-b="AA"><span></span></div><div class="bar het" data-b="Aa"><span></span></div><div class="bar alt" data-b="aa"><span></span></div></div>
      <div class="bar-labels"><div>AA · p²</div><div>Aa · 2pq</div><div>aa · q²</div></div>
      <div class="row" style="margin-top:.6em"><label>Disease incidence: 1 in</label>
      <input type="number" value="2500" min="1" style="width:9em;display:inline-block"> → q ≈ <span data-o="q2" class="mono"></span>, carriers (2pq) ≈ <b data-o="carrier"></b></div>`;
    const r = el.querySelector("input[type=range]"), n = el.querySelector("input[type=number]");
    const set = (k, v) => (el.querySelector(`[data-o="${k}"]`).textContent = v);
    const draw = () => {
      const q = Number(r.value), p = 1 - q, f = { AA: p * p, Aa: 2 * p * q, aa: q * q };
      set("q", q.toFixed(3)); set("p", p.toFixed(3));
      for (const k in f) { const b = el.querySelector(`[data-b="${k}"]`); b.style.height = Math.max(2, f[k] * 100) + "%"; b.querySelector("span").textContent = (f[k] * 100).toFixed(1) + "%"; }
    };
    const calc = () => { const q = Math.sqrt(1 / Math.max(1, Number(n.value))); const c = 2 * q * (1 - q); set("q2", q.toFixed(4)); set("carrier", c > 0 ? `1 in ${Math.round(1 / c)}` : "—"); };
    r.addEventListener("input", draw); n.addEventListener("input", calc);
    [r, n].forEach((x) => x.addEventListener("keydown", (e) => e.stopPropagation()));
    draw(); calc();
  }

  // ---------- SAM FLAG widget: twelve bits you can flip, the number they add up to, and what each means ----------
  function initFlag(el) {
    const BITS = [[1, "read is paired"], [2, "properly paired"], [4, "read unmapped"], [8, "mate unmapped"], [16, "read is reverse strand"], [32, "mate is reverse strand"],
      [64, "read 1 of the pair"], [128, "read 2 of the pair"], [256, "secondary alignment"], [512, "failed QC"], [1024, "PCR / optical duplicate"], [2048, "supplementary (split)"]];
    const high = [...BITS].reverse();
    el.innerHTML = `<div class="bitrow" role="group" aria-label="The twelve bits of the FLAG, largest on the left">${high.map(([v, t]) =>
        `<button type="button" class="bit" data-v="${v}" title="${t}" aria-pressed="false"><b>0</b><span>${v}</span></button>`).join("")}</div>
      <p class="bithint">Click a box to flip it between 0 and 1. Each box is worth double the one to its right; the FLAG is the sum of the boxes showing 1.</p>
      <div class="row"><label>FLAG <input type="number" min="0" max="4095" value="${el.dataset.flag || 99}"></label> <span class="mono" data-o="sum"></span></div>
      <div class="bits">${BITS.map(([v, t]) => `<label><input type="checkbox" value="${v}"><code>${v}</code> ${t}</label>`).join("")}</div>`;
    const n = el.querySelector("input[type=number]"), boxes = [...el.querySelectorAll("input[type=checkbox]")], bits = [...el.querySelectorAll(".bit")];
    let value = 0;
    const draw = (v, keepInput) => {
      value = Math.max(0, Math.min(4095, v | 0));
      if (!keepInput) n.value = value;
      boxes.forEach((b) => { b.checked = (value & Number(b.value)) !== 0; b.parentElement.classList.toggle("on", b.checked); });
      bits.forEach((b) => { const on = (value & Number(b.dataset.v)) !== 0; b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); b.firstChild.textContent = on ? "1" : "0"; });
      const on = high.filter(([x]) => value & x).map(([x]) => x);
      el.querySelector('[data-o="sum"]').textContent = on.length ? "= " + on.join(" + ") : "= no bits set";
    };
    n.addEventListener("input", () => draw(Number(n.value) || 0, true));
    n.addEventListener("keydown", (e) => e.stopPropagation());
    boxes.forEach((b) => b.addEventListener("change", () => draw(value ^ Number(b.value))));
    bits.forEach((b) => b.addEventListener("click", () => draw(value ^ Number(b.dataset.v))));
    draw(Number(n.value));
  }

  // ---------- CIGAR widget: decode a CIGAR, count the bases of each kind, then see it drawn ----------
  function initCigar(el) {
    const LIST = (el.dataset.cigars || "151M,30S121M,60M2I89M,70M3D81M,10S50M1I40M2D50M,42=1X31=2I20=1X54=").split(",").map((c) => c.trim());
    const Q = [["clip", "Soft-clipped bases"], ["ins", "Inserted bases"], ["del", "Deleted bases"], ["mis", "Mismatches (X)"], ["read", "Length of the read"], ["ref", "Reference bases covered"]];
    el.innerHTML = `<div class="row cg-top"><span class="lbl">CIGAR</span><input type="text" class="cg-in" spellcheck="false" aria-label="CIGAR string">
        <button type="button" data-a="next">Next one</button></div>
      <div class="cg-q">${Q.map(([k, t]) => `<label>${t}<input type="number" min="0" data-k="${k}" inputmode="numeric"></label>`).join("")}</div>
      <div class="row cg-act"><button type="button" data-a="check">Check</button><button type="button" data-a="show">Show the answer</button><span class="cg-msg" aria-live="polite"></span></div>
      <div class="cg-pic"></div>`;
    const input = el.querySelector(".cg-in"), msg = el.querySelector(".cg-msg"), pic = el.querySelector(".cg-pic");
    const fields = Object.fromEntries([...el.querySelectorAll(".cg-q input")].map((i) => [i.dataset.k, i]));
    let idx = 0, ops = [], answer = {};
    const parse = (text) => {
      const t = text.trim().toUpperCase();
      if (!/^(\d+[MIDNSHP=X])+$/.test(t)) return null;
      return [...t.matchAll(/(\d+)([MIDNSHP=X])/g)].map((m) => [Number(m[1]), m[2]]);
    };
    const sum = (set) => ops.filter(([, o]) => set.includes(o)).reduce((a, [n]) => a + n, 0);
    const COL = { M: "#2a8c8c", "=": "#2a8c8c", X: "#e76f51", S: "#6f7f8a", I: "#b3a4e6", D: "#e9a23b", N: "#e9a23b", H: "#3a4650", P: "#3a4650" };
    const draw = () => {
      // widths: proportional to length, but short operations stay wide enough to see
      const shown = ops.filter(([, o]) => o !== "P" && o !== "H");
      const total = shown.reduce((a, [n, o]) => a + (o === "I" ? 0 : n), 0) || 1;
      let w = shown.map(([n, o]) => (o === "I" ? 0 : Math.max(26, (n / total) * 640)));
      const scale = 640 / w.reduce((a, b) => a + b, 0); w = w.map((x) => x * scale);
      let x = 20, read = "", ref = "", labels = "";
      shown.forEach(([n, o], i) => {
        const mid = x + w[i] / 2;
        if (o === "I") {
          read += `<path d="M${x - 9},44 L${x + 9},44 L${x},62 z" fill="${COL.I}"/>`;
          labels += `<text x="${x}" y="36" text-anchor="middle" fill="${COL.I}">${n}I</text>`;
          return;
        }
        if (o === "S") read += `<rect x="${x}" y="64" width="${w[i]}" height="18" rx="3" fill="none" stroke="${COL.S}" stroke-width="2" stroke-dasharray="5 4"/>`;
        else if (o === "D" || o === "N") { read += `<line x1="${x}" y1="73" x2="${x + w[i]}" y2="73" stroke="${COL[o]}" stroke-width="3"/>`; ref += `<rect x="${x}" y="104" width="${w[i]}" height="12" fill="#9aa8b2"/>`; }
        else { read += `<rect x="${x}" y="64" width="${w[i]}" height="18" rx="3" fill="${COL[o]}"/>`; ref += `<rect x="${x}" y="104" width="${w[i]}" height="12" fill="#9aa8b2"/>`; }
        labels += `<text x="${mid}" y="${o === "S" || o === "D" || o === "N" ? 58 : 77}" text-anchor="middle" fill="${o === "S" ? "#9aa8b2" : o === "D" || o === "N" ? COL[o] : "#fff"}">${n}${o}</text>`;
        x += w[i];
      });
      pic.innerHTML = `<svg viewBox="0 0 680 158" role="img" aria-label="The read drawn against the reference"><g font-family="var(--mono)" font-size="14" font-weight="600">${read}${ref}${labels}</g>
        <g font-size="12.5" fill="#9aa8b2"><text x="20" y="18">read</text><text x="20" y="132">reference</text>
        <text x="20" y="152">dashed = clipped · line = bases missing from the read · ▼ = extra bases in the read</text></g></svg>`;
    };
    const set = (text) => {
      const p = parse(text);
      Object.values(fields).forEach((f) => { f.value = ""; f.classList.remove("ok", "bad"); f.disabled = false; f.placeholder = ""; });
      pic.innerHTML = ""; msg.textContent = "";
      if (!p) { ops = []; msg.textContent = "Not a CIGAR: write a number then a letter, e.g. 30S121M"; return; }
      ops = p;
      const hasM = ops.some(([, o]) => o === "M");
      answer = { clip: sum("S"), ins: sum("I"), del: sum("D"), mis: hasM ? null : sum("X"), read: sum("MIS=X"), ref: sum("MDN=X") };
      if (hasM) { fields.mis.disabled = true; fields.mis.placeholder = "M hides them"; }
    };
    const check = (reveal) => {
      if (!ops.length) return;
      let right = 0, asked = 0;
      for (const [k, f] of Object.entries(fields)) {
        if (answer[k] === null) continue;
        asked++;
        if (reveal) f.value = answer[k];
        const ok = f.value !== "" && Number(f.value) === answer[k];
        f.classList.toggle("ok", ok); f.classList.toggle("bad", !ok && f.value !== "");
        if (ok) right++;
      }
      msg.textContent = reveal ? "" : right === asked ? "All correct." : `${right} of ${asked} correct. Fix the red ones, or look at the picture.`;
      draw();
    };
    el.querySelector('[data-a="next"]').addEventListener("click", () => { idx = (idx + 1) % LIST.length; input.value = LIST[idx]; set(input.value); });
    el.querySelector('[data-a="check"]').addEventListener("click", () => check(false));
    el.querySelector('[data-a="show"]').addEventListener("click", () => check(true));
    input.addEventListener("input", () => set(input.value));
    el.querySelectorAll("input").forEach((i) => i.addEventListener("keydown", (e) => { e.stopPropagation(); if (e.key === "Enter") check(false); }));
    input.value = LIST[0]; set(LIST[0]);
  }

  // ---------- depth widget: binomial read sampling at a heterozygous site ----------
  function binom(n, k, p) { let c = 1; for (let i = 0; i < k; i++) c = (c * (n - i)) / (i + 1); return c * Math.pow(p, k) * Math.pow(1 - p, n - k); }
  function initDepth(el) {
    el.innerHTML = `
      <div class="row"><label>Read depth at a heterozygous site: <span data-o="d"></span>×</label><input type="range" min="2" max="60" value="${el.dataset.depth || 10}"></div>
      <div class="row"><label>Caller needs at least <span data-o="m"></span> ALT reads</label><input type="range" min="1" max="10" value="3" data-k="min"></div>
      <div class="chart short"><canvas></canvas></div>
      <div class="row">Chance of <b>missing</b> this het (fewer than the minimum ALT reads): <b data-o="miss" style="color:var(--coral)"></b></div>`;
    const [rd, rm] = el.querySelectorAll("input");
    const ctx = el.querySelector("canvas");
    const chart = new Chart(ctx, {
      type: "bar",
      data: { labels: [], datasets: [{ data: [], backgroundColor: [] }] },
      options: { animation: false, maintainAspectRatio: false, plugins: { legend: { display: false }, tooltip: { enabled: true } },
        scales: { x: { title: { display: true, text: "Number of reads carrying the ALT allele" } }, y: { title: { display: true, text: "Probability" } } } },
    });
    const draw = () => {
      const n = Number(rd.value), m = Number(rm.value);
      el.querySelector('[data-o="d"]').textContent = n; el.querySelector('[data-o="m"]').textContent = m;
      const ks = [...Array(n + 1).keys()], ps = ks.map((k) => binom(n, k, 0.5));
      chart.data.labels = ks; chart.data.datasets[0].data = ps;
      chart.data.datasets[0].backgroundColor = ks.map((k) => (k < m ? "#e76f51" : "#2a8c8c"));
      chart.update();
      const miss = ps.slice(0, m).reduce((a, b) => a + b, 0);
      el.querySelector('[data-o="miss"]').textContent = miss < 0.0001 ? "< 0.01%" : (miss * 100).toFixed(2) + "%";
    };
    [rd, rm].forEach((x) => { x.addEventListener("input", draw); x.addEventListener("keydown", (e) => e.stopPropagation()); });
    draw();
  }

  // ---------- charts ----------
  const C = { teal: "#2a8c8c", coral: "#e76f51", gold: "#e9a23b", plum: "#6d5ba8", navy: "#8fb0bf", grey: "#9aa5ad", soft: "#bfe6e3" };
  Chart.defaults.font.family = "Inter, system-ui, sans-serif";
  Chart.defaults.font.size = 15;
  Chart.defaults.color = "#c5d0d6";
  Chart.defaults.borderColor = "rgba(255, 255, 255, 0.12)";

  const CHARTS = {
    // NHGRI "Cost per Genome" (rounded, approximate) vs a Moore's-law halving every two years.
    cost() {
      const pts = [[2001, 95e6], [2002, 70e6], [2003, 40e6], [2004, 20e6], [2005, 14e6], [2006, 10e6], [2007, 7e6], [2008, 340e3], [2009, 70e3], [2010, 30e3], [2011, 10e3], [2012, 7e3], [2013, 5e3], [2014, 4e3], [2015, 1.4e3], [2016, 1.2e3], [2017, 1.1e3], [2018, 1e3], [2019, 950], [2020, 690], [2021, 560], [2022, 525]];
      const moore = pts.map(([y]) => ({ x: y, y: 95e6 / Math.pow(2, (y - 2001) / 2) }));
      return {
        type: "line",
        data: { datasets: [
          { label: "Cost per human genome (NHGRI, approx.)", data: pts.map(([x, y]) => ({ x, y })), borderColor: C.teal, backgroundColor: C.teal, borderWidth: 4, pointRadius: 3, tension: 0.15 },
          { label: "Moore's law (halves every 2 years)", data: moore, borderColor: C.grey, borderDash: [8, 6], borderWidth: 3, pointRadius: 0 },
          { label: "Headline claims 2022–24 ($100–200)", data: [{ x: 2023, y: 200 }, { x: 2024, y: 100 }], borderColor: C.coral, backgroundColor: C.coral, pointRadius: 8, showLine: false },
        ] },
        options: { maintainAspectRatio: false, plugins: { legend: { position: "bottom" } },
          scales: { x: { type: "linear", min: 2001, max: 2025, ticks: { stepSize: 2, callback: (v) => String(v) } },
            y: { type: "logarithmic", min: 50, max: 2e8, title: { display: true, text: "US$ (log scale)" },
              ticks: { callback: (v) => ([100, 1e3, 1e4, 1e5, 1e6, 1e7, 1e8].includes(v) ? "$" + Intl.NumberFormat("en", { notation: "compact" }).format(v) : "") } } } },
      };
    },
    genomesize() {
      const d = [["E. coli", 0.0046, C.grey], ["Baker's yeast", 0.012, C.grey], ["Fruit fly", 0.14, C.grey], ["Pufferfish (Takifugu)", 0.39, C.grey], ["Chicken", 1.1, C.grey], ["Human", 3.1, C.coral], ["Onion", 16, C.teal], ["Bread wheat", 16, C.teal], ["Axolotl", 32, C.plum], ["Australian lungfish", 43, C.plum], ["Paris japonica (plant)", 149, C.teal], ["Tmesipteris oblanceolata (fern)", 160, C.teal]];
      return {
        type: "bar",
        data: { labels: d.map((x) => x[0]), datasets: [{ data: d.map((x) => x[1]), backgroundColor: d.map((x) => x[2]), borderRadius: 4 }] },
        options: { indexAxis: "y", maintainAspectRatio: false, plugins: { legend: { display: false }, tooltip: { callbacks: { label: (c) => c.raw + " Gb (haploid)" } } },
          scales: { x: { type: "logarithmic", title: { display: true, text: "Haploid genome size, billions of bases (log scale)" }, ticks: { callback: (v) => ([0.01, 0.1, 1, 10, 100].includes(v) ? v : "") } } } },
      };
    },
    composition() {
      const d = [["LINEs (e.g. L1)", 20, C.plum], ["SINEs (e.g. Alu)", 13, "#9b8ad0"], ["LTR retrotransposons", 8, "#c2b7e6"], ["DNA transposons", 3, "#ddd6f2"], ["Protein-coding exons", 1.5, C.coral], ["Everything else: introns, UTRs, regulatory, ncRNA, satellites, unique intergenic", 54.5, C.soft]];
      return {
        type: "doughnut",
        data: { labels: d.map((x) => x[0]), datasets: [{ data: d.map((x) => x[1]), backgroundColor: d.map((x) => x[2]), borderWidth: 2 }] },
        options: { maintainAspectRatio: false, cutout: "55%", plugins: { legend: { position: "right", labels: { boxWidth: 18, font: { size: 14 } } }, tooltip: { callbacks: { label: (c) => ` ~${c.raw}%` } } } },
      };
    },
    phred() {
      const q = [0, 10, 20, 30, 40, 50];
      return {
        type: "bar",
        data: { labels: q.map((x) => "Q" + x), datasets: [{ label: "Accuracy %", data: q.map((x) => 100 * (1 - Math.pow(10, -x / 10))), backgroundColor: q.map((x) => (x >= 30 ? C.teal : x >= 20 ? C.gold : C.coral)), borderRadius: 6 }] },
        options: { maintainAspectRatio: false, plugins: { legend: { display: false }, tooltip: { callbacks: { label: (c) => `1 error in ${Math.round(Math.pow(10, q[c.dataIndex] / 10))} bases` } } },
          scales: { y: { min: 0, max: 100, title: { display: true, text: "Base-call accuracy (%)" } } } },
      };
    },
    // Effect size vs allele frequency (after Manolio et al. 2009 / McCarthy et al. 2008)
    effectfreq() {
      const pts = (arr, col, lab) => ({ label: lab, data: arr.map(([x, y]) => ({ x, y })), backgroundColor: col, pointRadius: 9 });
      return {
        type: "scatter",
        data: { datasets: [
          pts([[0.00005, 40], [0.0002, 25], [0.0004, 60], [0.001, 15]], C.coral, "Rare, high-penetrance (Mendelian: CFTR, BRCA1, HBB)"),
          pts([[0.003, 3], [0.008, 2.2], [0.02, 4]], C.gold, "Low-frequency, intermediate effect (CHEK2 1100delC)"),
          pts([[0.1, 1.15], [0.25, 1.08], [0.4, 1.05], [0.15, 1.3], [0.3, 1.12]], C.teal, "Common, small effect (GWAS hits)"),
          pts([[0.14, 3.5]], C.plum, "Common, large effect — rare (APOE ε4)"),
        ] },
        options: { maintainAspectRatio: false, plugins: { legend: { position: "bottom", labels: { font: { size: 13 } } } },
          scales: { x: { type: "logarithmic", min: 0.00002, max: 0.6, title: { display: true, text: "Allele frequency (log)" }, ticks: { callback: (v) => ([0.0001, 0.001, 0.01, 0.1].includes(v) ? v : "") } },
            y: { type: "logarithmic", min: 1, max: 100, title: { display: true, text: "Effect size (odds ratio, log)" }, ticks: { callback: (v) => ([1, 2, 5, 10, 50].includes(v) ? v : "") } } } },
      };
    },
    qualbyposition() {
      const xs = [...Array(150).keys()].map((i) => i + 1);
      const mean = xs.map((i) => 36 - (i > 100 ? (i - 100) * 0.12 : 0) - (i < 5 ? 3 : 0));
      const low = mean.map((m, i) => m - 4 - (i > 110 ? (i - 110) * 0.25 : 0));
      return {
        type: "line",
        data: { labels: xs, datasets: [
          { label: "Mean quality", data: mean, borderColor: C.teal, borderWidth: 3, pointRadius: 0 },
          { label: "Lower decile", data: low, borderColor: C.coral, borderWidth: 2, pointRadius: 0, borderDash: [6, 4] },
        ] },
        options: { maintainAspectRatio: false, plugins: { legend: { position: "bottom" } },
          scales: { x: { title: { display: true, text: "Position in read (bp)" }, ticks: { maxTicksLimit: 10 } }, y: { min: 0, max: 42, title: { display: true, text: "Phred quality" } } } },
      };
    },
  };

  function initCharts(slide) {
    slide.querySelectorAll(".chart[data-chart]:not([data-ready])").forEach((el) => {
      el.dataset.ready = "1";
      const canvas = el.querySelector("canvas") || el.appendChild(document.createElement("canvas"));
      new Chart(canvas, CHARTS[el.dataset.chart]());
    });
  }

  // ---------- DNA replication animation widget ----------
  const replControllers = new Map(); // element -> { play, pause }
  function initReplWidget(el) {
    const NS = "http://www.w3.org/2000/svg";
    const mk = (tag, attrs = {}) => {
      const node = document.createElementNS(NS, tag);
      for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, v);
      return node;
    };
    const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
    const prog = (t, a, b) => clamp((t - a) / (b - a));

    el.innerHTML = `
      <svg viewBox="0 0 1200 255" role="img" aria-label="Animated DNA replication fork showing helicase unzipping, RNA primer binding, continuous leading strand synthesis and Okazaki fragments on the lagging strand"></svg>
      <div class="repl-bar">
        <button type="button" data-a="play" class="active">⏸ Pause</button>
        <button type="button" data-step="0.05">1 · Unzip</button>
        <button type="button" data-step="0.25">2 · Primers</button>
        <button type="button" data-step="0.62">3 · Leading &amp; lagging</button>
        <button type="button" data-step="0.95">4 · Seal nicks</button>
        <input type="range" min="0" max="1000" value="0" aria-label="Animation timeline">
        <div class="repl-caption"></div>
      </div>`;

    const svg = el.querySelector("svg");
    const playBtn = el.querySelector('[data-a="play"]');
    const stepBtns = [...el.querySelectorAll("[data-step]")];
    const slider = el.querySelector("input[type=range]");
    const cap = el.querySelector(".repl-caption");
    slider.addEventListener("keydown", (e) => e.stopPropagation());

    // Static end labels & legend
    const rungsG = mk("g");
    const rungs = [];
    for (let x = 90; x <= 1110; x += 22) {
      const line = mk("line", { x1: x, y1: 119, x2: x, y2: 137, stroke: "#4d5f6b", "stroke-width": 2, "stroke-linecap": "round" });
      rungsG.appendChild(line);
      rungs.push({ x, line });
    }
    svg.appendChild(rungsG);

    const topTmpl = mk("path", { fill: "none", stroke: "#a9bcc7", "stroke-width": 5, "stroke-linecap": "round" });
    const botTmpl = mk("path", { fill: "none", stroke: "#a9bcc7", "stroke-width": 5, "stroke-linecap": "round" });
    svg.append(topTmpl, botTmpl);

    // Polarity labels
    const txt = (x, y, s, fill = "#9aa8b2", anchor = "middle", size = 14, weight = 600) => {
      const t = mk("text", { x, y, fill, "text-anchor": anchor, "font-size": size, "font-weight": weight });
      t.textContent = s; return t;
    };
    svg.append(
      txt(52, 67, "3′", "#9aa8b2", "end"), txt(52, 199, "5′", "#9aa8b2", "end"),
      txt(1152, 121, "5′", "#9aa8b2", "start"), txt(1152, 145, "3′", "#9aa8b2", "start"),
      txt(78, 36, "Leading strand (5′→3′, continuous)", "#5cc4be", "start", 15, 700),
      txt(78, 238, "Lagging strand (5′→3′, backwards in Okazaki fragments)", "#f0c478", "start", 15, 700),
    );

    // Leading strand elements
    const leadPrimer = mk("line", { x1: 78, y1: 82, x2: 78, y2: 82, stroke: "#e76f51", "stroke-width": 5, "stroke-linecap": "round" });
    const leadDna = mk("line", { x1: 114, y1: 82, x2: 114, y2: 82, stroke: "#5cc4be", "stroke-width": 5, "stroke-linecap": "round" });
    const leadArrow = mk("polygon", { fill: "#5cc4be", opacity: 0 });
    svg.append(leadPrimer, leadDna, leadArrow);

    // Lagging strand: 3 Okazaki fragments (each starts strictly after the fork has passed f.start)
    const FRAGS = [
      { start: 310, end: 78,  p0: 0.22, p1: 0.27, d0: 0.27, d1: 0.43, rm0: 0.65, rm1: 0.71, nick: null },
      { start: 545, end: 310, p0: 0.49, p1: 0.54, d0: 0.54, d1: 0.70, rm0: 0.88, rm1: 0.93, nick: { x: 310, t0: 0.70, t1: 0.77 } },
      { start: 780, end: 545, p0: 0.76, p1: 0.81, d0: 0.81, d1: 0.93, rm0: 1.1,  rm1: 1.2,  nick: { x: 545, t0: 0.93, t1: 0.99 } },
    ];
    const fragEls = FRAGS.map((f) => {
      const dna = mk("line", { x1: f.start - 34, y1: 174, x2: f.start - 34, y2: 174, stroke: "#e9a23b", "stroke-width": 5, "stroke-linecap": "round" });
      const primer = mk("line", { x1: f.start, y1: 174, x2: f.start, y2: 174, stroke: "#e76f51", "stroke-width": 5, "stroke-linecap": "round" });
      const patch = mk("line", { x1: f.start, y1: 174, x2: f.start, y2: 174, stroke: "#e9a23b", "stroke-width": 5, "stroke-linecap": "round", opacity: 0 });
      const arrow = mk("polygon", { fill: "#e9a23b", opacity: 0 });
      const glow = f.nick ? mk("circle", { cx: f.nick.x, cy: 174, r: 9, fill: "#8fd3cf", opacity: 0 }) : null;
      svg.append(dna, primer, patch, arrow);
      if (glow) svg.appendChild(glow);
      return { f, dna, primer, patch, arrow, glow };
    });

    // Enzyme badges: helicase, Pol ε, Pol δ, primase, ligase
    const badge = (label, rx, ry, fill, ink = "#fff") => {
      const g = mk("g");
      g.append(mk("ellipse", { cx: 0, cy: 0, rx, ry, fill, opacity: 0.94 }), txt(0, 4, label, ink, "middle", 12, 700));
      svg.appendChild(g);
      return g;
    };
    const helicase = badge("helicase", 36, 22, "#b3a4e6", "#12191f");
    const polE = badge("Pol ε", 28, 16, "#2a8c8c");
    const polD = badge("Pol δ", 28, 16, "#b97b14");
    const primase = badge("primase", 33, 15, "#e76f51");
    const ligase = badge("ligase", 28, 15, "#5cc4be", "#12191f");
    const place = (g, x, y, op = 1) => { g.setAttribute("transform", `translate(${x.toFixed(1)},${y.toFixed(1)})`); g.setAttribute("opacity", op.toFixed(2)); };

    const STAGES = [
      [0.00, "<b>1 · Unzipping:</b> helicase breaks base pairs and moves the replication fork rightward."],
      [0.06, "<b>2 · Primer binding:</b> primase lays short coral RNA primers — DNA polymerases cannot start from scratch."],
      [0.27, "<b>3 · Leading &amp; lagging synthesis (5′→3′):</b> Pol ε follows the fork continuously; Pol δ builds Okazaki fragments backwards."],
      [0.69, "<b>4 · Maturation &amp; ligation:</b> older RNA primers are replaced with DNA and ligase seals the nicks."],
    ];

    let t = 0, playing = false, raf = null, lastTs = null;
    const DURATION = 22000;

    function render(u) {
      t = clamp(u);
      slider.value = Math.round(t * 1000);
      const fx = 210 + 770 * prog(t, 0, 0.90);
      topTmpl.setAttribute("d", `M70,62 L${(fx - 70).toFixed(1)},62 C${(fx - 10).toFixed(1)},62 ${(fx - 5).toFixed(1)},116 ${(fx + 45).toFixed(1)},116 L1135,116`);
      botTmpl.setAttribute("d", `M70,194 L${(fx - 70).toFixed(1)},194 C${(fx - 10).toFixed(1)},194 ${(fx - 5).toFixed(1)},140 ${(fx + 45).toFixed(1)},140 L1135,140`);
      for (const r of rungs) r.line.setAttribute("opacity", clamp((r.x - (fx - 5)) / 35).toFixed(2));
      place(helicase, fx + 12, 128, 1);

      // Leading strand
      const lp = prog(t, 0.06, 0.12);
      leadPrimer.setAttribute("x2", (78 + 36 * lp).toFixed(1));
      leadPrimer.setAttribute("opacity", lp > 0 ? 1 : 0);
      const ldEnd = Math.max(114, Math.min(fx - 88, 880));
      const ldOn = t >= 0.12 && ldEnd > 116;
      leadDna.setAttribute("x2", (ldOn ? ldEnd : 114).toFixed(1));
      leadDna.setAttribute("opacity", ldOn ? 1 : 0);
      if (ldOn) {
        leadArrow.setAttribute("points", `${ldEnd + 11},82 ${ldEnd - 2},75 ${ldEnd - 2},89`);
        leadArrow.setAttribute("opacity", 1);
        place(polE, ldEnd + 6, 82, 1);
      } else {
        leadArrow.setAttribute("opacity", 0);
        place(polE, 114, 82, 0);
      }

      // Lagging strand Okazaki fragments
      let polDx = 0, polDop = 0, primX = 0, primY = 152, primOp = 0, ligX = 0, ligOp = 0;
      if (t >= 0.06 && t <= 0.13) { primX = 96; primY = 104; primOp = 1; }
      for (const { f, dna, primer, patch, arrow, glow } of fragEls) {
        const pp = prog(t, f.p0, f.p1);
        const dp = prog(t, f.d0, f.d1);
        const rm = prog(t, f.rm0, f.rm1);
        const pEnd = f.start - 34 * pp;
        primer.setAttribute("x2", pEnd.toFixed(1));
        primer.setAttribute("opacity", pp > 0 ? (1 - rm).toFixed(2) : 0);
        if (rm > 0) {
          patch.setAttribute("x2", (f.start - 34 * rm).toFixed(1));
          patch.setAttribute("opacity", 1);
        } else patch.setAttribute("opacity", 0);

        const dStart = f.start - 34;
        const dEnd = dStart - (dStart - f.end) * dp;
        dna.setAttribute("x2", dEnd.toFixed(1));
        dna.setAttribute("opacity", dp > 0 ? 1 : 0);
        if (dp > 0 && dp < 1) {
          arrow.setAttribute("points", `${dEnd - 11},174 ${dEnd + 2},167 ${dEnd + 2},181`);
          arrow.setAttribute("opacity", 1);
          polDx = dEnd - 6; polDop = 1;
        } else {
          arrow.setAttribute("opacity", 0);
        }
        if (pp > 0 && pp < 1) { primX = pEnd; primY = 152; primOp = 1; }
        if (f.nick && glow) {
          const np = prog(t, f.nick.t0, f.nick.t1);
          const pulse = np > 0 && np < 1 ? Math.sin(np * Math.PI) : 0;
          glow.setAttribute("opacity", (pulse * 0.85).toFixed(2));
          glow.setAttribute("r", (6 + pulse * 8).toFixed(1));
          if (pulse > 0.05) { ligX = f.nick.x; ligOp = pulse; }
        }
      }
      place(polD, polDx, 174, polDop);
      place(primase, primX, primY, primOp);
      place(ligase, ligX, 148, ligOp);

      let msg = STAGES[0][1];
      for (const [at, s] of STAGES) if (t >= at) msg = s;
      cap.innerHTML = msg;
    }

    function tick(ts) {
      if (!playing) return;
      if (lastTs !== null) t = (t + (ts - lastTs) / DURATION) % 1;
      lastTs = ts;
      render(t);
      raf = requestAnimationFrame(tick);
    }
    const play = () => { if (playing) return; playing = true; lastTs = null; playBtn.textContent = "⏸ Pause"; playBtn.classList.add("active"); raf = requestAnimationFrame(tick); };
    const pause = () => { playing = false; if (raf) cancelAnimationFrame(raf); raf = null; playBtn.textContent = "▶ Play"; playBtn.classList.remove("active"); };

    playBtn.addEventListener("click", () => (playing ? pause() : play()));
    stepBtns.forEach((b) => b.addEventListener("click", () => { pause(); render(Number(b.dataset.step)); }));
    slider.addEventListener("input", () => { pause(); render(Number(slider.value) / 1000); });
    replControllers.set(el, { play, pause });
    render(0);
    play();
  }

  // ---------- escape-room locks: type the answer, the lock opens; kept in this browser ----------
  // <span class="lock" data-key="1f3a…"></span> where data-key is lockKey(answer); see slides_md/README.md
  function lockNorm(v) { return String(v).toUpperCase().replace(/[^A-Z0-9]/g, ""); }
  function lockKey(v) { let h = 0x811c9dc5; for (const c of lockNorm(v)) { h ^= c.charCodeAt(0); h = Math.imul(h, 0x01000193) >>> 0; } return h.toString(16); }
  window.MET995.lockKey = lockKey;
  const LOCK_SVG = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><rect x="5" y="11" width="14" height="10" rx="2" fill="currentColor"/><path class="shackle" d="M8 11V8a4 4 0 0 1 8 0v3" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>';
  function lockTally() {
    const all = [...document.querySelectorAll(".lock[data-key]")], open = all.filter((l) => l.classList.contains("open")).length;
    document.querySelectorAll(".lock-tally").forEach((t) => {
      t.textContent = open === all.length ? (t.dataset.done || "All locks open.") : open + " of " + all.length + " locks open";
      t.classList.toggle("all-open", open === all.length);
    });
  }
  function initLocks() {
    document.querySelectorAll(".lock[data-key]:not([data-ready])").forEach((el) => {
      el.dataset.ready = "1";
      const store = "met995-lock-" + el.dataset.key;
      el.innerHTML = '<input type="text" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="' + (el.dataset.hint || "answer") + '" aria-label="Answer"><span class="lock-icon">' + LOCK_SVG + "</span>";
      const input = el.querySelector("input");
      const check = () => {
        const ok = lockKey(input.value) === el.dataset.key;
        el.classList.toggle("open", ok);
        el.classList.toggle("wrong", !ok && lockNorm(input.value).length > 0);
        try { if (ok) localStorage.setItem(store, input.value); } catch (e) {}
        lockTally();
      };
      try { const v = localStorage.getItem(store); if (v) input.value = v; } catch (e) {}
      input.addEventListener("input", check);
      input.addEventListener("keydown", (e) => e.stopPropagation());
      check();
    });
    lockTally();
  }

  function initWidgets(slide) {
    slide.querySelectorAll(".widget-seq:not([data-ready])").forEach((el) => { el.dataset.ready = "1"; initSeqWidget(el); });
    slide.querySelectorAll(".widget-codons:not([data-ready])").forEach((el) => { el.dataset.ready = "1"; initCodonTable(el); });
    slide.querySelectorAll(".widget-hwe:not([data-ready])").forEach((el) => { el.dataset.ready = "1"; initHwe(el); });
    slide.querySelectorAll(".widget-flag:not([data-ready])").forEach((el) => { el.dataset.ready = "1"; initFlag(el); });
    slide.querySelectorAll(".widget-cigar:not([data-ready])").forEach((el) => { el.dataset.ready = "1"; initCigar(el); });
    slide.querySelectorAll(".widget-depth:not([data-ready])").forEach((el) => { el.dataset.ready = "1"; initDepth(el); });
    slide.querySelectorAll(".widget-repl").forEach((el) => {
      if (!el.dataset.ready) { el.dataset.ready = "1"; initReplWidget(el); }
      else replControllers.get(el)?.play();
    });
  }

  // ---------- interactive 3D structures (3Dmol.js, lazy-loaded on click) ----------
  const THREEDMOL_CDN = "https://cdn.jsdelivr.net/npm/3dmol@2.5.5/build/3Dmol-min.js";
  const PASTEL_3D = ["#7fc8c2", "#9db7e8", "#b9a6e6", "#8fd3a0", "#e6b3cc", "#a8d8ea", "#c9d68a", "#d7b8a0", "#86b6c9", "#c3aed6", "#9ad0b5", "#e2c4a0"];
  const DNA_BASES = { DA: "#8fd3a0", DT: "#f0a08b", DG: "#f0c478", DC: "#9db7e8" };
  let threeDmolPromise = null;
  const live3d = new Map(); // figure -> close()

  function load3Dmol() {
    if (window.$3Dmol) return Promise.resolve(window.$3Dmol);
    if (!threeDmolPromise) {
      threeDmolPromise = new Promise((resolve, reject) => {
        const s = document.createElement("script");
        s.src = THREEDMOL_CDN;
        s.onload = () => resolve(window.$3Dmol);
        s.onerror = () => { threeDmolPromise = null; reject(new Error("Could not load 3Dmol.js")); };
        document.head.appendChild(s);
      });
    }
    return threeDmolPromise;
  }

  async function fetchStructure(fig) {
    if (fig.dataset.af) {
      const acc = fig.dataset.af.trim();
      let url = `https://alphafold.ebi.ac.uk/files/AF-${acc}-F1-model_v6.pdb`;
      try {
        const meta = await fetch(`https://alphafold.ebi.ac.uk/api/prediction/${acc}`).then((r) => (r.ok ? r.json() : null));
        if (Array.isArray(meta) && meta[0]?.pdbUrl) url = meta[0].pdbUrl;
      } catch (ignore) {}
      const r = await fetch(url);
      if (!r.ok) throw new Error(`AlphaFold ${acc}: HTTP ${r.status}`);
      return { data: await r.text(), fmt: "pdb", extUrl: `https://3dmol.csb.pitt.edu/viewer.html?url=${encodeURIComponent(url)}&type=pdb&style=cartoon` };
    }
    if (fig.dataset.pdb) {
      const id = fig.dataset.pdb.trim().toUpperCase();
      const r = await fetch(`https://files.rcsb.org/download/${id}.pdb`);
      if (!r.ok) throw new Error(`PDB ${id}: HTTP ${r.status}`);
      return { data: await r.text(), fmt: "pdb", extUrl: `https://3dmol.csb.pitt.edu/viewer.html?pdb=${id}&style=cartoon:color~chain` };
    }
    const id = fig.dataset.cif.trim().toUpperCase();
    const r = await fetch(`https://files.rcsb.org/download/${id}.cif`);
    if (!r.ok) throw new Error(`mmCIF ${id}: HTTP ${r.status}`);
    return { data: await r.text(), fmt: "cif", extUrl: `https://3dmol.csb.pitt.edu/viewer.html?cif=${id}&style=cartoon:color~chain` };
  }

  function style3d(viewer, fig, sphereMode) {
    viewer.setStyle({}, {});
    if (fig.dataset.af) {
      viewer.setStyle({}, {
        cartoon: {
          colorfunc: (a) => (a.b > 90 ? "#2f7bff" : a.b > 70 ? "#65cbf3" : a.b > 50 ? "#ffdb13" : "#ff7d45"),
        },
      });
    } else if (fig.dataset.style === "dna") {
      viewer.setStyle({ resn: ["DA", "DT", "DG", "DC"] }, sphereMode ? { sphere: { color: "#cfd8dd", scale: 0.95 } } : { cartoon: { color: "#cfd8dd", thickness: 0.45 }, stick: { color: "#cfd8dd", radius: 0.16 } });
      Object.entries(DNA_BASES).forEach(([resn, color]) => {
        const sel = { resn, atom: ["N1", "C2", "N3", "C4", "C5", "C6", "N6", "O6", "N7", "C8", "N9", "N2", "O2", "O4", "N4", "C7"] };
        viewer.addStyle(sel, sphereMode ? { sphere: { color, scale: 0.95 } } : { stick: { color, radius: 0.24 } });
      });
    } else {
      const atoms = viewer.selectedAtoms({ hetflag: false });
      const chains = [...new Set(atoms.map((a) => a.chain))];
      chains.forEach((ch, i) => viewer.setStyle({ chain: ch, hetflag: false }, { cartoon: { color: PASTEL_3D[i % PASTEL_3D.length] } }));
      viewer.setStyle({ resn: ["DA", "DT", "DG", "DC"] }, { cartoon: { color: "#f0a04b", style: "oval" }, stick: { color: "#f0a04b", radius: 0.15 } });
      viewer.setStyle({ resn: ["A", "U", "G", "C"] }, { cartoon: { color: "#f2705a", style: "oval" } });
      if (fig.dataset.highlight) {
        fig.dataset.highlight.split(",").forEach((pair) => {
          const [ch, col] = pair.split(":").map((s) => s.trim());
          if (ch && col) viewer.setStyle({ chain: ch }, { cartoon: { color: col } });
        });
      }
    }
    viewer.render();
  }

  function close3d(fig) {
    const fn = live3d.get(fig);
    if (fn) { live3d.delete(fig); fn(); }
  }

  function initStructures(slide) {
    slide.querySelectorAll("figure.struct[data-pdb], figure.struct[data-cif], figure.struct[data-af]").forEach((fig) => {
      if (fig.dataset.structReady) return;
      fig.dataset.structReady = "1";
      const img = fig.querySelector("img");
      if (!img) return;
      const stage = document.createElement("div");
      stage.className = "struct-stage";
      img.parentNode.insertBefore(stage, img);
      stage.appendChild(img);

      const bar = document.createElement("div");
      bar.className = "struct-3d-bar";
      const btn = document.createElement("button");
      btn.type = "button"; btn.className = "struct-3d-btn"; btn.textContent = "3D ↻";
      btn.title = "Load interactive 3D structure (drag to rotate, scroll to zoom)";
      bar.appendChild(btn);
      stage.appendChild(bar);

      btn.addEventListener("click", async (ev) => {
        ev.stopPropagation();
        if (live3d.has(fig)) { close3d(fig); return; }
        const imgH = Math.round(img.getBoundingClientRect().height / (window.Reveal?.getScale?.() || 1)) || 300;
        const h = Math.max(260, Math.min(460, Math.round(imgH * 1.25)));
        const canvas = document.createElement("div");
        canvas.className = "struct-3d-canvas";
        canvas.style.height = h + "px";
        canvas.innerHTML = '<div class="struct-3d-status">Loading 3D structure…</div>';
        ["pointerdown", "wheel", "keydown"].forEach((t) => canvas.addEventListener(t, (e) => e.stopPropagation()));
        img.hidden = true;
        img.style.display = "none";
        stage.insertBefore(canvas, bar);

        let viewer = null, spinning = false, sphereMode = false, closed = false;
        const restore = () => {
          closed = true;
          try { viewer?.spin(false); viewer?.clear(); } catch (ignore) {}
          canvas.remove();
          img.hidden = false;
          img.style.display = "";
          bar.innerHTML = "";
          btn.textContent = "3D ↻"; btn.classList.remove("active");
          btn.title = "Load interactive 3D structure (drag to rotate, scroll to zoom)";
          bar.appendChild(btn);
        };
        live3d.set(fig, restore);
        btn.textContent = "2D"; btn.classList.add("active");
        btn.title = "Return to static 2D render";

        try {
          const [$3Dmol, fetched] = await Promise.all([load3Dmol(), fetchStructure(fig)]);
          if (closed) return;
          viewer = $3Dmol.createViewer(canvas, { backgroundColor: "#12191f", antialias: true });
          viewer.addModel(fetched.data, fetched.fmt);
          style3d(viewer, fig, sphereMode);
          viewer.zoomTo();
          viewer.render();
          canvas.querySelector(".struct-3d-status")?.remove();

          if (fig.dataset.style === "dna") {
            const modeBtn = document.createElement("button");
            modeBtn.type = "button"; modeBtn.className = "struct-3d-btn"; modeBtn.textContent = "Spheres";
            modeBtn.addEventListener("click", (e) => {
              e.stopPropagation(); sphereMode = !sphereMode;
              modeBtn.textContent = sphereMode ? "Sticks" : "Spheres";
              style3d(viewer, fig, sphereMode);
            });
            bar.insertBefore(modeBtn, btn);
          }
          const spinBtn = document.createElement("button");
          spinBtn.type = "button"; spinBtn.className = "struct-3d-btn"; spinBtn.textContent = "Spin";
          spinBtn.addEventListener("click", (e) => {
            e.stopPropagation(); spinning = !spinning;
            viewer.spin(spinning ? "y" : false, 0.8);
            spinBtn.classList.toggle("active", spinning);
          });
          const ext = document.createElement("a");
          ext.className = "struct-3d-link"; ext.href = fetched.extUrl; ext.target = "_blank"; ext.textContent = "3Dmol ↗";
          ext.addEventListener("click", (e) => e.stopPropagation());
          bar.insertBefore(spinBtn, btn);
          bar.insertBefore(ext, btn);
        } catch (err) {
          if (!closed) canvas.querySelector(".struct-3d-status").textContent = "Could not load 3D (" + err.message + ")";
        }
      });
    });
  }

  function leaveStructures(slide) {
    slide?.querySelectorAll("figure.struct[data-struct-ready]").forEach(close3d);
    slide?.querySelectorAll(".widget-repl").forEach((el) => replControllers.get(el)?.pause());
    window.MET995_ANIM?.leave(slide);
  }

  function onSlide(slide) {
    if (!slide) return;
    if (location.protocol === "file:") {
      slide.querySelectorAll(".gw-embed:not([data-ready])").forEach((el) => { el.dataset.ready = "1"; el.innerHTML = window.MET995_FILE_NOTICE("(IGV slides work either way.)"); });
    }
    initTimers(slide); initLocks(); initWidgets(slide); window.MET995_ANIM?.enter(slide); initCharts(slide); initIgv(slide); initStructures(slide);
  }

  if (window.Reveal) {
    Reveal.initialize({
      hash: true, slideNumber: "c/t", width: 1280, height: 720, margin: 0.05,
      transition: "fade", backgroundTransition: "fade", center: false, controlsTutorial: false,
      plugins: [RevealNotes, RevealHighlight, RevealZoom, RevealSearch],
    }).then(() => onSlide(Reveal.getCurrentSlide()));
    Reveal.on("slidechanged", (e) => { leaveStructures(e.previousSlide); onSlide(e.currentSlide); });
  }
})();
