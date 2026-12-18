"""Day 4 drawings added 2026-12-17 (dark palette, hand-editable afterwards):
flowcell_lanes, sam_bam_index, genotypes_gt, phasing, adapter_trimming, duplicates, calling_two_ways.

    python3 src/figures/day4_extra.py

Re-running overwrites hand edits to those files.
"""
import random
from day3_extra import (BG, INK, MUTED, LINE, CARD, TEAL, GOLD, PLUM, CORAL, GREY, HEAD, BASE, HEADER, OUT,
                        T, lines, arrow, step)

MONO = 'font-family="JetBrains Mono, Menlo, monospace"'


def save(name, title, w, h, body):
    (OUT / f"{name}.svg").write_text(HEADER.replace("(day3)", "(day4)") % (title, w, h) + "\n".join(body) + "\n</svg>\n")
    print("wrote", f"slides_md/figures/{name}.svg")


def box(x, y, w, h, fill=CARD, stroke=LINE, rx=8, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.5" {extra}/>'


# ───────────────────────── lanes ─────────────────────────
def lanes():
    o = []
    rnd = random.Random(4)
    o += step(20, 30, "1", "One flow cell, four lanes")
    o.append(box(20, 48, 330, 236, "#0e1418", LINE, 14))
    cols = [TEAL, GOLD, PLUM]
    for i in range(4):
        y = 62 + i * 54
        o.append(f'<rect x="78" y="{y}" width="256" height="42" rx="6" fill="{CARD}" stroke="{LINE}"/>')
        o.append(T(68, y + 26, f"lane {i + 1}", MUTED, 14, 600, "end"))
        for _ in range(46):
            o.append(f'<circle cx="{rnd.uniform(86, 326):.0f}" cy="{rnd.uniform(y + 7, y + 35):.0f}" r="3.2" fill="{rnd.choice(cols)}"/>')
    o += lines(20, 306, ["Each lane is a separate channel. The same pool of", "libraries (here three samples) can be loaded in each."], MUTED, 14, 19)

    o.append(arrow(366, 166, 426, 166))
    o += step(440, 30, "2", "Reads are sorted by sample index")
    for k, (name, col) in enumerate([("Sample A", TEAL), ("Sample B", GOLD), ("Sample C", PLUM)]):
        o.append(f'<circle cx="{456 + k * 110}" cy="62" r="7" fill="{col}"/>')
        o.append(T(468 + k * 110, 67, name, INK, 14))
    o.append(T(440, 100, "Sample A gives one pair of FASTQ files per lane:", INK, 15))
    for i in range(4):
        y = 114 + i * 34
        o.append(box(440, y, 330, 26, CARD, TEAL, 5))
        o.append(T(450, y + 18, f"A_L00{i + 1}_R1.fastq.gz  +  A_L00{i + 1}_R2.fastq.gz", INK, 13, 400, "start", MONO))
    o.append(arrow(784, 166, 838, 166))
    o += step(848, 30, "3", "Aligned, merged")
    o.append(box(852, 126, 116, 80, CARD, TEAL, 8))
    o.append(T(910, 160, "A.bam", INK, 17, 700, "middle"))
    o.append(T(910, 182, "4 read groups", MUTED, 13, 400, "middle"))
    o += lines(440, 268, ["Each lane stays labelled inside the BAM as a <tspan font-weight='700'>read group</tspan> (@RG),", "so a bad lane can be found later."], MUTED, 14, 19)
    save("flowcell_lanes", "A flow cell has lanes; one sample is often read in several", 980, 334, o)


# ───────────────────────── SAM, BAM, index ─────────────────────────
def sam_bam_index():
    o = []
    # SAM
    o.append(T(20, 28, "SAM", HEAD, 19, 700)); o.append(T(68, 28, "text: one alignment per line", MUTED, 15))
    o.append(box(20, 40, 300, 100))
    rows = ["r1  99   chr12  25245202  60  151M …", "r2  163  chr3   1840221   60  151M …", "r3  83   chr1   9911507   60  151M …", "r4  99   chr12  1022054   60  151M …"]
    for i, r in enumerate(rows):
        o.append(T(30, 62 + i * 21, r, INK, 12.5, 400, "start", MONO + ' xml:space="preserve"'))
    o.append(arrow(330, 90, 398, 90)); o.append(T(364, 76, "compress", MUTED, 13, 400, "middle"))
    # BAM unsorted
    o.append(T(410, 28, "BAM", HEAD, 19, 700)); o.append(T(462, 28, "the same lines, packed into compressed blocks", MUTED, 15))
    rnd = random.Random(2)
    chroms = ["chr1", "chr2", "chr3", "…", "chr12", "…", "chrX"]
    shade = ["#3f6f8f", "#4f8f86", "#8f7a3f", "#555f66", "#e9a23b", "#555f66", "#7d5f9f"]
    order = [4, 2, 0, 6, 1, 4, 0]
    for i, k in enumerate(order):
        x = 410 + i * 78
        o.append(f'<rect x="{x}" y="62" width="70" height="56" rx="5" fill="{shade[k]}" opacity="0.9"/>')
        o.append(T(x + 35, 95, chroms[k] if chroms[k] != "…" else "chr7", "#0e1418", 13, 700, "middle"))
    o.append(T(410, 138, "straight from the aligner: reads in the order the machine made them", MUTED, 13))
    # sort
    o.append(arrow(682, 146, 682, 186)); o.append(T(694, 172, "samtools sort", INK, 13, 600, "start", MONO))
    for i, c in enumerate(chroms):
        x = 410 + i * 78
        o.append(f'<rect x="{x}" y="196" width="70" height="56" rx="5" fill="{shade[i]}" opacity="0.9"/>')
        o.append(T(x + 35, 229, c, "#0e1418", 13, 700, "middle"))
    o.append(T(410, 272, "sorted BAM: reads in genome order", MUTED, 13))
    # index
    o.append(T(20, 186, "tumour.bam.bai", HEAD, 17, 700, "start", MONO))
    o.append(box(20, 196, 300, 96, CARD, GOLD))
    o.append(T(34, 219, "region", MUTED, 13)); o.append(T(196, 219, "starts at byte", MUTED, 13))
    for i, (a, b) in enumerate([("chr11: 134 Mb", "4,812,330,112"), ("chr12:  25 Mb", "4,907,518,004"), ("chr12:  26 Mb", "4,910,002,771")]):
        o.append(T(34, 241 + i * 20, a, GOLD if i == 1 else INK, 13, 700 if i == 1 else 400, "start", MONO + ' xml:space="preserve"'))
        o.append(T(196, 241 + i * 20, b, GOLD if i == 1 else INK, 13, 700 if i == 1 else 400, "start", MONO))
    o.append(f'<path d="M320,236 C360,236 372,224 404,224" fill="none" stroke="{GOLD}" stroke-width="2.5" marker-end="url(#ah)"/>')
    o.append(f'<rect x="{410 + 4 * 78 - 3}" y="193" width="76" height="62" rx="7" fill="none" stroke="{GOLD}" stroke-width="3"/>')
    o.append(T(20, 314, "The index is a small second file: a table of where each region sits inside the BAM.", MUTED, 14))
    save("sam_bam_index", "SAM, BAM, sorting and the .bai index", 980, 326, o)


# ───────────────────────── genotypes ─────────────────────────
def pile(o, x, y, n, alt, w=150, col=GREY):
    for i in range(n):
        yy = y + i * 11
        o.append(f'<rect x="{x}" y="{yy}" width="{w}" height="7" rx="2" fill="{col}" opacity="0.75"/>')
        if i in alt:
            o.append(f'<rect x="{x + w / 2 - 5}" y="{yy - 1}" width="10" height="9" rx="1.5" fill="{CORAL}"/>')


def genotypes():
    o = []
    o.append(T(20, 28, "At this position the reference has", INK, 16))
    o.append(f'<rect x="282" y="10" width="26" height="24" rx="5" fill="{BASE["C"]}"/>'); o.append(T(295, 28, "C", BG, 16, 700, "middle"))
    o.append(T(318, 28, "(allele 0).   The variant is", INK, 16))
    o.append(f'<rect x="512" y="10" width="26" height="24" rx="5" fill="{CORAL}"/>'); o.append(T(525, 28, "A", BG, 16, 700, "middle"))
    o.append(T(548, 28, "(allele 1).   One number for each of your two copies.", INK, 16))
    panels = [("0/0", "homozygous reference", "CC", [], "no reads show A"),
              ("0/1", "heterozygous", "CA", [0, 2, 5], "about half the reads show A"),
              ("1/1", "homozygous variant", "AA", [0, 1, 2, 3, 4, 5], "all reads show A")]
    for k, (gt, name, alle, alt, cap) in enumerate(panels):
        x = 20 + k * 240
        o.append(box(x, 48, 224, 262))
        o.append(T(x + 112, 84, gt, HEAD, 30, 700, "middle", MONO))
        o.append(T(x + 112, 106, name, MUTED, 14, 400, "middle"))
        for j, b in enumerate(alle):
            yy = 126 + j * 30
            o.append(f'<rect x="{x + 22}" y="{yy}" width="180" height="14" rx="7" fill="{"#4b6f96" if j == 0 else "#8a5f86"}"/>')
            o.append(f'<rect x="{x + 100}" y="{yy - 5}" width="24" height="24" rx="5" fill="{BASE["C"] if b == "C" else CORAL}"/>')
            o.append(T(x + 112, yy + 13, b, BG, 15, 700, "middle"))
        o.append(T(x + 22, 198, "reads", MUTED, 12))
        pile(o, x + 37, 206, 6, alt)
        o.append(T(x + 112, 296, cap, INK, 13.5, 400, "middle"))
    # copies legend + phased
    x = 740
    o.append(box(x, 48, 224, 262, CARD, PLUM))
    o.append(T(x + 112, 80, "0|1   1|0", PLUM, 26, 700, "middle", MONO + ' xml:space="preserve"'))
    o.append(T(x + 112, 102, "phased: which copy has it", MUTED, 14, 400, "middle"))
    for m, alle in enumerate(["CA", "AC"]):
        for j, b in enumerate(alle):
            yy = 124 + m * 78 + j * 26
            o.append(f'<rect x="{x + 70}" y="{yy}" width="132" height="12" rx="6" fill="{"#4b6f96" if j == 0 else "#8a5f86"}"/>')
            o.append(f'<rect x="{x + 125}" y="{yy - 5}" width="22" height="22" rx="5" fill="{BASE["C"] if b == "C" else CORAL}"/>')
            o.append(T(x + 136, yy + 11, b, BG, 14, 700, "middle"))
        o.append(T(x + 20, 146 + m * 78, ["0|1", "1|0"][m], INK, 17, 700, "start", MONO))
    o += lines(x + 112, 278, ["first number = first copy", "/ means the order is unknown"], INK, 13.5, 19, "middle")
    save("genotypes_gt", "Genotypes in a VCF: 0/0, 0/1, 1/1 and phasing", 980, 322, o)


# ───────────────────────── adapter trimming ─────────────────────────
def frag(o, x, y, insert_w, ad=70):
    o.append(f'<rect x="{x}" y="{y}" width="{ad}" height="16" rx="4" fill="{GREY}"/>')
    o.append(f'<rect x="{x + ad}" y="{y}" width="{insert_w}" height="16" fill="{TEAL}"/>')
    o.append(f'<rect x="{x + ad + insert_w}" y="{y}" width="{ad}" height="16" rx="4" fill="{GREY}"/>')
    o.append(T(x + ad / 2, y - 6, "adapter", MUTED, 12, 400, "middle")); o.append(T(x + ad + insert_w + ad / 2, y - 6, "adapter", MUTED, 12, 400, "middle"))


def trimming():
    o = []
    R = 225   # drawn length of a 150-base read
    o += step(20, 30, "A", "Fragment longer than the read: nothing to trim")
    frag(o, 60, 62, 420)
    o.append(T(60 + 70 + 210, 75, "your DNA, 280 bases", BG, 12.5, 700, "middle"))
    o.append(f'<rect x="130" y="92" width="{R}" height="12" rx="3" fill="{HEAD}"/>'); o.append(arrow(130 + R, 98, 130 + R + 22, 98, HEAD))
    o.append(T(130, 124, "read 1, 150 bases: all of it is sample", MUTED, 13.5))

    o += step(20, 176, "B", "Fragment shorter than the reads: both reads run on into the far adapter")
    frag(o, 60, 208, 150)
    o.append(T(60 + 70 + 75, 221, "100 bases", BG, 12.5, 700, "middle"))
    o.append(f'<rect x="130" y="238" width="150" height="12" rx="3" fill="{HEAD}"/>')
    o.append(f'<rect x="280" y="238" width="{R - 150}" height="12" rx="3" fill="{CORAL}"/>'); o.append(arrow(130 + R, 244, 130 + R + 22, 244, CORAL))
    o.append(T(390, 249, "read 1", MUTED, 13.5))
    o.append(f'<rect x="130" y="260" width="150" height="12" rx="3" fill="{HEAD}"/>')
    o.append(f'<rect x="{280 - R}" y="260" width="{R - 150}" height="12" rx="3" fill="{CORAL}"/>'); o.append(arrow(280 - R, 266, 280 - R - 22, 266, CORAL))
    o.append(T(390, 271, "read 2", MUTED, 13.5))
    o.append(T(60, 298, "Each read: 100 bases of sample, then", MUTED, 13.5)); o.append(T(306, 298, "50 of adapter at its end", CORAL, 13.5, 600))

    # result
    o.append(arrow(560, 254, 640, 254)); o.append(T(600, 240, "trim", INK, 14, 600, "middle"))
    for y in (238, 260):
        o.append(f'<rect x="716" y="{y}" width="150" height="12" rx="3" fill="{HEAD}"/>')
    o.append(f'<rect x="872" y="238" width="{R - 150}" height="12" rx="3" fill="{CORAL}" opacity="0.3"/>')
    o.append(f'<rect x="{710 - (R - 150)}" y="260" width="{R - 150}" height="12" rx="3" fill="{CORAL}" opacity="0.3"/>')
    o.append(f'<line x1="869" y1="228" x2="869" y2="256" stroke="{CORAL}" stroke-width="2.5" stroke-dasharray="5 4"/>')
    o.append(f'<line x1="713" y1="254" x2="713" y2="282" stroke="{CORAL}" stroke-width="2.5" stroke-dasharray="5 4"/>')
    o.append(T(791, 298, "100 bases kept from each read", MUTED, 13.5, 400, "middle"))
    o.append(box(640, 96, 326, 92))
    o += lines(656, 122, ["The adapter is not in the genome.", "Left on, those 50 bases mismatch or", "are soft-clipped: false variants."], INK, 14.5, 22)
    save("adapter_trimming", "Adapter read-through and trimming", 980, 312, o)


# ───────────────────────── phasing ─────────────────────────
def phasing():
    o = []
    C1, C2, REFC = "#4b6f96", "#8a5f86", "#9aa8b2"
    o.append(T(20, 26, "Heterozygous sites along one stretch of a chromosome", HEAD, 17, 600))
    sites = [70, 150, 230, 310, 470, 550, 630]
    hap1 = [1, 0, 0, 1, 0, 1, 1]          # copy 1: 1 = variant
    # reads that link neighbouring sites
    o.append(T(20, 52, "long reads", MUTED, 13))
    reads = [(40, 260, 0), (120, 340, 1), (40, 180, 1), (200, 340, 0), (440, 660, 0), (440, 580, 1), (520, 660, 1)]
    rows = [62, 62 + 16, 62 + 32, 62 + 48, 62, 62 + 16, 62 + 32]
    for (a, b, cp), y in zip(reads, rows):
        o.append(f'<rect x="{a}" y="{y}" width="{b - a}" height="9" rx="3" fill="{C1 if cp == 0 else C2}" opacity="0.85"/>')
        for x, h in zip(sites, hap1):
            if a < x < b:
                alt = h if cp == 0 else 1 - h
                o.append(f'<rect x="{x - 5}" y="{y - 2}" width="10" height="13" rx="2" fill="{CORAL if alt else REFC}"/>')
    # two copies
    for k, (col, name) in enumerate([(C1, "copy 1"), (C2, "copy 2")]):
        y = 150 + k * 34
        o.append(f'<rect x="40" y="{y}" width="640" height="14" rx="7" fill="{col}"/>')
        o.append(T(690, y + 12, name, MUTED, 13))
        for x, h in zip(sites, hap1):
            alt = h if k == 0 else 1 - h
            o.append(f'<rect x="{x - 9}" y="{y - 4}" width="18" height="22" rx="4" fill="{CORAL if alt else REFC}"/>')
            o.append(T(x, y + 12, "1" if alt else "0", BG, 13, 700, "middle"))
    # genotypes
    for x, h in zip(sites, hap1):
        o.append(T(x, 222, f"{h}|{1 - h}", INK, 13.5, 700, "middle", MONO))
    o.append(T(20, 222, "GT", MUTED, 13))
    # blocks
    for a, b, lab in [(52, 328, "phase block 1"), (452, 648, "phase block 2")]:
        o.append(f'<path d="M{a},236 L{a},246 L{b},246 L{b},236" fill="none" stroke="{GOLD}" stroke-width="2"/>')
        o.append(T((a + b) / 2, 266, lab, GOLD, 14.5, 700, "middle"))
    o.append(T(390, 100, "no read", MUTED, 13, 400, "middle")); o.append(T(390, 116, "links these", MUTED, 13, 400, "middle"))
    o.append(f'<line x1="390" y1="126" x2="390" y2="250" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="4 4"/>')
    o += lines(20, 296, ["Inside a block we know which variants share a copy.",
                        "Between blocks we do not: block 2 could be the other way up."], INK, 14, 20)
    # why it matters
    x0 = 760
    o.append(box(x0, 14, 206, 314, CARD, PLUM))
    o.append(T(x0 + 103, 38, "Two variants in one gene", PLUM, 14.5, 700, "middle"))
    for m, (ttl, a, cap1, cap2) in enumerate([("same copy (cis)", [(1, 1), (0, 0)], "one working copy:", "carrier"), ("different copies (trans)", [(1, 0), (0, 1)], "no working copy:", "disease")]):
        y = 62 + m * 136
        o.append(T(x0 + 103, y, ttl, INK, 13.5, 600, "middle"))
        for k, alle in enumerate(a):
            yy = y + 14 + k * 24
            o.append(f'<rect x="{x0 + 24}" y="{yy}" width="158" height="12" rx="6" fill="{C1 if k == 0 else C2}"/>')
            for q, v in enumerate(alle):
                if v: o.append(f'<path d="M{x0 + 64 + q * 70},{yy - 4} l10,10 l-10,10 l-10,-10 z" fill="{CORAL}"/>')
        o.append(T(x0 + 103, y + 82, cap1, MUTED, 13, 400, "middle")); o.append(T(x0 + 103, y + 100, cap2, CORAL if m else TEAL, 14.5, 700, "middle"))
    save("phasing", "Phasing: reads link heterozygous sites into phase blocks; cis and trans", 980, 340, o)


# ───────────────────────── duplicates ─────────────────────────
def duplicates():
    o = []
    o += step(20, 30, "1", "PCR copies fragments")
    frags = [(40, 150, TEAL), (40, 110, GOLD), (40, 180, PLUM)]
    for i, (x, w, c) in enumerate(frags):
        o.append(f'<rect x="{x}" y="{58 + i * 26}" width="{w}" height="12" rx="4" fill="{c}"/>')
    o.append(arrow(130, 140, 130, 176)); o.append(T(142, 164, "PCR", MUTED, 13))
    ys = 190
    for i, (x, w, c, n) in enumerate([(40, 150, TEAL, 1), (40, 110, GOLD, 3), (40, 180, PLUM, 1)]):
        for j in range(n):
            o.append(f'<rect x="{x + j * 5}" y="{ys}" width="{w}" height="12" rx="4" fill="{c}" stroke="{BG}" stroke-width="1"/>'); ys += 18
        ys += 8
    o.append(T(20, 322, "The gold fragment was read three times.", MUTED, 13.5))

    o += step(330, 30, "2", "After alignment, copies sit at exactly the same place")
    x0, x1 = 340, 960
    o.append(f'<rect x="{x0}" y="62" width="{x1 - x0}" height="8" rx="3" fill="{GREY}"/>'); o.append(T(x1, 56, "reference", MUTED, 12.5, 400, "end"))

    def pair(xa, wa, xb, wb, y, col, err=None, faded=False):
        op = 0.38 if faded else 1
        o.append(f'<line x1="{xa + wa}" y1="{y + 5}" x2="{xb}" y2="{y + 5}" stroke="{col}" stroke-width="1.5" opacity="{op * 0.7}"/>')
        o.append(f'<rect x="{xa}" y="{y}" width="{wa}" height="10" rx="2.5" fill="{col}" opacity="{op}"/>')
        o.append(f'<rect x="{xb}" y="{y}" width="{wb}" height="10" rx="2.5" fill="{col}" opacity="{op}"/>')
        if err: o.append(f'<rect x="{err}" y="{y - 1}" width="8" height="12" rx="1.5" fill="{CORAL}"/>')

    pair(360, 90, 520, 90, 92, TEAL)
    pair(470, 90, 610, 90, 112, PLUM)
    for j in range(3):
        pair(560, 90, 730, 90, 148 + j * 18, GOLD, 600, faded=j > 0)
    pair(650, 90, 820, 90, 214, "#7fa8d8")
    pair(700, 90, 860, 90, 234, "#9bc47f")
    o.append(f'<line x1="560" y1="80" x2="560" y2="262" stroke="{GOLD}" stroke-width="1.5" stroke-dasharray="4 4"/>')
    o.append(f'<line x1="820" y1="80" x2="820" y2="204" stroke="{GOLD}" stroke-width="1.5" stroke-dasharray="4 4"/>')
    o.append(T(828, 158, "kept", GOLD, 13.5, 700)); o.append(T(828, 185, "flagged 1024", MUTED, 13.5))
    o += lines(340, 290, ["Same start <tspan font-weight='700'>and</tspan> same end: almost certainly copies of one molecule.",
                         "The red mark is one PCR error. Counted three times, it would look like three reads of support."], INK, 14, 21)
    save("duplicates", "PCR duplicates: copies of one fragment align to the same start and end", 980, 334, o)


# ───────────────────────── two ways to call ─────────────────────────
def calling():
    o = []
    o.append(T(20, 28, "The reads over one position", HEAD, 17, 600))
    o.append(box(20, 44, 200, 200))
    pile(o, 45, 66, 14, [1, 4, 6, 9, 10, 13])
    o.append(T(120, 266, "6 of 14 reads show A", MUTED, 13.5, 400, "middle"))
    o.append(f'<path d="M226,120 C270,120 262,84 304,84" fill="none" stroke="{MUTED}" stroke-width="2.5" marker-end="url(#ah)"/>')
    o.append(f'<path d="M226,170 C270,170 262,222 304,222" fill="none" stroke="{MUTED}" stroke-width="2.5" marker-end="url(#ah)"/>')
    # statistical
    o.append(box(312, 20, 420, 128, CARD, TEAL))
    o.append(T(328, 46, "1 · A statistical model", TEAL, 17, 700))
    o.append(T(328, 68, "People write down how errors happen, then ask:", INK, 13.5))
    for i, (g, p, w) in enumerate([("0/0", "very unlikely", 8), ("0/1", "likely", 110), ("1/1", "very unlikely", 14)]):
        y = 80 + i * 20
        o.append(T(328, y + 12, g, INK, 13.5, 700, "start", MONO))
        o.append(f'<rect x="370" y="{y + 2}" width="{w}" height="11" rx="3" fill="{TEAL}"/>')
        o.append(T(378 + w, y + 12, p, MUTED, 12.5))
    o.append(T(580, 126, "GATK, bcftools", MUTED, 13, 400))
    o.append(T(580, 92, "how likely are these", INK, 12.5)); o.append(T(580, 108, "reads, per genotype?", INK, 12.5))
    # learned
    o.append(box(312, 160, 420, 128, CARD, PLUM))
    o.append(T(328, 186, "2 · A model learned from examples", PLUM, 17, 700))
    o.append(T(328, 208, "The reads become a picture. A neural network", INK, 13.5))
    o.append(T(328, 226, "has seen millions of these with known answers.", INK, 13.5))
    rnd = random.Random(7)
    for r in range(4):
        for c in range(9):
            col = CORAL if c == 4 and r in (0, 2) else rnd.choice(["#33424d", "#3d4f5c", "#2b3841"])
            o.append(f'<rect x="{328 + c * 12}" y="{238 + r * 10}" width="11" height="9" fill="{col}"/>')
    o.append(arrow(446, 258, 480, 258))
    for i, yy in enumerate([244, 258, 272]):
        for j, y2 in enumerate([250, 266]):
            o.append(f'<line x1="496" y1="{yy}" x2="536" y2="{y2}" stroke="{LINE}" stroke-width="1"/>')
    for yy in [244, 258, 272]: o.append(f'<circle cx="496" cy="{yy}" r="5" fill="{PLUM}"/>')
    for yy in [250, 266]: o.append(f'<circle cx="536" cy="{yy}" r="5" fill="{PLUM}"/>')
    o.append(T(560, 262, "DeepVariant, Clair3", MUTED, 13))
    # output
    o.append(f'<path d="M738,84 C780,84 772,132 808,140" fill="none" stroke="{MUTED}" stroke-width="2.5" marker-end="url(#ah)"/>')
    o.append(f'<path d="M738,222 C780,222 772,174 808,166" fill="none" stroke="{MUTED}" stroke-width="2.5" marker-end="url(#ah)"/>')
    o.append(box(816, 104, 150, 100, CARD, GOLD))
    o.append(T(891, 130, "one VCF line", GOLD, 15, 700, "middle"))
    o.append(T(891, 158, "GT  0/1", INK, 16, 700, "middle", MONO + ' xml:space="preserve"'))
    o.append(T(891, 184, "+ how sure (GQ)", MUTED, 13, 400, "middle"))
    save("calling_two_ways", "Two ways to turn a pile of reads into a genotype", 980, 300, o)


if __name__ == "__main__":
    lanes(); sam_bam_index(); genotypes(); phasing(); trimming(); duplicates(); calling()
