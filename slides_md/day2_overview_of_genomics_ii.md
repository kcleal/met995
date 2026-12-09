+++
title: Overview of Genomics II
footer: MET995 Next Generation Sequencing I · Day 2 · Overview of Genomics II
+++

<!-- .slide: class="title" -->
<div class="cols wide-left middle" markdown="1">
<div markdown="1">
<div class="kicker">MET995 · Day 2 of 4</div>

# Overview of Genomics II

<p class="sub">Reference genomes, coordinates and genetic variation: the map, the grid references, and what changes between people.</p>

<div class="chips"><span class="chip">GRCh37 / GRCh38 / T2T</span><span class="chip">BED · GTF · VCF</span><span class="chip">HGVS</span><span class="chip">Ensembl VEP</span><span class="chip">IGV</span></div>
</div>
<figure class="struct"><img src="img/structures/dna_variant.png" alt="Atomic model of DNA with one base pair highlighted"></figure>
</div>

---

## Day 1 in pictures

<div class="cols three middle" markdown="1">
<div class="svgfile" data-file="figures/cell_eukaryote.svg" data-style="max-height:215px"></div>
<figure class="struct"><img src="img/structures/chromatin_fibre_6hkt.png" alt="A chromatin fibre: DNA wound round nucleosomes" style="max-height:190px"><figcaption>DNA is packaged: nucleosomes, chromatin</figcaption></figure>
<figure><img src="img/photo/karyotype.png" alt="A human karyotype" style="max-height:190px"></figure>
</div>

<div class="svgfile" data-file="figures/gene_overview.svg" data-style="max-height:215px"></div>

Note:
A reminder of Day 1, in place of questions: what a cell and a sample are; how DNA is packaged; the 23 pairs of chromosomes; and a gene, from promoter and exons to a spliced transcript and a protein.

---

## Today

<div class="cols" markdown="1">
<div class="card teal" markdown="1">
### Session 1
**Reference genomes, annotation and coordinates**

- 60 min: builds, versions, naming · 0-based vs 1-based · annotation sources, MANE, file formats
- 30 min practical: *Coordinates escape room*
</div>
<div class="card coral" markdown="1">
### Session 2
**Genetic variation**

- 60 min: where mutations come from · variant classes · coding &amp; non-coding consequences · HGVS &amp; inheritance
- 30 min practical: *Variant consequence lab* (VEP + real trio reads in IGV)
</div>
</div>

<p class="small muted">By the end of today you should be able to: convert between 0-based and 1-based coordinates · lift over between builds · read HGVS notation · predict variant consequences with VEP · read SNPs and deletions in IGV.</p>

---

<!-- .slide: class="divider" data-background-color="#1f6468" -->
<div class="kicker">Session 1 · Lecture</div>

## Reference genomes, annotation and coordinates

Everyone has to agree on the map before we can compare notes.

---

## What *is* a reference genome?

<div class="cols wide-left" markdown="1">
<div markdown="1">

- A **single, agreed sequence** per chromosome that acts as a **coordinate system**
- **Not** a "normal" or "healthy" genome, and not any one real person
- GRCh38 is a mosaic of several donors, but **~70% comes from one man**, library "RP11"
- Being a real genome, it carries some **rare and even disease-associated alleles**

<div class="why" markdown="1">
Variant callers report differences **from the reference**. A "variant" call can simply mean the *reference* has the rare allele and your sample has the common one.
</div>
</div>
<div markdown="1">
<div class="card teal" markdown="1">
### It is one haplotype per chromosome

You have two copies of each chromosome (Day 1); the reference shows **one sequence**. Where people differ, it had to pick an allele, and not always the common one.
</div>
</div>
</div>

---

## One genome, several builds

<div class="small" markdown="1">

| Build | Aliases | Year | Notes |
|---|---|---|---|
| **GRCh37** | hg19, b37 | 2009 | Still in many clinical labs, older datasets and GWAS summary stats |
| **GRCh38** | hg38 | 2013 (patched) | Current standard. Adds alt haplotypes and fixes errors |
| **T2T-CHM13** | hs1 | 2022 | **First gapless** genome (from a homozygous hydatidiform mole): +~200 Mb, all centromeres and acrocentric p-arms |
| **Human pangenome** | HPRC | 2023→ | A *graph* of many genomes (47 in release 1; 232 in release 2), not one line |

</div>

<div class="why" markdown="1">
Your alignment, your annotation, your known-sites VCFs and your population database must **all use the same build**. Mixing them is one of the commonest silent errors in genomics.
</div>

Note:
T2T-CHM13 (Nurk et al. 2022 Science) used a complete hydatidiform mole cell line whose two chromosome sets are identical (effectively haploid), removing the hardest assembly step: telling maternal and paternal copies apart inside repeats. HPRC release 1 (Liao et al. 2023 Nature) added ~119 Mb of euchromatic polymorphic sequence and ~1,100 gene duplications relative to GRCh38; release 2 (2025) expanded to 232 diverse individuals.

---

## The same variant, two addresses

<div class="cols" markdown="1">
<div markdown="1">

The sickle-cell variant **rs334**:

| Build | Position |
|---|---|
| GRCh37 / hg19 | chr11:**5,248,232** |
| GRCh38 / hg38 | chr11:**5,227,002** |

Same base, same person, 21,230 bp apart on paper.

**Liftover** tools convert coordinates between builds: UCSC liftOver, Ensembl Assembly Converter, CrossMap, Picard LiftoverVcf. Some positions fail to lift.
</div>
<div markdown="1">
<div class="card coral" markdown="1">
### Naming chaos

- `chr1` (UCSC) vs `1` (Ensembl / NCBI / b37)
- `chrM` vs `MT`
- Extra contigs: `chrUn_…`, `…_random`, `…_alt`, `chrEBV`, decoys `hs38d1`
- Many "**analysis sets**" exist: no-alt, with decoys, with masked PARs…

A BAM with `chr1` and a VCF with `1` won't talk to each other.
</div>
</div>
</div>

---

## Coordinates: the off-by-one problem

<div class="svgfile" data-file="figures/coordinates_off_by_one.svg"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- **1-based, closed**: count the bases; start and end both included
- **0-based, half-open**: count the *gaps between* bases; start included, end excluded
- Length in BED = `end − start`, neatly
</div>
<div class="fact small" markdown="1">
Off-by-one errors between BED and VCF are among the most common bugs in bioinformatics. Python is 0-based; R is 1-based. Write the convention in your code comments.
</div>
</div>

---

## Annotation: putting labels on the map

<div class="cols" markdown="1">
<div markdown="1">

- **Annotation** = which coordinates are genes, exons, transcripts, regulatory elements…
- Two main human gene sets:
  - **GENCODE / Ensembl** (ENSG, ENST)
  - **RefSeq** (NM_, NR_, XM_) from NCBI
- They mostly agree, but not exactly: different transcript counts and UTR ends
- **MANE Select**: one matched, identical transcript per protein-coding gene, agreed by both. Use it for clinical reporting.
</div>
<div markdown="1">
<div class="stats">
<div class="stat"><b>~20,000</b><span>protein-coding genes (GENCODE)</span></div>
<div class="stat plum"><b>~19,000+</b><span>long non-coding RNA genes</span></div>
<div class="stat coral"><b>250,000+</b><span>annotated transcripts</span></div>
</div>
<p class="tiny">Approximate; numbers shift with each GENCODE release.</p>
<div class="why small" markdown="1">
Annotation **versions change** results: VEP with GENCODE v38 and with v46 can give different consequences for the same VCF. Record the version.
</div>
</div>
</div>

---

## File formats you'll see all module

<div class="cols" markdown="1">
<div markdown="1">

**FASTA**: sequence
```text
>chr11
NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN
...CACCATGGTGCATCTGACTCCTGAGG...
```

**BED**: intervals (0-based). Exome *target* files are BED!
```text
chr11  5225463  5225726  HBB_exon3  0  -
```
</div>
<div markdown="1">

**GTF / GFF3**: gene models (1-based)
```text
chr11 HAVANA exon 5225464 5225726 . - . gene_name "HBB"; transcript_id "ENST00000335295"; exon_number 3;
```

**VCF**: variants (1-based). Day 4 in detail
```text
#CHROM POS     ID    REF ALT QUAL FILTER INFO  FORMAT SAMPLE
chr11  5227002 rs334 T   A   .    PASS   .     GT     0/1
```
</div>
</div>

<p class="tiny">Coordinates illustrative: check the exact exon boundaries in the practical.</p>

Note:
Compare the BED start 5225463 with the GTF start 5225464 for the same exon: that is the off-by-one in real files. (The coordinates illustrate HBB exon 3; you can check the exact values in the practical.)

---

## The genomics toolbox

<div class="small" markdown="1">

| I want to… | Go to |
|---|---|
| See a region with lots of evidence tracks | **UCSC Genome Browser**, **Ensembl** |
| Get gene/transcript details, orthologues | **Ensembl**, **NCBI Gene** |
| Look up a variant ID | **dbSNP**, **Ensembl** |
| Predict a variant's consequence | **Ensembl VEP** (web or command line) |
| See how common a variant is in the population | **gnomAD** |
| See clinical classifications | **ClinVar** |
| Find gene–disease links | **OMIM**, **PanelApp** (Genomics England) |
| Look at my own reads | **IGV** (desktop or igv.js) |
| Protein function, domains | **UniProt**, **InterPro**, AlphaFold DB |

</div>

---

## Checkpoint

<div class="tasks" markdown="1">
<div class="task fragment" markdown="1">A BED line says `chr7 100 101`. Which 1-based base is that? <span class="fragment">→ base **101**</span></div>
<div class="task fragment" markdown="1">You aligned to GRCh38 but annotate with a GRCh37 GTF. What goes wrong? <span class="fragment">→ coordinates don't match: wrong genes, wrong exons, silently</span></div>
<div class="task fragment" markdown="1">Why did T2T need a hydatidiform mole? <span class="fragment">→ a homozygous genome has no second haplotype to tell apart</span></div>
</div>

---

<!-- .slide: class="divider practical" data-background-color="#c4553a" -->
<div class="kicker">Session 1 · Practical · 30 min</div>

## Coordinates escape room

Four locks. Each answer is a number; together they open the next session.

---

## Coordinates escape room <span class="timer" data-min="25"></span>

<div class="cols wide-left" markdown="1">
<div class="tasks" markdown="1">
<div class="task" markdown="1">**Lock 1 · Two builds.** Find **rs334** in UCSC on **hg19** and **hg38**. Record both positions. What is the difference?</div>
<div class="task" markdown="1">**Lock 2 · Liftover.** Paste `chr11:5248232-5248232` into **UCSC liftOver** (hg19 → hg38). Does it agree with Lock 1?</div>
<div class="task" markdown="1">**Lock 3 · Off-by-one.** Use the **Table Browser** to export the *HBB* MANE exons as **BED**. Compare a BED exon start with the browser display (watch the strand: on `−`, the first BED line is exon 3!). What is the difference?</div>
<div class="task" markdown="1">**Lock 4 · Get DNA.** Retrieve the hg38 sequence of *HBB* exon 1 (*View → DNA*). Find the ATG. Remember the strand!</div>
<div class="task" markdown="1">**Bonus · The missing 8%.** Open the same region of **chr21 p-arm** in **hg38** and in **T2T-CHM13 (hs1)**. What's there in one but not the other?</div>
</div>
<div markdown="1">
<a class="btn" href="https://genome.ucsc.edu/cgi-bin/hgTracks?db=hg38&position=rs334" target="_blank">UCSC hg38</a>
<a class="btn" href="https://genome.ucsc.edu/cgi-bin/hgTracks?db=hg19&position=rs334" target="_blank">UCSC hg19</a>
<a class="btn ghost" href="https://genome.ucsc.edu/cgi-bin/hgLiftOver" target="_blank">liftOver</a>
<a class="btn ghost" href="https://genome.ucsc.edu/cgi-bin/hgTables" target="_blank">Table Browser</a>
<a class="btn ghost" href="https://genome.ucsc.edu/cgi-bin/hgTracks?db=hs1&position=chr21:1-12000000" target="_blank">T2T chr21</a>

<div class="card gold" markdown="1">
### Answers
Write them on the board as you go:

1. ______ / ______
2. ______
3. difference = ___
4. first codon = ___
</div>
</div>
</div>

Note:
Answers (try the locks first). Lock 1 hg19 chr11:5,248,232, hg38 chr11:5,227,002 (difference 21,230). Lock 2: liftOver returns chr11:5227002 (BED-style output may show 5227001–5227002: a second off-by-one). Lock 3: BED start is one less than the browser's 1-based start. Lock 4: the browser shows CAT on the + strand; reverse complement → ATG. Bonus: hg38 chr21 p-arm is mostly gaps (N); T2T has rDNA arrays and satellites there.

---

<!-- .slide: class="divider" data-background-color="#264653" -->
<div class="kicker">Break · 15 min</div>

## Coffee break

After the break, Session 2: *Genetic variation*.

---

<!-- .slide: class="divider" data-background-color="#1f6468" -->
<div class="kicker">Session 2 · Lecture</div>

## Genetic variation

What changes between genomes, how we describe it, and what it does.

---

## Where do variants come from?

<div class="cols" markdown="1">
<div markdown="1">

- **Replication errors**: polymerases are very accurate, and proofreading plus mismatch repair make them more so, but ~6.2 billion bases are copied each division
- **DNA damage**: UV, chemicals, spontaneous deamination
- **Repair failures** leave **mutational signatures** (e.g. UV → C>T at dipyrimidines; smoking → C>A)
- **Recombination errors** and transposon insertions
</div>
<div markdown="1">
<div class="stats">
<div class="stat"><b>~60–70</b><span>brand-new (<em>de novo</em>) SNVs in your genome that neither parent has</span></div>
<div class="stat coral"><b>~80%</b><span>of de novo mutations arise in the father's germline</span></div>
<div class="stat plum"><b>+1–2</b><span>extra de novo mutations per additional year of father's age at conception</span></div>
</div>
<p class="tiny">Kong et al. 2012 Nature; Jónsson et al. 2017 Nature.</p>
</div>
</div>

Note:
Why the paternal bias? Male germ cells divide continuously from puberty (~23 divisions/year, reaching hundreds of divisions by age 40), whereas oocytes complete their divisions before birth. Mutational signatures are catalogued in COSMIC (e.g. SBS7 for UV, SBS4 for tobacco smoke, SBS1 for clock-like CpG deamination).

---

## Double-strand breaks: two ways to mend them

<div class="cols wide-left" markdown="1">
<div markdown="1">
<div class="svgfile" data-file="figures/dsb_repair_nhej_hr.svg"></div>
</div>
<div markdown="1">
<figure class="struct" data-pdb="1JEY"><img src="img/structures/ku_1jey.png" alt="Ku heterodimer bound to DNA" style="max-height:215px"><figcaption><b>Ku70/80</b>: a ring that threads onto a broken DNA end (orange) within seconds. PDB 1JEY</figcaption></figure>
<div class="why small" markdown="1">
**CRISPR** editing works by cutting both strands and letting these pathways repair the break: end joining gives knock-out indels, HR copies in a template you supply.
</div>
</div>
</div>

<div class="small" markdown="1">

Cells without **BRCA1** or **BRCA2** cannot do HR. They fall back on the error-prone routes, so their genomes fill with deletions and rearrangements.

</div>

Note:
NHEJ: Ku70/80, DNA-PKcs, Artemis, XRCC4–LIG4; works throughout the cell cycle and is the main route in G1. The same machinery joins V(D)J segments in lymphocytes, so NHEJ defects cause severe combined immunodeficiency. HR: MRN and CtIP resect the ends, BRCA1 promotes resection, PALB2 and BRCA2 load RAD51 onto the single strand, RAD51 finds and invades the sister chromatid. It needs a sister, so only S and G2. Microhomology-mediated end joining (Pol θ, *POLQ*) is the back-up; its deletions flanked by a few matching bases are the hallmark of HR-deficient tumours. The structural-variant classes on Days 2–4 are mostly mis-repaired double-strand breaks.
Image: PDB 1JEY (Walker, Corpina & Goldberg 2001, Nature), rendered in PyMOL.

---

## CpG: a mutation hotspot written into the genome

<div class="cols" markdown="1">
<div markdown="1">

- In mammals, C in a **CpG** dinucleotide is usually **methylated** (5-methylcytosine)
- 5mC can spontaneously **deaminate → T**, which looks like a normal base, so repair often misses it
- Result: **C>T at CpG** happens **~10–15× more often** than other SNVs
</div>
<div markdown="1">
<div class="why small" markdown="1">
Methylated CpGs matter twice in this course: as a mutation hotspot here, and as a signal we can sequence directly (Day 3).
</div>
</div>
</div>

---

## Germline, somatic and in-between

<div class="cols three" markdown="1">
<div class="card teal" markdown="1">
### Germline
In the egg or sperm (or very early embryo) → in **every cell**, and **heritable**.

Rare disease diagnostics, carrier testing
</div>
<div class="card gold" markdown="1">
### Mosaic
Arises during development → in **some** cells. Allele fraction **below 50%**.

Can look like a "low-quality" het
</div>
<div class="card coral" markdown="1">
### Somatic
Arises in a tissue during life → **not inherited**.

Cancer; ageing tissues
</div>
</div>

<div class="fact" markdown="1">
Your blood is slowly becoming a mosaic. **Clonal haematopoiesis**, where blood stem-cell clones carry mutations (often in *DNMT3A*, *TET2*) and expand, is found in **over 10% of people over 70**. It raises the risk of blood cancer and heart disease, and can masquerade as a germline variant in a blood-derived exome.
</div>

Note:
Clonal haematopoiesis of indeterminate potential (CHIP): Jaiswal et al. 2014 (NEJM); Genovese et al. 2014 (NEJM). In cancer sequencing, using blood as the "matched normal" can miss or misclassify CHIP variants (especially in *TP53*, *DNMT3A*, *TET2*, *ASXL1*) as germline or tumour-derived.

---

## Variant classes: from one base to whole chromosomes

<div class="svgfile" data-file="figures/variant_classes.svg"></div>

<div class="small" markdown="1">
How short and long reads are made is Day 3. Also: **MNVs** (adjacent SNVs on the same haplotype), **repeat expansions** (e.g. *HTT* CAG ≥36 in Huntington disease), **mobile element insertions** (new *Alu* / L1 copies).
</div>

---

## One person's genome, by the numbers

<div class="stats">
<div class="stat"><b>4–5 million</b><span>sites differ from the reference (SNVs + indels)</span></div>
<div class="stat"><b>~20–30,000</b><span>of those are in coding exons, i.e. what an exome sees</span></div>
<div class="stat gold"><b>~100</b><span>predicted loss-of-function variants, ~20 of them homozygous, in healthy people</span></div>
<div class="stat coral"><b>~1–2</b><span>de novo coding variants</span></div>
<div class="stat plum"><b>99.9%</b><span>identical to any other human at the single-base level</span></div>
</div>

<div class="why" markdown="1">
In a rare-disease exome (the protein-coding ~1–2% of the genome), the job is to find the **1–2 causal variants among ~25,000**. The evidence used to do that has its own session, *From variant to diagnosis*.
</div>

<p class="tiny">1000 Genomes Project Consortium 2015; MacArthur et al. 2012 Science.</p>

---

## Coding consequences

<div class="cols wide-left" markdown="1">
<div class="small" markdown="1">

| Type | DNA (codon) | Protein | Usual impact |
|---|---|---|---|
| **Synonymous** | CAT → CAC | His → His | Usually none |
| **Missense** | GAG → GTG | Glu → Val | Depends where |
| **Nonsense / stop-gained** | CGA → TGA | Arg → Stop | Often loss of function |
| **Frameshift** | 1–2 bp indel | Garbled → stop | Often loss of function |
| **In-frame indel** | 3 bp del | One aa removed | Variable |
| **Start-lost / stop-lost** | ATG → ATA | No start / extended | Often damaging |
| **Splice donor / acceptor** | GT → AT | Exon skipped? | Often loss of function |

</div>
<div markdown="1">
<div class="card coral" markdown="1">
### Nonsense-mediated decay
A premature stop more than ~50–55 nt before the **last exon–exon junction** → the mRNA is usually destroyed.

A stop in the **last exon** often *escapes* NMD → truncated protein, which can even be toxic.
</div>
<div class="why small" markdown="1">
VEP groups these into **HIGH / MODERATE / LOW / MODIFIER** impact. You'll filter on them in the variant-calling block.
</div>
</div>
</div>

---

## The most famous missense variant

<div class="cols wide-left middle" markdown="1">
<div markdown="1">

**Sickle cell disease**: *HBB* c.20A>T, p.Glu7Val

- One base: **GAG → GTG**, glutamate → valine
- Haemoglobin polymerises when deoxygenated → sickle-shaped red cells
- Homozygous → sickle cell disease. Heterozygous → **sickle cell trait**: mostly healthy, *and* protected against severe malaria

<div class="fact" markdown="1">
Older papers call it **Glu6Val**. Protein numbering used to skip the initial methionine, which is removed from mature β-globin. Modern **HGVS** counts the Met, hence **Glu7Val**. Same variant, two names: check which convention a paper uses.
</div>
</div>
<figure class="struct"><img src="img/photo/sickle_blood_film.jpg" alt="Blood film from a person with sickle cell disease" style="max-height:330px;border-radius:6px"><figcaption>Blood film in sickle cell disease: long, curved <b>sickle cells</b> among normal round red cells. Graham Beards, CC BY-SA 3.0</figcaption></figure>
</div>

---

## Non-coding variants: action at a distance

<div class="cols" markdown="1">
<div markdown="1">

- **Promoter / enhancer**: change *how much* or *where* a gene is expressed
- **Splice region / deep intronic**: create or destroy splice sites
- **UTR**: alter mRNA stability or translation
- **Enhancers can be far away**: hundreds of kb, even inside *other* genes

**Lactase persistence**: the classic European variant (−13910C>T, rs4988235) sits in an intron of ***MCM6***, ~14 kb upstream of ***LCT***, and keeps lactase switched on in adults.
</div>
<div markdown="1">
<div class="why small" markdown="1">
An **exome** misses almost all of these. This is one reason why **genome** sequencing finds diagnoses that exomes miss.
</div>
</div>
</div>

---

## Naming variants: HGVS

<div class="cols wide-left" markdown="1">
<div markdown="1">

| Prefix | Reference type | Example |
|---|---|---|
| `g.` | genomic | NC_000011.10:**g.5227002T>A** |
| `c.` | coding DNA (from A of ATG = c.1) | NM_000518.5:**c.20A>T** |
| `p.` | protein | NP_000509.1:**p.(Glu7Val)** |
| `n.` | non-coding RNA | NR_002196.2:**n.102G>A** (*H19*) |

Introns: `c.315+1G>A` (1 base into intron after c.315), `c.316-2A>G`

Deletions / insertions: `c.1521_1523del` → **p.(Phe508del)** (CFTR)
</div>
<div markdown="1">
<div class="card teal" markdown="1">
### Notice

- The **g.** change is **T>A** but the **c.** change is **A>T**. *HBB* is on the minus strand!
- **p.** in brackets = *predicted*, not measured
- The transcript **version** (.5) is part of the name
</div>
<div class="small muted" markdown="1">
**rsIDs** (rs334) are dbSNP identifiers for a *position + alleles*. Handy for search, but not a full description of a change.
</div>
</div>
</div>

Note:
HGVS (Human Genome Variation Society) nomenclature is maintained at hgvs-nomenclature.org. In indels inside a repeat, HGVS uses the **3′-rule** (shift right along the transcript), whereas VCF left-aligns on the genomic + strand—another reason HGVS and VCF coordinates can differ by a few bases.

---

## Alleles, genotypes and inheritance

<div class="cols" markdown="1">
<div markdown="1">

| Genotype | VCF `GT` | Meaning |
|---|---|---|
| Hom ref | `0/0` | both copies = reference |
| Het | `0/1` | one of each |
| Hom alt | `1/1` | both copies alternate |
| Phased het | `0|1` | we know which haplotype |
| Hemizygous | `1` | one copy only (chrX in XY) |

**Compound heterozygous**: two *different* damaging variants in the same gene, one on each copy. You need **phase** to tell this apart from two variants on the same copy.
</div>
<div markdown="1">

| Pattern | Typical genotype needed |
|---|---|
| Autosomal **dominant** | het |
| Autosomal **recessive** | hom alt or compound het |
| **X-linked recessive** | hemizygous male |
| **De novo** | het, absent in both parents |
| **Mitochondrial** | maternal; heteroplasmy |

<div class="why small" markdown="1">
**Trio sequencing** (child + both parents) is powerful because it reveals de novo variants and phase directly. You'll see a real trio in the practical.
</div>
</div>
</div>

Note:
X-linked dominant conditions (e.g. Rett syndrome, *MECP2*) affect heterozygous females too; X-linked recessive conditions (e.g. Duchenne muscular dystrophy, haemophilia A) mainly affect hemizygous XY males while carrier XX females are usually unaffected or mildly affected due to skewed X-inactivation. Two variants on opposite chromosomes are **in trans** (compound het); on the same chromosome, **in cis** (one working copy remains).

---

## Checkpoint

<div class="tasks" markdown="1">
<div class="task fragment" markdown="1">Name the consequence: CAG → TAG in codon 50 of a 10-exon gene. <span class="fragment">→ nonsense (stop-gained), likely NMD</span></div>
<div class="task fragment" markdown="1">A variant is `c.-13910C>T` relative to *LCT*. Coding? Exome-captured? <span class="fragment">→ no and probably not: it's upstream, in an *MCM6* intron</span></div>
<div class="task fragment" markdown="1">Variant allele fraction 18% in a blood exome. Three explanations? <span class="fragment">→ mosaic, clonal haematopoiesis, contamination (or artefact)</span></div>
</div>

---

<!-- .slide: class="divider practical" data-background-color="#c4553a" -->
<div class="kicker">Session 2 · Practical · 30 min</div>

## Variant consequence lab

**Ensembl VEP** for predicted consequences, then **real sequencing reads** from a family in **IGV**.

---

## Part A · Predict the consequence <span class="timer" data-min="15"></span>

<div class="cols wide-left" markdown="1">
<div markdown="1">

Each group takes **two** variants. Paste the rsIDs into **Ensembl VEP** (GRCh38). For each, record: gene, MANE transcript, **HGVS c. and p.**, consequence, **impact**.

| # | Variant | Hint |
|---|---|---|
| 1 | rs334 | blood |
| 2 | rs113993960 | lungs |
| 3 | rs4988235 | milk |
| 4 | rs1800562 | iron |
| 5 | rs80357914 | breast / ovary |
| 6 | rs1815739 | sprinters |
| 7 | rs6025 | blood clots |
| 8 | rs429358 | Alzheimer's risk |

</div>
<div markdown="1">
<a class="btn" href="https://www.ensembl.org/Homo_sapiens/Tools/VEP" target="_blank">Ensembl VEP (web)</a>

<div class="card gold" markdown="1">
### Then discuss

- Which variants are **HIGH** impact? Are they all disease-causing?
- **#6** is a nonsense variant carried in homozygous form by over a billion healthy people. How can that be?
- Which variant would an **exome** miss?
</div>
</div>
</div>

Note:
Expected answers (annotations are updated over time, so yours may differ slightly):

1. rs334 HBB c.20A>T p.Glu7Val missense (sickle).
2. rs113993960 CFTR c.1521_1523del p.Phe508del in-frame deletion.
3. rs4988235 MCM6 intron variant (LCT −13910); MODIFIER. The exome misses it.
4. rs1800562 HFE c.845G>A p.Cys282Tyr missense (haemochromatosis; low penetrance).
5. rs80357914 BRCA1 c.68_69del p.Glu23ValfsTer17 frameshift, HIGH (Ashkenazi founder "185delAG").
6. rs1815739 ACTN3 c.1729C>T p.Arg577Ter stop-gained, HIGH, yet ~18% of people worldwide are homozygous (XX genotype) with no disease; α-actinin-2 compensates. Elite sprinters are rarely XX.
7. rs6025 F5 c.1601G>A p.Arg534Gln (legacy "R506Q", Factor V Leiden): another legacy-numbering example.
8. rs429358 APOE c.388T>C p.Cys130Arg, part of the ε4 haplotype (risk factor, not deterministic).

---

## Before Part B: what are we looking at?

<div class="cols wide-right middle" markdown="1">
<div class="small" markdown="1">

A sequencer reads millions of **short DNA fragments** (here 150 bases from each end of ~400 bp fragments; how is Day 3). Software then **aligns** each read to where it matches the reference.

- **Coverage** (grey histogram): how many reads overlap each base, ~30 here
- **Grey reads** match the reference; a **coloured letter** is a mismatch
- **Heterozygous**: ~half the reads show the other base. **Homozygous**: nearly all
- A few scattered mismatches = sequencing errors; a **column** of them = a real variant
- Faint / white reads: the aligner wasn't sure where they belong (**MAPQ 0**)
</div>
<div markdown="1">
<figure><img src="img/seq/reads_in_browser.png" alt="Aligned reads and coverage in a genome browser" style="max-height:190px"></figure>
<div class="img-row">
<figure><img src="img/seq/browser_het_snp.png" alt="Heterozygous SNP: about half the reads show C" style="max-height:165px"><figcaption>heterozygous SNP</figcaption></figure>
<figure><img src="img/seq/browser_hom_snp.png" alt="Homozygous SNP: all reads show T" style="max-height:165px"><figcaption>homozygous SNP</figcaption></figure>
</div>
</div>
</div>

Note:
A short primer on reading aligned reads before the IGV practical. Day 3 covers how the reads are made (library prep, clusters, paired-end) and Day 4 the SAM fields behind the picture. Day 1's question applies here too: what is this sample? These are lymphoblastoid cell lines from 1000 Genomes donors, so blood-derived B cells immortalised in culture.

---

## Part B · Read the reads (a real family) <span class="timer" data-min="15"></span>

<div class="cols wide-right" markdown="1">
<div class="small" markdown="1">

1000 Genomes **CEU trio**: daughter NA12878 and her parents, 30× Illumina WGS on GRCh38. *HBB*, codon 3.

<div class="tasks" markdown="1">
<div class="task" markdown="1">Where is the variant? Read the **coverage bar** colours: what are the two alleles?</div>
<div class="task" markdown="1">Genotype each person: `0/0`, `0/1` or `1/1`?</div>
<div class="task" markdown="1">Which parent passed it on?</div>
<div class="task" markdown="1">Look at the amino-acid track. Consequence?</div>
</div>

<a class="btn" href="igv.html?locus=chr11:5,226,990-5,227,035" target="_blank">Open full-screen</a>
</div>
<div class="igv-embed" data-locus="chr11:5,226,990-5,227,035" data-samples="NA12878,NA12891,NA12892" data-track-height="88"></div>
</div>

Note:
The variant is at chr11:5,227,013: + strand A/G, i.e. coding T>C at c.9, CAT→CAC, His3His (synonymous). Look it up in dbSNP (it should be rs713040). Daughter het, father hom ref, mother het → inherited from the mother. The sickle position (5,227,002) is in view and is reference in all three.

---

## Part C · Something is missing (extension) <span class="timer" data-min="8"></span>

<div class="cols wide-right" markdown="1">
<div class="small" markdown="1">

Same family, the ***GSTM1*** gene (chr1), zoomed out to 20 kb.

<div class="tasks" markdown="1">
<div class="task" markdown="1">One person has **no reads at all** over the gene. What kind of variant is this? Genotype?</div>
<div class="task" markdown="1">What must the daughter's genotype be? Can you *see* that in her coverage?</div>
<div class="task" markdown="1">Why are there so many coloured mismatches in everyone's reads here?</div>
</div>

<a class="btn" href="igv.html?locus=chr1:109,680,000-109,700,000" target="_blank">Open full-screen</a>
</div>
<div class="igv-embed" data-locus="chr1:109,680,000-109,700,000" data-samples="NA12878,NA12891,NA12892" data-track-height="88"></div>
</div>

Note:
The father (NA12891) is homozygous for the common GSTM1 whole-gene deletion ("GSTM1 null", ~50% of Europeans are homozygous null). The daughter must be heterozygous for the deletion, but a 50% depth drop is hard to see by eye, which is why CNV callers use statistics across many bins. The mismatches come from paralogous GSTM2/GSTM4/GSTM5 reads misplaced in this gene family: a preview of mapping-quality problems in the alignment block. Read depth is the evidence for deletions.

---

## Day 2 recap

<div class="cols wide-left" markdown="1">
<div markdown="1">

- A reference is a **coordinate system**, not a healthy genome. **Build** and **naming** must match everywhere
- **BED is 0-based**, VCF/GTF/HGVS are 1-based
- Use **MANE Select** and record transcript **versions**
- Variants range from 1 bp to whole chromosomes. **Technology determines what you can see** (Day 3)
- Consequence depends on **location**, **transcript** and **mechanism** (NMD, splicing, enhancers)
- ~100 LoF variants per genome: **damaging ≠ disease**
</div>
<div markdown="1">
<div class="card plum small" markdown="1">
### Before Day 3

- Think: a sequencer reads 150 bases at a time. How would you notice that 20,000 bases are **missing** from a sample?
- Look back at the IGV practical: what did a read pair look like?
- Optional reading: Nurk et al. (2022) *Science* 376:44, "The complete sequence of a human genome"
</div>
</div>
</div>
