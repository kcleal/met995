"""Day 3 drawings added 2026-12-16 (dark palette, hand-editable afterwards):
sanger_method, cytosine_methyl, target_capture, target_amplicon, rnaseq_cdna, droplet_capture,
spatial_spots, umi_consensus.

    python3 src/figures/day3_extra.py

Re-running overwrites hand edits to those files.
"""
import math, random
from pathlib import Path
OUT = Path(__file__).resolve().parents[2] / "slides_md" / "figures"
BG, INK, MUTED, LINE, CARD = "#12191f", "#e6ecef", "#9aa8b2", "#3a4650", "#1b252d"
TEAL, GOLD, PLUM, CORAL, GREY, HEAD = "#5cc4be", "#e9a23b", "#b3a4e6", "#e76f51", "#6f7f8a", "#cfe3ea"
BASE = {"A": "#5cc46a", "C": "#5aa2e6", "G": "#e9a23b", "T": "#e76f51"}
HEADER = '''<?xml version="1.0" encoding="UTF-8"?>
<!-- %s (day3). Drawn for the dark slide background (#12191f); edit freely in Inkscape. -->
<svg xmlns="http://www.w3.org/2000/svg" class="diagram" viewBox="0 0 %d %d" fill="#e6ecef" font-family="Inter, system-ui, sans-serif" font-size="15">
<defs>
<marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#9aa8b2"/></marker>
<marker id="ahc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#e76f51"/></marker>
</defs>
'''


def save(name, title, w, h, body):
    (OUT / f"{name}.svg").write_text(HEADER % (title, w, h) + "\n".join(body) + "\n</svg>\n")
    print("wrote", f"slides_md/figures/{name}.svg")


def T(x, y, s, fill=INK, size=15, weight=400, anchor="start", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'


def lines(x, y, rows, fill=INK, size=15, dy=20, anchor="start", weight=400):
    return [T(x, y + i * dy, r, fill, size, weight, anchor) for i, r in enumerate(rows)]


def arrow(x1, y1, x2, y2, col=MUTED, w=2.5):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{w}" marker-end="url(#{"ahc" if col == CORAL else "ah"})"/>'


def step(x, y, n, title, col=HEAD):
    return [f'<circle cx="{x + 13}" cy="{y - 6}" r="13" fill="{col}"/>', T(x + 13, y - 1, n, BG, 15, 700, "middle"), T(x + 34, y, title, col, 17, 600)]


# ───────────────────────── Sanger ─────────────────────────
def sanger():
    o = []
    new = "GATCCATG"                      # the strand being made, 5'→3'
    # 1 · the reaction
    o += step(20, 30, "1", "Copy the template; some copies stop early")
    o.append(T(20, 62, "template", MUTED, 14)); o.append(f'<rect x="100" y="50" width="380" height="12" rx="3" fill="{GREY}"/>')
    o.append(T(20, 86, "primer", MUTED, 14)); o.append(f'<rect x="100" y="74" width="110" height="12" rx="3" fill="{HEAD}"/>')
    o.append(arrow(214, 80, 262, 80)); o.append(T(270, 85, "polymerase adds bases", MUTED, 14))
    o += lines(20, 116, ["Mixed in: a few <tspan font-weight='700'>terminator</tspan> bases (ddA, ddC, ddG, ddT),", "each with its own dye. Once one is added, that copy stops."], INK, 14, 19)
    y0 = 152
    for i, b in enumerate(new):
        y = y0 + i * 20
        o.append(f'<rect x="100" y="{y}" width="{110 + i * 30}" height="11" rx="3" fill="{HEAD}" opacity="0.8"/>')
        o.append(f'<rect x="{210 + i * 30}" y="{y - 3}" width="26" height="17" rx="4" fill="{BASE[b]}"/>')
        o.append(T(223 + i * 30, y + 11, b, BG, 14, 700, "middle"))
    o.append(T(20, y0 + 11, "shortest", MUTED, 14)); o.append(T(20, y0 + 7 * 20 + 11, "longest", MUTED, 14))
    o.append(T(100, 326, "One fragment for every position, each ending in a coloured base", MUTED, 14))
    # 2 · the gel
    gx = 560
    o += step(gx, 30, "2", "Sort the fragments by length")
    o.append(f'<rect x="{gx + 20}" y="50" width="240" height="262" rx="8" fill="{CARD}" stroke="{LINE}" stroke-width="1.5"/>')
    for k, b in enumerate("ACGT"):
        o.append(T(gx + 56 + k * 56, 72, b, BASE[b], 17, 700, "middle"))
    for i, b in enumerate(new):
        y = 290 - i * 27
        k = "ACGT".index(b)
        o.append(f'<rect x="{gx + 34 + k * 56}" y="{y}" width="44" height="9" rx="3" fill="{BASE[b]}"/>')
    o.append(arrow(gx + 284, 110, gx + 284, 296)); o.append(T(gx + 296, 200, "short", MUTED, 14)); o.append(T(gx + 296, 218, "fragments", MUTED, 14)); o.append(T(gx + 296, 236, "travel", MUTED, 14)); o.append(T(gx + 296, 254, "furthest", MUTED, 14))
    o.append(T(gx + 140, 330, "a gel: one lane per terminator", MUTED, 14, 400, "middle"))
    # 3 · reading
    rx = 930
    o += step(rx, 30, "3", "Read from the bottom up")
    for i, b in enumerate(new):
        y = 299 - i * 27
        o.append(T(rx + 40, y, b, BASE[b], 20, 700, "middle", 'font-family="ui-monospace, Menlo, monospace"'))
    o.append(arrow(rx + 70, 296, rx + 70, 104))
    o += lines(rx + 90, 150, ["Each band is one", "base longer than", "the one below it.", "", "Bottom to top:"], INK, 14, 19)
    o.append(T(rx + 90, 250, "GATCCATG", TEAL, 19, 700, extra='font-family="ui-monospace, Menlo, monospace"'))
    o.append(T(rx + 90, 274, "the new strand, 5′ → 3′", MUTED, 14))
    save("sanger_method", "Sanger sequencing: chain termination, a gel, and reading the bases", 1200, 340, o)


# ───────────────────────── cytosine and 5-methylcytosine ─────────────────────────
def cytosine():
    o = []
    R = 52

    def mol(cx, cy, methyl, title):
        v = {n: (cx + R * math.cos(math.radians(a)), cy - R * math.sin(math.radians(a))) for n, a in
             [("C4", 90), ("C5", 30), ("C6", -30), ("N1", -90), ("C2", -150), ("N3", 150)]}
        ring = ["C4", "C5", "C6", "N1", "C2", "N3"]
        s = []
        for a, b in zip(ring, ring[1:] + ring[:1]):
            s.append(f'<line x1="{v[a][0]:.1f}" y1="{v[a][1]:.1f}" x2="{v[b][0]:.1f}" y2="{v[b][1]:.1f}" stroke="{INK}" stroke-width="3"/>')
        for a, b in [("C5", "C6"), ("N3", "C4")]:   # double bonds: a second line, moved towards the centre
            (x1, y1), (x2, y2) = v[a], v[b]
            f = 0.84
            s.append(f'<line x1="{cx + (x1 - cx) * f:.1f}" y1="{cy + (y1 - cy) * f:.1f}" x2="{cx + (x2 - cx) * f:.1f}" y2="{cy + (y2 - cy) * f:.1f}" stroke="{INK}" stroke-width="3"/>')
        # substituents
        x, y = v["C4"]; s.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y - 30}" stroke="{INK}" stroke-width="3"/>'); s.append(T(x, y - 38, "NH₂", INK, 19, 600, "middle"))
        x, y = v["C2"]
        for d in (-3.5, 3.5):
            s.append(f'<line x1="{x:.1f}" y1="{y + d:.1f}" x2="{x - 30:.1f}" y2="{y + 17 + d:.1f}" stroke="{INK}" stroke-width="3"/>')
        s.append(T(x - 44, y + 30, "O", INK, 19, 600, "middle"))
        x, y = v["N1"]; s.append(f'<line x1="{x}" y1="{y + 12}" x2="{x}" y2="{y + 40}" stroke="{MUTED}" stroke-width="3" stroke-dasharray="5 4"/>'); s.append(T(x, y + 58, "to the DNA backbone", MUTED, 14, 400, "middle"))
        for n in ("N1", "N3"):
            x, y = v[n]; s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="{BG}"/>'); s.append(T(f"{x:.1f}", f"{y + 7:.1f}", "N", INK, 19, 600, "middle"))
        x, y = v["C5"]
        if methyl:
            s.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + 30:.1f}" y2="{y - 17:.1f}" stroke="{CORAL}" stroke-width="4"/>')
            s.append(f'<rect x="{x + 32:.1f}" y="{y - 40:.1f}" width="56" height="30" rx="8" fill="{CORAL}"/>'); s.append(T(f"{x + 60:.1f}", f"{y - 19:.1f}", "CH₃", BG, 19, 700, "middle"))
            s.append(T(f"{x + 60:.1f}", f"{y + 8:.1f}", "methyl group", CORAL, 14, 600, "middle")); s.append(T(f"{x + 60:.1f}", f"{y + 26:.1f}", "on carbon 5", CORAL, 14, 400, "middle"))
        else:
            s.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x + 24:.1f}" y2="{y - 14:.1f}" stroke="{INK}" stroke-width="3"/>'); s.append(T(f"{x + 34:.1f}", f"{y - 12:.1f}", "H", INK, 19, 600, "middle"))
        s.append(T(cx, 26, title, HEAD, 18, 600, "middle"))
        return s
    o += mol(150, 150, False, "Cytosine (C)")
    o.append(arrow(268, 150, 338, 150)); o.append(T(303, 138, "DNMT", MUTED, 14, 400, "middle"))
    o += mol(460, 150, True, "5-methylcytosine (5mC)")
    o.append(T(330, 292, "Both pair with G: the sequence does not change", HEAD, 15, 600, "middle"))
    save("cytosine_methyl", "Cytosine and 5-methylcytosine", 660, 304, o)


# ───────────────────────── hybrid capture ─────────────────────────
def frag(x, y, w, col=GREY, h=8):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{col}"/>'


def target_frag(x, y, w, t0, tw):
    """A library fragment (grey) that contains part of the target (gold)."""
    return frag(x, y, w) + f'<rect x="{x + t0}" y="{y}" width="{tw}" height="8" fill="{GOLD}"/>'


def capture():
    o = []
    random.seed(4)
    W = 290
    titles = ["A library of the whole genome", "Add baits", "Pull the baits out with a magnet", "Sequence what is left"]
    for i, t in enumerate(titles):
        o += step(12 + i * 300, 30, str(i + 1), t)
    # 1 · library: mostly grey fragments, a few carrying the target
    for k in range(13):
        x, y, w = 24 + random.randint(0, 150), 56 + k * 15, random.randint(70, 110)
        o.append(target_frag(x, y, w, 20, 46) if k in (3, 8, 11) else frag(x, y, w))
    o += lines(24, 272, ["Every fragment of the genome.", "Only a few contain the", "exon we want (gold)."], INK, 14, 19)
    # 2 · baits
    x0 = 320
    o.append(frag(x0 + 40, 70, 70, PLUM)); o.append(f'<circle cx="{x0 + 36}" cy="74" r="7" fill="{CORAL}"/>')
    o.append(T(x0 + 122, 79, "a bait", PLUM, 14, 600))
    o += lines(x0 + 4, 108, ["A short piece of DNA, made to", "order, that matches the exon.", "Each carries a tag (coral) that", "a magnetic bead can grip."], INK, 14, 19)
    for k, yy in enumerate((200, 228, 256)):
        xx = x0 + 20 + k * 26
        o.append(target_frag(xx, yy, 100, 22, 46)); o.append(frag(xx + 16, yy - 10, 58, PLUM)); o.append(f'<circle cx="{xx + 12}" cy="{yy - 6}" r="6" fill="{CORAL}"/>')
    o.append(frag(x0 + 170, 206, 80)); o.append(frag(x0 + 190, 262, 70))
    o.append(T(x0 + 4, 296, "Baits pair with matching fragments", MUTED, 14)); o.append(T(x0 + 4, 314, "(base pairing: Day 1)", MUTED, 14))
    # 3 · beads and magnet
    x0 = 620
    o.append(f'<path d="M{x0 + 40},56 V214 a50,50 0 0,0 100,0 V56" fill="none" stroke="{HEAD}" stroke-width="2.5"/>')
    o.append(f'<rect x="{x0 + 150}" y="134" width="34" height="96" rx="4" fill="{CORAL}"/>'); o.append(T(x0 + 194, 186, "magnet", CORAL, 14, 600))
    for k, yy in enumerate((150, 180, 210)):
        o.append(f'<circle cx="{x0 + 126}" cy="{yy}" r="10" fill="#55646f" stroke="{HEAD}" stroke-width="1.5"/>')
        o.append(f'<line x1="{x0 + 70}" y1="{yy}" x2="{x0 + 116}" y2="{yy}" stroke="{GOLD}" stroke-width="6"/>'); o.append(f'<line x1="{x0 + 80}" y1="{yy - 7}" x2="{x0 + 114}" y2="{yy - 7}" stroke="{PLUM}" stroke-width="5"/>')
    for k in range(5):
        o.append(frag(x0 + 52 + (k % 2) * 24, 66 + k * 13, 46, GREY, 6))
    o.append(arrow(x0 + 90, 62, x0 + 90, 40, MUTED)); o.append(T(x0 + 200, 76, "everything", MUTED, 14)); o.append(T(x0 + 200, 94, "else is", MUTED, 14)); o.append(T(x0 + 200, 112, "washed away", MUTED, 14))
    o += lines(x0 + 4, 296, ["Bead grips tag, bait holds fragment,", "magnet holds bead"], MUTED, 14, 18)
    # 4 · coverage
    x0 = 920
    reads = [(s, s + random.randint(60, 90)) for s in [random.randint(x0 + 20, x0 + 180) for _ in range(40)]]
    base = 170
    pts = [(x, base - 2.6 * sum(1 for s, e in reads if s <= x <= e)) for x in range(x0 + 10, x0 + 271, 3)]
    sm = [(x, sum(p[1] for p in pts[max(0, i - 4):i + 5]) / len(pts[max(0, i - 4):i + 5])) for i, (x, _) in enumerate(pts)]
    o.append(f'<path d="M{x0 + 10},{base} ' + " ".join(f"L{x},{y:.1f}" for x, y in sm) + f' L{x0 + 270},{base} z" fill="{TEAL}" opacity="0.6"/>')
    o.append(T(x0 + 10, 66, "coverage", MUTED, 14))
    o.append(f'<line x1="{x0 + 10}" y1="190" x2="{x0 + 270}" y2="190" stroke="{GREY}" stroke-width="4"/>'); o.append(f'<rect x="{x0 + 90}" y="181" width="100" height="18" fill="{GOLD}"/>'); o.append(T(x0 + 140, 195, "exon", BG, 14, 700, "middle"))
    o += lines(x0 + 4, 232, ["Reads pile up over the exon,", "highest in the middle and", "spilling past its edges.", "Coverage is uneven."], INK, 14, 19)
    for i in (1, 2, 3):
        o.append(f'<line x1="{i * 300 + 4}" y1="46" x2="{i * 300 + 4}" y2="320" stroke="{LINE}" stroke-width="1.5"/>')
    save("target_capture", "Hybrid capture in four steps", 1210, 326, o)


def amplicon():
    o = []
    o += step(12, 30, "1", "Two primers mark the target"); o += step(420, 30, "2", "PCR copies only what lies between them"); o += step(850, 30, "3", "Sequence the copies")
    # 1
    o.append(f'<line x1="20" y1="100" x2="380" y2="100" stroke="{GREY}" stroke-width="5"/>'); o.append(f'<rect x="140" y="91" width="130" height="18" fill="{GOLD}"/>'); o.append(T(205, 105, "target", BG, 14, 700, "middle"))
    o.append(f'<line x1="100" y1="124" x2="150" y2="124" stroke="{CORAL}" stroke-width="5" marker-end="url(#ahc)"/>'); o.append(f'<line x1="310" y1="124" x2="260" y2="124" stroke="{CORAL}" stroke-width="5" marker-end="url(#ahc)"/>')
    o.append(T(205, 146, "primer pair", CORAL, 14, 600, "middle"))
    o += lines(20, 186, ["A primer is a short piece of DNA that", "tells the polymerase where to start.", "One on each side of the target."], INK, 14, 19)
    # 2
    for k in range(9):
        o.append(f'<line x1="520" y1="{70 + k * 13}" x2="730" y2="{70 + k * 13}" stroke="{TEAL}" stroke-width="7"/>')
    o += lines(430, 210, ["Each cycle doubles the number of copies.", "Works from tiny or damaged samples."], INK, 14, 19)
    # 3
    x0 = 860
    o.append(f'<path d="M{x0 + 90},150 V80 H{x0 + 250} V150 z" fill="{TEAL}" opacity="0.6"/>'); o.append(f'<line x1="{x0}" y1="150" x2="{x0 + 330}" y2="150" stroke="{GREY}" stroke-width="1.5"/>')
    o.append(T(x0, 70, "coverage", MUTED, 14))
    o.append(f'<line x1="{x0}" y1="170" x2="{x0 + 330}" y2="170" stroke="{GREY}" stroke-width="4"/>'); o.append(f'<rect x="{x0 + 105}" y="161" width="130" height="18" fill="{GOLD}"/>')
    o += lines(x0, 210, ["A block: full depth between the primers,", "nothing outside. Every read starts and", "ends at the same base."], INK, 14, 19)
    for x in (406, 836):
        o.append(f'<line x1="{x}" y1="46" x2="{x}" y2="256" stroke="{LINE}" stroke-width="1.5"/>')
    save("target_amplicon", "Amplicon sequencing in three steps", 1210, 262, o)


# ───────────────────────── RNA-seq: making cDNA ─────────────────────────
def rnaseq():
    o = []
    RNA, DNA = CORAL, TEAL
    xs = [12, 318, 624, 930]
    for i, t in enumerate(["Pick out the mRNA", "Copy RNA into DNA", "Make a library, sequence", "Align and count"]):
        o += step(xs[i], 30, str(i + 1), t)
    def wavy(x0, x1, y, col, w=5):
        d = f"M{x0},{y}" + "".join(f" q7,{-6 if k % 2 == 0 else 6} 14,0" for k in range(int((x1 - x0) / 14)))
        return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
    # 1
    x0 = xs[0] + 8
    o.append(wavy(x0, x0 + 170, 76, RNA)); o.append(T(x0 + 176, 81, "AAAAAA", RNA, 15, 700, extra='font-family="ui-monospace, Menlo, monospace"'))
    o.append(T(x0, 104, "mRNA, with its poly-A tail", RNA, 14, 600))
    for k in range(3):
        o.append(wavy(x0 + 10 + k * 20, x0 + 120 + k * 30, 140 + k * 18, GREY, 4))
    o.append(T(x0, 204, "ribosomal RNA: over 80% of the", MUTED, 14)); o.append(T(x0, 222, "RNA in a cell, and not wanted", MUTED, 14))
    o += lines(x0, 256, ["Keep RNA with a poly-A tail,", "or remove the ribosomal RNA."], INK, 14, 19)
    # 2
    x0 = xs[1] + 8
    o.append(wavy(x0, x0 + 170, 76, RNA)); o.append(T(x0 + 176, 81, "AAAAAA", RNA, 15, 700, extra='font-family="ui-monospace, Menlo, monospace"'))
    o.append(T(x0 + 176, 104, "TTTTTT", DNA, 15, 700, extra='font-family="ui-monospace, Menlo, monospace"')); o.append(T(x0 + 176, 122, "primer", DNA, 13, 400))
    o.append(f'<line x1="{x0 + 172}" y1="98" x2="{x0 + 92}" y2="98" stroke="{DNA}" stroke-width="5"/>')
    o.append(f'<ellipse cx="{x0 + 78}" cy="98" rx="20" ry="13" fill="{GOLD}"/>'); o.append(arrow(x0 + 54, 98, x0 + 22, 98, MUTED))
    o.append(T(x0 + 78, 132, "reverse transcriptase", GOLD, 14, 600, "middle"))
    o += lines(x0, 166, ["An enzyme that reads RNA and", "writes DNA. It starts from a", "primer on the tail and makes", "<tspan font-weight='700'>complementary DNA: cDNA</tspan>."], INK, 14, 19)
    o.append(f'<line x1="{x0}" y1="262" x2="{x0 + 200}" y2="262" stroke="{DNA}" stroke-width="5"/>'); o.append(f'<line x1="{x0}" y1="272" x2="{x0 + 200}" y2="272" stroke="{DNA}" stroke-width="5" opacity="0.6"/>')
    o.append(T(x0 + 208, 272, "cDNA", DNA, 14, 600)); o.append(T(x0, 296, "A sequencer reads DNA, not RNA", MUTED, 14))
    # 3
    x0 = xs[2] + 8
    for k, (a, w) in enumerate([(0, 70), (80, 60), (150, 70)]):
        o.append(f'<rect x="{x0 + a}" y="70" width="{w}" height="10" rx="3" fill="{DNA}"/>')
    o.append(T(x0, 104, "fragment the cDNA", MUTED, 14))
    for k in range(3):
        y = 130 + k * 20
        o.append(f'<rect x="{x0 + k * 26}" y="{y}" width="26" height="10" rx="3" fill="{PLUM}"/><rect x="{x0 + 26 + k * 26}" y="{y}" width="80" height="10" fill="{DNA}"/><rect x="{x0 + 106 + k * 26}" y="{y}" width="26" height="10" rx="3" fill="{PLUM}"/>')
    o.append(T(x0, 210, "add adapters: an ordinary library", MUTED, 14))
    o += lines(x0, 250, ["Sequenced on Illumina like any", "other library: 20–50 million", "read pairs per sample."], INK, 14, 19)
    # 4
    x0 = xs[3] + 8
    ex = [(0, 60), (110, 50), (200, 70)]
    o.append(f'<line x1="{x0}" y1="170" x2="{x0 + 270}" y2="170" stroke="{GREY}" stroke-width="3"/>')
    for a, w in ex:
        o.append(f'<rect x="{x0 + a}" y="161" width="{w}" height="18" fill="{GOLD}"/>')
    o.append(T(x0 + 135, 198, "a gene: three exons, two introns", MUTED, 14, 400, "middle"))
    random.seed(2)
    for k in range(4):
        for a, w in ex:
            s = x0 + a + random.randint(0, max(1, w - 34)); o.append(f'<rect x="{s}" y="{76 + k * 14}" width="32" height="8" rx="2" fill="{HEAD}"/>')
    for (a, w), (a2, w2), y in [(ex[0], ex[1], 132), (ex[1], ex[2], 146)]:
        o.append(f'<rect x="{x0 + a + w - 18}" y="{y}" width="18" height="8" fill="{HEAD}"/><rect x="{x0 + a2}" y="{y}" width="16" height="8" fill="{HEAD}"/><line x1="{x0 + a + w}" y1="{y + 4}" x2="{x0 + a2}" y2="{y + 4}" stroke="{HEAD}" stroke-width="1.5"/>')
    o.append(T(x0, 66, "reads", MUTED, 14))
    o += lines(x0, 232, ["Reads land on exons; some span", "a splice junction (thin line).", "<tspan font-weight='700'>Count the reads per gene.</tspan>"], INK, 14, 19)
    for i in (1, 2, 3):
        o.append(f'<line x1="{xs[i] - 8}" y1="46" x2="{xs[i] - 8}" y2="300" stroke="{LINE}" stroke-width="1.5"/>')
    save("rnaseq_cdna", "Short-read RNA-seq: from mRNA to cDNA to counts", 1220, 306, o)


# ───────────────────────── droplets ─────────────────────────
def droplets():
    o = []
    CH = "#22303a"
    o.append(T(20, 26, "Making droplets", HEAD, 17, 600))
    # channels: beads + cells from the left, oil from above and below, droplets leave to the right
    o.append(f'<rect x="20" y="118" width="330" height="56" fill="{CH}"/><rect x="300" y="46" width="56" height="200" fill="#3b3320"/><rect x="350" y="118" width="400" height="56" fill="#3b3320"/>')
    o.append(T(328, 40, "oil", GOLD, 14, 600, "middle")); o.append(arrow(328, 52, 328, 96, GOLD)); o.append(arrow(328, 240, 328, 196, GOLD))
    o.append(T(20, 108, "cells and barcoded beads, in water", MUTED, 14))
    def bead(x, y, col): return f'<circle cx="{x}" cy="{y}" r="11" fill="{col}"/>'
    def cell(x, y): return f'<circle cx="{x}" cy="{y}" r="9" fill="{BG}" stroke="{TEAL}" stroke-width="3"/><circle cx="{x}" cy="{y}" r="3.5" fill="{TEAL}"/>'
    cols = [PLUM, CORAL, "#5aa2e6", "#5cc46a", GOLD]
    for k, x in enumerate((60, 150, 240)):
        o.append(bead(x, 136, cols[k])); o.append(cell(x + 40, 158))
    for k, x in enumerate((430, 540, 650)):
        o.append(f'<ellipse cx="{x}" cy="146" rx="40" ry="25" fill="{CH}" stroke="{HEAD}" stroke-width="2"/>')
        o.append(bead(x - 13, 146, cols[k + 2] if k < 2 else PLUM)); o.append(cell(x + 17, 146))
    o.append(arrow(700, 146, 742, 146))
    o.append(T(540, 200, "each droplet: one cell and one bead", INK, 14, 600, "middle"))
    o += lines(20, 272, ["Inside the droplet the cell bursts and its mRNA sticks to the bead.", "Every bead has its own barcode, so every cell gets its own label."], INK, 14, 19)
    # the bead's oligo
    x0 = 800
    o.append(T(x0, 26, "On every bead: millions of these", HEAD, 17, 600))
    o.append(bead(x0 + 14, 96, PLUM))
    parts = [("adapter", 62, GREY), ("cell barcode", 104, PLUM), ("UMI", 52, GOLD), ("TTTTTT", 66, TEAL)]
    x = x0 + 28
    for lab, w, col in parts:
        o.append(f'<rect x="{x}" y="86" width="{w}" height="20" fill="{col}"/>'); o.append(T(x + w / 2, 101, lab, BG, 13, 700, "middle")); x += w
    o.append(T(x - 33, 78, "AAAAAA", CORAL, 14, 700, "middle", 'font-family="ui-monospace, Menlo, monospace"'))
    o.append(f'<path d="M{x + 2},73 q8,-7 16,0 q8,7 16,0 q8,-7 16,0 q8,7 16,0" fill="none" stroke="{CORAL}" stroke-width="5" stroke-linecap="round"/>'); o.append(T(x + 34, 56, "mRNA", CORAL, 14, 600, "middle"))
    o += lines(x0, 142, ["<tspan font-weight='700' fill='#b3a4e6'>Cell barcode</tspan>: the same on every strand", "of one bead. Says which cell.", "", "<tspan font-weight='700' fill='#e9a23b'>UMI</tspan>: a random tag, different on every", "strand. Says which molecule, so PCR", "copies are counted once.", "", "<tspan font-weight='700' fill='#5cc4be'>TTTTTT</tspan>: catches the poly-A tail."], INK, 14, 19)
    o.append(f'<line x1="778" y1="14" x2="778" y2="300" stroke="{LINE}" stroke-width="1.5"/>')
    save("droplet_capture", "Droplet single-cell RNA-seq: one cell and one barcoded bead per droplet", 1210, 306, o)


# ───────────────────────── spatial spots ─────────────────────────
def spatial():
    o = []
    random.seed(7)
    o.append(T(20, 26, "A slide covered in spots", HEAD, 17, 600))
    o.append(f'<rect x="20" y="44" width="470" height="236" rx="10" fill="{CARD}" stroke="{LINE}" stroke-width="2"/>')
    cols = ["#5aa2e6", PLUM, GOLD, "#5cc46a", CORAL, TEAL]
    spots = []
    for r in range(8):
        for c in range(15):
            x, y = 50 + c * 29 + (14 if r % 2 else 0), 70 + r * 26
            if x > 470: continue
            spots.append((x, y)); o.append(f'<circle cx="{x}" cy="{y}" r="9" fill="none" stroke="{GREY}" stroke-width="1.5"/>')
    # tissue section: a soft blob over the spots
    blob = "M120,90 C190,50 330,60 400,110 C450,150 430,230 360,250 C280,275 170,265 120,220 C80,180 80,120 120,90 z"
    o.append(f'<path d="{blob}" fill="{CORAL}" fill-opacity="0.22" stroke="{CORAL}" stroke-width="2"/>')
    o.append(T(255, 300, "a thin slice of tissue laid on top", CORAL, 14, 600, "middle"))
    sx, sy = 282, 174
    o.append(f'<circle cx="{sx}" cy="{sy}" r="11" fill="none" stroke="{HEAD}" stroke-width="3"/>')
    o.append(f'<path d="M{sx + 11},{sy - 4} L560,70 M{sx + 11},{sy + 4} L560,280" stroke="{HEAD}" stroke-width="1.2" stroke-dasharray="5 4" fill="none"/>')
    # zoom on one spot
    x0 = 560
    o.append(T(x0, 26, "One spot, from the side", HEAD, 17, 600))
    o.append(f'<rect x="{x0}" y="250" width="330" height="14" fill="#55646f"/>'); o.append(T(x0 + 165, 284, "glass slide", MUTED, 14, 400, "middle"))
    for cx in (x0 + 80, x0 + 180, x0 + 270):
        o.append(f'<ellipse cx="{cx}" cy="96" rx="52" ry="34" fill="{CORAL}" fill-opacity="0.22" stroke="{CORAL}" stroke-width="2"/><ellipse cx="{cx}" cy="96" rx="17" ry="12" fill="{CORAL}" fill-opacity="0.5"/>')
    o.append(T(x0 + 165, 54, "cells in the tissue release their mRNA", CORAL, 14, 600, "middle"))
    for k in range(9):
        px = x0 + 30 + k * 34
        o.append(f'<line x1="{px}" y1="250" x2="{px}" y2="236" stroke="{GREY}" stroke-width="4"/><line x1="{px}" y1="236" x2="{px}" y2="212" stroke="{PLUM}" stroke-width="4"/><line x1="{px}" y1="212" x2="{px}" y2="200" stroke="{GOLD}" stroke-width="4"/><line x1="{px}" y1="200" x2="{px}" y2="184" stroke="{TEAL}" stroke-width="4"/>')
        if k in (1, 3, 4, 6, 8):
            o.append(f'<path d="M{px},182 q-6,-7 0,-14 q6,-7 0,-14 q-6,-7 0,-14" fill="none" stroke="{CORAL}" stroke-width="3.5"/>')
    x1 = x0 + 350
    o += lines(x1, 190, ["poly-T: catches mRNA", "UMI", "<tspan font-weight='700'>spatial barcode</tspan>:", "the same for every probe", "in this spot, and", "different in every spot"], INK, 14, 18)
    o.append(f'<rect x="{x1 - 14}" y="180" width="8" height="12" fill="{TEAL}"/><rect x="{x1 - 14}" y="198" width="8" height="12" fill="{GOLD}"/><rect x="{x1 - 14}" y="216" width="8" height="12" fill="{PLUM}"/>')
    o += lines(x1, 70, ["A read's barcode says", "which spot it came", "from: where in the", "tissue that gene was on."], HEAD, 14, 18, weight=600)
    save("spatial_spots", "Spatial transcriptomics: barcoded spots under a tissue section", 1210, 306, o)


# ───────────────────────── UMIs ─────────────────────────
def umi():
    o = []
    random.seed(5)
    umis = [("#5aa2e6", False), (PLUM, True), ("#5cc46a", False)]
    o += step(12, 30, "1", "Tag each original molecule"); o += step(330, 30, "2", "PCR and sequence: errors appear"); o += step(770, 30, "3", "Group reads by tag and vote")
    W = 150
    def mol(x, y, col, mut, errs=(), w=W, op=1):
        s = f'<rect x="{x}" y="{y}" width="20" height="10" fill="{col}" opacity="{op}"/><rect x="{x + 20}" y="{y}" width="{w - 20}" height="10" fill="{GREY}" opacity="{op}"/>'
        if mut: s += f'<rect x="{x + 96}" y="{y - 3}" width="7" height="16" rx="2" fill="{GOLD}"/>'
        for e in errs: s += f'<rect x="{x + e}" y="{y - 2}" width="5" height="14" fill="{CORAL}"/>'
        return s
    for k, (col, mut) in enumerate(umis):
        y = 78 + k * 78
        o.append(mol(40, y, col, mut))
    o.append(T(40, 64, "tag (UMI)", MUTED, 13)); o.append(T(136, 148, "a real mutation", GOLD, 13, 600, "middle"))
    o += lines(20, 290, ["Three DNA molecules from the sample.", "Each gets a different random tag."], INK, 14, 19)
    for k, (col, mut) in enumerate(umis):
        y = 62 + k * 78
        for j in range(4):
            e = [[[44], [122], [], [70]], [[130], [], [36], [62]], [[], [58], [112], [34]]][k][j]
            o.append(mol(360 + (j % 2) * 200, y + (j // 2) * 22, col, mut, e))
    o += lines(340, 290, ["Every copy keeps its molecule's tag. Each read has", "the odd error (coral), in a different place each time."], INK, 14, 19)
    for k, (col, mut) in enumerate(umis):
        y = 78 + k * 78
        o.append(arrow(768, y + 5, 812, y + 5)); o.append(mol(830, y, col, mut))
        o.append(T(1000, y + 10, "mutation: in every copy" if mut else "errors outvoted", GOLD if mut else MUTED, 14, 600 if mut else 400))
    o += lines(770, 290, ["One consensus read per original molecule.", "An error is in one copy; a real change is in all."], INK, 14, 19)
    for x in (318, 744):
        o.append(f'<line x1="{x}" y1="46" x2="{x}" y2="316" stroke="{LINE}" stroke-width="1.5"/>')
    save("umi_consensus", "UMIs: tag each molecule, then build a consensus from its copies", 1220, 322, o)


# ---------------------------------------------------------------- two-colour chemistry
def two_colour():
    o = []
    xs = [150, 220, 290, 360]
    o.append(T(96, 30, "cluster", MUTED, 17, 400, "end"))
    for i, x in enumerate(xs):
        o.append(T(x, 30, str(i + 1), MUTED, 17, 400, "middle"))
    rows = [("image 1", CORAL, [1, 1, 0, 0]), ("image 2", TEAL, [1, 0, 1, 0])]
    for k, (lab, col, lit) in enumerate(rows):
        y = 70 + k * 56
        o.append(T(96, y + 6, lab, col, 19, 600, "end"))
        for x, on in zip(xs, lit):
            if on: o.append(f'<circle cx="{x}" cy="{y}" r="18" fill="{col}"/>')
            else: o.append(f'<circle cx="{x}" cy="{y}" r="18" fill="none" stroke="{GREY}" stroke-width="2" stroke-dasharray="4 4"/>')
    o.append(f'<line x1="20" y1="158" x2="400" y2="158" stroke="{LINE}" stroke-width="1.5"/>')
    o.append(T(96, 194, "base", INK, 19, 600, "end"))
    for x, b in zip(xs, "ACTG"):
        o.append(T(x, 196, b, GOLD if b == "G" else INK, 26, 700, "middle"))
    o.append(T(360, 222, "dark in both", GOLD, 15, 400, "middle"))
    save("two_colour", "Two-colour sequencing: two images, four bases", 420, 232, o)


if __name__ == "__main__":
    sanger(); cytosine(); capture(); amplicon(); rnaseq(); droplets(); spatial(); umi(); two_colour()
