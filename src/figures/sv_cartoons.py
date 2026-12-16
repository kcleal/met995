#!/usr/bin/env python3
"""Draw the structural-variant cartoons for Day 4 as inline SVG.

    python3 src/figures/sv_cartoons.py            # writes slides_md/figures/sv_*.svg

Each figure has the sample's chromosome on top (what was sequenced), reads taken from it,
and the same reads placed where they align on the reference. The geometry is computed:
a read is an interval on the sample, and each piece of the sample knows which reference
interval and strand it came from, so the pictures cannot disagree with the biology.
build_reveal.py inlines them where a slide says <div class="svgfile" data-file="figures/x.svg"></div>.
"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "slides_md" / "figures"
# Drawn for the decks' dark background. NAVY is free-standing text, lines and reads; DARK is text and outlines on the pastel blocks.
NAVY, TEAL, CORAL, GOLD, PLUM, MUTED, LINE = "#cfe3ea", "#5cc4be", "#e76f51", "#e9a23b", "#b3a4e6", "#9aa8b2", "#2a353e"
DARK, BG, DEPTH = "#1d2b36", "#12191f", "#3d4d59"
FILL = {"A": "#bfe6e3", "B": "#f6d9a6", "C": "#d5cdee", "D": "#f7c9bc", "X": "#f0a08b"}
H = 14  # read height


BASES = ["#5cc46a", "#5aa2e6", "#e9a23b", "#e76f51"]  # A, C, G, T as a genome browser colours mismatches


def softclip(x0, x1, y, h=H):
    """Soft-clipped bases as GW or IGV draw them: the read carries on, every base a coloured mismatch."""
    out = [f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{h}" fill="{NAVY}" fill-opacity="0.16"/>']
    for i in range(max(1, int((x1 - x0) / 4))):
        col = BASES[int(abs(math.sin(i * 12.9898 + x0 * 0.37)) * 43758.5453) % 4]
        out.append(f'<line x1="{x0 + 2 + i * 4}" y1="{y}" x2="{x0 + 2 + i * 4}" y2="{y + h}" stroke="{col}" stroke-width="2.6"/>')
    return "".join(out)


def rlabel(a, b, y, text, h=H, fill=DARK):
    """R1 / R2 written on a read."""
    return f'<text x="{(a + b) / 2}" y="{y + h / 2 + 4}" text-anchor="middle" font-size="{11.5 if h <= 14 else 14}" font-weight="700" fill="{fill}">{text}</text>'


def arrow(a, b, y, d, fill, extra="", H=H):
    a, b = min(a, b), max(a, b)
    t = min(7, (b - a) / 2)
    pts = [(a, y), (b - t, y), (b, y + H / 2), (b - t, y + H), (a, y + H)] if d > 0 else [(b, y), (a + t, y), (a, y + H / 2), (a + t, y + H), (b, y + H)]
    return f'<polygon points="{" ".join(f"{x:.1f},{yy:.1f}" for x, yy in pts)}" fill="{fill}" {extra}/>'


def bar(segs, y, h=24):
    """segs: (x0, x1, name, strand). A coloured block per segment, with its letter and direction."""
    out = []
    for x0, x1, name, strand in segs:
        out.append(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{h}" fill="{FILL[name[0]]}" stroke="{DARK}" stroke-width="1.5"/>')
        label = name if name[0] == "X" else (f"{name} →" if strand > 0 else f"← {name}")
        out.append(f'<text x="{(x0 + x1) / 2}" y="{y + h / 2 + 5.5}" text-anchor="middle" font-weight="700" fill="{DARK}">{label}</text>')
    return out


class Fig:
    def __init__(self, ref, sample, x0, height=340):
        """ref: {name: (x0, x1)} in px. sample: [(name, strand)] or [("X", width)], laid out from x0."""
        self.ref, self.pieces, self.h = ref, [], height
        x = x0
        for name, s in sample:
            if name == "X":
                self.pieces.append((x, x + s, "X", 0, None)); x += s
            else:
                r0, r1 = ref[name]
                self.pieces.append((x, x + r1 - r0, name, s, (r0, r1))); x += r1 - r0
        self.o = []

    def parts(self, s, e, d):
        """Pieces of a read [s, e] (direction d on the sample) as (ref_enter, ref_leave, direction, length), in read order."""
        res = []
        for p0, p1, name, strand, r in self.pieces:
            a, b = max(s, p0), min(e, p1)
            if b - a <= 0:
                continue
            if r is None:
                res.append((None, None, 0, b - a)); continue
            f = (lambda x: r[0] + (x - p0)) if strand > 0 else (lambda x: r[1] - (x - p0))
            res.append((f(a), f(b), strand, b - a) if d > 0 else (f(b), f(a), -strand, b - a))
        return res if d > 0 else res[::-1]

    def label(self, text, y, bold=True):
        self.o.append(f'<text x="8" y="{y}" font-weight="{700 if bold else 400}" fill="{NAVY if bold else MUTED}">{text}</text>')

    def draw(self, pair, split, long, cover, guides, sample_note="Sample", ref_bars=None, ref_note="Reference"):
        o = self.o
        # ---- sample and the reads taken from it
        self.label(sample_note, 27)
        o += bar([(p0, p1, n, s or 1) for p0, p1, n, s, _ in self.pieces], 10)
        (a1, b1), (a2, b2) = pair
        ys = {"pair": 46, "split": 68, "long": 90}
        o.append(f'<line x1="{b1}" y1="{ys["pair"] + 7}" x2="{a2}" y2="{ys["pair"] + 7}" stroke="{NAVY}" stroke-width="1.5"/>')
        o += [arrow(a1, b1, ys["pair"], 1, NAVY), arrow(a2, b2, ys["pair"], -1, NAVY), arrow(*split, ys["split"], 1, NAVY), arrow(*long, ys["long"], 1, PLUM)]
        o += [rlabel(a1, b1, ys["pair"], "R1"), rlabel(a2, b2, ys["pair"], "R2")]
        self.label("Read pair", 58, False); self.label("One short read", 80, False); self.label("Long read", 102, False)
        o.append(f'<text x="660" y="130" text-anchor="middle" font-size="14" fill="{MUTED}">↓  the aligner places each read where it matches the reference  ↓</text>')
        # ---- the same reads on the reference
        yr = {"pair": 148, "split": 174, "long": 200}
        for g in guides:
            o.append(f'<line x1="{g}" y1="140" x2="{g}" y2="{self.h - 6}" stroke="{CORAL}" stroke-width="1.5" stroke-dasharray="5 4"/>')
        # pair
        p1, p2 = self.parts(a1, b1, 1)[0], self.parts(a2, b2, -1)[0]
        y = yr["pair"]
        if p2[0] is None:
            o.append(arrow(p1[0], p1[1], y, p1[2], CORAL))
            o.append(f'<rect x="{max(p1[0], p1[1]) + 26}" y="{y}" width="70" height="{H}" fill="none" stroke="{CORAL}" stroke-dasharray="4 3" stroke-width="1.5"/>')
            o.append(rlabel(p1[0], p1[1], y, "R1")); o.append(rlabel(max(p1[0], p1[1]) + 26, max(p1[0], p1[1]) + 96, y, "R2", fill=CORAL))
            o.append(f'<text x="{max(p1[0], p1[1]) + 104}" y="{y + 12}" font-size="14" fill="{CORAL}">mate does not align</text>')
        else:
            xs = sorted([p1[0], p1[1], p2[0], p2[1]])
            o.append(f'<line x1="{xs[1]}" y1="{y + 7}" x2="{xs[2]}" y2="{y + 7}" stroke="{CORAL}" stroke-width="1.5"/>')
            o += [arrow(p1[0], p1[1], y, p1[2], CORAL), arrow(p2[0], p2[1], y, p2[2], CORAL)]
            o += [rlabel(p1[0], p1[1], y, "R1"), rlabel(p2[0], p2[1], y, "R2")]
        self.label("Read pair", y + 12, False)
        # split read: the larger part is the alignment, the rest is soft-clipped
        sp = self.parts(*split, 1)
        y = yr["split"]
        first_is_primary = sp[0][3] >= sp[1][3]
        prim, other = (sp[0], sp[1]) if first_is_primary else (sp[1], sp[0])
        o.append(arrow(prim[0], prim[1], y, prim[2], NAVY))
        edge = prim[1] if first_is_primary else prim[0]
        away = (1 if prim[1] > prim[0] else -1) * (1 if first_is_primary else -1)
        cx0, cx1 = sorted([edge, edge + away * other[3]])
        o.append(softclip(cx0, cx1, y))
        o.append(f'<text x="{cx1 + 6 if away > 0 else cx0 - 6}" y="{y + 12}" text-anchor="{"start" if away > 0 else "end"}" font-size="14" fill="{CORAL}">soft clip</text>')
        if other[0] is not None:
            a, b = sorted(other[:2])
            o.append(arrow(a, b, y, other[2], BG, f'stroke="{NAVY}" stroke-width="1.5" stroke-dasharray="4 3"'))
            left = b < min(prim[0], prim[1])
            o.append(f'<text x="{a - 6 if left else b + 6}" y="{y + 12}" text-anchor="{"end" if left else "start"}" font-size="14" fill="{MUTED}">where the clipped part aligns</text>')
        self.label("One short read", y + 12, False)
        # long read: every piece aligned, joined in read order
        lp = self.parts(*long, 1)
        y, drawn, prev_leave, prev_y = yr["long"], [], None, None
        for enter, leave, d, n in lp:
            if enter is None:
                o.append(f'<path d="M{prev_leave - 9},{prev_y - 3} L{prev_leave},{prev_y + H + 3} L{prev_leave + 9},{prev_y - 3} Z" fill="{PLUM}"/>')
                o.append(f'<text x="{prev_leave + 10}" y="{prev_y + H + 17}" font-size="14" fill="{PLUM}">extra bases inside the read (I in the CIGAR)</text>')
                continue
            a, b = sorted([enter, leave])
            row = y + (26 if any(a < db - 1 and b > da + 1 for da, db in drawn) else 0)
            if prev_leave is not None and (abs(enter - prev_leave) > 2 or row != prev_y):
                if row == prev_y:
                    o.append(f'<path d="M{prev_leave},{row} Q{(enter + prev_leave) / 2},{row - 22} {enter},{row}" fill="none" stroke="{PLUM}" stroke-width="1.8" stroke-dasharray="4 3"/>')
                else:
                    ya, yb2 = (prev_y + H, row) if row > prev_y else (prev_y, row + H)
                    o.append(f'<line x1="{prev_leave}" y1="{ya}" x2="{enter}" y2="{yb2}" stroke="{PLUM}" stroke-width="1.8" stroke-dasharray="4 3"/>')
            o.append(arrow(a, b, row, d, PLUM if d > 0 else "#8474c9"))
            drawn.append((a, b)); prev_leave, prev_y = leave, row
        self.label("Long read", y + 12, False)
        # ---- reference and depth
        yb = 246
        self.label(ref_note, yb + 17)
        o += bar(ref_bars or [(r0, r1, n, 1) for n, (r0, r1) in self.ref.items()], yb)
        yc, base = yb + 40, 26
        pts = [(cover[0][0], yc + 44)]
        for x0, x1, k in cover:
            pts += [(x0, yc + 44 - base * k), (x1, yc + 44 - base * k)]
        pts.append((cover[-1][1], yc + 44))
        o.append(f'<polygon points="{" ".join(f"{x},{yy:.0f}" for x, yy in pts)}" fill="{DEPTH}"/>')
        self.label("Depth", yc + 32)
        return f'<svg class="diagram" viewBox="0 0 1220 {self.h}" xmlns="http://www.w3.org/2000/svg" font-size="16">\n' + "\n".join(o) + "\n</svg>\n"


def deletion():
    ref = {"A": (130, 480), "B": (480, 760), "C": (760, 1190)}
    f = Fig(ref, [("A", 1), ("C", 1)], 270)
    return f.draw(((500, 570), (680, 750)), (560, 650), (360, 900), [(130, 480, 1), (480, 760, 0.5), (760, 1190, 1)], [480, 760])


def insertion():
    ref = {"A": (250, 600), "C": (600, 950)}
    f = Fig(ref, [("A", 1), ("X", 180), ("C", 1)], 170)
    f.pieces[1] = (520, 700, "X (new)", 0, None)
    return f.draw(((400, 470), (570, 640)), (465, 555), (250, 950), [(250, 950, 1)], [600])


def duplication():
    ref = {"A": (250, 520), "B": (520, 760), "C": (760, 1030)}
    f = Fig(ref, [("A", 1), ("B", 1), ("B", 1), ("C", 1)], 130, height=360)
    return f.draw(((560, 630), (650, 720)), (585, 675), (300, 1000), [(250, 520, 1), (520, 760, 1.5), (760, 1030, 1)], [520, 760])


def inversion():
    ref = {"A": (130, 480), "B": (480, 760), "C": (760, 1190)}
    f = Fig(ref, [("A", 1), ("B", -1), ("C", 1)], 130)
    return f.draw(((370, 440), (540, 610)), (430, 520), (250, 1000), [(130, 1190, 1)], [480, 760])


def translocation():
    ref = {"A": (130, 390), "B": (390, 600), "C": (700, 910), "D": (910, 1190)}
    f = Fig(ref, [("A", 1), ("D", 1)], 340)
    svg = f.draw(((470, 540), (660, 730)), (545, 635), (400, 820), [(130, 600, 1), (700, 1190, 1)], [390, 910], sample_note="Sample")
    notes = (f'<text x="365" y="{246 + 40}" text-anchor="middle" font-size="14" fill="{MUTED}">chr12</text>'
             f'<text x="945" y="{246 + 40}" text-anchor="middle" font-size="14" fill="{MUTED}">chr15</text>')
    return svg.replace("</svg>", notes + "\n</svg>")


def overview():
    """Five panels: reference above, sample below, ribbons joining the blocks they share."""
    o, W = [], 228
    def panel(i, title, colour, ref, sample, links):
        x = 6 + i * 244
        o.append(f'<text x="{x + W / 2}" y="24" text-anchor="middle" font-weight="700" font-size="19" fill="{colour}">{title}</text>')
        for a0, a1, b0, b1, name in links:
            o.append(f'<polygon points="{x + a0},92 {x + a1},92 {x + b1},150 {x + b0},150" fill="{FILL[name]}" fill-opacity="0.55"/>')
        o.extend(bar([(x + a, x + b, n, s) for a, b, n, s in ref], 68))
        o.extend(bar([(x + a, x + b, n, s) for a, b, n, s in sample], 150))
    panel(0, "Deletion", CORAL, [(0, 76, "A", 1), (76, 152, "B", 1), (152, 228, "C", 1)], [(38, 114, "A", 1), (114, 190, "C", 1)],
          [(0, 76, 38, 114, "A"), (152, 228, 114, 190, "C")])
    panel(1, "Insertion", PLUM, [(38, 114, "A", 1), (114, 190, "C", 1)], [(0, 76, "A", 1), (76, 152, "X", 1), (152, 228, "C", 1)],
          [(38, 114, 0, 76, "A"), (114, 190, 152, 228, "C")])
    panel(2, "Duplication", TEAL, [(28, 85, "A", 1), (85, 142, "B", 1), (142, 199, "C", 1)], [(0, 57, "A", 1), (57, 114, "B", 1), (114, 171, "B", 1), (171, 228, "C", 1)],
          [(28, 85, 0, 57, "A"), (85, 142, 57, 114, "B"), (85, 142, 114, 171, "B"), (142, 199, 171, 228, "C")])
    panel(3, "Inversion", GOLD, [(0, 76, "A", 1), (76, 152, "B", 1), (152, 228, "C", 1)], [(0, 76, "A", 1), (76, 152, "B", -1), (152, 228, "C", 1)],
          [(0, 76, 0, 76, "A"), (76, 152, 152, 76, "B"), (152, 228, 152, 228, "C")])
    panel(4, "Translocation", NAVY, [(0, 54, "A", 1), (54, 108, "B", 1), (120, 174, "C", 1), (174, 228, "D", 1)], [(0, 54, "A", 1), (54, 108, "D", 1), (120, 174, "C", 1), (174, 228, "B", 1)],
          [(0, 54, 0, 54, "A"), (54, 108, 174, 228, "B"), (120, 174, 120, 174, "C"), (174, 228, 54, 108, "D")])
    x4 = 6 + 4 * 244
    o.append(f'<text x="{x4 + 54}" y="60" text-anchor="middle" font-size="13" fill="{MUTED}">chr12</text><text x="{x4 + 174}" y="60" text-anchor="middle" font-size="13" fill="{MUTED}">chr15</text>')
    for i in range(5):
        x = 6 + i * 244
        o.append(f'<text x="{x}" y="{60 if i < 4 else 46}" font-size="13" fill="{MUTED}">{"Reference" if i < 4 else ""}</text>')
        o.append(f'<text x="{x}" y="192" font-size="13" fill="{MUTED}">Sample</text>')
    return '<svg class="diagram" viewBox="0 0 1220 200" xmlns="http://www.w3.org/2000/svg" font-size="15">\n' + "\n".join(o) + "\n</svg>\n"


def clues():
    """The vocabulary: a proper pair, discordant pairs, and a soft-clipped (split) read."""
    o, RH = [], 22
    def ref(y, x0=30, x1=640):
        o.append(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="8" fill="{DEPTH}"/>')
    def txt(x, y, t, fill=MUTED, size=17, weight=400, anchor="start"):
        o.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{t}</text>')
    def pair(a1, b1, a2, b2, y, col, d2=-1, link=True):
        if link:
            o.append(f'<line x1="{b1}" y1="{y + RH / 2}" x2="{a2}" y2="{y + RH / 2}" stroke="{col}" stroke-width="1.5"/>')
        o.append(arrow(a1, b1, y, 1, col, H=RH)); o.append(rlabel(a1, b1, y, "R1", RH))
        if a2 is not None:
            o.append(arrow(a2, b2, y, d2, col, H=RH)); o.append(rlabel(a2, b2, y, "R2", RH))
    X = 670
    # 1 proper pair
    txt(30, 22, "A proper pair", NAVY, 19, 700)
    pair(210, 300, 400, 490, 36, NAVY); ref(64); txt(350, 32, "~400 bp", MUTED, 15, 400, "middle"); txt(X, 54, "R1 and R2 face each other,"); txt(X, 76, "the expected distance apart")
    # 2 discordant pairs
    txt(30, 116, "Discordant pairs", CORAL, 19, 700)
    pair(70, 160, 510, 600, 130, CORAL); ref(158); txt(X, 148, "too far apart")
    pair(210, 300, 400, 490, 184, CORAL, d2=1); ref(212); txt(X, 202, "same direction (or facing outwards)")
    pair(210, 300, None, None, 238, CORAL, link=False)
    o.append(f'<line x1="300" y1="249" x2="350" y2="249" stroke="{CORAL}" stroke-width="1.5" stroke-dasharray="4 3"/>')
    txt(358, 255, "R2 on chr15", CORAL, 16, 700); ref(266); txt(X, 256, "mate on another chromosome")
    # 3 soft clip
    txt(30, 312, "A soft-clipped (split) read", PLUM, 19, 700)
    o.append(arrow(210, 350, 328, 1, NAVY, H=RH)); o.append(softclip(350, 446, 328, RH))
    o.append(f'<line x1="350" y1="318" x2="350" y2="372" stroke="{CORAL}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    ref(356)
    txt(280, 386, "90 bases aligned", NAVY, 15, 400, "middle"); txt(400, 386, "61 clipped", CORAL, 15, 400, "middle")
    txt(X, 336, "The read matches up to a point,"); txt(X, 358, "then every base disagrees: a browser")
    txt(X, 380, "draws the clipped bases in colour")
    return '<svg class="diagram" viewBox="0 0 1000 394" xmlns="http://www.w3.org/2000/svg" font-size="17">\n' + "\n".join(o) + "\n</svg>\n"


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in [("sv_overview", overview), ("sv_clues", clues), ("sv_del", deletion), ("sv_ins", insertion), ("sv_dup", duplication), ("sv_inv", inversion), ("sv_tra", translocation)]:
        (OUT / f"{name}.svg").write_text(fn())
        print("wrote", f"slides_md/figures/{name}.svg")
