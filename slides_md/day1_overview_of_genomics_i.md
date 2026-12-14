+++
title: Genomics I
footer: MET995 Next Generation Sequencing I · Day 1 · Overview of Genomics I
+++

<!-- .slide: class="title" -->
<div class="cols wide-left middle" markdown="1">
<div markdown="1">
<div class="kicker">MET995 · Day 1 of 4</div>

# Overview of Genomics I

<p class="sub">DNA, chromosomes, genes.</p>

<div class="chips"><span class="chip">UCSC Genome Browser</span><span class="chip">BLAT</span><span class="chip">Ensembl</span></div>
</div>
<figure class="struct"><img src="img/structures/dna_bform_sticks.png" alt="Atomic model of the DNA double helix" style="max-height:440px"></figure>
</div>

<div>Dr Kez Cleal: <strong>clealk@cardiff.ac.uk</strong></div>

Note:
The aim of these first four days is to build up a shared understanding of basic principles of genomics, and experiment with core tools such as samtools and genome browsers.

---

## Module overview

<div class="cols wide-left" markdown="1">
<div markdown="1">

| Block | Lectures | What you'll do |
|---|---|---|
| **Overview of Genomics** | 1–3 | The biology behind the data + how sequencing works |
| **NGS & workflow** | 4 | File formats, the workflow |
| NGS sequence alignment | 5–8 | Alignment, kmers, sequence analysis |
| NGS processing and variant calling | 9–10 | Produce clean BAMs and call SNVs/indels |
| Annotating and interpreting variants | 11 | Identify deleterious rare variants |
| Advanced NGS analysis | 12 | WGS, long-read analysis, and calling other variant classes |
| Pipelines in Nextflow | 13–14 | Reproducible workflows |

</div>
<div markdown="1">
<div class="why" markdown="1">
To ask the right questions, you need to think like a biologist **and** a data scientist!
</div>
<div class="card gold" markdown="1">
### Assessment link
One report, built up in parts as the module goes on. Part 1 comes from these four days.
</div>
</div>
</div>

Note:
Genetics studies one gene or a few loci at a time; genomics all of the DNA at once (sequence, annotation, variation, function). With modern sequencing technologies, the bottleneck has moved from generating data to interpreting it.

---

## How you will be assessed

<div class="cols wide-left" markdown="1">
<div markdown="1">

| Report | What you do | Taught in | Words | Weight |
|---|---|---|---|---|
| **Part&nbsp;1** | **Read the evidence**: decide which variant calls are real and justify each one from the reads using a genome browser | Lectures&nbsp;1–4 | 1,000 | 20% |
| **Part&nbsp;2** | Alignment | Lectures&nbsp;5–8 | 1,500 | 30% |
| **Part&nbsp;3** | Annotate and filter a VCF to find variants likely to cause a neurodevelopmental condition<br><span class="small muted">9–10 · NGS processing and variant calling: produce clean BAMs and call SNVs/indels<br>11 · Annotating and interpreting variants: identify deleterious rare variants<br>12 · Advanced NGS analysis: WGS, long-read analysis, and calling other variant classes</span> | <span style="white-space:nowrap">Lectures 9–12</span> | 1,500 | 30% |
| **Part&nbsp;4** | Writing pipelines in Nextflow | <span style="white-space:nowrap">Lectures 13–14</span> | – | – |
| **Talk** | Presentation: 10 min + 5 min of questions, one-to-one | Whole module | – | 20% |

<div class="small muted">Parts 1–3 are handed in together as <strong>one report of up to 4,000 words</strong>. Part 1 is briefed on Day 4; its data are on Learning Central.</div>
</div>
<div markdown="1">
<div class="stats">
<div class="stat"><b>Thu 4 Feb</b><span>2027, 1 pm. Report and presentation slides, both on Learning Central</span></div>
<div class="stat coral"><b>Fri 5 Feb</b><span>2027. Presentations, in person</span></div>
</div>
<div class="card plum small" markdown="1">
**Nextflow** is taught last, so it is not expected in the report. However, you may still be questioned on it during the presentation.
</div>
</div>
</div>

Note:
One report, three aligned parts, one deadline. Each part is set by the people teaching that block, so you can finish part 1 while these four days are fresh and before the alignment block starts. The full brief for part 1 is the last content slide of Day 4, after you have practised the same task in class.
The module description still applies: the report documents the design, implementation and critical evaluation of a complete NGS workflow. Part 1 is the "can you read the data and judge a result" end of that. Parts 2 and 3 are briefed in their own blocks.
Presentation: slides go in with the report on the Thursday; you present them one-to-one on the Friday.

---

## Today

<div class="cols" markdown="1">
<div class="card teal" markdown="1">
### Session 1
**DNA, chromosomes and the genome**

- 60 min: the cell → what a sample is → DNA, replication, damage and repair → chromosomes → genomes
- 30 min practical: *Genome GPS* with the UCSC Genome Browser and BLAT
</div>
<div class="card coral" markdown="1">
### Session 2
**From genes to proteins**

- 60 min: how transcription is regulated (factors, chromatin, enhancers, 3D folding) → splicing → the genetic code → proteins
- 30 min practical: *Sequence detectives* with BLAT and Ensembl
</div>
</div>

<p class="small muted">By the end of today you should be able to: use a genome browser such as UCSC browser · explain strand, exon, intron, UTR, CDS · reverse-complement and translate a sequence · use BLAT to find where a sequence sits in the genome.</p>


---

<!-- .slide: class="divider" data-background-color="#1f6468" -->
<div class="kicker">Session 1 · Lecture</div>

## What are we actually sequencing?

From one cell to a tube of DNA: a zoom through the scales of a human body

Note:
The thread for the whole module: every dataset is a slice through a living, layered, changing system. Before any coordinates or file formats, you should be able to ask "what *is* this sample?".

---

## Domains of life and genomics

Three domains of cellular life, plus the viruses:

<div class="cols four small" markdown="1">
<div class="card teal" markdown="1">
<figure class="struct"><img src="img/photo/ecoli_sem.jpg" alt="Scanning electron micrograph of E. coli" style="height:105px;width:100%;object-fit:cover;border-radius:6px"></figure>

### Bacteria
No nucleus, ~1 µm. One small, usually circular chromosome: *E. coli* has **4.6 Mb, ~4,300 genes**, packed end to end.
</div>
<div class="card gold" markdown="1">
<figure class="struct"><img src="img/photo/archaea_halobacterium.jpg" alt="Scanning electron micrograph of Halobacterium salinarum" style="height:105px;width:100%;object-fit:cover;border-radius:6px"></figure>

### Archaea
Look like bacteria, but copy and read DNA with machinery more like **ours**. Hot springs, salt lakes, your gut.
</div>
<div class="card coral" markdown="1">
<figure class="struct"><img src="img/photo/cells_fluorescent.jpg" alt="Fluorescence micrograph of endothelial cells: nuclei blue, microtubules green, actin red" style="height:105px;width:100%;object-fit:cover;border-radius:6px"></figure>

### Eukaryotes
A **nucleus** and internal compartments. 10–100 µm, **~1,000× the volume** of a bacterium. Animals, plants, fungi, protists.
</div>
<div class="card plum" markdown="1">
<figure class="struct"><img src="img/photo/sarscov2_tem.jpg" alt="Transmission electron micrograph of SARS-CoV-2 particles" style="height:105px;width:100%;object-fit:cover;border-radius:6px"></figure>

### Viruses
**Not cells**: a genome (DNA *or* RNA, ~2 kb to 2.5 Mb) in a protein coat. They can only copy themselves **inside** a cell.
</div>
</div>


Note:
Bacteria and archaea are "prokaryotes" (no nucleus), but they are as different from each other as either is from us (Woese's three domains, 1977–1990). The older "kingdoms" (animals, plants, fungi, protists) all sit inside the eukaryotes. Viruses: SARS-CoV-2 is 30 kb of RNA; the largest giant viruses (pandoraviruses) reach ~2.5 Mb, bigger than some bacteria. Sequencing them is the same chemistry (RNA viruses via cDNA), and viral reads turn up in human samples (EBV in the 1000 Genomes cell lines, HPV in cervical tumours). Endogenous retroviruses (HERVs) make up ~8% of the human genome; you will see them as LTR elements in the repeat track. A stool sample is mostly bacterial DNA. Sender, Fuchs & Milo 2016: ~3.8 × 10^13 bacteria vs ~3.0 × 10^13 human cells. Gene density: E. coli ~1 gene per kb; human ~1 per 150 kb.

---

## Development: one genome, many programmes

<div class="cols wide-left middle" markdown="1">
<div markdown="1">

- Cells divide, signal to each other and switch on different **gene-regulatory programmes**
- Same DNA in a neuron and a liver cell; different genes **expressed**
- **Environment** steers the trajectory: nutrition, infection, UV, smoking, age
- Every division copies 6.2 billion bases imperfectly: **somatic mutations** accumulate, roughly **20–40 per cell per year** in adult tissues

</div>
<figure class="struct"><img src="img/photo/blastocyst_photo.jpg" alt="Light micrograph of a human blastocyst" style="max-height:320px;border-radius:6px"><figcaption>A human <b>blastocyst</b>, day 5, about 0.2 mm across: the inner cell mass becomes you. Ekem (RWJMS IVF Program), public domain</figcaption></figure>
</div>

<div class="why" markdown="1">
No two of your cells have *exactly* the same genome: a sample is a **population** of genomes.
</div>

Note:
Rates: Ju et al. 2017 (Nature) for early embryonic divisions; Mitchell et al. 2022 (Nature) ~17–20 SNVs per year in haematopoietic stem cells; Lee-Six et al. 2019 (Nature) ~40–50 per year in colonic crypts. Mutations from the first divisions are shared by large fractions of the body (mosaic variants, Day 2); late ones by tiny clones.

---

## Two copies of everything: haplotypes and ploidy

<div class="cols wide-left" markdown="1">
<div markdown="1">
<div class="svgfile" data-file="figures/haplotypes_ploidy.svg" data-style="max-height:175px"></div>

<div class="small" markdown="1">

- Autosomes come in **homologous pairs** (one maternal, one paternal) carrying **alleles**: **homozygous** (A/A) or **heterozygous** (A/G)
- A **haplotype** is the run of alleles sitting together on **one** copy, inherited as a block; separating them is **phasing** (Day 3)
- Files code genotypes as **0** = reference, **1** = alternative: `0/1` het, `1/1` hom; `/` = *unphased*, `|` = *phased*

</div>
</div>
<div class="small" markdown="1">

**Ploidy** = how many chromosome sets a cell carries:

| Ploidy | Sets | Who |
|---|---|---|
| **Haploid** (n) | 1 | eggs, sperm; male honeybees |
| **Diploid** (2n) | 2 | your body cells; most animals |
| **Triploid** (3n) | 3 | bananas, seedless watermelons |
| **Tetraploid** (4n) | 4 | potato, pasta wheat |
| **Hexaploid** (6n) | 6 | bread wheat (a ~17 Gb genome) |

<div class="card coral" markdown="1">
**Aneuploidy**: wrong count of *one* chromosome. **Trisomy** 21 (Down), 18, 13; **monosomy** X (Turner); common in cancers.
</div>
</div>
</div>

<div class="why" markdown="1">
Variant callers **assume a ploidy**. Diploid means reads split roughly **0%, 50% or 100%**; anything else hints at a mixture, copy-number change, or tumour.
</div>

Note:
Polyploid crops: banana (Cavendish) 3n = 33, sterile, hence no seeds; potato 4n = 48; durum wheat 4n, bread wheat 6n = 42 with three sub-genomes (A, B, D); garden strawberry 8n = 56. Many plants, some fish and frogs are polyploid; mammals essentially never. In humans a whole extra set (triploidy, 69 chromosomes) happens in ~1–3% of conceptions and almost always miscarries; only trisomies 21, 18 and 13 and sex-chromosome aneuploidies (45,X; 47,XXY; 47,XXX; 47,XYY) reach birth with any frequency. Our liver cells and megakaryocytes are naturally polyploid: "diploid" is a statement about the germline.
In VCF files, `|` marks phased genotypes within a phase set (which alleles sit on the same haplotype); it does not universally mean maternal-first unless phased with parental genotypes (a trio).
The haplotype idea returns as: long reads that phase variants, and maternal/paternal methylation at H19 (Day 3); phased genotypes in VCF and haplotype tags on reads (Day 4).

---

## Zoom out: what is a sample?

<div class="zoom" style="--n:5">
<div class="step"><img src="img/photo/vitruvian_man.jpg" alt="Leonardo da Vinci's Vitruvian Man"><b>A person</b><span>~36 trillion cells, a few hundred cell types</span></div>
<div class="step"><img src="img/photo/colon_histology.jpg" alt="Stained section of colon wall, showing rows of crypts"><b>Organ → tissue</b><span>built from repeating <b>functional tissue units</b></span></div>
<div class="step"><img src="img/photo/cells_fluorescent.jpg" alt="Fluorescence micrograph of cells: nuclei blue"><b>A cell</b><span>one nucleus: 2 × 3.1 Gb, ~6.6 pg of DNA</span></div>
<div class="step"><img src="img/photo/karyotype.png" alt="Human karyotype"><b>Chromosomes</b><span>46, packed as chromatin</span></div>
<div class="step hl"><img src="img/structures/dna_bform.png" alt="Atomic model of DNA" style="object-fit:contain"><b>The tube</b><span>1 µg of DNA ≈ <b>150,000 genomes</b>, sheared into fragments</span></div>
</div>

Every sequencing experiment starts by **choosing a slice** (a tissue, a biopsy, a blood draw, one cell) and then **averaging** over whatever is in it.

Note:
1 µg / 6.6 pg per diploid genome ≈ 150,000 genome copies: a typical WGS library input is a population, not "a genome". Think about a buccal swab, a tumour biopsy and a blood sample: which cells are those 150,000 genomes from in each?
Useful numbers: 3.1 billion bp per haploid genome, 6.2 billion in a diploid cell; ~2 m of DNA per nucleus in a space ~6 µm across; ~98 years to read one haploid genome aloud at one base per second. ~84% of cells are red blood cells with no nucleus (Sender et al. 2016), so 'your DNA would reach the Sun' claims are overstated.

---

## Blood: the mixture you'll sample most

<div class="cols wide-right middle" markdown="1">
<figure class="struct"><img src="img/photo/blood_sem.jpg" alt="Scanning electron micrograph of human blood cells" style="max-height:270px;border-radius:6px"><figcaption>Human blood (scanning electron micrograph): disc-shaped <b>red cells</b>, knobbly <b>white cells</b>, small <b>platelets</b>. B. Wetzel and H. Schaefer, National Cancer Institute, public domain</figcaption></figure>
<div class="small" markdown="1">

| Per µL of blood | Count | DNA? |
|---|---|---|
| Red blood cells | ~5,000,000 | **none** (no nucleus or mitochondria) |
| Platelets | ~250,000 | **no nuclear DNA** (carry mtDNA) |
| White blood cells | ~7,000 | yes: neutrophils 40–70%, lymphocytes 20–40%, monocytes, eosinophils… |
| Plasma | | **cell-free DNA**: ~167 bp fragments from dying cells |

</div>
</div>

<div class="small" markdown="1">

- "Germline DNA from blood" is really the DNA of **neutrophils and lymphocytes**. Usually the same germline genome, but **clonal haematopoiesis** (Day 2) can sneak in
- Plasma **cfDNA** mixes fragments from all over the body: ~10% from the placenta in pregnancy (prenatal testing), often **<1% from a tumour** (liquid biopsy)

</div>

Note:
Typical adult ranges: RBC 4–6 million/µL, WBC 4,000–11,000/µL, platelets 150–400 × 10^3/µL. cfDNA comes mostly from blood-cell turnover (Moss et al. 2018). Fetal fraction in maternal plasma ~10% at 10–20 weeks.

---

## Every assay is a slice through this complexity

<div class="cols three" markdown="1">
<div class="card teal" markdown="1">
### Bulk DNA / RNA
Thousands to millions of cells **averaged**. Cheap, deep, standard.

A variant's **allele fraction** tells you what *fraction* of the mixture carries it.
</div>
<div class="card plum" markdown="1">
### Single-cell
Each cell profiled separately: **cell types, states, clones**.

But cells are pulled out of the tissue: the **architecture is lost**, and fragile cells drop out.
</div>
<div class="card gold" markdown="1">
### Spatial
Measurements **stay on the tissue section**, keeping who sits next to whom.

Fewer molecules per spot, and one thin slice of a 3D organ.
</div>
</div>

<div class="cols" markdown="1">
<div class="card coral" markdown="1">
### Cell-free DNA
Fragments from the whole body in one blood draw. Dilute, short, non-invasive.
</div>
<div class="card" markdown="1">
### Long single molecules
One DNA molecule per read: **haplotypes** and **methylation** together.
</div>
</div>

Note:
Here the point is the sampling trade-off. Day 3 covers how each of these datasets is made (single-cell and single-nucleus RNA-seq, spatial, cell-free tumour DNA, long reads); MET998 covers single-cell and spatial analysis. A question to try: which of these could tell you that a mutation is in the epithelium but not the immune cells next to it?

---

## Cancer: where you cut matters

<div class="cols wide-left" markdown="1">
<div markdown="1">

A solid tumour is a **mixture**: cancer cells, normal stroma, immune cells, blood vessels, and the cancer cells themselves form **subclones**.

- **Purity**: the fraction of cells that are cancer
- **Heterogeneity**: different regions carry different mutations; a biopsy samples one region
- Multi-region sequencing (e.g. TRACERx, lung cancer) found many drivers in only *some* regions

<div class="small" markdown="1">

**Expected allele fraction** of a somatic heterozygous mutation in a diploid region:
VAF ≈ purity × fraction of cancer cells carrying it ÷ 2

</div>
</div>
<div markdown="1">
<div class="q" markdown="1">
A mutation sits on one copy in **every** cancer cell. The biopsy is **60%** cancer cells. What fraction of reads should carry it?
<span class="fragment">→ 0.6 × 1 ÷ 2 = **30%**. In a 20%-pure sample, just 10%: easy to dismiss as noise</span>
</div>
<div class="why" markdown="1">
On Day 4 you'll look at **HG008**, a pancreatic tumour cell line, beside normal tissue from the same patient: your coursework dataset.
</div>
</div>
</div>

Note:
Copy-number changes and loss of heterozygosity move VAFs away from purity/2 (e.g. TP53 on Day 4 is ~100% in the tumour because the other copy is lost). Jamal-Hanjani et al. 2017 (NEJM) TRACERx.

---

## The question to ask of every dataset

<div class="cols wide-left middle" markdown="1">
<div class="tasks" markdown="1">
<div class="task" markdown="1">**Whose** genome? One person, a family, a tumour and its host, a pathogen inside a host?</div>
<div class="task" markdown="1">**Which tissue, which cells**, and in what proportions?</div>
<div class="task" markdown="1">**Which molecules**: genomic DNA, RNA, cell-free DNA? Fragmented how?</div>
<div class="task" markdown="1">**Averaged or resolved**: bulk, single cell, spatial, single molecule?</div>
<div class="task" markdown="1">So what **allele fractions** and artefacts should I expect?</div>
</div>
<div class="why" markdown="1">
**What is this sample?** comes before every pipeline choice: aligner settings, caller ploidy, filters, and how you interpret a 12% variant.
</div>
</div>

---

<!-- .slide: class="divider" data-background-color="#1f6468" -->
<div class="kicker">Session 1 · Lecture</div>

## Zooming in: DNA, chromosomes and the genome

What is the genome physically, how big is it, and how is it organised?

---

## DNA: the molecule

<div class="cols wide-left middle" markdown="1">
<div markdown="1">

- A polymer of **nucleotides**: sugar + phosphate + base
- Four bases: **A**, **C**, **G**, **T** (RNA uses **U** instead of T)
- Two strands, held together by base pairing: **A–T** (2 hydrogen bonds) and **G–C** (3)
- Strands are **antiparallel**: one runs 5'→3', its partner 3'→5'
- By convention we always **write sequence 5'→3'**
- The helix has a wide **major groove** and a narrow **minor groove**; proteins read the bases mostly through the major groove

<div class="why" markdown="1">
G–C pairs are "stickier". **GC-rich** and **AT-rich** regions amplify and sequence less evenly, so you will meet *GC bias* in your QC reports.
</div>
</div>
<figure class="struct" data-pdb="1BNA" data-style="dna"><img src="img/structures/dna_bform_grooves.png" alt="Space-filling model of B-form DNA with the major and minor grooves labelled" style="max-height:440px"><figcaption>24 base pairs of B-form DNA, every atom drawn. Backbone grey; <b style="color:#8fd3a0">A</b> <b style="color:#f0a08b">T</b> <b style="color:#f0c478">G</b> <b style="color:#9db7e8">C</b></figcaption></figure>
</div>

---

## Strands, and why bioinformaticians obsess over them

<div class="cols" markdown="1">
<div markdown="1">
<div class="seq">5'-GATTACAGGCTC-3'<br>3'-CTAATGTCCGAG-5'</div>

- **Complement**: swap each base for its partner (A↔T, G↔C). That gives the bottom strand as drawn, `CTAATGTCCGAG`, which runs 3'→5'
- **Reverse** it so it is written 5'→3': `GAGCCTGTAATC`. This is the **reverse complement** of the top strand
- A reference genome stores only **one strand** (the "+" or forward strand)
- Genes sit on **either** strand: about half are on "−"
- A gene on "−" looks *backwards and complemented* in the browser

</div>
<div markdown="1">
<div class="q" markdown="1">
Write the reverse complement of `ATGGTGCATCTG`.
<span class="fragment">→ `CAGATGCACCAT`</span>
</div>
<div class="why" markdown="1">
Sequencing reads come from **both** strands at random, so software that places reads on the genome must try each read *and* its reverse complement, and record which one fitted.
</div>
</div>
</div>

Note:
`ATGGTGCATCTG` is the start of the HBB coding sequence: we'll meet it again in the practical, where HBB is on the minus strand.

---

## Try it: reverse complement and translate

<div class="widget widget-seq" data-seq="ATGGTGCATCTGACTCCTGAGGAGAAGTCTGCC"></div>

<p class="small muted">Edit the sequence live. The default is the first 33 bases of the human β-globin (<em>HBB</em>) coding sequence. Spot the protein's first residues: <span class="mono">M V H L T P E E K S A</span>.</p>

Note:
Try: change position 20 (the A in GAG at codon 7) to T → GTG = Val. That is the sickle-cell mutation, which we'll revisit on Day 2. Then delete one base to see a frameshift.

---

## Packing 2 m of DNA into a nucleus

<div class="cols wide-right middle" markdown="1">
<figure class="struct" data-cif="6HKT"><img src="img/structures/chromatin_fibre_6hkt.png" alt="Six nucleosomes stacked in a chromatin fibre, seen end on"><figcaption>Six <b>nucleosomes</b> in a chromatin fibre, seen end on: DNA (orange) wound around histones (blue), in two stacks of three. Cryo-EM, PDB 6HKT</figcaption></figure>
<div markdown="1">

- DNA wraps ~1.7 times around **histone** octamers: the **nucleosome** (~147 bp each)
- Nucleosomes fold into **chromatin**
  - **Euchromatin**: open, genes active
  - **Heterochromatin**: compact, mostly silent
- Chemical tags on histones and DNA (e.g. **5-methylcytosine**) mark regulatory state: the *epigenome*

<div class="why" markdown="1">
Open chromatin is what ATAC-seq measures (your MET998 module). Nucleosome spacing even leaves a ~167 bp signature in **cell-free DNA** fragment lengths, which is the basis of non-invasive prenatal testing and liquid biopsy.
</div>
</div>
</div>

---

## Copying the genome: DNA replication

<div class="widget-repl"></div>

<div class="cols wide-left small" markdown="1">
<div markdown="1">

- Before a cell divides, all **6.2 billion base pairs** are copied, in about 8 hours
- Each strand is a template for a new partner (*semi-conservative*), starting at tens of thousands of **origins**
- DNA polymerases only **add to a 3′ end**: they need a **primer** to start and build **5′→3′** — continuous on the leading strand, backwards in **Okazaki fragments** on the lagging strand

</div>
<div class="why" markdown="1">
Those two rules — a primer and 5′→3′ extension — are also how **PCR** and **sequencing by synthesis** work (Day 3). Sequencing borrows the cell's own copying chemistry.
</div>
</div>

Note:
Human cells license roughly 250,000 possible origins and fire 30,000–50,000 of them in each S phase; forks travel at about 1–2 kb per minute. The helicase (the CMG complex: Cdc45, MCM2–7, GINS) is loaded onto origins in G1 and switched on in S phase, which is how the cell makes sure each origin fires only once per cycle. Regions that replicate early are gene-rich and open; late-replicating regions pick up more mutations, one reason mutation density varies along a tumour genome. Semi-conservative replication was shown by Meselson and Stahl in 1958. See the **Extras** at the end of this deck for leading/lagging strand mechanics (Okazaki fragments, *POLE* strand bias) and the end-replication problem.

---

## DNA is damaged all the time

<div class="stats" style="grid-template-columns:repeat(3,1fr)">
<div class="stat"><b>~70,000</b><span>lesions in the DNA of one cell, every day</span></div>
<div class="stat coral"><b>10–50</b><span>of them are double-strand breaks</span></div>
<div class="stat plum"><b>~1 per billion</b><span>bases copied wrongly, after proofreading and mismatch repair. The polymerase alone: 1 per 100,000</span></div>
</div>

<div class="svgfile" data-file="figures/dna_damage_pathways.svg" data-style="max-height:215px"></div>

<div class="why" markdown="1">
Each pathway fixes one kind of damage. Lose a pathway and **its** damage builds up as a recognisable pattern of mutations: a *mutational signature* (Day 2).
</div>

Note:
Lesion counts: Lindahl 1993 (Nature); Tubbs & Nussenzweig 2017 (Cell): ~70,000 per cell per day, three quarters of them single-strand breaks; depurination alone ~10,000. Nobel Prize in Chemistry 2015 (Lindahl, Modrich, Sancar) for base excision, mismatch and nucleotide excision repair. Fidelity ladder: polymerase selectivity ~10^-5, 3′→5′ proofreading exonuclease ×100, mismatch repair ×100–1,000.
Not on the diagram: direct reversal. MGMT simply removes the methyl group from O6-methylguanine; in glioblastoma a methylated (silenced) *MGMT* promoter predicts response to temozolomide.
Base excision: a glycosylase cuts out the damaged base (UNG for uracil, OGG1 for 8-oxoguanine), APE1 nicks the backbone, Pol β fills one nucleotide, ligase seals. Nucleotide excision removes a ~30-nt stretch around the lesion; on transcribed strands a stalled Pol II calls it in (transcription-coupled repair), which is why tumours carry fewer UV or smoking mutations on the transcribed strand of expressed genes. Double-strand break repair (NHEJ vs HR, *BRCA1/2*, CRISPR) is covered on Day 2 alongside where variants come from.

---

## When repair fails: what you see in the data

<div class="cols wide-left" markdown="1">
<div class="small" markdown="1">

| Pathway lost | Genes | Condition | In the sequence data |
|---|---|---|---|
| **Mismatch repair** | *MLH1, MSH2, MSH6, PMS2* | Lynch syndrome: bowel, womb cancer | thousands of indels in short repeats: **microsatellite instability** |
| **Homologous recombination** | *BRCA1, BRCA2, PALB2* | hereditary breast, ovarian, prostate cancer | deletions with microhomology, many rearrangements |
| **Nucleotide excision** | *XPA* to *XPG* | xeroderma pigmentosum | C>T at CC and TC from UV; skin cancer in childhood |
| **Base excision** | *MUTYH* | bowel polyps and cancer | C>A changes |
| **Proofreading** | *POLE*, *POLD1* | bowel, womb cancer | "ultramutated": over 100 mutations per Mb |

</div>
<div markdown="1">
<figure class="struct" data-pdb="2O8B"><img src="img/structures/muts_2o8b.png" alt="MutS alpha bound to a DNA mismatch" style="max-height:200px"><figcaption><b>MSH2–MSH6</b> clamped around DNA (orange) at a G·T mismatch. PDB 2O8B</figcaption></figure>
</div>
</div>

<div class="why small" markdown="1">
The fingerprint chooses the treatment: mismatch-repair-deficient tumours respond to **immune checkpoint inhibitors**; HR-deficient tumours to **PARP inhibitors** such as olaparib.
</div>

Note:
These are among the most-tested genes in clinical genomics. Lynch syndrome is ~1 in 300 people; NICE recommends testing every colorectal and endometrial cancer for mismatch-repair deficiency. *PMS2* has a near-identical pseudogene (*PMS2CL*), so it returns on the "dark regions" slide later in this session. PARP inhibitors are the textbook case of synthetic lethality: block single-strand break repair, the breaks become double-strand breaks at replication, and a cell without HR cannot mend them. HR deficiency is scored from the genome itself (signature SBS3, microhomology deletions, large-scale rearrangement "scars"; e.g. HRDetect). Xeroderma pigmentosum: more than 1,000-fold raised skin cancer risk. Proofreading: *POLE* exonuclease-domain mutations. Signatures are defined on Day 2.
Image: PDB 2O8B (Warren et al. 2007, Mol Cell), rendered in PyMOL.

---

## Chromosomes and the karyotype

<div class="cols wide-left" markdown="1">
<div markdown="1">

- Humans: **22 pairs of autosomes + 2 sex chromosomes = 46**
- Numbered (roughly) by size, chr1 largest (~248 Mb)
- Body cells are **diploid** (two sets); cancer cells are often **aneuploid**: HeLa cells carry ~76–80 chromosomes

<div class="why" markdown="1">
Chromosome names are the first column of nearly every genomics file. **Size matters clinically**: trisomy 21 is survivable partly because chr21 is the smallest autosome, with the fewest genes.
</div>
</div>
<figure><img src="img/photo/karyotype.png" alt="Karyotype of a human male" style="max-height:330px"><figcaption>A human <b>karyotype</b> (46,XY): chromosomes photographed at metaphase and sorted by size. National Human Genome Research Institute, public domain</figcaption></figure>
</div>

Note:
GRCh38 lengths: chr21 ≈ 46.7 Mb, chr22 ≈ 50.8 Mb (chr21 is smaller than chr22: the numbering was fixed from microscope images).

---

## Chromosome landmarks: centromeres and telomeres

<div class="svgfile" data-file="figures/chromosome_landmarks.svg" data-style="max-height:150px"></div>

<div class="cols" markdown="1">
<div class="card coral" markdown="1">
### Centromere

- Where the spindle attaches when the cell divides
- Made of **α-satellite**: a 171 bp unit repeated for **millions of bases**
</div>
<div class="card gold" markdown="1">
### Telomeres

- Caps on each end: `TTAGGG` repeated for **~5–15 kb**, bound by protective proteins
- They **shorten** with each division (the end-replication problem); **telomerase** rebuilds them in stem cells and most cancers
</div>
</div>

<div class="why" markdown="1">
Short reads **can't be placed** in near-identical repeats: until 2022, centromeres were gaps or modelled placeholders in the reference.
</div>

Note:
p = petite. Five chromosomes (13, 14, 15, 21, 22) are acrocentric: the p arm is tiny and carries the ribosomal RNA gene arrays. Centromere identity is epigenetic (the histone variant CENP-A), not the sequence alone. Telomere shortening is one of the "hallmarks of ageing" and the basis of the Hayflick limit. You will see both landmarks in GW shortly.

---

## Sex chromosomes: special cases everywhere

<div class="cols wide-left" markdown="1">
<div markdown="1">

- XX or XY (plus variations: XXY, 45,X, XYY, mosaics); genes on chrX in XY males are **hemizygous** (one copy only)
- **X-inactivation**: one X in each female cell is silenced into a **Barr body**, chosen at random early in development
- **Pseudoautosomal regions (PAR1/PAR2)**: identical stretches at the tips of X and Y that pair and recombine like autosomes

<div class="why" markdown="1">
Reference genomes often **mask the Y-chromosome PARs** so reads don't split between two identical copies. Calling variants on chrX in XY samples needs **ploidy = 1**: GATK has to be told.
</div>
</div>
<div markdown="1">
<figure class="struct"><img src="img/photo/barr_body.jpg" alt="Fluorescence micrographs of a female cell nucleus with the inactive X marked" style="max-height:330px;border-radius:6px"><figcaption>One female nucleus, two views. Top: both X chromosomes lit up; the inactive one (<b>Xi</b>) is smaller and denser. Bottom: a DNA stain shows it as the <b>Barr body</b> (arrow). Steffen Dietzel, CC BY-SA 3.0</figcaption></figure>
</div>
</div>

---

## The other genome: mitochondria

<div class="cols wide-left middle" markdown="1">
<div markdown="1">

- Descended from an engulfed bacterium (~2 billion years ago): a circular genome of **16,569 bp** (chrM / MT) with **37 genes** (13 proteins, 22 tRNAs, 2 rRNAs)
- **Hundreds to thousands of copies per cell**, inherited **maternally** (from the egg)
- **Heteroplasmy**: mutant and normal copies mixed inside one cell
- Uses a slightly **altered genetic code** (e.g. `UGA` codes for Trp, not Stop)

<div class="why" markdown="1">
Because mtDNA is so abundant, WGS gives it thousands-fold coverage for free. Heteroplasmy calling needs **allele-fraction** thinking, not 0/50/100%.
</div>
</div>
<figure class="struct"><img src="img/photo/mitochondria_tem.jpg" alt="Electron micrograph of two mitochondria" style="max-height:300px;border-radius:6px"><figcaption>Two <b>mitochondria</b> in a lung cell (~0.5 µm across; EM). The stripes are <b>cristae</b>, where ATP is made. Louisa Howard, public domain</figcaption></figure>
</div>

Note:
Endosymbiosis: Lynn Margulis (1967); the host was probably an Asgard archaeon, the guest an alphaproteobacterium. Most mitochondrial proteins (~1,136 in MitoCarta 3.0) are now encoded in the nucleus and imported; only 13 are still made from mtDNA. Nuclear copies of mitochondrial DNA (NUMTs) are a mapping trap you meet in the practical. Vertebrate mitochondrial code differences: UGA = Trp (not Stop), AUA = Met (not Ile), AGA/AGG = Stop (not Arg).

---

## What is actually in the genome?

<div class="cols wide-left middle" markdown="1">
<div class="chart" data-chart="composition"><canvas></canvas></div>
<div markdown="1">

- Only **~1.5%** codes for protein
- **~45%** is derived from **transposable elements**: "jumping genes" and their fossils
- *Alu* alone: **~1.1 million copies**, ~10% of the genome
- The rest: introns, regulatory elements, non-coding RNA genes, centromeric satellites…

<p class="tiny">Approximate; categories overlap (Lander et al. 2001; Nurk et al. 2022).</p>
</div>
</div>

Note:
Is non-coding DNA "junk"? This is still debated. ENCODE (2012) claimed biochemical function for ~80% of the genome; evolutionary biologists pushed back hard because only ~8–15% shows signs of selective constraint. Both camps agree regulation lives in the non-coding genome.

---

## Repeats: the aligner's nemesis

<div class="cols" markdown="1">
<div markdown="1">

A 150 bp read that falls entirely inside an *Alu* could have come from thousands of places.

- The aligner can't decide → **mapping quality (MAPQ) ≈ 0**
- Variants there are hard or impossible to call with short reads
- Longer reads (Day 3) span the repeat and anchor in unique sequence
</div>
<div markdown="1">
<div class="card coral" markdown="1">
### Genes that live in "dark" regions

- *SMN1* / *SMN2* (spinal muscular atrophy): nearly identical copies
- *PMS2* / *PMS2CL* (Lynch syndrome)
- *GBA1* / *GBAP1* (Gaucher, Parkinson's risk)
- *CYP2D6* / *CYP2D7* (drug metabolism)
</div>
</div>
</div>

<div class="why" markdown="1">
You'll see this in real data from Day 2: browsers draw reads the aligner couldn't place confidently as pale or white.
</div>

---

## A gene in one slide

<div class="svgfile" data-file="figures/gene_overview.svg"></div>

<div class="cols" markdown="1">
<div markdown="1">

- A **gene** is a stretch of DNA transcribed into RNA; ~20,000 code for proteins
- **Exons** are kept in the mature RNA; **introns** are cut out (splicing)
- Only the **coding sequence (CDS)**, from ATG to the stop codon, is translated
</div>
<div markdown="1">

- About half of genes sit on the **− strand**: drawn right to left, read as the reverse complement
- One gene can make several **transcripts**; browsers often show one representative, **MANE Select**
</div>
</div>

---

## A walk along the genome: repeats in GW

<div class="gw-embed" data-set="genome" data-view="telomere"></div>

Note:
GW is the genome browser your lecturer develops (also a desktop app); here it runs inside the slide (click it to take control; click outside it, e.g. on the title, to get the arrow keys back for the slides).
The buttons take you to: telomere repeat (TAACCC)n at the very start of chr1 (the reference starts at 10,001: the first 10 kb are N); the chr1 centromere, ~3.4 Mb of ALR/Alpha satellite (in hg38 a modelled sequence; T2T-CHM13 sequenced it); chrY SRY then the q12 satellite; the HTT CAG repeat (Huntington's: 36+ repeats); the β-globin cluster with ~80 LINEs/SINEs in 100 kb.
Click any repeat to see its class, family and divergence (older copies are more diverged: compare AluY with AluJ).
You repeat the tour yourself in Practical Part C.

---

## Checkpoint

<div class="tasks" markdown="1">
<div class="task fragment" markdown="1">A gene is on the "−" strand. The browser shows `...CAT...` at its start. What does the coding strand say? <span class="fragment">→ `ATG`, the start codon</span></div>
<div class="task fragment" markdown="1">A heterozygous SNP in a 40× diploid sample: how many reads should carry each allele? <span class="fragment">→ ~20 / ~20, give or take sampling noise</span></div>
<div class="task fragment" markdown="1">Why might a variant in *SMN1* be missed by short-read sequencing? <span class="fragment">→ near-identical paralogue *SMN2*, so reads get low MAPQ</span></div>
<div class="task fragment" markdown="1">Which genome is inherited only from your mother? <span class="fragment">→ mitochondrial</span></div>
</div>

---

<!-- .slide: class="divider practical" data-background-color="#c4553a" -->
<div class="kicker">Session 1 · Practical · 30 min</div>

## Genome GPS

Navigating the human genome with the **UCSC Genome Browser** and **BLAT**

<a class="btn ghost" style="color:white !important;border-color:white" href="https://genome-euro.ucsc.edu/cgi-bin/hgTracks?db=hg38&position=HBB" target="_blank">Open UCSC at HBB (hg38)</a>

---

## Part A · Find your way to a gene <span class="timer" data-min="12"></span>

<div class="cols wide-left" markdown="1">
<div class="tasks" markdown="1">
<div class="task" markdown="1">Open the UCSC Genome Browser, choose **Human GRCh38/hg38**, search for **HBB**. Write down the **assembly**, **chromosome** and **start–end coordinates**.</div>
<div class="task" markdown="1">Which **strand** is HBB on? (Look at the arrows on the gene model.)</div>
<div class="task" markdown="1">How many **exons**? Which parts are **UTR** (thin) and which are **coding** (thick)?</div>
<div class="task" markdown="1">Zoom in to base level at the **start** of the coding sequence. Find the ATG. Why does it look like `CAT`? (Tip: *View → DNA* or click "↔" to show the reverse strand.)</div>
<div class="task" markdown="1">Turn on **RepeatMasker**, **Conservation (100 vertebrates)** and **dbSNP Common**. Zoom out to 2 Mb. What do you notice about the β-globin cluster?</div>
</div>
<div markdown="1">
<div class="card teal" markdown="1">
### Browser survival kit

- Track settings: **hide / dense / squish / pack / full**
- Click a feature for details
- Drag on the ruler to zoom
- `Ctrl/⌘ + click` a track name for options
- *Tools → BLAT* finds where a sequence matches the genome (Part B)
</div>
<a class="btn" href="https://genome-euro.ucsc.edu/cgi-bin/hgTracks?db=hg38&position=HBB" target="_blank">UCSC: HBB</a>
<a class="btn ghost" href="https://genome-euro.ucsc.edu/training/" target="_blank">UCSC tutorials</a>
</div>
</div>

Note:
Answers (try the task first): hg38 `chr11:5,225,464–5,227,071` (~1.6 kb, MANE Select `ENST00000335295.4` / `NM_000518.5`; extended GENCODE readthrough transcripts reach `5,229,395`), minus strand, 3 exons. The β-globin cluster (HBE1, HBG2, HBG1, HBD, HBB) is arranged in the order of developmental expression: embryonic → fetal → adult. Conservation peaks over the exons and the locus control region upstream.

---

## Part B · Mystery sequences (groups) <span class="timer" data-min="15"></span>

Each group pastes one sequence into **BLAT** (genome: Human, assembly hg38). Where does it land: which chromosome, gene and strand? How many hits? &nbsp; <a class="btn" href="https://genome-euro.ucsc.edu/cgi-bin/hgBlat?db=hg38" target="_blank">Open BLAT (hg38)</a>

<div class="small" markdown="1">

**Group 1**
<div class="seq">TGAGGAGAAGTCTGCCGTTACTGCCCTGTGGGGCAAGGTGAACGTGGATGAAGTTGGTGGTGAGGCCCTGGGCAGGCTGCTGGTGGTCTACCCTTGGACCCAGAGGTTCTTTGAGTCCTTTGGGGATCTGTCCACTCCTGATGCTGTTAT</div>

**Group 2**
<div class="seq">AACTACGCAAAGGCCCCAACGTTGTAGGCCCCTACGGGCTACTACAACCCTTCGCTGACGCCATAAAACTCTTCACCAAAGAGCCCCTAAAACCCGCCACATCTACCATCACCCTCTACATCACCGCCCCGACCTTAGCTCTCACCATCG</div>

**Group 3**
<div class="seq">TTGTCCAGCTGCTGCAGCACCGCAGCCCGGGCCACCAGTGCACCGGCCTCCAGCAGGAGGATGACGGCCGTCTCCAGCACGTTGCTCCCGCTCACCAGCAGGTCCGACAAGGCCAGGCAGCAGATGAAGCAGTACATGGGTGAGTGCAGG</div>

**Group 4**
<div class="seq">TTGTCACCCAGGCTGGAGTGTGCAGTGGCGCGATCTCTGCTCACCGCAAGCTCTGCCTCCCAGGTTCACGCCATTCTCCTGCCTCAGCCTCCCGAGTAGCTGGGACTACAGGCACCCGCCACTGTCTCTGGCTAATTTTTTGTATTTTTA</div>

</div>

Note:
BLAT takes a sequence and finds where it matches a genome, in a few seconds. On the results page, each row is one place the sequence matched; click **browser** to see it in the genome browser.
Answer key (try it first):

1. Human β-globin mRNA (NM_000518.5): the last 75 bases of exon 1 joined to the first 75 of exon 2. BLAT lands on chr11, "−" strand, in **two blocks** with a 130 bp gap between them. The gap is intron 1: the mRNA has had it spliced out, the genome has not.
2. Human mitochondrial genome (NC_012920.1:3401–3550), MT-ND1 region. BLAT lands on chrM. It may also show weaker hits on nuclear chromosomes: old copies of mitochondrial DNA that were inserted into the nucleus (NUMTs).
3. MC1R (NM_002386.4:601–750), given as the **reverse complement**. BLAT hits chr16 on the "−" strand relative to the query. MC1R variants → red hair, fair skin, freckles. A single-exon gene.
4. An *AluY* repeat taken from the β-globin cluster (hg38 chr11:5,244,201–5,244,350). BLAT returns a long list of hits on many chromosomes with similar scores: the sequence has no single home.

---

## Part C · Repeat safari (extension) <span class="timer" data-min="10"></span>

<a class="btn" href="genome-explorer.html?set=genome" target="_blank">Open the genome landscape in GW</a> &nbsp; <span class="small">Click a repeat for its class, family and divergence.</span>

<div class="tasks" markdown="1">
<div class="task" markdown="1">**Telomere.** What repeat unit starts chr1? Why does it read `TAACCC` rather than the textbook `TTAGGG`?</div>
<div class="task" markdown="1">**Centromere.** Which repeat fills chr1 between ~121.6 and 125.1 Mb? What does the gene track show there, and why?</div>
<div class="task" markdown="1">**chrY.** Find *SRY*. Then go to `chrY:56,670,000-56,780,000`. What is there, and what does the reference sequence look like further right?</div>
<div class="task" markdown="1">**Microsatellite.** Count the CAG codons in *HTT* exon 1. Is the reference in the healthy range?</div>
<div class="task" markdown="1">**Find your own.** Find an *Alu* inside an intron of any gene. Is it an old (*AluJ*) or young (*AluY*) one? Check its divergence.</div>
</div>

Note:
Answers:
1. (TAACCC)n from 10,001 (bases 1–10,000 are N). It is the telomere repeat TTAGGG read on the other strand: the reference is written 5'→3' on the + strand, and at the p-arm end the G-rich strand runs the other way. Then TAR1 subtelomeric satellite.
2. ALR/Alpha satellite (171 bp monomers in higher-order repeats), ~3.4 Mb. No genes: centromeres are gene-free; in hg38 this sequence is a model built from reads, which T2T-CHM13 replaced with a real assembly in 2022.
3. SRY at chrY:2.79 Mb (one exon, minus strand). At 56.67 Mb: ~100 kb of (AATGGAATGG)n, part of the q12 heterochromatin (HSat); further right the reference is N, sequenced only by T2T.
4. 19 pure CAGs, then CAA CAG (21 glutamine codons). Healthy: 10–35; 36–39 reduced penetrance; ≥40 full penetrance.
5. Many answers. Roughly: AluJ ~15–20% divergence (the oldest, ~65 Myr), AluS ~10%, AluY a few % (the youngest; some copies still jump).

---

## Genome GPS: what the four sequences showed

| Group | The sequence was | BLAT shows | Why it matters |
|---|---|---|---|
| **1** | β-globin **mRNA** | chr11, two blocks with a 130 bp gap | The gap is an **intron**: RNA matches the genome in pieces |
| **2** | **Mitochondrial** DNA | chrM, sometimes weaker hits elsewhere | The nucleus holds old copies of mitochondrial DNA that can mislead |
| **3** | ***MC1R***, written backwards | chr16, strand "−" | A sequence can come from **either strand** |
| **4** | An ***Alu*** repeat | A long list of near-equal hits | **No single home**: an aligner gives this MAPQ ≈ 0 |


<div class="why" markdown="1">
You did by hand what an aligner does 600 million times per genome: take a short sequence, find where it belongs, and decide which strand it came from.
</div>

---

<!-- .slide: class="divider" data-background-color="#264653" -->
<div class="kicker">Break · 15 min</div>

## Coffee break

After the break, Session 2: *From genes to proteins*.

---

<!-- .slide: class="divider" data-background-color="#1f6468" -->
<div class="kicker">Session 2 · Lecture</div>

## From genes to proteins

How a cell decides which genes to read, how the RNA is processed into protein, and how we name and compare genes.

---

## Quick poll: guess the gene count

<div class="cols" markdown="1">
<div markdown="1">

How many **protein-coding genes** does each organism have?

1. Human
2. A roundworm (*C. elegans*, ~1 mm long, 959 cells)
3. A grapevine
4. A water flea (*Daphnia*)

Shout out, or write your guesses down.
</div>
<div class="fragment" markdown="1">
<div class="stats">
<div class="stat"><b>~20,000</b><span>Human</span></div>
<div class="stat"><b>~20,000</b><span>Roundworm</span></div>
<div class="stat coral"><b>~26,000+</b><span>Grapevine</span></div>
<div class="stat plum"><b>~31,000</b><span>Water flea</span></div>
</div>

Complexity is **not** about gene count. It comes from *regulation*: when, where and how much, and which version of each gene is made.
</div>
</div>

Note:
Early estimates for human were 50,000–100,000+ genes; sweepstakes ("GeneSweep") were run in 2000 and the lowest guesses won. The adult hermaphrodite worm famously has 959 somatic cells.

---

## The central dogma, and its fine print

<div class="cols wide-left middle" markdown="1">
<div markdown="1">

**DNA → RNA → protein**: *transcription*, then *translation*.

But:

- Many genes make **functional RNA** that is never translated (rRNA, tRNA, miRNA, lncRNA…)
- **Reverse transcription** (RNA → DNA) happens: retroviruses like HIV, and the LINE-1 elements that make up ~17–20% of *your* genome
- **Regulation** decides which genes are used, where, when, and how much

<div class="why" markdown="1">
Each arrow is something we can sequence: DNA (genome, exome), RNA (RNA-seq). Proteins are inferred from the other two.
</div>
</div>
<div markdown="1">
<figure class="struct" data-cif="5FLM"><img src="img/structures/pol2_5flm.png" alt="RNA polymerase II transcribing DNA" style="max-height:205px"><figcaption><b>RNA polymerase II</b> in the act of transcribing: 12 proteins, with the new RNA (red) in the centre. PDB 5FLM</figcaption></figure>
<figure class="struct" data-cif="4UG0"><img src="img/structures/ribosome_4ug0.png" alt="The human ribosome" style="max-height:205px"><figcaption>The human <b>ribosome</b>: 80 proteins on 4 RNAs, ~220,000 atoms. Large subunit blue, small gold. PDB 4UG0</figcaption></figure>
</div>
</div>

---

## Anatomy of a gene: human β-globin (*HBB*)

<div class="svgfile" data-file="figures/gene_anatomy_hbb.svg"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- ~1.6 kb gene, **3 exons, 2 introns**, 147 amino acids
- Introns almost always start **GT** and end **AG**: the *splice sites*
- Upstream **promoter** recruits RNA polymerase II
</div>
<div class="why small" markdown="1">
An exome kit captures the **exons** (plus a few bases either side). Variants deep in introns or in the promoter are simply not in your data.
</div>
</div>

Note:
Approximate HBB layout: exon 1 142 bp (50 bp 5'UTR), intron 1 ~130 bp, exon 2 223 bp, intron 2 ~850 bp, exon 3 261 bp (~132 bp 3'UTR). Diagram not to exact scale.

---

## Transcription: making the RNA copy

<div class="cols" markdown="1">
<div markdown="1">

- **RNA polymerase II** reads the *template* strand and builds RNA 5'→3'
- The RNA matches the **coding (sense) strand**, with U for T
- It starts at the **transcription start site (TSS)**, just downstream of the **promoter**
- The polymerase is the same in every cell. **Whether it starts** is the regulated step, and it differs by tissue, time and condition: the basis of RNA-seq
</div>
<div class="card teal" markdown="1">
### How a cell decides: the next five slides

1. **Transcription factors** read short DNA motifs
2. **Chromatin** decides which motifs can be reached
3. **Enhancers and silencers** act from a distance
4. **3D folding** decides which enhancer meets which gene
5. **Master regulators** tie it into a cell identity
</div>
</div>

Note:
The next five slides take these steps one at a time (see the **Extras** for pioneer factors and the Mediator + pre-initiation complex). Genes vary enormously in size: *DMD* (dystrophin) spans 2.2 Mb for ~11 kb of exons and takes Pol II ~16 hours to transcribe; *HBB* fits in 1.6 kb. Three nuclear polymerases: Pol I (rRNA), Pol II (mRNA, most non-coding RNA), Pol III (tRNA, 5S rRNA).

---

## Transcription factors: proteins that read DNA

<div class="cols wide-left" markdown="1">
<div markdown="1">
<div class="svgfile" data-file="figures/transcription_factor.svg" data-style="max-height:175px"></div>
<div class="small" markdown="1">

- Humans have **~1,600 transcription factors (TFs)**. Each recognises a short **motif** through a folded **DNA-binding domain** (zinc finger, homeodomain, helix-loop-helix…)
- The rest of the protein is mostly **disordered**: flexible activation or repression domains that recruit the machinery
- A motif turns up **millions of times** by chance, and only a few per cent of copies are bound. **Chromatin** and **partner TFs** decide which

</div>
</div>
<div markdown="1">
<figure class="struct" data-af="P04637"><img src="img/structures/af_tp53.png" alt="AlphaFold model of human p53 coloured by confidence" style="max-height:290px"><figcaption><b>p53</b> (<em>TP53</em>), AlphaFold model. The blue fold is the DNA-binding domain; the orange tails have no fixed shape.</figcaption></figure>
<div class="plddt"><span><i style="background:#2f7bff"></i>very high</span><span><i style="background:#65cbf3"></i>confident</span><span><i style="background:#ffdb13"></i>low</span><span><i style="background:#ff7d45"></i>very low (usually disordered)</span></div>
</div>
</div>

<div class="why small" markdown="1">
A non-coding variant can **create or destroy a motif**. TF binding is mapped genome-wide by **ChIP-seq**; motifs are catalogued in **JASPAR**.
</div>

Note:
TF census: Lambert et al. 2018 (Cell), 1,639 human TFs; about 750 are C2H2 zinc fingers, ~200 homeodomains, ~110 bHLH, 48 nuclear receptors. Activation domains work by weak, multivalent contacts with co-activators: p300/CBP (acetylates histones, H3K27ac), Mediator, and remodellers such as BAF (SWI/SNF). Repression domains recruit co-repressors and histone deacetylases instead.
p53 (393 aa) binds DNA as a tetramer; *TP53* is the most often mutated gene in cancer (about half of tumours) and the hotspots (R175, R248, R273) are all in the blue DNA-binding domain. In the AlphaFold model ~30% of residues score pLDDT < 50: the N-terminal activation domain and the C-terminal tail. AlphaFold colours and what they mean come back on the "Proteins" slide.
Image: AlphaFold Protein Structure Database, AF-P04637-F1 (CC BY 4.0), rendered in PyMOL.

---

## Chromatin decides what can be read

<div class="svgfile" data-file="figures/chromatin_marks.svg" data-style="max-height:190px"></div>

<div class="cols wide-left" markdown="1">
<div class="small" markdown="1">

| Histone mark | Where | What it tells you |
|---|---|---|
| **H3K4me3** | promoters | start site in use, or ready |
| **H3K4me1** | enhancers | an enhancer |
| **H3K27ac** | enhancers, promoters | **active right now** |
| **H3K36me3** | gene bodies | being transcribed |
| **H3K27me3** | broad blocks | silenced by Polycomb |
| **H3K9me3** | repeats, centromeres | permanently packed away |

<p class="muted" style="font-size:0.85em">Read a name as: histone <b>H3</b>, lysine <b>K27</b>, <b>ac</b>etylated (or <b>me</b>thylated ×3). Marks are mapped by ChIP-seq or CUT&amp;Tag.</p>
</div>
<div markdown="1">
<figure class="struct" data-pdb="1KX5"><img src="img/structures/nucleosome_1kx5.png" alt="Nucleosome core particle structure" style="max-height:195px"><figcaption><b>Nucleosome</b>: 147 bp of DNA (orange) around eight histones. The loose tails carry the marks. PDB 1KX5</figcaption></figure>
</div>
</div>

Note:
Builds on "Packing 2 m of DNA" from session 1. Two separate ideas:
(1) Nucleosome positioning. A nucleosome covers 147 bp, with ~20–60 bp of linker between. Where they sit is not random: active promoters keep a nucleosome-depleted region of ~150 bp just upstream of the TSS, flanked by well-positioned −1 and +1 nucleosomes; active enhancers have a gap where TFs sit. Positions are set by DNA sequence (stiff poly(dA:dT) tracts exclude nucleosomes), by bound TFs, and by ATP-driven remodellers (SWI/SNF or BAF, ISWI, CHD, INO80) that slide or evict them. ATAC-seq (MET998) reads out the gaps; MNase-seq the nucleosomes; the ~167 bp ladder in cell-free DNA is the same footprint.
(2) Histone marks. Enzymes "write" them (EZH2 in Polycomb complex PRC2 writes H3K27me3; p300 writes H3K27ac), "erase" them (HDACs, demethylases) and other proteins "read" them (bromodomains read acetyl-lysine; HP1 reads H3K9me3). Combinations define chromatin states (ChromHMM, the ENCODE and Roadmap tracks in UCSC). Cancer links: EZH2 inhibitors (tazemetostat); the H3 K27M histone mutation in diffuse midline glioma; *ARID1A* (BAF) is among the most mutated genes in cancer. See **Extras** for pioneer factors that open closed chromatin.
Image: PDB 1KX5 (Davey et al. 2002), rendered in PyMOL.

---

## Enhancers and silencers: switches at a distance

<div class="svgfile" data-file="figures/enhancers_silencers.svg" data-style="max-height:245px"></div>

<div class="cols wide-left" markdown="1">
<div class="small" markdown="1">

- An **enhancer** is a few hundred bp packed with TF motifs. It raises transcription of its target promoter, in either orientation
- A **silencer** is the same idea with **repressors** bound
- One gene can have dozens, each used in a different tissue or stage: **~1 million** candidate elements in the genome, for ~20,000 genes

</div>
<div class="card coral small" markdown="1">
- **~90% of GWAS hits** are non-coding, mostly in enhancers
- The limb enhancer of *SHH* sits **1 Mb away**, inside another gene. Single-base changes in it cause extra fingers
- The CRISPR therapy for sickle cell disease cuts an **enhancer** of *BCL11A*
</div>
</div>

Note:
Enhancers were found in SV40 (Banerji, Rusconi & Schaffner 1981). ENCODE's registry lists ~1 million human candidate cis-regulatory elements. GWAS: Maurano et al. 2012 (Science). The *SHH* enhancer is the ZRS, in an intron of *LMBR1* (Lettice et al. 2003). Silencers: the classic repressor is REST (NRSF), which keeps neuronal genes off in non-neuronal cells by recruiting histone deacetylases; Polycomb response elements are another class. Insulators (CTCF sites) come on the 3D slide; Mediator (how an enhancer talks to Pol II) is in the **Extras**.
β-globin thread: BCL11A switches off fetal haemoglobin (*HBG1/2*) after birth. Exa-cel (Casgevy; first approved by the UK MHRA, November 2023) disrupts the erythroid-specific enhancer of *BCL11A* in the patient's own stem cells, so fetal haemoglobin comes back and compensates for sickle *HBB*. The gene itself is untouched, and so is BCL11A in other tissues.
Exomes capture almost none of this; it is one argument for genomes over exomes in the coursework.

---

## The 3D genome: loops and TADs

<div class="svgfile" data-file="figures/tads_loops.svg" data-style="max-height:215px"></div>

<div class="cols wide-left" markdown="1">
<div class="small" markdown="1">

- Chromosomes fold into **topologically associating domains (TADs)**, typically ~1 Mb. DNA inside a TAD touches itself far more than its neighbours
- The **cohesin** ring reels DNA through itself until it meets two **CTCF** sites: **loop extrusion**
- An enhancer mostly acts on promoters **inside its own TAD**
- Measured by **Hi-C**: cross-link DNA that is touching, ligate, sequence the junctions

</div>
<div class="card coral small" markdown="1">
### Break a boundary: enhancer hijacking
A deletion, inversion or translocation can put an enhancer beside the **wrong gene**:

- *MYC* next to the *IGH* enhancers in Burkitt lymphoma
- a *GATA2* enhancer moved to *MECOM* in leukaemia
- limb malformations around *EPHA4*

A structural variant can cause disease **without touching an exon**.
</div>
</div>

Note:
TADs: Dixon et al. 2012 and Nora et al. 2012 (Nature); loops and CTCF orientation: Rao et al. 2014 (Cell). The two CTCF sites at a loop's base point towards each other ("convergent"); invert one and the loop is lost. Cohesin is the same ring that holds sister chromatids together after replication. Remove cohesin and TADs vanish within hours, yet most genes change expression only modestly: TADs bias enhancer–promoter contact rather than dictate it.
Examples: *EPHA4* locus rearrangements (Lupiáñez et al. 2015, Cell); t(8;14) in Burkitt; inv(3)/t(3;3) in AML (Gröschel et al. 2014, Cell); *GFI1* in medulloblastoma (Northcott et al. 2014). This is why the structural-variant work on Days 2–3 matters for non-coding DNA: the breakpoints, not the gene content, can be the mechanism. Hi-C belongs with the long-read and linked technologies on Day 3.

---

## Master regulators: a few factors set a cell's identity

<div class="svgfile" data-file="figures/master_regulators.svg" data-style="max-height:185px"></div>

<div class="cols wide-left" markdown="1">
<div class="small" markdown="1">

- Each cell type has a handful of TFs at the top of its programme: **MYOD1** (muscle), **GATA1** (red cells), **PAX6** (eye), **SRY → SOX9** (testis)
- They switch on each other, and themselves, through large clusters of enhancers (**super-enhancers**). The loop sustains itself, which is why a liver cell stays a liver cell
- Many are **pioneer factors**: they can start a programme in closed chromatin

<div class="why" markdown="1">
Cancers lean on them, and break them: ***MYCN*** amplification in neuroblastoma, the ***PAX3–FOXO1*** fusion in rhabdomyosarcoma, new enhancers at ***TAL1*** in T-cell leukaemia.
</div>
</div>
<div markdown="1">
<figure class="struct" data-af="P48431"><img src="img/structures/af_sox2.png" alt="AlphaFold model of human SOX2" style="max-height:220px"><figcaption><b>SOX2</b>, AlphaFold model: one small DNA-binding box (blue). The rest is predicted to have no fixed shape.</figcaption></figure>
</div>
</div>

Note:
This is the mechanism behind "Development: one genome, many programmes" in session 1. MyoD: Davis, Weintraub & Lassar 1987 (Cell). iPS cells: Takahashi & Yamanaka 2006 (Cell), Nobel Prize 2012 with John Gurdon. B cell to macrophage: Xie et al. 2004 (Cell). *PAX6*/eyeless makes extra eyes on a fly's legs and wings (Halder et al. 1995); in humans, heterozygous loss causes aniridia. *SRY* on chrY switches on *SOX9* and so decides testis development: one TF, one decision. Super-enhancers: Whyte et al. 2013; Hnisz et al. 2013 (Cell). *TAL1*: small somatic insertions create a new MYB motif and so a new enhancer (Mansour et al. 2014, Science).
In the SOX2 model only ~27% of residues are confidently folded (the HMG box). Image: AlphaFold DB AF-P48431-F1 (CC BY 4.0), rendered in PyMOL.

---

## RNA processing: from pre-mRNA to mRNA

<div class="cols wide-left" markdown="1">
<div markdown="1">

1. **5' cap** added (protects, helps ribosome binding)
2. **Splicing**: introns removed, exons joined (next slide)
3. **3' cleavage + poly(A) tail** (~200 A's)

All three happen **while the RNA is still being made**, then the mRNA is exported to the cytoplasm.
</div>
<div markdown="1">
<div class="why" markdown="1">
The **poly(A)** tail is why most mRNA-seq library preps capture RNA with oligo-dT. RNAs without one (histone mRNAs, many non-coding RNAs) are missing from those libraries.
</div>
</div>
</div>

---

## The spliceosome: cutting to the exact base

<div class="cols wide-left" markdown="1">
<div markdown="1">
<div class="svgfile" data-file="figures/spliceosome_steps.svg" data-style="max-height:300px"></div>
</div>
<div markdown="1">
<figure class="struct" data-cif="5XJC"><img src="img/structures/spliceosome_5xjc.png" alt="Human spliceosome structure" style="max-height:210px"><figcaption>Human <b>spliceosome</b> just before it joins two exons: <b>46 protein chains</b> around 4 RNAs (red). Cryo-EM, PDB 5XJC</figcaption></figure>
<div class="small" markdown="1">

- Five small RNAs (**U1, U2, U4, U5, U6**) and ~150 proteins, built afresh on **every intron**: ~200,000 in the genome
- **RNA reads RNA**: U1 base-pairs with the 5′ site, U2 with the branch point, and the U2/U6 RNAs do the cutting

</div>
</div>
</div>

<div class="why small" markdown="1">
Variants at the **GT / AG** (±1, ±2) usually abolish splicing and are treated as loss-of-function. Subtler ones weaken a site, hit the branch point or create a new site deep in an intron: **SpliceAI** scores these, and RNA-seq confirms them.
</div>

Note:
The numbers: the 5′ site consensus is GURAGU, the branch point A sits 18–40 nt upstream of the 3′ site, followed by a pyrimidine-rich tract and AG. Two transesterifications: (1) the branch A's 2′-OH attacks the 5′ site, freeing exon 1 and making the lariat; (2) exon 1's 3′-OH attacks the 3′ site, joining the exons. The active site is RNA (U2/U6) holding two magnesium ions: the spliceosome is a ribozyme, descended from self-splicing group II introns. Eight helicases drive it through the E, A, B, Bact, C, C* and P states; the picture is C* (Zhang et al. 2017, Cell). A second, "minor" spliceosome (U11/U12) handles ~700 introns.
Splice-site choice is helped by exonic and intronic enhancers and silencers bound by SR proteins and hnRNPs, which is how a synonymous variant can still be pathogenic. At least 10% of disease-causing point variants act on splicing.
Disease and therapy: somatic *SF3B1* mutations (a U2 protein) in myelodysplastic syndromes, CLL and uveal melanoma; *SMN1*, the "dark region" gene from session 1, encodes the protein that assembles snRNPs, and nusinersen treats spinal muscular atrophy by blocking an intronic splicing silencer so that *SMN2* includes exon 7.
Image: PDB 5XJC, rendered in PyMOL.

---

## Alternative splicing and transcript choice

<div class="svgfile" data-file="figures/alternative_splicing.svg"></div>

<div class="why" markdown="1">
The same variant can be *missense* in one transcript and *intronic* in another. Clinical reporting uses an agreed transcript per gene: **MANE Select** (a joint NCBI/EMBL-EBI set, ~19,000 genes). Always say which transcript you used.
</div>

---

## The genetic code

<div class="cols wide-right" markdown="1">
<div markdown="1">

- Read in **codons** of 3 bases → 4³ = **64 codons**
- **61** encode the 20 amino acids, **3** are **stops** (TAA, TAG, TGA)
- **ATG** = methionine = usual **start**
- The code is **degenerate**: most amino acids have several codons, often differing only at the 3rd base

<div class="why small" markdown="1">
Degeneracy is why many SNVs at a codon's 3rd position are **synonymous**, with no change to the protein.
</div>
</div>
<div class="widget-codons"></div>
</div>

---

## Reading frames: why one base matters

<div class="cols" markdown="1">
<div markdown="1">
<div class="seq" style="font-size:0.85em">THE FAT CAT ATE THE RAT</div>

Delete one letter (the **F**):

<div class="seq fragment" style="font-size:0.85em">THE ATC ATA TET HER AT…</div>

Delete three letters (**FAT**):

<div class="seq fragment" style="font-size:0.85em">THE CAT ATE THE RAT</div>
</div>
<div markdown="1">

- Indels of **1 or 2** bases (not a multiple of 3) → **frameshift** → usually a premature stop codon
- Indels of **3** → **in-frame**: one amino acid lost or gained (e.g. CFTR **p.Phe508del**, the most common cystic fibrosis variant)
- Premature stops often trigger **nonsense-mediated decay (NMD)**: the cell destroys the faulty mRNA

</div>
</div>

---

## Proteins: from sequence to machine

<div class="cols three" markdown="1">
<div class="small" markdown="1">

- Sequence determines fold. **Domains** are reusable modules: kinase, zinc finger, BRCT…
- **AlphaFold** predicts structure from sequence: over 200 million models, free to download (Nobel Prize in Chemistry, 2024)
- Colour is the model's **confidence (pLDDT)**. Orange usually means the chain has **no fixed structure**
- The machines on the last few slides are dozens of these, working as one

</div>
<figure class="struct" data-af="P49711"><img src="img/structures/af_ctcf.png" alt="AlphaFold model of CTCF" style="max-height:300px"><figcaption><b>CTCF</b> (727 aa): eleven zinc fingers in a row, each reading about three bases of DNA</figcaption></figure>
<figure class="struct" data-af="P38398"><img src="img/structures/af_brca1.png" alt="AlphaFold model of BRCA1" style="max-height:300px"><figcaption><b>BRCA1</b> (1,863 aa): two small folded ends. 80% of the chain is low confidence</figcaption></figure>
</div>

<div class="plddt"><span><i style="background:#2f7bff"></i>very high</span><span><i style="background:#65cbf3"></i>confident</span><span><i style="background:#ffdb13"></i>low</span><span><i style="background:#ff7d45"></i>very low (usually disordered)</span></div>

<div class="why" markdown="1">
A missense variant in a confident, tightly packed domain is more worrying than one in a floppy linker. **AlphaMissense** scores every possible substitution on this basis, and VEP can report it.
</div>

Note:
AlphaFold 2: Jumper et al. 2021 (Nature); database at alphafold.ebi.ac.uk, one model per UniProt sequence, pLDDT stored in the B-factor column of the file. Low pLDDT correlates well with intrinsic disorder, and disordered does not mean unimportant: these regions carry the phosphorylation sites and the binding motifs (BRCA1's middle binds PALB2 and DNA). BRCA1's folded ends are the RING domain (binds BARD1) and the two BRCT repeats; most known pathogenic missense variants are in those. AlphaFold models single chains in isolation; the complexes on the earlier slides are experimental cryo-EM structures. AlphaMissense: Cheng et al. 2023 (Science).
Titin (*TTN*) is the largest human protein, ~34,000 aa from 363 exons; truncating variants cause dilated cardiomyopathy, but the gene is so big that most people carry rare *TTN* variants.
Images: AlphaFold DB AF-P49711-F1 and AF-P38398-F1 (CC BY 4.0), rendered in PyMOL.

---

## Gene families and conservation

<div class="cols three" markdown="1">
<div class="card teal" markdown="1">
### Orthologues
Same gene in **different species**, separated by **speciation**.

Human *HBB* ↔ mouse *Hbb-bs*

→ Used to **transfer function** from model organisms
</div>
<div class="card plum" markdown="1">
### Paralogues
Copies **within a genome**, separated by **duplication**.

*HBB*, *HBD*, *HBG1*, *HBG2*, *HBE1* (the β-globin cluster)

→ Often diverge in function, and **confuse aligners**
</div>
<div class="card gold" markdown="1">
### Conservation
Sequence that matters is kept: mutations there are removed by selection.

**phyloP** and **phastCons** score it across ~100 vertebrates.

→ Conserved non-coding DNA often marks **enhancers**; the scores feed **CADD** and **REVEL**
</div>
</div>

Note:
Lack of conservation is not lack of function: human-specific regulatory elements exist.

---

## Names and identifiers

<div class="cols wide-left" markdown="1">
<div markdown="1">

| What | Example | Source |
|---|---|---|
| Gene symbol | *HBB* | HGNC |
| Ensembl gene / transcript / protein | ENSG00000244734 / ENST… / ENSP… | Ensembl / GENCODE |
| RefSeq mRNA / protein | NM_000518.5 / NP_000509.1 | NCBI |
| Chromosome accession | NC_000011.10 (chr11, GRCh38) | NCBI |
| Variant | rs334 | dbSNP |

The **.5** in NM_000518.5 is a **version**: sequences get revised, and coordinates in c. notation depend on it.
</div>
<div markdown="1">
<div class="fact" markdown="1">
In 2020 HGNC **renamed 27 genes** because Excel kept converting them into dates: *SEPT1* → *SEPTIN1*, *MARCH1* → *MARCHF1*. One survey found gene-name errors in about **one in five** papers with Excel supplementary gene lists (Ziemann et al. 2016).
</div>
</div>
</div>

---

## Bringing it together

<div class="cols four" markdown="1">
<div class="card teal" markdown="1">
### Where?
Chromosome, coordinates, strand, assembly. **The genome is a coordinate system.**
</div>
<div class="card gold" markdown="1">
### What?
Exon / intron / UTR / CDS, transcript, codon, domain. **Sequence has structure.**
</div>
<div class="card coral" markdown="1">
### When and where?
Motifs, chromatin marks, enhancers, TADs. **Most of the genome is instructions for using the rest.**
</div>
<div class="card plum" markdown="1">
### Compared to what?
Orthologues, paralogues, conservation. **Evolution tells us what matters.**
</div>
</div>

<div class="why" markdown="1">
Day 2 asks: when the sequence **changes**, how do we describe it, and what happens?
</div>

---

## Checkpoint

<div class="tasks" markdown="1">
<div class="task fragment" markdown="1">A neuron and a liver cell carry the same DNA. Why do they make different proteins? <span class="fragment">→ different **transcription factors** and chromatin switch on different genes</span></div>
<div class="task fragment" markdown="1">Why is a 1 bp deletion in a coding exon usually far worse than a 3 bp deletion? <span class="fragment">→ 1 bp causes a **frameshift** (and usually a premature stop / NMD); 3 bp removes one amino acid **in-frame**</span></div>
<div class="task fragment" markdown="1">One gene can make several different proteins. How? <span class="fragment">→ **alternative splicing**: different exons are joined in different transcripts</span></div>
</div>

---

<!-- .slide: class="divider practical" data-background-color="#c4553a" -->
<div class="kicker">Session 2 · Practical · 30 min</div>

## Sequence detectives

**BLAT** and **Ensembl**: from a sequence to a gene and its relatives.

---

## Part A · One protein, a family of genes <span class="timer" data-min="15"></span>

<div class="cols wide-left" markdown="1">
<div class="tasks" markdown="1">
<div class="task" markdown="1">Copy the human **β-globin protein** below and paste it into **BLAT** (Human, hg38). BLAT works out that it is protein.</div>
<div class="task" markdown="1">Look at the **top hit**: which chromosome and strand? What is its **% identity**? Click **browser**: which gene is it?</div>
<div class="task" markdown="1">Now the **other hits** on chr11. Click **browser** for each: which genes are they, and how identical?</div>
<div class="task" markdown="1">Why would one genome hold several similar genes side by side?</div>
</div>
<div markdown="1">
<a class="btn" href="https://genome-euro.ucsc.edu/cgi-bin/hgBlat?db=hg38" target="_blank">Open BLAT (hg38)</a>

<div class="card gold" markdown="1">
### Reading BLAT results

- One row = one place the sequence matched
- **IDENTITY**: % of aligned positions that match
- **SCORE**: higher = longer, better match
- **STRAND**, **START**, **END**: where it is
- **browser** opens the hit in the genome browser
</div>
</div>
</div>

<div class="seq">MVHLTPEEKSAVTALWGKVNVDEVGGEALGRLLVVYPWTQRFFESFGDLSTPDAVMGNPKVKAHGKKVLGAFSDGLAHLDNLKGTFATLSELHCDKLHVDPENFRLLGNVLVCVLAHHFGKEFTPPVQAAYQKVVAGVANALAHKYH</div>

Note:
What you should find: the top hit is HBB itself on chr11, "−" strand, 100% identity, in three blocks (the three exons: a protein, like an mRNA, has no introns). Next comes HBD (δ-globin, about 93% identical), right beside HBB. BLAT may also list weaker, partial hits to the γ-globin genes (HBG1, HBG2) and ε-globin (HBE1), all about 75% identical and all in the same cluster. Why several similar genes side by side: an ancestral globin gene was duplicated, and the copies then drifted apart (paralogues). BLAT only finds close matches, so the more distant relatives (α-globin on chr16, myoglobin on chr22) do not appear.

---

## Part B · β-globin in other species <span class="timer" data-min="12"></span>

<div class="cols wide-left" markdown="1">
<div class="tasks" markdown="1">
<div class="task" markdown="1">Open **HBB** in Ensembl with the button on the right. How many **transcripts** does it have? Find the one tagged **MANE Select**: how many amino acids (aa) is its protein?</div>
<div class="task" markdown="1">Click the **Gene relationships** tab. The table lists the matching gene in other species. Write down the **% Protein similarity** for **chimpanzee, mouse, chicken, tropical clawed frog** and **zebrafish**.</div>
<div class="task" markdown="1">Put the five species in order of similarity. What does the order tell you?</div>
<div class="task" markdown="1">Mouse is in the table **twice**. Look at the two gene symbols: what might have happened?</div>
<div class="task" markdown="1">If there's time: search (magnifier icon) for ***MC1R***, ***LCT*** or ***FOXP2*** and repeat.</div>
</div>
<div markdown="1">
<a class="btn" href="https://www.ensembl.org/feature-explorer/GCA_000001405.29/gene:ENSG00000244734" target="_blank">Ensembl: HBB</a>

<div class="card teal" markdown="1">
### Words to use

- **Orthologues**: the same gene in **different** species
- **Paralogues**: related genes in the **same** genome, made by duplication
- **MANE Select**: the one transcript per gene agreed as the default
</div>
</div>
</div>

Note:
What you should find (Ensembl release 2026-07; numbers can shift between releases): 19 transcripts; the MANE Select transcript is ENST00000335295 (matching RefSeq NM_000518) and its protein is 147 aa, the same sequence you pasted into BLAT in Part A.
Protein similarity to human HBB: chimpanzee 100%, mouse 80%, chicken 69%, tropical clawed frog 53%, zebrafish 51%. The order follows how long ago each species last shared an ancestor with us: the longer two lineages have been apart, the more the protein has changed. Even at 51% it is still recognisably a β-globin.
Mouse appears twice because it has two adult β-globin genes, *Hbb-bs* and *Hbb-bt*: the gene was duplicated in the mouse lineage, so both are orthologues of our single HBB (and paralogues of each other).

---

## Day 1 recap

<div class="cols" markdown="1">
<div markdown="1">

- A sample is a **mixture of cells**: ask *what is this sample?* first
- ~1.5% coding, ~45% transposon-derived, and **repeats** challenge short-read alignment
- Strand matters: genes sit on both, reads come from both
- Genes = exons + introns + UTRs; **transcript choice** changes interpretation
- **Regulation** is layered (TF motifs, chromatin, enhancers, 3D folding) and mostly non-coding: an exome does not see it
- Each **repair pathway** that fails leaves its own pattern of mutations
</div>
<div markdown="1">
<div class="card plum" markdown="1">
### Before Day 2

- Look up your own favourite gene in UCSC *and* Ensembl. Do the transcript counts agree?
- Optional: Lander et al. (2001) *Nature* 409:860, the first-draft human genome. Skim "Repeat content".
</div>
</div>
</div>

---

<!-- .slide: class="divider" data-background-color="#264653" -->
<div class="kicker">Extras</div>

## If there's time, or for self-study

Cell biology · replication fork &amp; telomeres · pioneer factors &amp; Mediator · genome size · history

---

## Inside a eukaryotic cell

<div class="cols wide-left middle" markdown="1">
<div class="svgfile" data-file="figures/cell_eukaryote.svg"></div>
<div class="small" markdown="1">

Membranes divide the cell into **compartments**, each with its own job, and cargo moves between them in **vesicles**:

- **Out**: ER → Golgi → cell surface. An antibody-making cell ships **~2,000 antibodies a second** this way
- **In**: surface → endosome → **lysosome**, where material is broken down and reused
- Vesicles are hauled along **cytoskeleton** tracks (grey lines) by motor proteins

<div class="stats">
<div class="stat"><b>~10 billion</b><span>protein molecules in one human cell</span></div>
<div class="stat coral"><b>~2%</b><span>of a liver cell's membrane is its outer surface: the rest is inside</span></div>
</div>
</div>
</div>

Note:
The nucleus is drawn with gaps: nuclear pores, through which every mRNA leaves and every nuclear protein enters. Numbers: ~10^10 proteins and ~10^7 ribosomes per mammalian cell (BioNumbers / Milo & Phillips, Cell Biology by the Numbers); hepatocyte membrane areas from Alberts, Molecular Biology of the Cell (plasma membrane ~2%, ER ~50%, mitochondrial membranes ~40%). Plasma cells secrete on the order of thousands of antibody molecules per second.
Why a bioinformatician cares: where a protein ends up (signal peptides, transmembrane domains) is predictable from sequence, and compartments are why RNA-seq of "nuclear" vs "cytoplasmic" fractions differ.

---

## It starts with two cells

<div class="cols wide-right middle" markdown="1">
<div class="img-row">
<figure><img src="img/photo/oocyte_icsi.jpg" alt="A human egg held by a pipette while a needle injects one sperm"><figcaption>egg: 23 + mitochondria. The needle carries one sperm: 23. ZEISS Microscopy, CC BY-SA 2.0</figcaption></figure>
<figure><img src="img/photo/zygote_pronuclei.jpg" alt="Human zygote with two pronuclei"><figcaption>zygote: 46. The two circles are the maternal and paternal nuclei. Niña Sesina, CC BY-SA 4.0</figcaption></figure>
</div>
<div markdown="1">

- Egg and sperm are **haploid**: one set of 23 chromosomes each
- The zygote is **diploid**: one **maternal** set, one **paternal**. This is your **germline** genome, copied into every cell
- **Mitochondria come only from the egg**, so mtDNA is inherited from your mother

</div>
</div>

Note:
Revision, to fix the words haploid, diploid, germline and maternal mtDNA. Which half of each parent's genome went into the egg or sperm was shuffled by recombination.

---

## Leading and lagging strands

<div class="svgfile" data-file="figures/replication_fork.svg" data-style="max-height:265px"></div>

<div class="cols wide-left" markdown="1">
<div markdown="1">

- The two template strands run in **opposite directions**, but polymerases only build 5′→3′
- So one new strand follows the fork in one piece, and the other is made in **tens of millions of fragments** per cell cycle
- Sliding clamps and **proofreading** keep errors to about 1 in 10 million bases before repair

</div>
<div class="why" markdown="1">
The two strands are copied by **different polymerases** (Pol ε and Pol δ). When one is faulty, as in *POLE*-mutant tumours, the extra mutations fall mostly on one strand: a pattern you can see in sequencing data.
</div>
</div>

Note:
Primase is part of the Pol α complex: it lays about 10 nucleotides of RNA, Pol α adds about 20 of DNA, and then the main polymerase takes over. The sliding clamp is PCNA, a ring that holds the polymerase on the DNA. On the lagging strand Pol δ runs into the primer of the fragment ahead and lifts it as a flap, FEN1 cuts the flap off, and DNA ligase I seals the nick. Okazaki fragments are about 150–200 nucleotides in eukaryotes, roughly one nucleosome's worth, and 1,000–2,000 in bacteria; named after Reiji and Tsuneko Okazaki (1968). The single-stranded template is coated with RPA, and topoisomerases relieve the twist that builds up ahead of the helicase; topoisomerase inhibitors (irinotecan, etoposide) are cancer drugs.

---

## The end-replication problem

<div class="svgfile" data-file="figures/end_replication.svg" data-style="max-height:265px"></div>

<div class="cols wide-left" markdown="1">
<div markdown="1">

- On the lagging strand, the last primer sits at the very tip. Once it is removed there is **nothing to prime from**, so the end cannot be copied
- Chromosome ends are therefore buffers: **telomeres**, the repeat `TTAGGG` for 5–15 kb, with no genes to lose
- **Telomerase** rebuilds them, but most body cells switch it off, so telomeres shorten with age

</div>
<div class="why" markdown="1">
About **85–90% of cancers** switch telomerase back on, often by a single-base mutation in the *TERT* **promoter**: one of the commonest non-coding driver mutations. Telomere length can be estimated from genome sequencing by counting `TTAGGG` reads.
</div>
</div>

Note:
The problem was predicted by Alexey Olovnikov (1971) and James Watson (1972). Telomerase was discovered by Carol Greider and Elizabeth Blackburn in 1985 (Nobel Prize 2009, with Jack Szostak). It is a reverse transcriptase (TERT) that carries its own RNA template (TERC, also written TR), so it is another example of RNA to DNA from the central dogma slide. The limit on divisions in cultured cells is the Hayflick limit (about 50 divisions for human fibroblasts). The end of a telomere is a single-stranded 3′ overhang of 50–300 nucleotides, tucked back into the duplex (the t-loop) and coated by the shelterin proteins, so that the cell does not mistake the chromosome end for a double-strand break and try to "repair" it; unprotected ends get fused together by end joining. About 10–15% of cancers keep their telomeres without telomerase, by recombination (ALT, alternative lengthening of telomeres). Inherited defects in telomere maintenance (*TERT*, *TERC*, *DKC1*) cause dyskeratosis congenita and some pulmonary fibrosis. Tools that estimate telomere length from short reads include TelSeq and Telomerecat; long reads can now measure individual telomeres.

---

## Pioneer factors: the first ones in

<div class="cols wide-left" markdown="1">
<div markdown="1">
<div class="svgfile" data-file="figures/pioneer_factors.svg" data-style="max-height:200px"></div>
<div class="small" markdown="1">

- Most TFs **cannot bind** a motif that is wrapped on a nucleosome
- **Pioneer factors** can: FOXA1, GATA, SOX2, OCT4, KLF4, PU.1
- They bring in remodellers and histone-modifying enzymes; the site opens and other TFs follow
- They act first in development, and whenever a cell changes identity

</div>
</div>
<div markdown="1">
<figure class="struct" data-cif="6T90" data-highlight="K:#ff5fa2,L:#7c5cff"><img src="img/structures/pioneer_6t90.png" alt="OCT4 and SOX2 bound to a nucleosome" style="max-height:290px"><figcaption><b>OCT4</b> (pink) and <b>SOX2</b> (violet) gripping DNA that is still wrapped on a nucleosome. Cryo-EM, PDB 6T90</figcaption></figure>
<div class="why small" markdown="1">
**FOXA1** opens the sites that the oestrogen and androgen receptors then use: it is recurrently mutated in breast and prostate cancer.
</div>
</div>
</div>

Note:
Concept from Ken Zaret (Zaret & Carroll 2011, Genes Dev). FOXA's winged-helix domain resembles linker histone H1, which is how it sits on nucleosomal DNA. In ATAC-seq, a new peak appearing during differentiation usually has a pioneer motif under it. Structure: Michael et al. 2020 (Science), OCT4–SOX2 on a nucleosome; the two factors pull the DNA end away from the histones.
Image: PDB 6T90, rendered in PyMOL.

---

## Mediator: how an enhancer talks to the polymerase

<div class="cols wide-left" markdown="1">
<div markdown="1">
<div class="svgfile" data-file="figures/mediator.svg" data-style="max-height:215px"></div>
<div class="small" markdown="1">

- At the promoter, **general transcription factors** (TFIID finds the TATA box; then TFIIA, B, E, F, H) position **RNA polymerase II**: the **pre-initiation complex**
- **Mediator** is the bridge: TF activation domains hold one side, Pol II the other
- TFIIH opens the DNA and phosphorylates Pol II's tail. Pol II starts, **pauses** after ~50 bases, and a second kinase (CDK9) releases it into the gene

</div>
</div>
<div markdown="1">
<figure class="struct" data-cif="7ENC"><img src="img/structures/pic_mediator_7enc.png" alt="Human pre-initiation complex with Mediator" style="max-height:360px"><figcaption>The real thing: human <b>Mediator + pre-initiation complex</b> on promoter DNA (orange). <b>76 protein chains</b>, one colour each. Cryo-EM, PDB 7ENC</figcaption></figure>
</div>
</div>

Note:
Starting one transcript takes a machine of ~76 polypeptides (Pol II has 12 subunits, TFIID 13+, TFIIH 10, Mediator ~26 in this structure; ~30 with its kinase module), about 4 MDa. Structure: Chen et al. 2021 (Science). Only a fifth or so of human promoters have a real TATA box; TFIID recognises the others through different elements.
Pol II's tail (CTD) is 52 repeats of YSPTSPS: Ser5 phosphorylation (TFIIH's CDK7) marks initiation, Ser2 (CDK9 in P-TEFb) marks elongation; the same tail recruits the capping enzyme and splicing factors, which is why processing happens as the RNA is made. Promoter-proximal pausing is a second regulated step at most genes.
Disease: *MED12* is mutated in ~70% of uterine fibroids; germline Mediator variants (*MED12*, *MED13L*) cause neurodevelopmental syndromes.
Image: PDB 7ENC, rendered in PyMOL.

---

## A cell at human scale

A membrane is ~5 nm thick. **Make it the thickness of a house wall (20 cm)** and scale everything else by the same 40 million:

<div class="stats" style="grid-template-columns:repeat(4,1fr)">
<div class="stat"><b>800 m</b><span>a typical cell (20 µm): a small town</span></div>
<div class="stat"><b>240 m</b><span>its nucleus (6 µm): a stadium</span></div>
<div class="stat coral"><b>60 m</b><span>a mitochondrion (1.5 µm): an airliner</span></div>
<div class="stat plum"><b>1 m</b><span>a ribosome (25 nm): a washing machine. The town has ~10 million</span></div>
<div class="stat gold"><b>4 m</b><span>a transport vesicle (100 nm): a van, driven at ~140 km/h</span></div>
<div class="stat"><b>8 cm</b><span>the DNA double helix (2 nm): a drainpipe…</span></div>
<div class="stat coral"><b>80,000 km</b><span>…of it in the stadium (2 m of DNA): twice round the Earth</span></div>
<div class="stat plum"><b>4.8 km</b><span>a human egg (120 µm). A sperm head (5 µm) is just 200 m</span></div>
</div>

<div class="why" markdown="1">
Sequencing starts by breaking the wall and fishing out the drainpipe. How gently you do it decides whether you get long reads or short fragments.
</div>

Note:
Scale factor 0.2 m / 5 nm = 4 × 10^7. Motor proteins (kinesin) walk ~1 µm per second in 8 nm steps: ×4 × 10^7 = 40 m/s ≈ 140 km/h. A macrophage takes in membrane equal to its whole surface roughly every half hour (Alberts). A small protein diffuses across a cell in a few seconds; nothing in the town stands still.
The egg is the largest human cell and just visible to the naked eye (~0.1 mm).

---

## Functional tissue units: the repeating parts

<div class="cols four" markdown="1">
<figure><img src="img/bioart/ftu_renal_corpuscle.jpeg" alt="Renal corpuscle"><figcaption><b>Kidney</b>: renal corpuscle, a blood filter. ~1 million per kidney</figcaption></figure>
<figure><img src="img/bioart/ftu_colon_crypt.jpeg" alt="Colonic crypt" style="max-height:260px"><figcaption><b>Colon</b>: crypt, ~2,000 cells from a few stem cells</figcaption></figure>
<figure><img src="img/bioart/ftu_intestinal_villus.jpeg" alt="Intestinal villus" style="max-height:260px"><figcaption><b>Small intestine</b>: villus, absorbs food</figcaption></figure>
<figure><img src="img/bioart/ftu_liver_lobule.jpeg" alt="Liver lobule"><figcaption><b>Liver</b>: lobule, zoned from portal vein to central vein</figcaption></figure>
</div>


Note:
Functional tissue units (FTUs): the smallest structure that performs an organ's function, a concept from the HuBMAP Human Reference Atlas (illustrations shown). Different cell types sit in fixed arrangements; position matters (e.g. liver zonation). A bulk sample from an organ is a mixture of thousands of these.

---

## Genome size ≠ complexity

<div class="chart short" data-chart="genomesize"><canvas></canvas></div>


---

## A very short history of genomics

<div class="small" markdown="1">

| Year | Milestone |
|---|---|
| 1953 | Double helix (Watson, Crick, **Franklin**, Wilkins) |
| 1977 | Sanger sequencing; first DNA genome (phage ΦX174, 5,386 bp) |
| 1990–2003 | **Human Genome Project**: 13 years, ~US$2.7 billion |
| 2005–2008 | Next-generation sequencing arrives (454, Solexa/Illumina) |
| 2015 | 1000 Genomes Project: 2,504 people, 26 populations |
| 2018 | UK **100,000 Genomes Project** completes; NHS Genomic Medicine Service launches |
| 2022 | **Telomere-to-telomere (T2T)**: the first truly complete human genome |
| 2023 | Human **pangenome** draft; UK Biobank releases ~500,000 whole genomes |

</div>

