# Render the 3D structure pictures in reveal/img/structures/ with open-source PyMOL.
#
#   conda create -p <env> -c conda-forge pymol-open-source pillow
#   <env>/bin/pymol -cq src/figures/structures.py -- <structures_dir> reveal/img/structures [name ...]
#
# <structures_dir> holds the input coordinates (not kept in this repository):
#   AF-<UniProt>.pdb   AlphaFold DB models (alphafold.ebi.ac.uk, CC BY 4.0): P04637 TP53, P48431 SOX2,
#                      P49711 CTCF, P38398 BRCA1. pLDDT is in the B-factor column.
#   <PDB>.cif.gz       experimental structures from files.rcsb.org (CC0): 1KX5 nucleosome, 6T90 OCT4-SOX2
#                      on a nucleosome, 7ENC Mediator + pre-initiation complex, 5XJC spliceosome,
#                      6WG3 cohesin-NIPBL-DNA, 1JEY Ku on DNA, 2O8B MutS-alpha on a mismatch,
#                      6HKT six-nucleosome chromatin fibre with H1, 5FLM transcribing RNA polymerase II,
#                      4UG0 human 80S ribosome.
# dna_bform needs no input: PyMOL builds an ideal 24 bp B-form double helix (fnab).
# AlphaFold models are coloured by pLDDT; complexes one pastel per protein chain, DNA orange, RNA red.
# Output PNGs have a transparent background (for the dark slides) and are cropped to the molecule;
# the copies in reveal/img/structures/ were then scaled to fit 1000 x 800.
import sys, os
from pymol import cmd

src, out = sys.argv[1], sys.argv[2]
only = set(sys.argv[3:])
PLDDT = [("vhigh", "0x2f7bff", "b > 90"), ("conf", "0x65cbf3", "b > 70 and b < 90.0001"),
         ("low", "0xffdb13", "b > 50 and b < 70.0001"), ("vlow", "0xff7d45", "b < 50.0001")]
PASTEL = ["0x7fc8c2", "0x9db7e8", "0xb9a6e6", "0x8fd3a0", "0xe6b3cc", "0xa8d8ea", "0xc9d68a", "0xd7b8a0",
          "0x86b6c9", "0xc3aed6", "0x9ad0b5", "0xe2c4a0", "0xa3b8d9", "0xb7dcc0", "0xd4a9c7", "0x94c7d6"]
DNA, RNA = "0xf0a04b", "0xf2705a"

def common():
    cmd.bg_color("black")
    cmd.set("ray_opaque_background", 0)
    cmd.set("antialias", 2)
    cmd.set("ambient", 0.35); cmd.set("direct", 0.6); cmd.set("specular", 0.15)
    cmd.set("ray_shadows", 0); cmd.set("depth_cue", 1); cmd.set("fog_start", 0.5)
    cmd.set("orthoscopic", 1)
    cmd.hide("everything")
    cmd.remove("solvent or hydro")

def shoot(name, w=1400, h=1050):
    cmd.orient("all"); cmd.zoom("all", 3, complete=1)
    for k, v in VIEW_TURNS.get(name, []): cmd.turn(k, v)
    cmd.ray(w, h)
    path = os.path.join(out, name + ".png")
    cmd.png(path, dpi=150)
    from PIL import Image
    im = Image.open(path); box = im.getchannel("A").getbbox()
    pad = 24; box = (max(box[0]-pad, 0), max(box[1]-pad, 0), min(box[2]+pad, im.width), min(box[3]+pad, im.height))
    im.crop(box).save(path, optimize=True)
    print("rendered", name, cmd.count_atoms("all"))

VIEW_TURNS = {"chromatin_fibre_6hkt": [("x", 90)]}
HIGHLIGHT = {"6T90": {"K": "0xff5fa2", "L": "0x7c5cff"}}  # OCT4 (POU domain), SOX2 on the nucleosome

def alphafold(name, acc, mode="cartoon"):
    cmd.reinitialize(); cmd.load(os.path.join(src, "AF-%s.pdb" % acc), "m"); common()
    cmd.show("cartoon"); cmd.set("cartoon_transparency", 0)
    cmd.set("cartoon_loop_radius", 0.45); cmd.set("cartoon_oval_length", 1.5); cmd.set("cartoon_rect_length", 1.6)
    for _, col, sel in PLDDT: cmd.color(col, sel)
    shoot(name)

def complex_(name, pdb, style="surface", w=1400, h=1050):
    cmd.reinitialize(); cmd.load(os.path.join(src, pdb + ".cif.gz"), "m"); common()
    cmd.remove("hetatm and not polymer")
    chains = cmd.get_chains("polymer.protein")
    for i, ch in enumerate(chains):
        cmd.color(PASTEL[i % len(PASTEL)], "polymer.protein and chain '%s'" % ch)
    na = "polymer.nucleic"
    dna = "polymer.nucleic and resn DA+DC+DG+DT"
    cmd.color(RNA, na); cmd.color(DNA, dna)
    for ch, col in HIGHLIGHT.get(pdb, {}).items(): cmd.color(col, "polymer.protein and chain " + ch)
    if style == "spheres":   # space-filling: histones in two blues, DNA orange
        cmd.color("0x7fa6d9", "polymer.protein"); cmd.color("0xa9c4ea", "polymer.protein and resi 1-40")
        cmd.show("spheres"); cmd.set("sphere_scale", 1.2); cmd.set("ray_shadows", 1); cmd.set("ambient", 0.25)
    elif style == "surface":
        cmd.set("surface_quality", 0); cmd.set("solvent_radius", 2.2)
        cmd.set("surface_mode", 3)
        cmd.show("surface", "polymer.protein")
        cmd.show("spheres", na); cmd.set("sphere_scale", 1.15)
    else:
        cmd.show("cartoon", "polymer.protein")
        cmd.set("cartoon_ring_mode", 3); cmd.set("cartoon_ladder_mode", 1)
        cmd.show("cartoon", na); cmd.set("cartoon_nucleic_acid_color", -1)
        cmd.show("sticks", na + " and not name P+OP1+OP2+O5'+C5'+O3'"); cmd.set("stick_radius", 0.5)
    shoot(name, w, h)

BASES = {"DA": "0x8fd3a0", "DT": "0xf0a08b", "DG": "0xf0c478", "DC": "0x9db7e8"}  # A green, T coral, G gold, C blue

def dna_bform(name, style):
    """Ideal B-DNA, helix axis vertical. spheres: space-filling, shows the grooves; sticks: the base pairs."""
    cmd.reinitialize(); cmd.fnab("GCATGACTAGCTTACGGATCAGCT", name="m", mode="DNA", form="B", dbl_helix=1); common()
    backbone = "name P+OP1+OP2+O5'+C5'+C4'+C3'+O3'+C2'+C1'+O4'"
    cmd.color("0xcfd8dd", backbone)
    for resn, col in BASES.items(): cmd.color(col, "resn %s and not (%s)" % (resn, backbone))
    if style == "spheres":
        cmd.show("spheres"); cmd.set("sphere_scale", 1.0); cmd.set("ray_shadows", 1); cmd.set("ambient", 0.25)
    else:
        cmd.show("sticks"); cmd.set("stick_radius", 0.32)
        cmd.show("cartoon"); cmd.set("cartoon_ring_mode", 0); cmd.set("cartoon_ladder_mode", 0)
        cmd.set("cartoon_tube_radius", 0.5); cmd.set("cartoon_nucleic_acid_color", "0xcfd8dd")
    VIEW_TURNS[name] = [("z", 90)]
    shoot(name, 900, 1500)

def dna_variant(name):
    """Title picture for Day 2: the same helix lying on its side, one base pair picked out."""
    cmd.reinitialize(); cmd.fnab("GCATGACTAGCTTACGGATCAGCT", name="m", mode="DNA", form="B", dbl_helix=1); common()
    cmd.color("0x8fa3ad", "all"); cmd.color("0xc5d0d6", "name P+OP1+OP2+O5'+C5'+C4'+C3'+O3'+C2'+C1'+O4'")
    cmd.color("0xe76f51", "(chain A and resi 12) or (chain B and resi \\-12)")
    cmd.show("spheres"); cmd.set("ray_shadows", 1); cmd.set("ambient", 0.25)
    shoot(name, 1500, 700)

def ribosome(name, pdb):
    """Human 80S: space-filling; 60S blue (rRNA pale, proteins darker), 40S gold, tRNA red."""
    cmd.reinitialize(); cmd.load(os.path.join(src, pdb + ".cif.gz"), "m"); common()
    cmd.remove("hetatm and not polymer")
    cmd.color("0xb8cdea", "chain L* and polymer.nucleic"); cmd.color("0x6f93cf", "chain L* and polymer.protein")
    cmd.color("0xf2dba0", "chain S* and polymer.nucleic"); cmd.color("0xd9a441", "chain S* and polymer.protein")
    cmd.color(RNA, "chain S6")
    cmd.show("spheres"); cmd.set("sphere_scale", 1.3); cmd.set("ray_shadows", 1); cmd.set("ambient", 0.25)
    shoot(name)

JOBS = {
    "af_tp53":  lambda: alphafold("af_tp53", "P04637"),
    "af_sox2":  lambda: alphafold("af_sox2", "P48431"),
    "af_ctcf":  lambda: alphafold("af_ctcf", "P49711"),
    "af_brca1": lambda: alphafold("af_brca1", "P38398"),
    "nucleosome_1kx5": lambda: complex_("nucleosome_1kx5", "1KX5", "cartoon"),
    "pioneer_6t90":    lambda: complex_("pioneer_6t90", "6T90", "cartoon"),
    "ku_1jey":         lambda: complex_("ku_1jey", "1JEY", "cartoon"),
    "muts_2o8b":       lambda: complex_("muts_2o8b", "2O8B", "cartoon"),
    "cohesin_6wg3":    lambda: complex_("cohesin_6wg3", "6WG3", "surface"),
    "spliceosome_5xjc": lambda: complex_("spliceosome_5xjc", "5XJC", "surface"),
    "pic_mediator_7enc": lambda: complex_("pic_mediator_7enc", "7ENC", "surface"),
    "dna_bform":        lambda: dna_bform("dna_bform", "spheres"),
    "dna_bform_sticks": lambda: dna_bform("dna_bform_sticks", "sticks"),
    "dna_variant":      lambda: dna_variant("dna_variant"),
    "chromatin_fibre_6hkt": lambda: complex_("chromatin_fibre_6hkt", "6HKT", "spheres"),
    "pol2_5flm":        lambda: complex_("pol2_5flm", "5FLM", "surface"),
    "ribosome_4ug0":    lambda: ribosome("ribosome_4ug0", "4UG0"),
}
for n, f in JOBS.items():
    if not only or n in only: f()
