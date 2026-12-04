+++
title: Overview of Genomics III
footer: MET995 Next Generation Sequencing I · Day 3 · Overview of Genomics III
+++

<!-- .slide: class="title" -->
<div class="cols wide-left middle" markdown="1">
<div markdown="1">
<div class="kicker">MET995 · Day 3 of 4</div>

# Overview of Genomics III

<p class="sub">From a variant to a diagnosis, and from a tube of DNA to data: the evidence we weigh, and the machines that produce it.</p>

<div class="chips"><span class="chip">gnomAD</span><span class="chip">ClinVar</span><span class="chip">ACMG/AMP</span><span class="chip">Illumina</span><span class="chip">PacBio · Nanopore</span><span class="chip">single-cell · spatial · ctDNA</span></div>
</div>
<figure class="struct"><img src="img/photo/novaseq_flowcell.jpg" alt="An Illumina NovaSeq flow cell" style="border-radius:8px"><figcaption>An Illumina NovaSeq flow cell: billions of DNA fragments are read in these four lanes. Ciro Santilli, CC BY-SA 4.0</figcaption></figure>
</div>

---

## Warm-up: three questions from Day 2

<div class="tasks" markdown="1">
<div class="task" markdown="1">A VCF says `chr11 5227002 T A` and the report says *HBB* `c.20A>T`. Contradiction? <span class="fragment">→ no: *HBB* is on the minus strand, so the coding change is the complement</span></div>
<div class="task" markdown="1">A healthy person's genome has about how many predicted loss-of-function variants? <span class="fragment">→ ~100. Damaging to a protein is not the same as causing disease</span></div>
<div class="task" markdown="1">A variant is in 18% of reads from a blood sample. Name two explanations. <span class="fragment">→ mosaicism, clonal haematopoiesis, contamination or an artefact</span></div>
</div>

---

## Today

<div class="cols" markdown="1">
<div class="card teal" markdown="1">
### Session 1
**From variant to diagnosis**

- Filtering 25,000 variants down to one
- Allele frequency: the strongest filter
- Population, computational and clinical evidence
- ACMG/AMP classification, penetrance
- Practical: *Diagnostic detectives* (group cases)
</div>
<div class="card coral" markdown="1">
### Session 2
**Sequencing technologies**

- Sanger to short reads: how a read is made
- Long reads, and short vs long side by side
- Base modifications
- Single-cell, spatial and cell-free DNA assays
- Practical: *Design a sequencing strategy*
</div>
</div>

<div class="why" markdown="1">
Session 1 finishes the story of Day 2: what a variant *means*. Session 2 turns to how the data are produced, which leads into Day 4: the files and the workflow.
</div>

---

<!-- .slide: class="divider" data-background-color="#1f6468" -->
<div class="kicker">Session 1 · Lecture</div>

## From variant to diagnosis

Turning an evidence pile into a structured, defensible judgement.

---
## Why this matters

<div class="stats">
<div class="stat"><b>&gt;7,000</b><span>known rare diseases, ~80% with a genetic cause</span></div>
<div class="stat coral"><b>1 in 17</b><span>people in the UK will have a rare disease at some point</span></div>
<div class="stat gold"><b>~5 years</b><span>average "diagnostic odyssey" before a diagnosis</span></div>
<div class="stat plum"><b>~25%</b><span>new diagnoses from WGS in the 100,000 Genomes Project rare-disease pilot (NEJM 2021)</span></div>
</div>

<div class="cols" markdown="1">
<div class="why" markdown="1">
Since 2018 the **NHS Genomic Medicine Service** has offered WGS for specific rare diseases and cancers, the first national health system to do so. The **Generation Study** (from 2024) aims to sequence **100,000 newborns**.
</div>
<div class="card teal" markdown="1">
Most of the work in a genomic diagnosis is **not** sequencing or variant calling. It's *interpretation*: the subject of this session.
</div>
</div>

---

## The filtering funnel

<div class="svgfile" data-file="figures/filtering_funnel.svg"></div>

<div class="small muted center">Each step can throw away the answer. Every filter must be justified, which is exactly what your coursework asks you to do.</div>

<p class="links">Open: <a href="https://gnomad.broadinstitute.org/" target="_blank">gnomAD</a> <a href="https://hpo.jax.org/" target="_blank">Human Phenotype Ontology</a> <a href="https://panelapp.genomicsengland.co.uk/" target="_blank">PanelApp</a></p>

---

## Allele frequency: how common is this variant?

<div class="cols" markdown="1">
<div markdown="1">

Count alleles, not people. In 1,000 people at one site:

| Genotype | People | Copies of **a** |
|---|---|---|
| AA | 640 | 0 |
| Aa | 320 | 320 |
| aa | 40 | 80 |

- **Allele number (AN)** = 2 × 1,000 = 2,000 chromosomes
- **Allele count (AC)** = 400
- **Allele frequency (AF)** = AC / AN = **0.2**
</div>
<div markdown="1">
<div class="card teal" markdown="1">
### Frequency depends on ancestry

- Humans left Africa in small groups, each carrying a **subset** of the variation
- So a variant rare in one ancestry group can be common in another
- Databases report AF **per genetic ancestry group**, plus the number of **homozygotes**
</div>
<div class="why small" markdown="1">
A variant too common to cause a rare disease can be discarded. That single idea removes most of the 25,000, **if** the database represents the patient's ancestry.
</div>
</div>
</div>

Note:
This is the one piece of population genetics this session needs; MET996 covers Hardy–Weinberg, linkage disequilibrium and GWAS. Under random mating, q = 0.2 predicts 4% homozygotes (q²), which is what the table shows.

---

## Common does not mean harmless

<div class="cols three" markdown="1">
<div class="card teal" markdown="1">
### Recessive carriers
A recessive disease needs two copies, so the allele hides in healthy carriers.

Cystic fibrosis: ~1 in 2,500 births in N. Europeans, yet **~1 in 25** people carry a pathogenic *CFTR* variant.
</div>
<div class="card coral" markdown="1">
### Selection
The sickle-cell allele (Day 2) protects carriers from severe malaria.

Its frequency is **above 1%**, in places above 10%, where malaria is or was common.
</div>
<div class="card plum" markdown="1">
### Founders
A population that grew from a few ancestors keeps their rare variants.

About **1 in 40** people of Ashkenazi Jewish ancestry carry one of three *BRCA1/2* variants.
</div>
</div>

<div class="why" markdown="1">
A blanket "discard anything above 1%" would throw away the best-known pathogenic variant in the world. Thresholds must fit the **disease** (how common, which inheritance) and the **ancestry group**.
</div>

---

## Types of evidence

<div class="cols four" markdown="1">
<div class="card teal" markdown="1">
### Population
gnomAD frequency, homozygote counts, gene **constraint** (pLI, LOEUF)
</div>
<div class="card plum" markdown="1">
### Computational
Conservation, CADD, REVEL, **AlphaMissense**, **SpliceAI**
</div>
<div class="card gold" markdown="1">
### Segregation & de novo
Does it track with disease in the family? Is it new in an affected child?
</div>
<div class="card coral" markdown="1">
### Functional & clinical
Lab assays, RNA evidence, ClinVar, literature, phenotype match
</div>
</div>

<div class="why" markdown="1">
No single line of evidence decides. A calibrated predictor such as **AlphaMissense** or **REVEL** can carry real weight, but it still has to agree with frequency, family and clinical data.
</div>

<p class="links">Open: <a href="https://gnomad.broadinstitute.org/" target="_blank">gnomAD</a> <a href="https://cadd.gs.washington.edu/" target="_blank">CADD</a> <a href="https://alphamissense.hegelab.org/" target="_blank">AlphaMissense</a> <a href="https://spliceailookup.broadinstitute.org/" target="_blank">SpliceAI lookup</a> <a href="https://www.ncbi.nlm.nih.gov/clinvar/" target="_blank">ClinVar</a></p>

---

## gnomAD: what healthy-ish people carry

<div class="cols" markdown="1">
<div markdown="1">

- **gnomAD**: exomes and genomes from **~800,000** people
- Not disease-free, but severe childhood disease is depleted
- AF per ancestry group, homozygotes, quality flags
- **Constraint**: how many loss-of-function (LoF) variants a gene *should* show in this many people vs how many it *does*. Far fewer than expected (low **LOEUF** score) means the gene does not tolerate LoF, so a LoF variant there is suspicious
</div>
<div markdown="1">
<div class="card coral" markdown="1">
### Classic mistakes

- "Absent from gnomAD" **≠** pathogenic. Most private variants are benign
- "Present in gnomAD" **≠** benign, for recessive or low-penetrance conditions
- Using the **global** AF when the patient's ancestry group is very different
- Ignoring gnomAD's **filter flags** (the call itself may be poor)
</div>
</div>
</div>

<p class="links">Open: <a href="https://gnomad.broadinstitute.org/" target="_blank">gnomAD browser</a> <a href="https://gnomad.broadinstitute.org/gene/ENSG00000012048?dataset=gnomad_r4" target="_blank">a gene page: BRCA1 constraint</a> <a href="https://gnomad.broadinstitute.org/help" target="_blank">gnomAD help</a></p>

---

## ClinVar: the shared memory of clinical labs

<div class="cols" markdown="1">
<div markdown="1">

Five-tier classification:

<div class="chips">
<span class="chip coral">Pathogenic</span><span class="chip coral">Likely pathogenic</span><span class="chip gold">Uncertain significance (VUS)</span><span class="chip">Likely benign</span><span class="chip">Benign</span>
</div>

- **Review status** stars (0–4): from "no assertion criteria" to "practice guideline"
- **Conflicting interpretations** are common, and informative
- Classifications **change**: VUS are frequently reclassified as evidence accumulates
</div>
<div markdown="1">
<div class="fact" markdown="1">
**Ancestry bias has caused real misdiagnoses.** Manrai et al. (NEJM 2016) found variants classified "pathogenic" for hypertrophic cardiomyopathy that were in fact **common benign variants in Black Americans**. They had looked rare only because early studies were mostly European.
</div>
</div>
</div>

<p class="links">Open: <a href="https://www.ncbi.nlm.nih.gov/clinvar/" target="_blank">ClinVar</a> <a href="https://clinicalgenome.org/" target="_blank">ClinGen</a> <a href="https://www.omim.org/" target="_blank">OMIM</a> <a href="https://www.deciphergenomics.org/" target="_blank">DECIPHER</a></p>

---

## ACMG/AMP: structured judgement

<div class="cols wide-left" markdown="1">
<div class="small" markdown="1">

**28 criteria** (Richards et al. 2015), each with a direction and strength:

| Code | Strength | Example |
|---|---|---|
| **PVS1** | Very strong (P) | Null variant (nonsense, frameshift, ±1/2 splice) in a gene where LoF causes disease |
| **PS2** | Strong (P) | Confirmed **de novo** in a patient with the disease |
| **PM2** | Moderate→Supporting (P) | Absent / extremely rare in population databases |
| **PP3 / BP4** | Supporting (up to Strong if calibrated) | Computational evidence for / against |
| **BA1** | Stand-alone (B) | Allele frequency > 5% |
| **BS1** | Strong (B) | Frequency greater than expected for the disorder |

Combined by rules into the five classes. UK labs follow **ACGS Best Practice** guidelines; ClinGen expert panels refine rules per gene.
</div>
<div markdown="1">
<div class="why" markdown="1">
**VEP** (Day 2) provides much of the raw material: consequence, gnomAD AF, CADD/REVEL/SpliceAI, ClinVar. The *judgement* is yours.
</div>
<div class="q small" markdown="1">
A novel frameshift in *BRCA1*, absent from gnomAD, in a woman with early-onset breast cancer. Which codes?
<span class="fragment"><br>→ PVS1 + PM2 (supporting) + case evidence → likely pathogenic / pathogenic</span>
</div>
</div>
</div>

<p class="links">Open: <a href="https://doi.org/10.1038/gim.2015.30" target="_blank">Richards et al. 2015</a> <a href="https://www.acgs.uk.com/quality/best-practice-guidelines/" target="_blank">ACGS best practice guidelines</a> <a href="https://cspec.genome.network/cspec/ui/svi/" target="_blank">ClinGen criteria specifications</a></p>

Note:
Under ClinGen SVI calibration (Pejaver et al. 2022 AJHG) and the ACGS 2024 UK guidelines, well-calibrated computational tools (REVEL, AlphaMissense, SpliceAI) can reach Moderate or Strong weight at extreme score thresholds rather than being capped at Supporting. The upcoming ACMG/AMP v4 framework formalises all criteria on a Bayesian point scale (Tavtigian et al. 2020).

---

## Penetrance and expressivity

<div class="cols" markdown="1">
<div markdown="1">

- **Penetrance**: the chance that a genotype causes disease at all
- **Expressivity**: how severe, in those affected

<div class="small" markdown="1">

| Variant | Penetrance |
|---|---|
| *HTT* CAG ≥40 (Huntington) | ~100% |
| *BRCA1* pathogenic (breast cancer by 80) | ~70% |
| *HFE* C282Y homozygous (iron overload disease) | low: most never develop serious disease |
| *APOE* ε4/ε4 (Alzheimer's) | high risk, not destiny |

</div>
</div>
<div markdown="1">
<div class="fact myth" markdown="1">
"A nonsense variant means a broken gene, so disease." Not necessarily. ***ACTN3* R577X** is a stop-gained variant, and **~18% of people worldwide are homozygous** with no disease (a paralogue, *ACTN2*, compensates). But very few **elite sprinters** carry two copies.
</div>
<div class="why small" markdown="1">
Population databases are full of incompletely penetrant pathogenic variants. That's why gnomAD presence is *evidence*, not a verdict.
</div>
</div>
</div>

---

## Not just rare disease

<div class="cols three" markdown="1">
<div class="card coral" markdown="1">
### Cancer (somatic)

- **Tumour–normal** pairs separate somatic from germline
- Allele fraction reflects **purity** and subclones (Day 1), not 50/100%
- Tiered by **actionability** (AMP/ASCO/CAP 2017): e.g. *BRAF* V600E, *EGFR* exon 19 del

<span class="small">→ Day 4: the **HG008** tumour and matched normal.</span>
</div>
<div class="card teal" markdown="1">
### Pharmacogenomics

- ***DPYD***: NHS tests before fluoropyrimidine chemotherapy (5-FU, capecitabine) to avoid severe toxicity
- ***HLA-B\*57:01***: abacavir hypersensitivity
- ***CYP2D6***: codeine to morphine conversion. Ultra-rapid metabolisers are at risk
</div>
<div class="card plum" markdown="1">
### Ethics

- **Secondary findings**: ACMG list of 80+ actionable genes
- **Re-identification**: a genome identifies a person, and says something about their relatives, who never consented
- **Equity**: databases skewed to European ancestry give other patients more uncertain results
</div>
</div>

<p class="links">Open: <a href="https://cancer.sanger.ac.uk/cosmic" target="_blank">COSMIC</a> <a href="https://www.oncokb.org/" target="_blank">OncoKB</a> <a href="https://cpicpgx.org/" target="_blank">CPIC</a> <a href="https://www.pharmgkb.org/" target="_blank">PharmGKB</a> <a href="https://www.ncbi.nlm.nih.gov/clinvar/docs/acmg/" target="_blank">ACMG secondary findings</a></p>

---

## Checkpoint

<div class="tasks" markdown="1">
<div class="task fragment" markdown="1">A variant has AF = 4% in gnomAD's African/African-American group, 0.01% overall. Benign? <span class="fragment">→ depends: sickle cell HbS looks like this. Use group-specific AF and disease-specific thresholds</span></div>
<div class="task fragment" markdown="1">De novo missense in a constrained gene, REVEL 0.92, in a child with matching phenotype. Codes? <span class="fragment">→ PS2 (+PM2, PP3…) → likely pathogenic</span></div>
<div class="task fragment" markdown="1">Why does a 4-star ClinVar entry carry more weight than a 0-star one? <span class="fragment">→ expert panel / practice guideline review vs a single unreviewed submission</span></div>
</div>

---

<!-- .slide: class="divider practical" data-background-color="#c4553a" -->
<div class="kicker">Session 1 · Practical · 30 min</div>

## Diagnostic detectives

Each group gets a patient and a shortlist of variants from their exome. Rank them, justify, present.

---

## The cases <span class="timer" data-min="20"></span>

<div class="cols three" markdown="1">
<div class="card teal" markdown="1">
### Case A
8-year-old. Recurrent chest infections, poor weight gain, salty-tasting skin.

- rs113993960 (het)
- rs78655421 (het)
- rs1815739 (hom)
- rs1801133 (hom)
- rs1799945 (het)
</div>
<div class="card coral" markdown="1">
### Case B
35-year-old woman. Mother and aunt had breast cancer before 45.

- rs80357914 (het)
- rs1042522 (hom)
- rs1799943 (het)
- rs555607708 (het)
- rs429358 (het)
</div>
<div class="card plum" markdown="1">
### Case C
45-year-old man. Fatigue, joint pain, abnormal liver tests, high ferritin.

- rs1800562 (hom)
- rs4988235 (hom)
- rs6025 (het)
- rs334 (het)
- rs1815739 (het)
</div>
</div>

<p class="small">For each variant: gene · consequence (VEP) · gnomAD AF (right ancestry) · ClinVar classification and stars · fits phenotype/inheritance? Then <strong>rank</strong>, name the <strong>ACMG codes</strong>, and flag anything you'd report as a <strong>secondary finding</strong>.</p>

<a class="btn" href="https://www.ensembl.org/Homo_sapiens/Tools/VEP" target="_blank">VEP</a><a class="btn" href="https://gnomad.broadinstitute.org/" target="_blank">gnomAD</a><a class="btn" href="https://www.ncbi.nlm.nih.gov/clinvar/" target="_blank">ClinVar</a><a class="btn ghost" href="https://panelapp.genomicsengland.co.uk/" target="_blank">PanelApp</a><a class="btn ghost" href="https://www.omim.org/" target="_blank">OMIM</a>

Note:
Answers (try the cases first; ClinVar classifications change over time, so check the current entries):

Case A (cystic fibrosis): CFTR F508del (rs113993960) + CFTR R117H (rs78655421). Two different CFTR variants = possible compound heterozygote; a good answer says that parental testing is needed to confirm they are in trans. R117H has variable penetrance (depends on the poly-T tract). Distractors: ACTN3 R577X hom (common, benign), MTHFR c.665C>T (legacy "C677T", common, over-hyped, not diagnostic), HFE H63D het (common, low penetrance).

Case B (hereditary breast/ovarian cancer): BRCA1 c.68_69del (rs80357914): pathogenic frameshift, Ashkenazi founder. CHEK2 c.1100delC (rs555607708): moderate penetrance, pathogenic/risk. TP53 p.Pro72Arg (rs1042522): common polymorphism, benign. BRCA2 c.-26G>A (rs1799943): common 5'UTR, benign. APOE rs429358 het (ε4 carrier): discuss whether to report, which is a secondary-finding / consent discussion.

Case C (hereditary haemochromatosis): HFE C282Y hom (rs1800562): fits phenotype; discuss low penetrance (the phenotype is present here). Incidental: F5 Leiden het (rs6025, thrombophilia risk: actionable? context), HBB rs334 het (sickle cell trait, relevant for family planning), LCT persistence and ACTN3 are irrelevant.

---

## Present: two minutes per group <span class="timer" data-min="10"></span>

<div class="cols" markdown="1">
<div markdown="1">

1. Your **top-ranked** variant and the **evidence** for it
2. The variant you **ruled out** with most confidence, and why
3. Anything you'd **report as a secondary finding**, or deliberately *not* report
4. What **extra data** would change your mind? (parents? RNA? another tissue?)
</div>
<div markdown="1">
<figure class="img-md"><img src="img/bioart/scientists_collab.jpeg" alt="Two scientists discussing"><figcaption>NIAID BioArt</figcaption></figure>
</div>
</div>

---

<!-- .slide: class="divider" data-background-color="#264653" -->
<div class="kicker">Break · 15 min</div>

## Coffee break

Back at **10:45** for Session 2: *Sequencing technologies*.

---

<!-- .slide: class="divider" data-background-color="#1f6468" -->
<div class="kicker">Session 2 · Lecture</div>

## Sequencing technologies

Every case this morning began as a tube of DNA. How does it become data, and which machine would you choose?

---

## Faster than Moore's law

<div class="chart" data-chart="cost"><canvas></canvas></div>

<p class="tiny">NHGRI Genome Sequencing Program cost data (rounded); headline claims from Illumina (NovaSeq X, 2022) and Ultima (UG100, 2022). Excludes analysis, storage and interpretation.</p>

Note:
The cliff around 2008 is the arrival of second-generation (massively parallel) sequencing. The HGP cost ~$2.7 billion over 13 years for the first genome (includes all development). The sticker price ignores labour, analysis, storage and interpretation, which now dominate.

---

## Sanger sequencing: the original

<div class="cols" markdown="1">
<div markdown="1">

- **Chain termination** (Sanger, 1977): DNA polymerase copies a template; fluorescent **dideoxynucleotides** stop each copy at a known base
- Fragments are separated by size in a capillary, and the colours are read in order
- **~800–1,000 bp** reads, ~99.99% accurate, **one fragment at a time**
- Still the usual way to **confirm** a single variant found by NGS
</div>
<div markdown="1">
<div class="stats">
<div class="stat"><b>13 years</b><span>Human Genome Project (1990–2003), mostly Sanger</span></div>
<div class="stat coral"><b>~US$2.7 bn</b><span>for one genome. The limit was doing one fragment per capillary</span></div>
</div>
</div>
</div>

---

## The NGS idea: massively parallel

<div class="svgfile" data-file="figures/ngs_massively_parallel.svg"></div>

<div class="cols small" markdown="1">
<div markdown="1">**Targeted** libraries add a step: **hybrid capture** (exome kits: biotinylated baits pull down exons) or **amplicon PCR** (panels, 16S).</div>
<div class="why" markdown="1">**PCR duplicates** (copies of the same original molecule) inflate apparent evidence. That's why we **mark duplicates** in the exome block.</div>
</div>

---

## Illumina: sequencing by synthesis

<div class="cols four" markdown="1">
<figure><img src="img/seq/library_prep.png" alt="Genomic DNA fragmented, adapters ligated, giving a sequencing library"><figcaption><b>1 · Library</b>: fragment DNA, ligate adapters</figcaption></figure>
<figure><img src="img/seq/cluster_amplification.png" alt="Fragments bind the flow cell and are bridge-amplified into clusters"><figcaption><b>2 · Clusters</b>: each fragment is copied ~1,000× in place on the flow cell</figcaption></figure>
<figure><img src="img/seq/sbs_cycles.png" alt="Each cycle adds one fluorescent base; the flow cell is imaged"><figcaption><b>3 · Cycles</b>: add one labelled, blocked base; image; unblock; repeat</figcaption></figure>
<figure><img src="img/seq/flowcell_clusters.jpeg" alt="Fluorescence image of clusters on a flow cell"><figcaption><b>4 · Images → bases</b>: each spot is a cluster (20 µm box)</figcaption></figure>
</div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- 150 cycles → a 150-base read from every cluster, billions at once
- Errors are mostly **substitutions**, about 1 in 1,000 bases
</div>
<div class="why small" markdown="1">
**Why clusters?** One molecule is too faint to image; ~1,000 copies glow together. As copies fall out of step the signal blurs, so **quality drops along the read**.
</div>
</div>

Note:
Figures from the ME3036 lecture (after Illumina's "Introduction to NGS"). Reversible terminators: each nucleotide carries a dye and a blocking group, so exactly one base is added per cycle. Phasing/pre-phasing (copies falling out of sync) is the main reason base quality declines with cycle number. A NovaSeq X run yields up to ~16 Tb.

---

## Paired-end reads

<div class="cols wide-left middle" markdown="1">
<div markdown="1">

- After read 1, the fragment is **flipped** on the flow cell and read from its **other end**: read 2
- The two reads point **towards each other**, with **unread DNA in the middle**
- The fragment (insert) is roughly **300–500 bp**, so the two reads should align about that far apart, facing each other

<figure><img src="img/seq/paired_end_alignment.png" alt="Read 1 and read 2 from each end of a fragment, aligned to the reference" style="max-height:150px"></figure>
</div>
<div markdown="1">
<div class="card teal" markdown="1">
### Why pairs are worth it

- **Repeats** (Day 1): if one read falls in an *Alu*, its mate in unique DNA anchors it
- **Structural variants** (Day 2): pairs too far apart, too close, or facing the wrong way reveal deletions, insertions and inversions
- **Duplicates**: identical pair positions flag PCR copies
</div>
</div>
</div>

Note:
"Insert" historically meant the DNA inserted between adapters. A 30× genome is roughly 300 million read pairs. Day 4 shows where the pairing is recorded in the alignment file (FLAG, mate position, template length).

---

## Other short-read platforms

<div class="small" markdown="1">

| Platform | Chemistry | Notes |
|---|---|---|
| **Illumina** (NovaSeq X, NextSeq, MiSeq) | Reversible-terminator SBS | Market leader; the default for clinical WGS/WES in the UK |
| **MGI / Complete Genomics** (DNBSEQ) | DNA nanoballs + SBS | Fewer PCR duplicates; low cost |
| **Element** (AVITI) | Avidity sequencing | Very high base quality |
| **Ultima** (UG100) | Mostly-natural flow chemistry on a spinning wafer | Aims at the "$100 genome" |

</div>

<div class="why" markdown="1">
The **analysis is the same** on all of them: reads are aligned, then variants are called (Day 4). But each platform has its own **error profile**, and callers and filters need to know it.
</div>

---

## Long reads I: PacBio HiFi

<div class="cols" markdown="1">
<div markdown="1">

- **Single-molecule real-time (SMRT)** sequencing: one polymerase at the bottom of a tiny well, watched as it adds fluorescent nucleotides
- No amplification: the read comes from **one original molecule**
- **HiFi**: the template is a circle, read many times round, then merged into a consensus
- **15–25 kb reads at >99.9% accuracy**
- The polymerase **slows down at modified bases**, so DNA methylation comes with every run
</div>
<div markdown="1">
<div class="card plum" markdown="1">
### Best for

- Structural variants and complex rearrangements
- **Phasing**: which variants sit on the same haplotype (Day 1)
- Repeat expansions and near-identical genes
- *De novo* assembly: the gapless T2T genome (Day 2)
- Full-length transcript isoforms
</div>
</div>
</div>

---

## Long reads II: Oxford Nanopore

<div class="cols" markdown="1">
<div markdown="1">

- A strand of DNA (or **RNA directly**) is pulled through a **protein pore** in a membrane
- The bases inside the pore change the **electrical current**; a neural network turns the signal into sequence
- Read length = molecule length: routinely 10–100 kb, the longest over 1 Mb
- **Real-time**: reads can be analysed as they arrive, and unwanted molecules ejected (*adaptive sampling*)
- Modified bases change the current too, so they are read **directly**
</div>
<div markdown="1">
<div class="card plum" markdown="1">
### Best for

- The longest reads: assembly, large rearrangements
- **Speed**: a diagnostic genome within hours
- Small, portable instruments: outbreak tracking in the field
- Base modifications in DNA and RNA
</div>
<div class="why small" markdown="1">
Errors are mostly small **insertions and deletions**, especially in homopolymers (AAAAAA). Accuracy has improved quickly: check the chemistry and basecaller version of any dataset.
</div>
</div>
</div>

---

## Short and long reads, side by side

<div class="gw-embed" data-set="versus"></div>

Note:
Same sample throughout (HG008 tumour; the last two views use the normal). Reading the display was introduced on Day 2: grey bars are reads, the histogram is coverage, coloured letters are mismatches, pale reads are ones the aligner could not place (mapping quality 0).

- Read length: same depth, very different pieces. It takes about 100 short reads to cover one long read.
- SNV: no real difference. This is why short reads remain the workhorse for small variants.
- Deletion: short reads show a hole plus a few pairs spanning it; a long read simply contains the junction.
- Inversion: coverage is flat; the short-read evidence is indirect. Day 4 goes through these signals properly.
- Near-identical genes (SMN1/SMN2) and the HTT repeat: where short reads cannot be placed or cannot span.

Technology: Illumina 2 × 150 bp at ~40×, PacBio Revio HiFi at ~30×.

---

## Platforms side by side

<div class="small" markdown="1">

| | Illumina short read | PacBio HiFi | ONT nanopore |
|---|---|---|---|
| Read length | 2 × 150 bp | 15–25 kb | 10 kb → Mb |
| Per-read accuracy | ~99.9% | >99.9% | >99% simplex (~99.9% duplex) |
| Main error type | Substitutions | Few; some indels | Indels, homopolymers |
| Throughput / run | Very high | High | Low → very high (MinION → PromethION) |
| Cost per Gb | Lowest | Higher | Moderate |
| Sweet spot | SNVs/indels at scale: **exomes, panels, genomes, RNA-seq, single-cell** | SVs, phasing, assembly, methylation | SVs, speed, field work, methylation, direct RNA |

</div>

<div class="why" markdown="1">
This module focuses on **Illumina short-read exomes**, still the workhorse of clinical genomics. But you should be able to argue *when* you'd switch.
</div>

---

## Beyond A, C, G, T: base modifications

<div class="cols" markdown="1">
<div markdown="1">

- Cells add chemical marks to bases **without changing the sequence**, and copy them when they divide: **epigenetic** information
- The main one in humans: **5-methylcytosine (5mC)** at **CpG** sites (Day 2's mutation hotspot)
- Most CpGs are methylated. **CpG islands at promoters** usually are not; methylating one **switches the gene off**
</div>
<div markdown="1">
<div class="card teal small" markdown="1">
### Where it matters

- **Cell identity**: one genome, many cell types (Day 1), each with its own methylation pattern
- **X-inactivation** and **imprinting**: one parental copy silenced
- **Cancer**: tumour suppressors switched off by promoter methylation (*MLH1* in bowel cancer)
- **Tissue of origin**: the pattern on a DNA fragment says which cell type it came from
</div>
</div>
</div>

<div class="why" markdown="1">
A standard variant pipeline reports none of this. Whether you can see modifications is decided when you choose the assay.
</div>

Note:
Other modifications: 5hmC (brain, stem cells), 6mA (mainly bacteria), and many RNA modifications such as m6A. MGMT promoter methylation predicts response to temozolomide in glioblastoma. 5mC = a methyl group on carbon 5 of cytosine, added by DNMT enzymes; DNMT1 copies the pattern onto the new strand after replication. Imprinting disorders: Beckwith–Wiedemann, Silver–Russell, Prader–Willi, Angelman. Tissue-of-origin from methylation is the basis of several cell-free DNA tests (later in this session).

---

## How modifications are read

<div class="small" markdown="1">

| Method | How it works | Trade-offs |
|---|---|---|
| **Bisulfite seq** | Converts unmethylated C→U (read as T); 5mC protected | Single-base standard; harsh on DNA; needs special aligner; mixes 5mC + 5hmC |
| **EM-seq** | Same C→T conversion, using enzymes | Gentler: suits low-input and cell-free DNA |
| **Arrays** | ~900k chosen CpGs by hybridisation | Cheap at scale; fixed sites only |
| **PacBio HiFi** | Polymerase slows at modified bases | 5mC at CpGs free with every run, phased |
| **Nanopore** | Modified base alters pore current | 5mC, 5hmC, 6mA; direct RNA modifications |

</div>

<div class="cols" markdown="1">
<div class="small" markdown="1">
Conversion changes the **sequence** (so unmethylated C looks like a C>T variant). Long reads keep the sequence and store marks in `MM`/`ML` tags (Day 4).
</div>
<div class="why small" markdown="1">
One long-read library gives sequence, SVs, phasing **and** methylation (e.g. *FMR1* CGG expansion + silencing in Fragile X).
</div>
</div>

Note:
Bisulfite: WGBS (whole genome) and RRBS (reduced representation). Aligners: Bismark, bwa-meth, which align against C→T converted references. Arrays: Illumina EPIC v2 has ~935,000 probes. 5hmC needs oxidative bisulfite or TAB-seq to separate it from 5mC with short reads.

---

## Methylation on single molecules: imprinting at *H19*

<div class="cols wide-right" markdown="1">
<div class="small" markdown="1">

Each row is one PacBio read; marks show **methylated CpGs** on that molecule.

Reads are grouped by **haplotype** (Day 1): which parental copy each came from.

At the *H19/IGF2* control region, **one parental copy is methylated and the other is not**. That is **imprinting**: the gene's activity depends on which parent it came from.

Short reads plus bisulfite could measure "about 50% methylated" here. Only single long molecules show it is **all of one copy and none of the other**.
</div>
<div class="gw-embed" data-views="mods"></div>
</div>

Note:
Measured from these reads (normal tissue, chr11:1,997,500–2,003,500): haplotype 1 ~70% of CpG calls methylated, haplotype 2 ~25–30%; outside the control region both ~60%. Tumour shows the same pattern here.
Normally the paternal H19 control region is methylated (we can't tell which haplotype is paternal without the parents). Loss or gain of methylation here causes Beckwith–Wiedemann and Silver–Russell syndromes.

---

## What to sequence: choosing an assay

<div class="cols four" markdown="1">
<div class="card teal" markdown="1">
### Panel
Tens to hundreds of genes, read **very deeply**. Cheap, quick to interpret. Only finds what you looked for.
</div>
<div class="card gold" markdown="1">
### Exome (WES)
The ~1–2% of the genome that codes for protein (**~35–60 Mb**), pulled out with capture probes. Misses non-coding variants and many SVs.
</div>
<div class="card coral" markdown="1">
### Genome (WGS)
Everything, with **more even coverage** than an exome. SVs and non-coding variants. More data to store and interpret.
</div>
<div class="card plum" markdown="1">
### RNA-seq
What is **expressed** and how it is **spliced**. Confirms splice variants, finds gene fusions. The tissue matters.
</div>
</div>

<div class="why" markdown="1">
All four usually start from **bulk** tissue: millions of cells averaged (Day 1: every assay is a slice). The rest of this session covers assays that change **what is sampled**: single cells, tissue sections, and DNA floating in blood.
</div>

---

## Depth and coverage

<div class="cols" markdown="1">
<div markdown="1">

**Mean depth = (number of reads × read length) ÷ target size**

30× human genome with 2 × 150 bp:
<div class="seq">30 × 3.1×10⁹ bp ÷ 300 bp per pair ≈ 310 million read pairs</div>

- **Depth**: how many reads cover a base
- **Breadth**: the share of the target covered at least X times
</div>
<div class="small" markdown="1">

| Assay | Typical depth | Why |
|---|---|---|
| Germline genome | 30× | both alleles sampled ~15 times each |
| Exome | ~100× | capture is uneven: most exons must clear 20× |
| Tumour panel | 500× and more | impure samples, subclones (Day 1) |
| Cell-free tumour DNA | 10,000× and more | tumour fragments below 1% |

</div>
</div>

<div class="why" markdown="1">
Depth follows from the **lowest allele fraction you need to detect**: 50% for an inherited heterozygote, a few percent in a tumour, 0.01% in plasma.
</div>

Note:
The statistics of sampling a heterozygote at different depths is an interactive slide on Day 4, with variant calling.

---

## Single cells: scRNA-seq and snRNA-seq

<div class="cols" markdown="1">
<div markdown="1">

- Bulk RNA-seq gives one averaged profile per tissue. Single-cell methods give **one expression profile per cell**
- **Droplet** methods put each cell in an oil droplet with a barcoded bead. Every captured RNA gets a **cell barcode** (which cell) and a **UMI**, a random tag that lets PCR copies of one molecule be counted once
- All droplets are pooled and sequenced on Illumina: read 1 holds the barcode and UMI, read 2 the transcript
- Result: a **cells × genes table of counts**, thousands of cells at a time
</div>
<div class="small" markdown="1">

| | Whole cells (scRNA-seq) | Nuclei (snRNA-seq) |
|---|---|---|
| Starts from | fresh tissue, gently dissociated | **frozen** or tough tissue |
| Suits | blood, immune cells | brain, muscle, fat; biobanks |
| Captures | cytoplasmic mRNA | nuclear RNA: many **intronic** reads |
| Watch for | stress from dissociation; fragile or large cells lost | fewer molecules per nucleus |

<div class="why" markdown="1">
Each cell yields only a few thousand molecules, so most genes read **zero** in most cells. The analysis (clustering, cell types) is in MET998.
</div>
</div>
</div>

Note:
10x Genomics Chromium is the common droplet platform; plate-based methods (Smart-seq) give full-length transcripts for fewer cells; combinatorial indexing scales to millions. Neurons are too large and too entangled to dissociate intact, which is why brain atlases use nuclei. Doublets (two cells in one droplet) and ambient RNA are the standard artefacts. The same barcoding idea underlies single-cell ATAC and multiome kits.

---

## Spatial transcriptomics: keeping the map

<div class="cols" markdown="1">
<div class="card teal" markdown="1">
### Capture and sequence

- A tissue section sits on a slide coated with capture probes; each position carries a known **spatial barcode**
- RNA is captured, sequenced on Illumina, and each read is placed back by its barcode
- **Whole transcriptome**
- Resolution: 55 µm spots (several cells each), now down to ~2 µm bins

<span class="small">Visium, Visium HD, Stereo-seq</span>
</div>
<div class="card plum" markdown="1">
### Image in place

- Fluorescent probes bind RNA **inside the tissue**; many rounds of imaging spell out a barcode for each gene
- A microscope, not a sequencer
- **Single molecules, subcellular** resolution
- A chosen panel of hundreds to a few thousand genes

<span class="small">MERFISH, Xenium, CosMx</span>
</div>
</div>

<div class="why" markdown="1">
Single-cell methods lose the tissue's layout; spatial methods keep it. Day 1's functional tissue units are ~100 µm across: one or two 55 µm spots, or thousands of 2 µm bins. The data are counts **plus coordinates plus an image**.
</div>

Note:
The trade-off is resolution × number of genes × area × cost. Sequencing-based spots are often deconvolved into cell-type mixtures using a matched single-cell reference. Analysis belongs to MET998; the point here is what the assay samples and what files it produces (FASTQ plus an image and a barcode-to-position table).

---

## Liquid biopsy: tumour DNA in blood

<div class="cols" markdown="1">
<div markdown="1">

- Dying cells release DNA into plasma: **cell-free DNA (cfDNA)**, in ~167 bp fragments, cleared within about an hour
- Most comes from blood cells. In a cancer patient, some comes from the tumour: **circulating tumour DNA (ctDNA)**
- The tumour's share ranges from over 10% in advanced disease to **below 0.01%** after surgery
</div>
<div markdown="1">
<div class="card coral small" markdown="1">
### What it is used for

- **Choosing a drug** when a tissue biopsy is not possible (e.g. *EGFR* in lung cancer)
- **Monitoring**: is the treatment working, is resistance emerging?
- **Minimal residual disease (MRD)**: is any cancer left after surgery?
- **Early detection** in people without symptoms: in trials
</div>
</div>
</div>

<div class="stats">
<div class="stat"><b>10 mL</b><span>of blood gives ~4 mL of plasma</span></div>
<div class="stat coral"><b>~20–40 ng</b><span>of cfDNA in that plasma</span></div>
<div class="stat plum"><b>~6,000–12,000</b><span>copies of each position in the genome. That is the whole sample</span></div>
</div>

Note:
One haploid genome weighs ~3.3 pg, so 1 ng ≈ 300 copies. Healthy plasma holds roughly 5–10 ng cfDNA per mL; cancer patients often more. The same principle, at a ~10% fetal fraction, is non-invasive prenatal testing (Day 1).

---

## MRD: one mutant molecule in ten thousand

<div class="cols three" markdown="1">
<div class="card teal small" markdown="1">
### 1 · Suppress errors
A sequencer's error rate (~0.1%) is **louder than the signal**.

Tag each original molecule with a **UMI** before PCR and build a consensus from its copies. **Duplex** methods also require both strands to agree.
</div>
<div class="card coral small" markdown="1">
### 2 · Track many mutations
**Tumour-informed**: sequence the tumour first (exome or genome), then follow tens to thousands of *its* mutations in plasma.

Any one site may have no mutant molecule in the tube; many sites together rarely all miss.
</div>
<div class="card plum small" markdown="1">
### 3 · Or use no tumour at all
**Tumour-agnostic**: a fixed gene panel, plus **methylation** and fragment-size patterns.

Faster, no tissue needed, usually less sensitive.
</div>
</div>

<div class="cols" markdown="1">
<div class="q small" markdown="1">
ctDNA is 0.01% of 10,000 genome copies. How many mutant molecules do you expect at one site? And the chance of none?
<span class="fragment"><br>→ one on average; ~37% chance of zero. Across 16 tracked sites, the chance that all are missing is about 1 in 10 million.</span>
</div>
<div class="why small" markdown="1">
**Clonal haematopoiesis** (Day 2) puts mutations from blood-cell clones into cfDNA. Sequencing the white cells from the same tube tells them apart from tumour.
</div>
</div>

Note:
Poisson: P(0) = e^−1 ≈ 0.37 for a mean of 1; for 16 independent sites e^−16 ≈ 1e−7. Real assays need two or more sites positive to call MRD. Tumour-informed panels: 16–50 variants (bespoke PCR panels) up to thousands (whole-genome tumour-informed methods). Duplex consensus reaches error rates around 1 in 10 million bases.

---

## Checkpoint

<div class="tasks" markdown="1">
<div class="task fragment" markdown="1">Why does base quality fall towards the end of an Illumina read? <span class="fragment">→ the ~1,000 copies in a cluster drift out of step, blurring the signal</span></div>
<div class="task fragment" markdown="1">A 3 kb inversion with flat coverage. Which data would show it most directly? <span class="fragment">→ long reads that contain the inverted segment; short reads only through odd pairs at the breakpoints</span></div>
<div class="task fragment" markdown="1">You have frozen brain tissue from a biobank and want expression per cell type. Which assay? <span class="fragment">→ single-nucleus RNA-seq: intact cells cannot be recovered from frozen brain</span></div>
<div class="task fragment" markdown="1">Why can't MRD be solved by sequencing one hotspot ever more deeply? <span class="fragment">→ the tube may hold no mutant molecule at that site, and errors swamp it: track many sites, with error suppression</span></div>
</div>

---

<!-- .slide: class="divider practical" data-background-color="#c4553a" -->
<div class="kicker">Session 2 · Practical · 30 min</div>

## Design a sequencing strategy

You are the genomics core. Six requests have arrived. Choose, justify, cost.

---

## The requests <span class="timer" data-min="18"></span>

<div class="cols three" markdown="1">
<div class="card teal" markdown="1">
### 1 · Rare disease
A child with developmental delay and seizures; parents unaffected. Previous gene panel negative.
</div>
<div class="card coral" markdown="1">
### 2 · Tumour
Lung adenocarcinoma biopsy: small, formalin-fixed, little DNA. Oncologist needs treatable variants in **10 days**.
</div>
<div class="card plum" markdown="1">
### 3 · Repeat disorder
Adult with suspected hereditary ataxia; family history; a repeat expansion is suspected but the gene is unknown.
</div>
<div class="card gold" markdown="1">
### 4 · Intensive care
Critically ill newborn. Result needed in **under 3 days** to guide treatment.
</div>
<div class="card teal" markdown="1">
### 5 · After surgery
Bowel cancer removed three weeks ago; tumour tissue is stored. Is any cancer left, and will it come back?
</div>
<div class="card coral" markdown="1">
### 6 · Brain bank
Frozen cortex from donors with and without Alzheimer's. Which cell types change, and where in the tissue?
</div>
</div>

<p class="small">For your request: <strong>assay</strong> · <strong>platform</strong> · <strong>depth / read length</strong> · <strong>samples</strong> (trio? tumour plus normal?) · <strong>relative cost</strong> (£ → ££££) · <strong>what it will miss</strong> · <strong>one question for the requester</strong>.</p>

Note:
Suggested answers (there are several defensible ones):

1. Trio exome or, better, trio genome (new mutations absent from both parents, copy-number changes, non-coding variants); the NHS uses genome sequencing for this indication.
2. Targeted DNA + RNA panel (fusions) on Illumina, deep; tumour plus normal, or tumour-only with a germline filter; formalin damage causes C>T artefacts; fast turnaround favours panels.
3. Long-read genome (PacBio HiFi or Nanopore) to size expansions and find the gene; or Nanopore adaptive sampling over known ataxia loci. Methylation comes free.
4. Rapid trio genome (Illumina rapid run or Nanopore); the bottleneck is analysis and interpretation, not sequencing.
5. Tumour-informed ctDNA MRD: exome or genome of the stored tumour plus a blood normal, then a personalised panel on plasma at very high depth with UMIs, repeated every few months. White cells sequenced to exclude clonal haematopoiesis. Tumour-agnostic panel if tissue were unavailable.
6. Single-nucleus RNA-seq (frozen brain; cells cannot be dissociated) for cell types, plus spatial transcriptomics on sections for location. Bulk RNA-seq would confound cell composition with expression.

---

## Debrief: two minutes per group <span class="timer" data-min="12"></span>

<div class="cols" markdown="1">
<div markdown="1">

- What did you choose, and **why not** the alternatives?
- Where did **sample type** (fixed, frozen, plasma) change your plan?
- Where did **time** beat cost?
- What would you need to **validate** a finding? (Sanger? orthogonal platform?)
</div>
<div class="why" markdown="1">
There's rarely one right answer. Real decisions balance **question, sample, time, money, and what's already been done**, and that is what your coursework design section should show.
</div>
</div>

---

## Day 3 recap

<div class="cols" markdown="1">
<div markdown="1">

- **Allele frequency** is the strongest filter, with the right ancestry group and a disease-specific threshold
- Interpretation is **structured evidence** (ACMG/AMP)
- **Short reads**: cheap, accurate, the default for small variants
- **Long reads** span SVs and repeats, phase haplotypes, read methylation
- Assays differ in **what they sample**: bulk, single cells, sections, cfDNA
- **Depth** follows from the lowest allele fraction you must detect
</div>
<div markdown="1">
<div class="card plum" markdown="1">
### Before Day 4

- Open the <a href="samtools.html" target="_blank">samtools sandbox</a> once, so your browser has it ready
- Optional: Richards et al. (2015) *Genet Med* 17:405 (ACMG/AMP); Logsdon et al. (2020) *Nat Rev Genet* 21:597 (long reads)
</div>
</div>
</div>
