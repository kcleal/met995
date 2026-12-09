+++
title: From variant to diagnosis
footer: MET995 Next Generation Sequencing I · From variant to diagnosis
+++

<!-- .slide: class="title" -->
<div class="kicker">MET995 · Session</div>

# From variant to diagnosis

<p class="sub">Turning a list of variants into a structured, defensible judgement: allele frequency, population and clinical databases, ACMG/AMP classification.</p>

<div class="chips"><span class="chip">allele frequency</span><span class="chip">gnomAD</span><span class="chip">ClinVar</span><span class="chip">ACMG/AMP</span><span class="chip">penetrance</span></div>

Note:
This session was Session 1 of Day 3 until December 2026 and now stands alone: one hour of teaching and a 30-minute group practical. It assumes Day 2 (variant classes, consequences, VEP).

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

<span class="small">→ the **HG008** tumour and matched normal used in Days 3 and 4.</span>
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
<div class="kicker">Practical · 30 min</div>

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
<div class="why" markdown="1">
There is rarely one right answer. What is marked, here and in a clinical report, is the **evidence** you give for the ranking.
</div>
</div>

---

## Recap

<div class="cols" markdown="1">
<div markdown="1">

- **Allele frequency** is the strongest filter, with the right ancestry group and a disease-specific threshold
- **Common does not mean harmless**: carriers, selection, founders
- No single line of evidence decides: population, computational, family, functional and clinical data are combined
- **ACMG/AMP** turns that evidence into five classes, and classifications change
- **Penetrance** is why a pathogenic variant can sit in a healthy person
</div>
<div markdown="1">
<div class="card plum" markdown="1">
### Reading

- Richards et al. (2015) *Genet Med* 17:405 (ACMG/AMP)
- Manrai et al. (2016) *NEJM* 375:655 (ancestry and misclassification)
- Chen et al. (2024) *Nature* 625:92 (gnomAD v4)
</div>
</div>
</div>
