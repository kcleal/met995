"""Day 3 drawings: target_enrichment.svg, chip_atac.svg, pacbio_library.svg and nanopore_library.svg (dark palette, hand-editable afterwards).

    python3 src/figures/day3_assays.py

Re-running overwrites hand edits to those files.
"""
import math, random
from pathlib import Path
OUT = Path(__file__).resolve().parents[2] / "slides_md" / "figures"
HEAD = '''<?xml version="1.0" encoding="UTF-8"?>
<!-- %s (day3). Drawn for the dark slide background (#12191f); edit freely in Inkscape. -->
<svg xmlns="http://www.w3.org/2000/svg" xmlns:sodipodi="http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="%d" height="%d" class="diagram" viewBox="0 0 %d %d" fill="#e6ecef" font-family="Inter, system-ui, sans-serif">
<sodipodi:namedview pagecolor="#12191f" bordercolor="#2a353e" inkscape:pageopacity="1" inkscape:deskcolor="#0c1115"/>
<defs><marker id="ahc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#e76f51"/></marker></defs>
'''
T, C, G, P, M, TX, HD, LP = '#2a8c8c', '#e76f51', '#e9a23b', '#6d5ba8', '#9aa8b2', '#e6ecef', '#cfe3ea', '#a99be0'
def save(name, title, w, h, body):
    (OUT / f'{name}.svg').write_text(HEAD % (title, w, h, w, h) + body + '\n</svg>\n')

def coverage(reads, x0, x1, base, scale):
    """Step-free area path: depth at each x from a list of (start, end) reads."""
    pts = []
    for x in range(x0, x1 + 1, 2):
        d = sum(1 for s, e in reads if s <= x <= e)
        pts.append((x, base - d * scale))
    # light smoothing
    sm = [(x, sum(p[1] for p in pts[max(0, i - 4):i + 5]) / len(pts[max(0, i - 4):i + 5])) for i, (x, _) in enumerate(pts)]
    return f'M{x0},{base} ' + ' '.join(f'L{x},{y:.1f}' for x, y in sm) + f' L{x1},{base} z'

# ── target enrichment ──
random.seed(3)
b = f'<g font-size="19" font-weight="600" fill="{HD}"><text x="20" y="26">Hybrid capture (exomes, large panels)</text><text x="640" y="26">Amplicon PCR (small panels, 16S)</text></g>'
b += '<line x1="600" y1="10" x2="600" y2="330" stroke="#2a353e" stroke-width="2"/>'
REF, COVB = 150, 118
cap = [(s, s + random.randint(90, 130)) for s in [random.randint(120, 345) for _ in range(46)]]
b += f'<path d="{coverage(cap, 30, 560, COVB, 1.9)}" fill="{T}" opacity="0.55"/><line x1="30" y1="{COVB}" x2="560" y2="{COVB}" stroke="#55646f" stroke-width="1.5"/>'
b += f'<text x="30" y="58" font-size="14" fill="{M}">coverage</text><text x="414" y="62" font-size="14" fill="#7fc8c8">a mountain: highest mid-exon,</text><text x="414" y="80" font-size="14" fill="#7fc8c8">sloping away past the edges</text>'
b += f'<line x1="30" y1="{REF}" x2="560" y2="{REF}" stroke="#55646f" stroke-width="4"/><rect x="220" y="{REF-10}" width="150" height="20" fill="{G}"/><text x="295" y="{REF+5}" font-size="13.5" font-weight="700" text-anchor="middle" fill="#12191f">exon (target)</text>'
b += f'<rect x="225" y="{REF+20}" width="65" height="8" fill="{P}"/><rect x="298" y="{REF+20}" width="65" height="8" fill="{P}"/><circle cx="222" cy="{REF+24}" r="5" fill="{C}"/><circle cx="295" cy="{REF+24}" r="5" fill="{C}"/><text x="380" y="{REF+29}" font-size="14" fill="{LP}">baits (biotin-tagged probes)</text>'
yy = REF + 46
for s, e in cap[:10]:
    b += f'<line x1="{s}" y1="{yy}" x2="{e}" y2="{yy}" stroke="{T}" stroke-width="6"/>'; yy += 11
for i, l in enumerate(['Library made first,', 'then fragments that', 'stick to a bait are', 'pulled out']):
    b += f'<text x="30" y="{REF+70+i*20}" font-size="14.5" fill="{TX}">{l}</text>'
b += f'<text x="30" y="322" font-size="14.5" fill="{M}">Reads start at random places and spill past the exon edges; coverage is uneven</text>'
ox = 640
amp = [(ox + 170, ox + 380)] * 46
b += f'<path d="M{ox+170},{COVB} V{COVB-70} H{ox+380} V{COVB} z" fill="{T}" opacity="0.55"/><line x1="{ox+10}" y1="{COVB}" x2="{ox+540}" y2="{COVB}" stroke="#55646f" stroke-width="1.5"/>'
b += f'<text x="{ox+10}" y="58" font-size="14" fill="{M}">coverage</text><text x="{ox+394}" y="62" font-size="14" fill="#7fc8c8">a block: full depth</text><text x="{ox+394}" y="80" font-size="14" fill="#7fc8c8">between the primers,</text><text x="{ox+394}" y="98" font-size="14" fill="#7fc8c8">nothing outside</text>'
b += f'<line x1="{ox+10}" y1="{REF}" x2="{ox+540}" y2="{REF}" stroke="#55646f" stroke-width="4"/><rect x="{ox+200}" y="{REF-10}" width="150" height="20" fill="{G}"/><text x="{ox+275}" y="{REF+5}" font-size="13.5" font-weight="700" text-anchor="middle" fill="#12191f">target</text>'
b += f'<line x1="{ox+170}" y1="{REF+24}" x2="{ox+205}" y2="{REF+24}" stroke="{C}" stroke-width="5" marker-end="url(#ahc)"/><line x1="{ox+380}" y1="{REF+24}" x2="{ox+345}" y2="{REF+24}" stroke="{C}" stroke-width="5" marker-end="url(#ahc)"/><text x="{ox+395}" y="{REF+29}" font-size="14" fill="{C}">primer pair</text>'
yy = REF + 46
for i in range(10):
    b += f'<line x1="{ox+170}" y1="{yy}" x2="{ox+380}" y2="{yy}" stroke="{T}" stroke-width="6"/>'; yy += 11
for i, l in enumerate(['PCR copies only', 'the stretch between', 'two primers']):
    b += f'<text x="{ox+10}" y="{REF+70+i*20}" font-size="14.5" fill="{TX}">{l}</text>'
b += f'<text x="{ox+10}" y="322" font-size="14.5" fill="{M}">Every read starts and ends at the same base: duplicates cannot be told apart</text>'
save('target_enrichment', 'Target enrichment: hybrid capture vs amplicon, with coverage profiles', 1200, 335, b)

# ── ChIP-seq and ATAC-seq ──
random.seed(11)
W = 1200
b = f'<text x="20" y="26" font-size="19" font-weight="600" fill="{HD}">In the nucleus</text>'
DY = 78
b += f'<line x1="150" y1="{DY}" x2="1180" y2="{DY}" stroke="#55646f" stroke-width="4"/>'
nuc = [170 + i * 44 for i in range(8)] + [800 + i * 44 for i in range(9)]
for x in nuc:
    b += f'<circle cx="{x}" cy="{DY}" r="19" fill="{P}"/><path d="M{x-19},{DY-5} q19,-12 38,0 M{x-19},{DY+6} q19,-12 38,0" stroke="#55646f" stroke-width="3" fill="none"/>'
TF = 640
b += f'<path d="M{TF-34},{DY-6} q34,-44 68,0 q-34,22 -68,0 z" fill="{C}"/><text x="{TF}" y="{DY-36}" font-size="14" text-anchor="middle" fill="{C}">transcription factor</text>'
b += f'<text x="20" y="{DY-4}" font-size="14" fill="{LP}">nucleosomes:</text><text x="20" y="{DY+14}" font-size="14" fill="{LP}">DNA wrapped up</text>'
b += f'<path d="M508,{DY+30} v8 H772 v-8" stroke="{G}" stroke-width="2" fill="none"/><text x="640" y="{DY+58}" font-size="14.5" text-anchor="middle" fill="{G}">open chromatin: no nucleosomes, DNA exposed</text>'
def track(y, title, sub, col, path, note):
    s = f'<text x="20" y="{y-22}" font-size="16.5" font-weight="600" fill="{col}">{title}</text><text x="20" y="{y-3}" font-size="13.5" fill="{M}">{sub}</text>'
    s += f'<path d="{path}" fill="{col}" opacity="0.75"/><line x1="150" y1="{y}" x2="1180" y2="{y}" stroke="#55646f" stroke-width="1.5"/>'
    s += f'<text x="1180" y="{y-40}" font-size="14" text-anchor="end" fill="{TX}">{note}</text>'
    return s
def prof(y, f, scale):
    pts = [(x, y - scale * max(0, f(x) + random.uniform(0, 0.05))) for x in range(150, 1181, 4)]
    return f'M150,{y} ' + ' '.join(f'L{x},{v:.1f}' for x, v in pts) + f' L1180,{y} z'
g = lambda x, m, s: math.exp(-((x - m) / s) ** 2)
b += track(215, 'ChIP-seq', 'antibody pull-down', C, prof(215, lambda x: g(x, TF, 34), 62), 'a sharp peak: this protein was bound here')
b += track(300, 'ATAC-seq', 'transposase tagging', G, prof(300, lambda x: 0.9 * g(x, 580, 46) + 0.9 * g(x, 705, 46) + 0.55 * g(x, TF, 90) - 0.55 * g(x, TF, 22), 62), 'a broader peak: the DNA is accessible here')
b += f'<text x="{TF}" y="318" font-size="13" text-anchor="middle" fill="{M}">dip: the bound protein shields its own site</text>'
b += f'<line x1="{TF}" y1="{DY+8}" x2="{TF}" y2="300" stroke="#55646f" stroke-width="1.5" stroke-dasharray="4 4"/>'
save('chip_atac', 'ChIP-seq and ATAC-seq: what the read pile-ups mean', W, 330, b)

# ── long-read libraries ──
LT = '#7fc8c8'
def step(x, n, title): return f'<text x="{x}" y="28" font-size="18" font-weight="600" fill="{HD}">{n} · {title}</text>'
def cap(x, lines, y=196): return ''.join(f'<text x="{x}" y="{y+i*20}" font-size="14.5" fill="{TX if i == 0 else M}">{l}</text>' for i, l in enumerate(lines))
def duplex(x0, x1, y=110): return f'<line x1="{x0}" y1="{y-6}" x2="{x1}" y2="{y-6}" stroke="{T}" stroke-width="6"/><line x1="{x0}" y1="{y+6}" x2="{x1}" y2="{y+6}" stroke="{LT}" stroke-width="6"/>'
def arrow(x): return f'<path d="M{x},110 h34 m-9,-7 l9,7 l-9,7" stroke="{M}" stroke-width="3" fill="none"/>'
def hairpins(x0, x1, y=110):
    return (f'<path d="M{x0},{y-6} h-18 C{x0-56},{y-24} {x0-56},{y+24} {x0-18},{y+6} h18" stroke="{C}" stroke-width="6" fill="none"/>'
            f'<path d="M{x1},{y-6} h18 C{x1+56},{y-24} {x1+56},{y+24} {x1+18},{y+6} h-18" stroke="{C}" stroke-width="6" fill="none"/>')
b = step(20, 1, 'Long fragments') + duplex(40, 340) + f'<text x="190" y="88" font-size="14" text-anchor="middle" fill="{M}">15–20 kb, double-stranded</text>'
b += f'<text x="40" y="140" font-size="13" fill="{T}">forward strand</text><text x="340" y="140" font-size="13" text-anchor="end" fill="{LT}">reverse strand</text>'
b += cap(20, ['Shear gently to 15–20 kb', 'Needs long, undamaged DNA to start with', 'No PCR: the original molecules are sequenced'])
b += arrow(370) + step(420, 2, 'Hairpin adapters') + duplex(480, 720) + hairpins(480, 720)
b += f'<text x="600" y="88" font-size="14" text-anchor="middle" fill="{C}">a hairpin joins the two strands at each end</text>'
b += cap(420, ['A hairpin adapter is ligated to each end', 'The two strands are now one closed loop:', 'the "SMRTbell"'])
b += arrow(770) + step(820, 3, 'Primer and polymerase') + duplex(900, 1120) + hairpins(900, 1120)
b += f'<ellipse cx="862" cy="110" rx="20" ry="15" fill="{G}"/><text x="862" y="70" font-size="14" text-anchor="middle" fill="{G}">polymerase</text>'
b += f'<path d="M1030,74 a112,60 0 0 1 150,36" stroke="{M}" stroke-width="2" fill="none" stroke-dasharray="5 4" marker-end="url(#ahm)"/><text x="1040" y="64" font-size="13" fill="{M}">round and round</text>'
b += cap(820, ['A primer and one polymerase bind a hairpin', 'One loaded loop drops into each well', 'The polymerase can lap the loop many times'])
b = b.replace('</text><ellipse', '</text><defs><marker id="ahm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#9aa8b2"/></marker></defs><ellipse', 1)
save('pacbio_library', 'PacBio library: the SMRTbell', 1200, 250, b)

b = step(20, 1, 'Long DNA, as extracted') + duplex(40, 340) + f'<text x="190" y="88" font-size="14" text-anchor="middle" fill="{M}">10 kb to over 100 kb</text>'
b += cap(20, ['No need to fragment: longer DNA, longer reads', 'Ends are repaired so adapters can attach', 'No PCR: the original molecules are sequenced'])
b += arrow(370) + step(420, 2, 'Adapters with a motor') + duplex(480, 720)
b += f'<path d="M480,104 l-34,-24 M480,116 l-34,24 M720,104 l34,-24 M720,116 l34,24" stroke="{C}" stroke-width="6" fill="none" stroke-linecap="round"/>'
b += f'<circle cx="456" cy="86" r="13" fill="{G}"/><circle cx="744" cy="134" r="13" fill="{G}"/>'
b += f'<text x="600" y="72" font-size="14" text-anchor="middle" fill="{C}">forked adapter on each end</text><text x="600" y="150" font-size="14" text-anchor="middle" fill="{G}">motor protein, already attached</text>'
b += cap(420, ['An adapter is ligated to each end', 'It carries the motor protein, parked', 'and waiting, on one strand'])
b += arrow(770) + step(820, 3, 'At the pore')
b += f'<rect x="860" y="118" width="128" height="18" rx="4" fill="#33424d"/><rect x="1012" y="118" width="128" height="18" rx="4" fill="#33424d"/>'
b += f'<path d="M972,96 h18 l4,62 h-18 z M1028,96 h-18 l-4,62 h18 z" fill="{P}"/>'
b += f'<path d="M930,44 C960,50 1000,60 1000,84 V176" stroke="{T}" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M936,36 C980,40 1010,56 1060,52 S1130,40 1150,58" stroke="{LT}" stroke-width="6" fill="none" stroke-linecap="round"/>'
b += f'<ellipse cx="1000" cy="84" rx="22" ry="13" fill="{G}"/><text x="1036" y="90" font-size="13" fill="{G}">motor unzips the DNA</text><text x="1180" y="28" font-size="13" text-anchor="end" fill="{LT}">other strand stays outside</text>'
b += f'<text x="866" y="152" font-size="13" fill="{M}">membrane</text><text x="1036" y="170" font-size="13" fill="{LP}">pore</text>'
b += cap(820, ['The adapter finds a pore; the motor starts', 'It feeds one strand through at a steady rate', 'When it finishes, the pore takes the next molecule'])
save('nanopore_library', 'Nanopore library: adapters carrying a motor protein', 1200, 250, b)
print('wrote 4 figures')
