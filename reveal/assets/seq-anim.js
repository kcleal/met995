/* MET995 sequencing animations (Day 3).
   <div class="widget-anim" data-anim="library|cluster|sbs|paired|hifi|nanopore"></div>
   Each animation is a function build(svg, h) that draws its static parts and returns render(t),
   t in 0..1. The shell adds Play/Pause, step buttons, a scrubber and a caption, as in the
   replication widget. deck.js calls MET995_ANIM.enter(slide) / .leave(slide). */
(function () {
  const NS = "http://www.w3.org/2000/svg";
  const mk = (tag, attrs = {}, parent) => {
    const n = document.createElementNS(NS, tag);
    for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, v);
    if (parent) parent.appendChild(n);
    return n;
  };
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const prog = (t, a, b) => clamp((t - a) / (b - a));
  const ease = (p) => p * p * (3 - 2 * p);
  const lerp = (a, b, p) => a + (b - a) * p;
  const C = { teal: "#2a8c8c", lteal: "#7fc8c8", coral: "#e76f51", gold: "#e9a23b", plum: "#6d5ba8", lplum: "#a99be0",
              mute: "#9aa8b2", text: "#e6ecef", head: "#cfe3ea", line: "#33424d", bg: "#12191f" };
  const BASE = { A: "#8fd3a0", C: "#9db7e8", G: "#f0c478", T: "#f0a08b" };
  const COMP = { A: "T", T: "A", G: "C", C: "G" };
  // deterministic pseudo-random in 0..1
  const rnd = (i, salt = 0) => { const x = Math.sin(i * 127.1 + salt * 311.7) * 43758.5453; return x - Math.floor(x); };

  function helpers(svg) {
    const h = { mk: (tag, a) => mk(tag, a, svg), C, BASE };
    h.txt = (x, y, s, o = {}) => {
      const n = mk("text", { x, y, "font-size": o.size || 15, fill: o.fill || C.text, "text-anchor": o.anchor || "start",
                             "font-weight": o.weight || 400, ...(o.mono ? { "font-family": "ui-monospace, Menlo, monospace" } : {}) }, o.parent || svg);
      n.textContent = s; return n;
    };
    h.op = (n, v) => n.setAttribute("opacity", clamp(v).toFixed(2));
    h.set = (n, a) => { for (const k in a) n.setAttribute(k, typeof a[k] === "number" ? a[k].toFixed(1) : a[k]); };
    return h;
  }

  // ───────────────────────── 1 · library ─────────────────────────
  function library(svg, h) {
    const Y = 120, Hh = 34;
    // genomic DNA: five fragments, the middle one becomes the insert
    const frags = [[100, 290], [290, 470], [470, 740], [740, 930], [930, 1100]].map(([a, b], i) =>
      ({ a, b, i, n: h.mk("rect", { y: 52, height: 12, rx: 4, fill: C.teal }) }));
    const dnaLabel = h.txt(100, 36, "DNA from the sample", { fill: C.mute });
    const segs = [["P5", C.plum, 10, 90], ["i5", C.gold, 100, 90], ["", C.coral, 190, 150], ["", C.coral, 860, 150], ["i7", C.gold, 1010, 90], ["P7", C.plum, 1100, 90]]
      .map(([lab, col, x, w]) => ({ lab, col, x, w, n: h.mk("rect", { y: Y, width: w - 4, height: Hh, rx: 5, fill: col }),
                                    t: lab ? h.txt(0, Y + 23, lab, { anchor: "middle", weight: 700, size: 16, fill: lab[0] === "i" ? C.bg : "#fff" }) : null }));
    const insertTxt = h.txt(600, Y + 23, "your DNA fragment (the insert), ~300–500 bp", { anchor: "middle", weight: 600, size: 16, fill: "#fff" });
    const lab = svg.appendChild(document.createElementNS(NS, "g"));
    const L = (x, s, col, sub) => { h.txt(x, Y + 62, s, { anchor: "middle", weight: 600, fill: col, parent: lab }); if (sub) h.txt(x, Y + 82, sub, { anchor: "middle", size: 13.5, fill: C.mute, parent: lab }); };
    L(53, "P5", C.lplum, "to flow cell"); L(143, "index", C.gold, "sample"); L(263, "primer site", C.coral, "read 1 starts here");
    L(600, "insert", C.lteal, "the only part that came from the sample");
    L(933, "primer site", C.coral, "read 2 starts here"); L(1053, "index", C.gold, "sample"); L(1143, "P7", C.lplum, "to flow cell");
    const arrows = svg.appendChild(document.createElementNS(NS, "g"));
    mk("path", { d: `M340,${Y - 14} H520 m-10,-6 l10,6 l-10,6`, stroke: C.text, "stroke-width": 3, fill: "none" }, arrows);
    mk("path", { d: `M856,${Y - 14} H676 m10,-6 l-10,6 l10,6`, stroke: C.text, "stroke-width": 3, fill: "none" }, arrows);
    h.txt(340, Y - 24, "Read 1", { parent: arrows }); h.txt(856, Y - 24, "Read 2", { anchor: "end", parent: arrows });
    h.txt(598, Y - 24, "not read", { anchor: "middle", fill: C.mute, size: 14, parent: arrows });
    return (t) => {
      const sp = ease(prog(t, 0.06, 0.2)), mv = ease(prog(t, 0.2, 0.34));
      h.op(dnaLabel, 1 - prog(t, 0.18, 0.26));
      for (const f of frags) {
        const gap = (f.i - 2) * 26 * sp;
        if (f.i === 2) {
          h.set(f.n, { x: lerp(f.a + 2, 340, mv), width: lerp(f.b - f.a - 4, 516, mv), y: lerp(52, Y, mv), height: lerp(12, Hh, mv) });
        } else { h.set(f.n, { x: f.a + gap + 2, width: f.b - f.a - 4 }); h.op(f.n, 1 - prog(t, 0.2, 0.3) * 0.82); }
      }
      h.op(insertTxt, prog(t, 0.32, 0.38));
      segs.forEach((s, k) => {
        const inner = k === 2 || k === 3, left = k < 3;
        const p = ease(inner ? prog(t, 0.38, 0.54) : prog(t, 0.6, 0.76));
        const x = lerp(left ? s.x - 420 : s.x + 420, s.x, p);
        h.set(s.n, { x }); h.op(s.n, p * 1.6);
        if (s.t) { h.set(s.t, { x: x + s.w / 2 - 2 }); h.op(s.t, p * 1.6); }
      });
      h.op(lab, prog(t, 0.8, 0.88)); h.op(arrows, prog(t, 0.88, 0.95));
    };
  }
  library.view = "0 0 1200 215";
  library.steps = [[0.02, "1 · Fragment"], [0.45, "2 · Adapters"], [0.7, "3 · Indexes by PCR"], [0.97, "4 · Finished"]];
  library.stages = [[0, "<b>Fragment.</b> Sound waves or enzymes break the DNA into pieces of a few hundred bases."],
    [0.2, "Follow <b>one fragment</b>. The same happens to millions of others in the tube."],
    [0.38, "<b>Adapters</b> are ligated to both ends: short known sequences where the sequencing reads will start."],
    [0.6, "A few cycles of <b>PCR</b> add an <b>index</b> (which sample) and the ends that bind the flow cell (P5, P7)."],
    [0.8, "<b>A finished library molecule.</b> Only the insert came from the sample; everything else was added."]];
  library.duration = 16000;

  // ───────────────────────── 2 · cluster ─────────────────────────
  function cluster(svg, h) {
    const Y0 = 232, H = 120;
    h.mk("rect", { x: 40, y: Y0, width: 1120, height: 10, rx: 3, fill: C.line });
    h.txt(48, Y0 + 28, "flow cell surface, covered in short DNA oligos that match the adapters (P5, P7)", { fill: C.mute, size: 14 });
    for (let x = 60; x <= 1140; x += 15) h.mk("line", { x1: x, y1: Y0, x2: x, y2: Y0 - 12, stroke: (x / 15) % 2 ? C.plum : C.lplum, "stroke-width": 2.5, "stroke-linecap": "round" });
    // neighbouring clusters (fade in late)
    const others = svg.appendChild(document.createElementNS(NS, "g"));
    [[250, C.gold], [950, C.coral]].forEach(([cx, col]) => { for (let i = 0; i < 22; i++) { const x = cx + (rnd(i, cx) - 0.5) * 150; mk("line", { x1: x, y1: Y0, x2: x + (rnd(i, 9) - 0.5) * 10, y2: Y0 - H * (0.8 + rnd(i, 4) * 0.25), stroke: col, "stroke-width": 3, "stroke-linecap": "round", opacity: 0.75 }, others); } });
    const crowd = svg.appendChild(document.createElementNS(NS, "g"));
    const crowdF = [], crowdR = [];
    for (let i = 0; i < 26; i++) { const x = 600 + (rnd(i, 1) - 0.5) * 190; const f = i % 2 === 0; const n = mk("line", { x1: x, y1: Y0, x2: x + (rnd(i, 2) - 0.5) * 10, y2: Y0 - H * (0.8 + rnd(i, 3) * 0.25), stroke: f ? C.teal : C.lteal, "stroke-width": 3, "stroke-linecap": "round" }, crowd); (f ? crowdF : crowdR).push(n); }
    // strands: [anchor x, colour key, born cycle, parent anchor]
    const S = [[600, "F", 0, null], [630, "R", 1, 600], [570, "R", 2, 600], [660, "F", 2, 630], [540, "F", 3, 570], [585, "R", 3, 600], [645, "F", 3, 630], [690, "R", 3, 660]]
      .map(([x, k, born, par]) => ({ x, k, born, par, n: h.mk("path", { fill: "none", stroke: k === "F" ? C.teal : C.lteal, "stroke-width": 4.5, "stroke-linecap": "round" }) }));
    const free = h.mk("line", { stroke: C.teal, "stroke-width": 4.5, "stroke-linecap": "round" });
    const freeLab = h.txt(0, 0, "one library molecule", { fill: C.mute, size: 14 });
    const count = h.txt(600, 60, "", { anchor: "middle", size: 22, weight: 700, fill: C.head });
    const sub = h.txt(600, 84, "", { anchor: "middle", size: 14.5, fill: C.mute });
    const cyc = [[0.3, 0.44], [0.44, 0.58], [0.58, 0.72]];
    const stand = (x) => `M${x},${Y0} Q${x},${Y0 - H / 2} ${x},${Y0 - H}`;
    const bend = (xa, xb, p) => { // strand anchored at xa, tip moving from upright to touch the surface at xb
      const tx = lerp(xa, xb, p), ty = lerp(Y0 - H, Y0 - 12, p), cx = lerp(xa, (xa + xb) / 2, p), cy = lerp(Y0 - H / 2, Y0 - 105, p);
      return `M${xa},${Y0} Q${cx.toFixed(1)},${cy.toFixed(1)} ${tx.toFixed(1)},${ty.toFixed(1)}`;
    };
    return (t) => {
      // arrival and first copy
      const arr = ease(prog(t, 0.02, 0.12)), copy = prog(t, 0.13, 0.24), leave = prog(t, 0.24, 0.3);
      h.set(free, { x1: lerp(520, 594, arr), y1: lerp(40, Y0 - 12, arr) - leave * 60, x2: lerp(640, 594, arr) + leave * 80, y2: lerp(40, Y0 - 12 - H, arr) - leave * 90 });
      h.op(free, 1 - leave); h.set(freeLab, { x: lerp(650, 440, arr), y: lerp(44, 90, arr) }); h.op(freeLab, 1 - prog(t, 0.2, 0.27));
      let nStr = 0;
      for (const s of S) {
        let d = stand(s.x), op = 1;
        if (s.born === 0) { op = copy > 0 ? 1 : 0; d = `M${s.x},${Y0} L${s.x},${(Y0 - 12 - (H - 12) * Math.max(copy, 0.001)).toFixed(1)}`; if (t >= 0.24) d = stand(s.x); }
        else {
          const [a, b] = cyc[s.born - 1]; const p = prog(t, a, b);
          if (p <= 0) op = 0;
          else if (p < 1) { // copy appears along the parent's bridge, then straightens up
            const up = ease(prog(p, 0.62, 1)); op = prog(p, 0.35, 0.6);
            const tx = lerp(s.par, s.x, up), ty = lerp(Y0 - 12, Y0 - H, up), cx = lerp((s.par + s.x) / 2, s.x, up), cy = lerp(Y0 - 105, Y0 - H / 2, up);
            d = `M${s.x},${Y0} Q${cx.toFixed(1)},${(cy + 5 * (1 - up)).toFixed(1)} ${tx.toFixed(1)},${ty.toFixed(1)}`;
          }
        }
        // a parent bends over during any cycle in which it has a child
        for (const c of S) if (c.par === s.x && c.born > s.born) {
          const [a, b] = cyc[c.born - 1]; const p = prog(t, a, b);
          if (p > 0 && p < 1) d = bend(s.x, c.x, p < 0.62 ? ease(prog(p, 0, 0.3)) : 1 - ease(prog(p, 0.62, 1)));
        }
        const cut = s.k === "R" ? prog(t, 0.88, 0.96) : 0;
        s.n.setAttribute("d", d); h.op(s.n, op * (1 - cut)); if (op > 0.5) nStr++;
      }
      const many = prog(t, 0.72, 0.84), cutAll = prog(t, 0.88, 0.96);
      crowdF.forEach((n) => h.op(n, many)); crowdR.forEach((n) => h.op(n, many * (1 - cutAll)));
      h.op(others, prog(t, 0.76, 0.86) * 0.9);
      count.textContent = t < 0.13 ? "" : many > 0.5 ? "about 1,000 copies: one cluster" : nStr + (nStr === 1 ? " copy" : " copies");
      sub.textContent = cutAll > 0.5 ? "one strand of each pair is cut away: every copy now reads the same way" : many > 0.5 ? "neighbouring clusters grew from other library molecules" : "";
    };
  }
  cluster.view = "0 0 1200 268";
  cluster.steps = [[0.05, "1 · Bind"], [0.2, "2 · Copy"], [0.37, "3 · Bridge"], [0.8, "4 · Cluster"], [0.98, "5 · One strand"]];
  cluster.stages = [[0, "<b>Bind.</b> A single library molecule sticks to an oligo on the flow cell by its adapter."],
    [0.13, "<b>Copy.</b> A polymerase extends the oligo along it. The copy is fixed to the surface; the original is washed away."],
    [0.3, "<b>Bridge amplification.</b> The strand bends over, its free adapter binds a neighbouring oligo, and it is copied again."],
    [0.44, "Each round <b>doubles</b> the number of copies, and they stay where they are made."],
    [0.72, "After ~35 rounds: about <b>1,000 identical copies</b> in a spot a micrometre across. Bright enough to image."],
    [0.88, "The reverse strands are cut off. What is left is thousands of copies of <b>one strand</b>, ready for read 1."]];
  cluster.duration = 22000;

  // ───────────────────────── 3 · sequencing by synthesis ─────────────────────────
  function sbs(svg, h) {
    const TPL = "TGCATCGA".split(""), N = TPL.length, X0 = 250, DX = 52, YT = 96, YN = 150;
    h.txt(40, YT + 6, "template strand", { fill: C.mute, size: 14 }); h.txt(40, YN + 6, "new strand", { fill: C.mute, size: 14 });
    h.mk("rect", { x: 150, y: YT - 19, width: X0 + N * DX - 130, height: 30, rx: 6, fill: C.line });
    h.mk("rect", { x: 150, y: YN - 19, width: 86, height: 30, rx: 6, fill: "#55646f" }); h.txt(193, YN + 1, "primer", { anchor: "middle", size: 13.5 });
    TPL.forEach((b, i) => h.txt(X0 + i * DX + 20, YT + 2, b, { anchor: "middle", size: 19, weight: 700, mono: true, fill: BASE[b] }));
    const slots = TPL.map((b, i) => { const c = COMP[b]; const g = svg.appendChild(document.createElementNS(NS, "g"));
      mk("rect", { x: X0 + i * DX + 2, y: YN - 19, width: 36, height: 30, rx: 6, fill: BASE[c] }, g);
      h.txt(X0 + i * DX + 20, YN + 3, c, { anchor: "middle", size: 19, weight: 700, mono: true, fill: C.bg, parent: g });
      const glow = h.mk("circle", { cx: X0 + i * DX + 20, cy: YN - 4, r: 26, fill: BASE[c] });
      const cap = h.mk("rect", { x: X0 + i * DX + 38, y: YN - 14, width: 8, height: 20, rx: 2, fill: C.text });
      return { c, g, glow, cap }; });
    const pool = "ACGT".split("").map((b, k) => { const g = svg.appendChild(document.createElementNS(NS, "g"));
      mk("circle", { r: 15, fill: BASE[b] }, g); h.txt(0, 6, b, { anchor: "middle", size: 17, weight: 700, mono: true, fill: C.bg, parent: g });
      mk("rect", { x: 13, y: -8, width: 6, height: 16, rx: 2, fill: C.text }, g); return { b, g, k }; });
    // camera panel
    const PX = 760;
    h.txt(PX, 34, "What the camera records, cycle by cycle", { fill: C.head, weight: 600, size: 16 });
    const cams = TPL.map((b, i) => { h.mk("rect", { x: PX + i * 50, y: 48, width: 42, height: 42, rx: 6, fill: "#0c1115", stroke: C.line });
      h.txt(PX + i * 50 + 21, 106, i + 1, { anchor: "middle", size: 12.5, fill: C.mute });
      return h.mk("circle", { cx: PX + i * 50 + 21, cy: 69, r: 13, fill: BASE[COMP[b]] }); });
    h.txt(PX, 142, "Read so far:", { fill: C.mute, size: 14.5 });
    const read = h.txt(PX + 96, 144, "", { mono: true, size: 21, weight: 700 });
    h.txt(PX, 178, "One base per cycle, from every cluster on the", { fill: C.mute, size: 14 });
    h.txt(PX, 197, "flow cell at once. 150 cycles → 150-base reads.", { fill: C.mute, size: 14 });
    const legend = h.txt(40, 205, "▮ = blocker: stops the strand after one base, until it is removed", { fill: C.mute, size: 14 });
    return (t) => {
      const u = clamp(t / 0.96) * N, cyc = Math.min(N - 1, Math.floor(u)), p = t >= 0.96 ? 1 : u - cyc;
      let s = "";
      slots.forEach((sl, i) => {
        const done = i < cyc || (i === cyc && p >= 0.42);
        h.op(sl.g, done ? 1 : 0);
        const fl = i === cyc ? (p > 0.45 && p < 0.72 ? Math.sin(((p - 0.45) / 0.27) * Math.PI) : 0) : 0;
        h.op(sl.glow, fl * 0.5); sl.glow.setAttribute("r", (20 + fl * 14).toFixed(1));
        const off = i === cyc ? ease(prog(p, 0.74, 0.95)) : i < cyc ? 1 : 0;
        h.set(sl.cap, { y: YN - 14 - off * 46 }); h.op(sl.cap, done ? 1 - off : 0);
        h.op(cams[i], i < cyc || (i === cyc && p > 0.55) ? 1 : 0);
        if (i < cyc || (i === cyc && p > 0.55)) s += sl.c;
      });
      read.textContent = s;
      const sx = X0 + cyc * DX + 20, want = COMP[TPL[cyc]];
      pool.forEach((n) => {
        const a = ease(prog(p, 0, 0.26)), hx = sx - 78 + n.k * 52, hy = 40 + (n.k % 2) * 12;
        let x = lerp(hx + (n.k - 1.5) * 90, hx, a), y = lerp(-30, hy, a), op = a;
        if (n.b === want) { const m = ease(prog(p, 0.28, 0.42)); x = lerp(hx, sx, m); y = lerp(hy, YN - 4, m); op = p < 0.42 ? a : 0; }
        else { const o = prog(p, 0.4, 0.6); y = hy - o * 80; op = a * (1 - o); }
        n.g.setAttribute("transform", `translate(${x.toFixed(1)},${y.toFixed(1)})`); h.op(n.g, t >= 0.96 ? 0 : op);
      });
      h.op(legend, 1);
    };
  }
  sbs.view = "0 0 1200 222";
  sbs.steps = [[0.02, "1 · Add bases"], [0.047, "2 · One binds"], [0.07, "3 · Image"], [0.105, "4 · Unblock"], [0.99, "After 8 cycles"]];
  sbs.stages = [[0, "<b>Each cycle:</b> all four bases are washed in. Each carries its own colour of dye and a blocker."],
    [0.034, "The base that pairs with the template is added. The blocker stops a second one from following."],
    [0.052, "<b>Image.</b> Unused bases are washed away and the flow cell is photographed: the colour says which base was added."],
    [0.088, "<b>Unblock.</b> Dye and blocker are cut off, and the next cycle begins."],
    [0.12, "Cycle after cycle: add, image, unblock. The read grows by exactly <b>one base per cycle</b>."],
    [0.96, "The colours seen at this spot, in order, are the read. A quality score comes from how clean each colour was."]];
  sbs.duration = 30000;

  // ───────────────────────── 4 · paired-end ─────────────────────────
  function paired(svg, h) {
    const Y0 = 246, H = 170, XA = 170, XB = 400;
    h.mk("rect", { x: 40, y: Y0, width: 560, height: 10, rx: 3, fill: C.line });
    for (let x = 55; x <= 590; x += 15) h.mk("line", { x1: x, y1: Y0, x2: x, y2: Y0 - 11, stroke: (x / 15) % 2 ? C.plum : C.lplum, "stroke-width": 2.5, "stroke-linecap": "round" });
    h.txt(48, Y0 + 28, "one strand of a cluster (all ~1,000 do the same)", { fill: C.mute, size: 14 });
    const F = h.mk("path", { fill: "none", stroke: C.teal, "stroke-width": 6, "stroke-linecap": "round" });
    const R = h.mk("path", { fill: "none", stroke: C.lteal, "stroke-width": 6, "stroke-linecap": "round" });
    const r1 = h.mk("line", { stroke: C.gold, "stroke-width": 6, "stroke-linecap": "round" });
    const r2 = h.mk("line", { stroke: C.coral, "stroke-width": 6, "stroke-linecap": "round" });
    const dotA = h.mk("circle", { r: 8, fill: C.gold }), dotB = h.mk("circle", { r: 8, fill: C.coral });
    const tag = h.txt(0, 0, "", { size: 15, weight: 600 });
    // fragment panel
    const PX = 690, PY = 120, PW = 460;
    h.txt(PX, 40, "The same fragment, laid flat", { fill: C.head, weight: 600, size: 16 });
    h.mk("rect", { x: PX, y: PY, width: PW, height: 22, rx: 5, fill: C.teal });
    h.mk("circle", { cx: PX, cy: PY + 11, r: 9, fill: C.gold }); h.mk("circle", { cx: PX + PW, cy: PY + 11, r: 9, fill: C.coral });
    const a1 = h.mk("path", { stroke: C.gold, "stroke-width": 6, fill: "none", "stroke-linecap": "round" });
    const a2 = h.mk("path", { stroke: C.coral, "stroke-width": 6, fill: "none", "stroke-linecap": "round" });
    const l1 = h.txt(PX, PY - 34, "Read 1 →", { fill: C.gold, weight: 600 }), l2 = h.txt(PX + PW, PY + 72, "← Read 2", { fill: C.coral, weight: 600, anchor: "end" });
    const mid = h.txt(PX + PW / 2, PY + 44, "middle: not read", { anchor: "middle", fill: C.mute, size: 14 });
    const fin = [h.txt(PX, 226, "Two reads from the two ends of one fragment,", { size: 14.5 }), h.txt(PX, 246, "pointing towards each other, a known distance apart.", { size: 14.5 })];
    const up = (x) => `M${x},${Y0} Q${x},${Y0 - H / 2} ${x},${Y0 - H}`;
    const arc = (xa, xb, p) => `M${xa},${Y0} Q${lerp(xa, (xa + xb) / 2, p).toFixed(1)},${lerp(Y0 - H / 2, Y0 - 150, p).toFixed(1)} ${lerp(xa, xb, p).toFixed(1)},${lerp(Y0 - H, Y0 - 11, p).toFixed(1)}`;
    return (t) => {
      const R1 = prog(t, 0.05, 0.27), strip = prog(t, 0.28, 0.34), bendP = ease(prog(t, 0.36, 0.46)), copy = prog(t, 0.46, 0.56),
            rise = ease(prog(t, 0.57, 0.66)), cut = prog(t, 0.66, 0.73), R2 = prog(t, 0.76, 0.96);
      // forward strand: upright, then bridged, then upright again, then cut away
      const fb = bendP * (1 - rise);
      F.setAttribute("d", arc(XA, XB, fb)); h.op(F, 1 - cut);
      const fx = lerp(XA, XB, fb), fy = lerp(Y0 - H, Y0 - 11, fb);
      h.set(dotA, { cx: fx, cy: fy }); h.op(dotA, 1 - cut);
      // reverse strand: made along the bridge, anchored at XB; its free end is the fragment's other end
      R.setAttribute("d", `M${XB},${Y0} Q${lerp((XA + XB) / 2, XB, rise).toFixed(1)},${lerp(Y0 - 142, Y0 - H / 2, rise).toFixed(1)} ${lerp(XA, XB, rise).toFixed(1)},${lerp(Y0 - 11, Y0 - H, rise).toFixed(1)}`);
      h.op(R, copy);
      h.set(dotB, { cx: lerp(XA, XB, rise), cy: lerp(Y0 - 11, Y0 - H, rise) }); h.op(dotB, copy);
      // read 1 grows down the forward strand from its free end; read 2 down the reverse strand
      const len = H * 0.42;
      h.set(r1, { x1: XA + 12, y1: Y0 - H + 4, x2: XA + 12, y2: Y0 - H + 4 + len * R1 }); h.op(r1, R1 > 0 ? 1 - strip : 0);
      h.set(r2, { x1: XB + 12, y1: Y0 - H + 4, x2: XB + 12, y2: Y0 - H + 4 + len * R2 }); h.op(r2, R2 > 0 ? 1 : 0);
      a1.setAttribute("d", `M${PX + 4},${PY - 20} H${(PX + 4 + PW * 0.3 * R1).toFixed(1)}`); h.op(a1, R1 > 0 ? 1 : 0); h.op(l1, R1 > 0 ? 1 : 0.25);
      a2.setAttribute("d", `M${PX + PW - 4},${PY + 46} H${(PX + PW - 4 - PW * 0.3 * R2).toFixed(1)}`); h.op(a2, R2 > 0 ? 1 : 0); h.op(l2, R2 > 0 ? 1 : 0.25);
      h.op(mid, prog(t, 0.9, 0.97)); fin.forEach((n) => h.op(n, prog(t, 0.93, 0.99)));
      const msg = R2 > 0 ? ["Read 2", XB + 30, C.coral] : cut > 0 ? ["forward strand cut off", XA - 60, C.mute] : copy > 0 ? ["copied: the reverse strand", (XA + XB) / 2 - 80, C.lteal]
        : bendP > 0 ? ["strand bends over", (XA + XB) / 2 - 55, C.mute] : R1 > 0 ? ["Read 1", XA + 30, C.gold] : ["", 0, C.mute];
      tag.textContent = msg[0]; h.set(tag, { x: msg[1], y: R2 > 0 || (R1 > 0 && bendP === 0) ? Y0 - H + 40 : 44 }); tag.setAttribute("fill", msg[2]);
    };
  }
  paired.view = "0 0 1200 282";
  paired.steps = [[0.16, "1 · Read 1"], [0.42, "2 · Flip"], [0.6, "3 · Copy"], [0.72, "4 · Cut"], [0.9, "5 · Read 2"]];
  paired.stages = [[0, "After cluster generation every strand in the cluster is the same way up, its far end (gold) free."],
    [0.05, "<b>Read 1.</b> Sequencing by synthesis starts at the free end and reads 150 bases towards the surface."],
    [0.28, "The read-1 product is washed off. (The index reads are done here, the same way.)"],
    [0.36, "<b>Flip.</b> The strand bends over and bridges to a neighbouring oligo, exactly as in cluster generation."],
    [0.46, "It is copied once more. The new strand is the reverse complement, fixed at the other end."],
    [0.66, "The original strand is <b>cut off</b>. Now the fragment's <i>other</i> end (coral) is the free one."],
    [0.76, "<b>Read 2.</b> The same chemistry again, 150 bases from the opposite end of the same fragment."]];
  paired.duration = 24000;

  // ───────────────────────── 5 · PacBio HiFi ─────────────────────────
  function hifi(svg, h) {
    const WX = 150, WY0 = 78, WY1 = 222;
    h.txt(30, 28, "One well (zero-mode waveguide)", { fill: C.head, weight: 600, size: 16 });
    const light = h.mk("ellipse", { cx: WX, cy: WY1 + 4, rx: 46, ry: 26, fill: "#bfe6e3", opacity: 0.25 });
    h.mk("rect", { x: 30, y: WY0, width: 76, height: WY1 - WY0, rx: 4, fill: C.line }); h.mk("rect", { x: 194, y: WY0, width: 76, height: WY1 - WY0, rx: 4, fill: C.line });
    h.mk("rect", { x: 30, y: WY1, width: 240, height: 9, fill: "#55646f" });
    // excitation light: a wave running along under the glass; it cannot climb the narrow well
    const beam = h.mk("path", { fill: "none", stroke: "#7fd0ff", "stroke-width": 2.5, "stroke-linecap": "round", opacity: 0.9 });
    h.mk("path", { d: `M22,${WY1 + 21} l8,-5 v10 z`, fill: "#7fd0ff" });
    h.txt(150, WY1 + 48, "laser light runs under the glass: too wide a wave", { anchor: "middle", size: 12.5, fill: "#7fd0ff" });
    h.txt(150, WY1 + 64, "to enter the well, so only the floor is lit", { anchor: "middle", size: 12.5, fill: "#7fd0ff" });
    // SMRTbell loop: four dashed paths sharing one ellipse, pathLength normalised to 100
    const loopD = `M${WX},${WY1 - 14} a26,50 0 1,1 0,-100 a26,50 0 1,1 0,100 z`;
    const seg = [[C.teal, 42, 0], [C.coral, 8, 42], [C.lteal, 42, 50], [C.coral, 8, 92]].map(([col, len, start]) =>
      ({ len, start, n: h.mk("path", { d: loopD, pathLength: 100, fill: "none", stroke: col, "stroke-width": 5, "stroke-dasharray": `${len} ${100 - len}` }) }));
    const flash = h.mk("circle", { cx: WX, cy: WY1 - 12, r: 18, fill: "#fff", opacity: 0 });
    h.mk("ellipse", { cx: WX, cy: WY1 - 12, rx: 17, ry: 12, fill: C.gold });
    h.txt(WX, WY0 - 10, "polymerase (gold) at the floor", { size: 12.5, fill: C.gold, anchor: "middle" });
    const nts = [...Array(10)].map((_, i) => h.mk("circle", { r: 4.5, fill: BASE["ACGT"[i % 4]], opacity: 0.85 }));
    // pulse trace
    const TX = 330, TW = 840, TY = 108, NE = 64, PASS = 16;
    h.txt(TX, 28, "Light pulses from that one well: each colour is a base being added", { fill: C.head, weight: 600, size: 16 });
    h.mk("line", { x1: TX, y1: TY, x2: TX + TW, y2: TY, stroke: C.mute, "stroke-width": 1.5 });
    const seq = [...Array(PASS)].map((_, i) => "ACGT"[Math.floor(rnd(i, 5) * 4)]);
    const pulses = [...Array(NE)].map((_, i) => { const pass = Math.floor(i / PASS), k = i % PASS;
      let b = pass % 2 ? COMP[seq[PASS - 1 - k]] : seq[k]; const err = rnd(i, 8) < 0.13; if (err) b = "ACGT"[("ACGT".indexOf(b) + 1 + Math.floor(rnd(i, 2) * 3)) % 4];
      return { err, pass, k, n: h.mk("rect", { x: TX + 8 + i * (TW - 16) / NE, y: TY - 18 - rnd(i, 3) * 30, width: 7, height: 18 + rnd(i, 3) * 30, rx: 2, fill: BASE[b] }) }; });
    const marks = [1, 2, 3].map((p) => h.mk("line", { x1: TX + 6 + p * PASS * (TW - 16) / NE, y1: TY - 56, x2: TX + 6 + p * PASS * (TW - 16) / NE, y2: TY + 6, stroke: C.coral, "stroke-width": 2, "stroke-dasharray": "4 3" }));
    const plab = [0, 1, 2, 3].map((p) => h.txt(TX + 8 + (p + 0.5) * PASS * (TW - 16) / NE, TY + 20, `pass ${p + 1} (${p % 2 ? "reverse" : "forward"} strand)`, { anchor: "middle", size: 13, fill: C.mute }));
    // passes stacked
    const SY = 166, RW = 520;
    const slab = h.txt(TX, SY - 4, "The passes, lined up", { fill: C.mute, size: 14 });
    const rows = [0, 1, 2, 3].map((p) => ({ bar: h.mk("rect", { x: TX, y: SY + 6 + p * 17, height: 10, fill: p % 2 ? C.lteal : C.teal }),
      errs: pulses.filter((q) => q.pass === p && q.err).map((q) => ({ k: p % 2 ? PASS - 1 - q.k : q.k, n: h.mk("rect", { y: SY + 4 + p * 17, width: 5, height: 14, fill: C.coral }) })) }));
    const cons = svg.appendChild(document.createElementNS(NS, "g"));
    mk("path", { d: `M${TX + RW + 20},${SY + 36} h46 m-9,-6 l9,6 l-9,6`, stroke: C.mute, "stroke-width": 2.5, fill: "none" }, cons);
    mk("rect", { x: TX + RW + 84, y: SY + 28, width: 230, height: 16, fill: C.teal }, cons);
    h.txt(TX + RW + 84, SY + 18, "HiFi read", { weight: 600, size: 16, parent: cons });
    h.txt(TX + RW + 84, SY + 66, "15–25 kb, >99.9% accurate", { size: 14.5, parent: cons });
    const SPIN = 0.72;
    return (t) => {
      const u = clamp(t / SPIN), ev = u * NE, turns = u * 2; // two turns of the loop = four passes
      seg.forEach((s) => s.n.setAttribute("stroke-dashoffset", (-(s.start + turns * 100) % 100).toFixed(2)));
      const ph = ev - Math.floor(ev), on = t < SPIN ? Math.sin(ph * Math.PI) : 0;
      const cur = pulses[Math.min(NE - 1, Math.floor(ev))];
      flash.setAttribute("fill", cur.n.getAttribute("fill")); h.op(flash, on * 0.75); flash.setAttribute("r", (14 + on * 10).toFixed(1));
      light.setAttribute("opacity", (0.2 + on * 0.12).toFixed(2));
      // free nucleotides wander (a sum of slow sines per dot), they do not fall
      nts.forEach((n, i) => { const a = t * 55, f1 = 0.6 + rnd(i, 1), f2 = 0.5 + rnd(i, 2), f3 = 1.3 + rnd(i, 3), f4 = 1.1 + rnd(i, 4);
        const wx = 0.62 * Math.sin(a * f1 + i * 1.7) + 0.38 * Math.sin(a * f3 + i * 4.1), wy = 0.62 * Math.sin(a * f2 + i * 2.9) + 0.38 * Math.cos(a * f4 + i * 0.7);
        h.set(n, { cx: WX + wx * 36, cy: (WY0 + WY1) / 2 - 8 + wy * 58 }); });
      { let d = ""; const ph2 = t * 260; for (let x = 30; x <= 270; x += 4) d += (x === 30 ? "M" : "L") + x + "," + (WY1 + 21 + Math.sin(x * 0.2 - ph2) * 6).toFixed(1); beam.setAttribute("d", d); }
      pulses.forEach((q, i) => h.op(q.n, i < ev ? 1 : 0));
      marks.forEach((m, p) => h.op(m, ev >= (p + 1) * PASS ? 0.9 : 0)); plab.forEach((l, p) => h.op(l, ev > p * PASS + 2 ? 1 : 0));
      h.op(slab, ev > 3 ? 1 : 0);
      rows.forEach((r, p) => { const pr = clamp((ev - p * PASS) / PASS);
        h.set(r.bar, { width: RW * pr }); r.errs.forEach((e) => { h.set(e.n, { x: TX + RW * (e.k + 0.5) / PASS }); h.op(e.n, pr > (e.k + 0.5) / PASS ? 1 : 0); }); });
      h.op(cons, prog(t, 0.8, 0.9));
    };
  }
  hifi.view = "0 0 1200 292";
  hifi.steps = [[0.05, "1 · One molecule"], [0.3, "2 · Round the loop"], [0.7, "3 · Four passes"], [0.95, "4 · Consensus"]];
  hifi.stages = [[0, "<b>One polymerase, one DNA molecule</b>, at the bottom of a well. Laser light passes under the glass; the well is too narrow for it to enter, so only the floor is lit."],
    [0.06, "Dye-tagged bases drift in and out. Only a base the polymerase <b>holds</b> to add stays in the lit floor long enough to glow: a <b>pulse</b>."],
    [0.18, "The template is a <b>closed loop</b>: forward strand, hairpin, reverse strand, hairpin. The polymerase just keeps going."],
    [0.36, "Each lap gives another <b>pass</b> over the same insert. A single pass has ~10–15% errors (coral), at random places."],
    [0.72, "Line the passes up: the errors fall in different places each time."],
    [0.8, "<b>Consensus.</b> A majority vote at each position removes them: one long, accurate HiFi read."]];
  hifi.duration = 24000;

  // ───────────────────────── 6 · Nanopore ─────────────────────────
  function nanopore(svg, h) {
    const SEQ = "GATCGTTACAGGCTAAAAAAAGTCCATGCGATTGACCTAG".split(""), N = SEQ.length, PX = 150, PORE = 168, STEP = 21;
    h.txt(30, 26, "One strand, one pore", { fill: C.head, weight: 600, size: 16 });
    const clip = h.mk("clipPath", { id: "np-clip-" + Math.random().toString(36).slice(2) });
    mk("rect", { x: 100, y: 36, width: 100, height: 226 }, clip);
    const strand = h.mk("g", { "clip-path": `url(#${clip.id})` });
    const bases = SEQ.map((b) => { const g = mk("g", {}, strand); mk("rect", { x: -9, y: -9, width: 18, height: 18, rx: 4, fill: BASE[b] }, g);
      const tx = mk("text", { x: 0, y: 5, "text-anchor": "middle", "font-size": 13, "font-weight": 700, fill: C.bg, "font-family": "ui-monospace, Menlo, monospace" }, g); tx.textContent = b; return g; });
    h.mk("rect", { x: 20, y: 150, width: 84, height: 34, rx: 6, fill: C.line }); h.mk("rect", { x: 196, y: 150, width: 84, height: 34, rx: 6, fill: C.line });
    h.mk("path", { d: "M104,128 h34 l6,78 h-34 z", fill: C.plum }); h.mk("path", { d: "M196,128 h-34 l-6,78 h34 z", fill: C.plum });
    h.mk("path", { d: "M112,96 a38,20 0 0 1 26,-18 v36 a38,20 0 0 1 -26,-18 z", fill: C.gold }); h.mk("path", { d: "M188,96 a38,20 0 0 0 -26,-18 v36 a38,20 0 0 0 26,-18 z", fill: C.gold });
    h.txt(206, 92, "motor: feeds the", { size: 12.5, fill: C.gold }); h.txt(206, 108, "strand through", { size: 12.5, fill: C.gold });
    h.txt(206, 222, "pore", { size: 12.5, fill: C.lplum }); h.txt(24, 204, "membrane", { size: 12.5, fill: C.mute });
    h.mk("path", { d: `M118,${PORE - 10} h-22 m0,20 h22`, stroke: C.coral, "stroke-width": 2, fill: "none" });
    h.txt(14, PORE - 16, "sensed here:", { size: 12, fill: C.coral }); h.txt(14, PORE - 2, "several bases", { size: 12, fill: C.coral });
    // trace
    const TX = 330, TW = 840, TY0 = 50, TH = 96, SW = TW / N, SPB = 6;
    h.txt(TX, 26, "Current through the pore", { fill: C.head, weight: 600, size: 16 });
    h.mk("path", { d: `M${TX},${TY0 - 6} V${TY0 + TH + 6} H${TX + TW}`, stroke: C.mute, "stroke-width": 1.5, fill: "none" });
    const trace = h.mk("polyline", { fill: "none", stroke: C.coral, "stroke-width": 2, "stroke-linejoin": "round" });
    const level = (i) => { let k = 0; for (let j = -2; j <= 2; j++) k = k * 4 + "ACGT".indexOf(SEQ[clamp(i + j, 0, N - 1)]); return 0.1 + 0.8 * rnd(k, 7); };
    const pts = []; for (let i = 0; i < N; i++) for (let s = 0; s < SPB; s++) pts.push([TX + (i + s / SPB) * SW, TY0 + TH * (1 - level(i)) + (rnd(i * SPB + s, 3) - 0.5) * 7]);
    const hs = SEQ.join("").indexOf("AAAAAAA"), hl = 7;
    const brace = svg.appendChild(document.createElementNS(NS, "g"));
    mk("path", { d: `M${TX + (hs + 2) * SW},${TY0 + TH + 12} v6 H${TX + (hs + hl - 2) * SW} v-6`, stroke: C.gold, "stroke-width": 2, fill: "none" }, brace);
    h.txt(TX + (hs + hl / 2) * SW, TY0 + TH + 36, "flat: the same bases in the pore. How many?", { anchor: "middle", size: 13.5, fill: C.gold, parent: brace });
    h.txt(TX, 204, "True sequence", { size: 13, fill: C.mute }); h.txt(TX, 236, "Basecalled", { size: 13, fill: C.mute });
    const LX = TX + 110, LW = (TW - 110) / N;
    const truth = SEQ.map((b, i) => h.txt(LX + (i + 0.5) * LW, 205, b, { anchor: "middle", mono: true, size: 15, weight: 700, fill: BASE[b] }));
    // the basecaller drops one A of the homopolymer
    const called = SEQ.map((b, i) => h.txt(LX + (i + 0.5) * LW, 237, i === hs + 3 ? "–" : b, { anchor: "middle", mono: true, size: 15, weight: 700, fill: i === hs + 3 ? C.coral : BASE[b] }));
    const verdict = h.txt(LX + (hs + hl / 2) * LW, 258, "7 A's read as 6: a one-base deletion", { anchor: "middle", size: 13.5, fill: C.coral, weight: 600 });
    return (t) => {
      const u = clamp(t / 0.9) * N;
      bases.forEach((g, i) => g.setAttribute("transform", `translate(${PX},${(PORE - (i - u) * STEP).toFixed(1)})`));
      const n = Math.min(pts.length, Math.floor(u * SPB));
      trace.setAttribute("points", pts.slice(0, Math.max(n, 1)).map((p) => p[0].toFixed(1) + "," + p[1].toFixed(1)).join(" "));
      truth.forEach((x, i) => h.op(x, i < u ? 1 : 0.12)); called.forEach((x, i) => h.op(x, i < u - 3 ? 1 : 0));
      h.op(brace, u > hs + 3 ? 1 : 0); h.op(verdict, u > hs + hl + 4 ? 1 : 0);
    };
  }
  nanopore.view = "0 0 1200 266";
  nanopore.steps = [[0.05, "1 · Thread"], [0.25, "2 · Signal"], [0.52, "3 · A homopolymer"], [0.97, "4 · Basecalled"]];
  nanopore.stages = [[0, "<b>Thread.</b> A motor protein feeds a single strand through a protein pore, base by base. No copying, no light."],
    [0.1, "<b>Signal.</b> Ions flow through the pore too. The bases inside partly block them, so the <b>current</b> changes as the strand moves."],
    [0.25, "Each level is set by the handful of bases in the narrowest part, not one base: a neural network <b>basecalls</b> the trace."],
    [0.4, "<b>A homopolymer.</b> AAAAAAA: the same bases stay in the pore, so the level does not change."],
    [0.62, "The only clue to its length is <b>how long</b> the flat stretch lasts, and the strand does not move at a perfectly even speed."],
    [0.9, "Result: the read is right almost everywhere, but one A short. That is the typical Nanopore error, an <b>indel in a homopolymer</b>."]];
  nanopore.duration = 26000;

  const ANIMS = { library, cluster, sbs, paired, hifi, nanopore };
  const ctl = new Map();

  function init(el) {
    const A = ANIMS[el.dataset.anim];
    if (!A) { el.textContent = "Unknown animation: " + el.dataset.anim; return; }
    el.innerHTML = `<svg viewBox="${A.view}" role="img" aria-label="Animation: ${el.dataset.anim}" fill="${C.text}" font-family="Inter, system-ui, sans-serif"></svg>
      <div class="repl-bar"><button type="button" data-a="play" class="active">⏸ Pause</button>${A.steps.map(([at, s]) => `<button type="button" data-step="${at}">${s}</button>`).join("")}
      <input type="range" min="0" max="1000" value="0" aria-label="Animation timeline"><div class="repl-caption"></div></div>`;
    const svg = el.querySelector("svg"), playBtn = el.querySelector('[data-a="play"]'), slider = el.querySelector("input"), cap = el.querySelector(".repl-caption");
    slider.addEventListener("keydown", (e) => e.stopPropagation());
    const draw = A(svg, helpers(svg));
    let t = 0, playing = false, raf = null, last = null, hold = 0;
    const render = (u) => { t = clamp(u); slider.value = Math.round(t * 1000); draw(t); let m = A.stages[0][1]; for (const [at, s] of A.stages) if (t >= at) m = s; cap.innerHTML = m; };
    const tick = (ts) => {
      if (!playing) return;
      if (last !== null) { const dt = ts - last; if (t >= 1) { hold += dt; if (hold > 3500) { hold = 0; t = 0; } } else t = Math.min(1, t + dt / A.duration); }
      last = ts; render(t); raf = requestAnimationFrame(tick);
    };
    const play = () => { if (playing) return; playing = true; last = null; playBtn.textContent = "⏸ Pause"; playBtn.classList.add("active"); raf = requestAnimationFrame(tick); };
    const pause = () => { playing = false; if (raf) cancelAnimationFrame(raf); raf = null; playBtn.textContent = "▶ Play"; playBtn.classList.remove("active"); };
    playBtn.addEventListener("click", () => (playing ? pause() : (t >= 1 && (t = 0), play())));
    el.querySelectorAll("[data-step]").forEach((b) => b.addEventListener("click", () => { pause(); render(Number(b.dataset.step)); }));
    slider.addEventListener("input", () => { pause(); render(Number(slider.value) / 1000); });
    ctl.set(el, { play, pause, render });
    render(0); play();
  }

  window.MET995_ANIM = {
    enter(slide) { slide.querySelectorAll(".widget-anim").forEach((el) => { if (!el.dataset.ready) { el.dataset.ready = "1"; init(el); } else { const c = ctl.get(el); if (c) { c.render(0); c.play(); } } }); },
    leave(slide) { slide?.querySelectorAll(".widget-anim").forEach((el) => ctl.get(el)?.pause()); },
    get: (el) => ctl.get(el),
  };
})();
