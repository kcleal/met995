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

<div class="chips"><span class="chip">GRCh37 / GRCh38 / T2T</span><span class="chip">BED · GTF · VCF</span><span class="chip">Pangenomes</span><span class="chip">DNA repair</span><span class="chip">Signatures</span><span class="chip">Methylation</span><span class="chip">HGVS</span><span class="chip">GW · IGV</span></div>

<p class="links">Before we start: <a href="downloads/met995_day2_practical.zip" download>Download today's data (5 MB zip)</a> <a href="https://igv.org/doc/desktop/#DownloadPage/" target="_blank">Install IGV Desktop</a> <a href="index.html#data" target="_blank">All course data</a></p>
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

- A short history of the reference · builds · what is in the FASTA
- Highly divergent regions, and the pangenome graph
- 0-based and 1-based coordinates
- Gene annotation, transcripts and MANE
- Practical: *Finding your way in IGV* (builds, coordinates, reads over repeats)
</div>
<div class="card coral" markdown="1">
### Session 2
**Genetic variation**

- Where mutations come from · DNA repair, pathway by pathway
- Mutational signatures
- DNA methylation and the CpG hotspot
- Variant classes, in real reads · consequences · HGVS · genotypes
- Practical: *Variant consequence lab* (a real family's reads in IGV Desktop)
</div>
</div>

<p class="small muted">By the end of today you should be able to: convert between 0-based and 1-based coordinates · lift over between builds · explain why divergent regions need a pangenome · say which repair pathway fixes which damage · read a mutational signature · explain why methylated CpGs mutate · read HGVS notation · work out a variant's consequence · read SNVs, insertions and deletions in a genome browser.</p>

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

## A brief history of the human reference

<div class="svgfile" data-file="figures/reference_timeline.svg" data-style="max-height:300px"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- The **Human Genome Project** was public and international. It sequenced the genome clone by clone, from mapped pieces
- In 2001 two drafts appeared in the same week: the public one and a private one from **Celera**
- Each release since is a **build** with its own coordinates

</div>
<div class="why small" markdown="1">
Every dataset you download was aligned to one of these builds. The older the data, the older the build is likely to be.
</div>
</div>

Note:
The public consortium published in Nature and Celera in Science, in February 2001. Celera used whole-genome shotgun: break the whole genome into random pieces and let software find the overlaps, which is how all genomes are assembled now. The 2003 "finished" sequence covered about 99% of the gene-rich part of the genome. The Genome Reference Consortium (GRC) has maintained the reference since; GRCh37 and GRCh38 are its builds.

---

## How a reference is put together

<div class="svgfile" data-file="figures/assembly_hierarchy.svg" data-style="max-height:300px"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- No instrument reads a whole chromosome. A genome is **assembled** from overlapping reads
- Reads that overlap merge into **contigs**; contigs are ordered into **scaffolds**
- A stretch nobody could read is written as a run of **`N`**

</div>
<div class="why small" markdown="1">
GRCh38 still holds about **150 million `N`**, mostly the short arms of five chromosomes and huge blocks of satellite repeat. No read can align there, so no variant can be called there: a gap in the map is a gap in your results.
</div>
</div>

Note:
The Human Genome Project cloned the genome into ~150 kb pieces (BACs), mapped where each clone sat, and sequenced the clones one by one, which is why the reference is a patchwork of donors. Modern assemblies start from long reads (Day 3) and skip the cloning. "Assembly" is the general word for building a genome sequence from reads; a "build" is a released version of the human reference.

---

## Closing the gaps: from draft to telomere-to-telomere

<div class="stats" style="grid-template-columns:repeat(4,1fr)">
<div class="stat"><b>~150,000</b><span>gaps in the 2001 draft</span></div>
<div class="stat"><b>341</b><span>gaps in the 2004 "finished" sequence</span></div>
<div class="stat plum"><b>~150 Mb</b><span>still unknown in GRCh38: about 5% of the genome</span></div>
<div class="stat coral"><b>0</b><span>gaps in T2T-CHM13 (2022)</span></div>
</div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

**What was missing for 20 years**

- every **centromere** (GRCh38 fills them with a computer model, not real sequence)
- the short arms of chromosomes 13, 14, 15, 21 and 22, with the ribosomal RNA genes
- large blocks of near-identical **duplicated** sequence

</div>
<div class="small" markdown="1">

**What finally closed them**

- **Long reads** that span the repeats (Day 3)
- A cell line, **CHM13**, whose two copies of every chromosome are identical, so there is only one version to assemble
- Result: ~200 Mb of new sequence and about 100 more protein-coding genes

</div>
</div>

Note:
T2T = telomere to telomere, i.e. each chromosome as one unbroken sequence (Nurk et al. 2022, Science). CHM13 comes from a complete hydatidiform mole, a growth in which an egg that lost its own DNA carries a duplicated sperm genome. CHM13 has no Y; a complete Y from another donor was added in 2023. Most clinical and population resources (gnomAD, ClinVar, GENCODE) are still keyed to GRCh38, which is why the field has not simply moved to T2T.

---


## The gaps in hg38

<div class="gw-embed" data-set="gaps"></div>

Note:
GW showing the hg38 reference with two tracks: genes, and a BED file of every assembly gap (each interval is a run of N; its name is the kind of gap). The same BED file is in today's download, so you can load it into IGV in the practical.
The buttons: the short arm of chr21 (a 5 Mb gap, then many small ones between assembled pieces); the exact base where that gap ends and sequence begins; the middle of chr1 with its 18 Mb block of unassembled satellite; and all of chrY, more than half of which is gap.
Across hg38 there are about 600 gaps adding up to 150 Mb: 72 Mb of heterochromatin (satellite blocks), 64 Mb for the short arms of chromosomes 13, 14, 15, 21 and 22, and the rest in smaller gaps and the telomeres. Things to discuss: why are genes absent from the gaps but dense right next to some of them? What happens to a read that really came from a gap?


---

## One genome, several builds

<div class="small" markdown="1">

| Build | Aliases | Year | Notes |
|---|---|---|---|
| **GRCh37** | hg19, b37 | 2009 | Still in many clinical labs, older datasets and GWAS summary stats |
| **GRCh38** | hg38 | 2013 (patched) | Current standard. Adds alt haplotypes and fixes errors |
| **T2T-CHM13** | hs1 | 2022 | **First gapless** genome (from a homozygous hydatidiform mole): +~200 Mb, all centromeres and acrocentric p-arms |
| **Human pangenome** | HPRC | 2023→ | A *graph* of many genomes, not one line (later this session) |

</div>

<div class="why" markdown="1">
Your alignment, your annotation, your known-sites VCFs and your population database must **all use the same build**. Mixing them is one of the commonest silent errors in genomics.
</div>

Note:
GRC = Genome Reference Consortium, which maintains the human reference; "hg" names are UCSC's labels for the same builds. The last two slides gave the story behind each row; this table is the one to remember.

---

## What is inside a reference FASTA

<div class="cols" markdown="1">
<div markdown="1">

**The sequences** (hg38 has 455 of them)

| Name | What it is |
|---|---|
| `chr1` … `chr22`, `chrX`, `chrY` | the chromosomes |
| `chrM` | the mitochondrial genome |
| `chr1_KI270706v1_random` | known chromosome, position unknown |
| `chrUn_…` | chromosome unknown |
| `chr15_KI270848v1_alt` | an **alternative version** of a variable region |
| `chrEBV`, decoys | extra sequence that soaks up stray reads |

</div>
<div markdown="1">

**The letters**

```text
>chr11
NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN
tcatgtcctttacccattttttgtggcattgt
AGACTTCTCCTCAGGAGTCAGATGCACCATGG
```

- `ACGT`: sequence · `N`: unknown
- **lower case**: a repeat, "soft-masked". Still real sequence

<div class="card coral small" markdown="1">
### Naming chaos
`chr1` (UCSC) or `1` (Ensembl, NCBI, b37) · `chrM` or `MT`. A BAM with `chr1` and a VCF with `1` won't talk to each other.
</div>
</div>
</div>

Note:
The same build is distributed in several "analysis sets": with or without the alt contigs, with or without decoys, with the pseudo-autosomal regions of chrY masked. They share coordinates on the main chromosomes but are not interchangeable as files. Day 4 shows how to tell which one a BAM or VCF was made with.

---

## The same variant, two addresses

<div class="cols" markdown="1">
<div markdown="1">

The commonest cystic fibrosis variant, *CFTR* F508del:

| Build | Position |
|---|---|
| GRCh37 / hg19 | chr7:**117,199,644** |
| GRCh38 / hg38 | chr7:**117,559,590** |

Same bases, same person, 359,946 bp apart on paper.

</div>
<div markdown="1">
<div class="card teal" markdown="1">
### Liftover

Converts coordinates from one build to another using a **chain file**: a list of blocks that line up between the two builds.

Tools: UCSC liftOver, CrossMap, Picard LiftoverVcf.
</div>
<div class="why small" markdown="1">
Some positions **fail to lift**: the region was deleted, split or rearranged in the new build. Always count what you lost.
</div>
</div>
</div>

Note:
A coordinate without a build is not an address. Lifting variants (rather than plain intervals) needs extra care: if the reference base itself changed between builds, REF and ALT may need to swap. Where you can, re-align the reads to the new build instead of lifting the calls.

---

## When the reference carries the rare allele

<div class="cols wide-left" markdown="1">
<div markdown="1">

**Factor V Leiden** (rs6025) raises the risk of blood clots. About 1 in 20 Europeans carries it.

| Build | Position | Reference base |
|---|---|---|
| hg19 | chr1:169,519,049 | **T** (the Leiden allele) |
| hg38 | chr1:169,549,811 | **C** (the common allele) |

- Against hg19, a healthy person is "homozygous variant" here, and a Leiden homozygote shows **no variant at all**
- The donor's allele was replaced when GRCh38 was built

</div>
<div markdown="1">
<div class="card gold" markdown="1">
### Reference bias

A read carrying the reference allele matches perfectly. A read carrying anything else has a mismatch, so it aligns slightly less well.

Non-reference alleles are a little under-counted everywhere, and badly so in very variable regions.
</div>
</div>
</div>

Note:
The reference base at a site is an accident of which donor's DNA covered it. dbSNP flags such sites as "reference is the minor allele"; there are a couple of million of them. Reference bias is at its worst in the highly divergent regions on the next slides.

---

## Highly divergent regions: where one sequence cannot stand for everyone

<div class="svgfile" data-file="figures/divergent_haplotypes.svg" data-style="max-height:330px"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- Across most of the genome two people differ at about **1 base in 1,000**. Reads align to the reference anyway
- In some regions the versions people carry differ at **several bases in every 100**, or hold **different genes**
- A linear reference can show only **one** of those versions

</div>
<div class="why small" markdown="1">
Reads from the other versions align badly, in the wrong place, or not at all. The result is false variants and missed variants, in regions that are often medically important.
</div>
</div>

Note:
"Haplotype" (Day 1) is the word for one version of a region: the sequence along one copy of a chromosome. In a divergent region there are many haplotypes in the population, and they are too different to describe as a few SNVs against the reference.

---

## Where the divergent regions are

<div class="small" markdown="1">

| Region | What differs between people | Why you will meet it |
|---|---|---|
| **MHC / HLA** (chr6) | thousands of versions of each gene; some genes present only in some people | transplant matching, autoimmune disease, drug reactions |
| **KIR** (chr19), **antibody** and **T-cell receptor** genes | how many genes there are | immune response |
| **Segmental duplications** (~5–7% of the genome) | copy number: *AMY1* from 2 to 15 or more; *CYP2D6*; *SMN1/SMN2*; *GSTM1* | drug metabolism, spinal muscular atrophy |
| **Large inversions**: 17q21.31 (~900 kb), 8p23.1 (~4 Mb) | which way round a stretch of chromosome lies | two families of haplotypes that never recombine |
| **Centromeres**, short arms of chr13–15, 21, 22 | megabases of repeats, different in everyone | missing from GRCh38 altogether |

</div>

<div class="why" markdown="1">
Together these are a few per cent of the genome, and they hold a large share of the **structural variation** between people. Short reads and a single reference see them worst.
</div>

Note:
Segmental duplications are stretches of at least 1 kb that occur more than once in the genome at 90% identity or more; because the copies are so alike they misalign with each other in meiosis, which is how copy number changes. *AMY1* makes salivary amylase; *CYP2D6* metabolises about a fifth of prescribed drugs; *SMN1* loss causes spinal muscular atrophy, and the near-identical *SMN2* modifies its severity. You will see *GSTM1*, a gene many people lack entirely, in the practical. The 17q21.31 inversion has two forms, H1 and H2; H2 is carried by about one European chromosome in five.

---

## The MHC: the most variable place in the genome

<div class="cols wide-left" markdown="1">
<div markdown="1">

- About 4 Mb on the short arm of chromosome 6, with more than 200 genes, many of them immune genes
- The **HLA** genes present fragments of proteins to T cells. Each has **thousands of named versions**; most people carry two different ones
- Gene content differs too: *HLA-DRB3*, *DRB4* and *DRB5* each exist only on some haplotypes
- Variation is kept by selection: carrying two different versions lets you present more pathogens

</div>
<div markdown="1">
<div class="card coral" markdown="1">
### In your data

- reads with many mismatches, or with nowhere to align
- reads from one HLA gene landing on another
- ordinary variant calls here are **not reliable**
</div>
<div class="why small" markdown="1">
HLA types are worked out with dedicated tools that compare reads with a database of every known version, not with one reference.
</div>
</div>
</div>

Note:
MHC = major histocompatibility complex; HLA (human leukocyte antigen) is the name of the human MHC genes. The IPD-IMGT/HLA database lists tens of thousands of alleles. Some human HLA versions are more similar to a chimpanzee version than to other human ones: the variation is older than our species. HLA associations you may meet: HLA-B27 and ankylosing spondylitis; HLA-B*57:01 and abacavir hypersensitivity (tested before prescribing); HLA-DQ2/DQ8 and coeliac disease.

---


## Reads: how a sample is compared with the reference

<div class="svgfile" data-file="figures/reads_aligned.svg" data-style="max-height:300px"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- A sequencer reads millions of short pieces of a person's DNA: **reads**, here 150 bases each
- An **aligner** places each read where it best matches the reference
- **Coverage** is the number of reads over a base: about 30 in the data we use today

</div>
<div class="why small" markdown="1">
Every variant you will ever call is a place where the reads disagree with the reference. If reads are placed badly, the variants are wrong.
</div>
</div>

Note:
Just enough about reads to look at some. How they are made is Day 3; the file they are stored in is Day 4. A genome browser draws this picture from real data: GW (used in these slides), IGV (used in the practicals) and JBrowse 2 are three you will meet. Grey means the read agrees with the reference; a coloured mark is a base that differs.


---


## Mapping quality: is this read in the right place?

<div class="svgfile" data-file="figures/mapq_repeats.svg" data-style="max-height:330px"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- The aligner gives every read a **mapping quality** (MAPQ): how sure it is that the read belongs *here* and nowhere else
- **60** = confident. **0** = it fits at least one other place just as well

</div>
<div class="why small" markdown="1">
Mapping quality only knows about the reference. If the reference lacks a copy that the person has, reads are misplaced with full confidence.
</div>
</div>

Note:
Mapping quality is on a log scale: 20 means a 1 in 100 chance the read is in the wrong place, 30 means 1 in 1,000, and 60 is the top of the scale for the aligner used here (BWA-MEM). Browsers draw MAPQ 0 reads pale or hollow, and variant callers skip them, so genes with a near-identical copy are blind spots for short reads.
The third panel is the opposite problem and harder to spot: the reference holds fewer copies than the person. Reads from all the person's copies land on the one copy there is. Coverage is higher than elsewhere, and every base that differs between the copies looks like a heterozygous variant, in everybody. You will find one of each case in the practical.


---


## A divergent region in real reads: *HLA-DRB1*

<div class="gw-embed" data-set="divergent"></div>

Note:
One person (NA12878, from the 1000 Genomes Project), 30× short reads aligned to GRCh38, shown in GW. First button: 12 kb over *HLA-DRB1*. Coloured marks are mismatches with the reference; the coverage swings between double the average and almost nothing. Second button: the same person and the same sequencing run over an ordinary 12 kb on chr11, for comparison.
Nothing is wrong with the sequencing at *HLA-DRB1*. This person's two versions of the gene are simply unlike the one in the reference, so some reads align with many mismatches, some pile up from related genes, and some have nowhere to go. Click a read in GW to see its mapping quality.


---

## How GRCh38 copes: alt contigs and patches

<div class="cols" markdown="1">
<div markdown="1">

- GRCh38 added **261 alternative sequences** for 178 regions: extra FASTA entries such as `chr6_GL000250v2_alt`
- The MHC has eight versions: the main chromosome plus seven alts
- **Patches** correct errors between builds without changing any coordinates (GRCh38.p14)

</div>
<div markdown="1">
<div class="card coral" markdown="1">
### The catch

A read that matches both the chromosome and an alt has two equally good homes, so an ordinary aligner gives it **mapping quality 0**.

Many pipelines therefore use a reference **without** the alts. The extra versions exist but go unused.
</div>
<div class="why small" markdown="1">
Alts are a flat list of a few versions, with nothing to say how they relate to each other or to the chromosome. A graph fixes exactly that.
</div>
</div>
</div>

Note:
"Alt-aware" alignment (bwa-mem with an `.alt` file) keeps the read on the main chromosome and records the alt hit as well. The "no-alt analysis set" of GRCh38 is the common choice for short-read pipelines. Day 4 shows how to tell which version of the reference a file was made with.

---

## The future reference: a pangenome graph

<div class="svgfile" data-file="figures/pangenome_graph.svg" data-style="max-height:290px"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- A **pangenome** stores many genomes as a **graph**: sequence everyone shares is stored once, and differences are alternative paths
- Each person's genome is a **path** through the graph
- A read is compared with every known version of a region, not just one

</div>
<div class="why small" markdown="1">
A divergent region stops being a place where reads fail to align. Each haplotype is a path, so its reads have somewhere to go.
</div>
</div>

Note:
New file formats come with it. GFA (Graphical Fragment Assembly) holds the graph: `S` lines are segments (nodes of sequence), `L` lines are links between them, `P` or `W` lines are the path each genome takes. GAF (Graph Alignment Format) records which nodes each read passes through.

---

## The first human pangenomes

<div class="stats" style="grid-template-columns:repeat(4,1fr)">
<div class="stat"><b>47</b><span>people in the first draft (2023): 94 assembled haplotypes</span></div>
<div class="stat"><b>232</b><span>people in release 2 (2025)</span></div>
<div class="stat plum"><b>+119 Mb</b><span>of sequence that GRCh38 lacks</span></div>
<div class="stat coral"><b>2×</b><span>the structural variants found per person from short reads</span></div>
</div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- Built by the **Human Pangenome Reference Consortium** from long-read assemblies of both copies of each person's genome
- Donors chosen to span human diversity, not one population
- Short reads aligned to the graph gave about **a third fewer** small-variant errors

</div>
<div class="small" markdown="1">

**Why it is not yet routine**

- Gene annotation, gnomAD and ClinVar all use linear GRCh38 coordinates
- So results are usually **projected back** to GRCh38, and BAM and VCF still work
- Tools and clinical validation are still catching up

</div>
</div>

<div class="why small" markdown="1">
You will use linear GRCh38 throughout this module. Expect to meet graphs first where one reference does worst: structural variants, divergent regions and under-represented populations.
</div>

Note:
Liao et al. 2023 (Nature) is the first draft: it added 119 Mb of euchromatic sequence and about 1,100 gene duplications relative to GRCh38, and reported 34% fewer small-variant errors and 104% more structural variants detected per haplotype. Tools you may meet: minigraph and Minigraph-Cactus (build the graph), vg giraffe (align short reads to it), DeepVariant and PanGenie (call or genotype variants using it).

---

## Coordinates: the off-by-one problem

<div class="svgfile" data-file="figures/coordinates_off_by_one.svg"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- **1-based, closed**: count the bases; start and end both included
- **0-based, half-open**: count the *gaps between* bases; start included, end excluded
- Length in BED = `end − start`, neatly
</div>
<div class="why small" markdown="1">
Off-by-one errors between BED and VCF are among the most common bugs in bioinformatics. Python is 0-based; R is 1-based. Write the convention in your code comments.
</div>
</div>

---

## The same exon in both systems

<div class="cols" markdown="1">
<div markdown="1">

*CFTR* exon 11, 192 bases:

| | Start | End | Length |
|---|---|---|---|
| **1-based** | 117,559,464 | 117,559,655 | end − start **+ 1** |
| **0-based** | 117,559,463 | 117,559,655 | end − start |

**To convert:** subtract 1 from the start to go to 0-based. The end stays the same.

</div>
<div class="small" markdown="1">

| 1-based, closed | 0-based, half-open |
|---|---|
| GTF / GFF | BED |
| VCF | BAM (the binary file) |
| SAM (the text you read) | Python, C |
| HGVS | UCSC's tables |
| browser position boxes | |
| `samtools` regions | |

<div class="why" markdown="1">
One base has start = end in 1-based (`117559590-117559590`) and end = start + 1 in 0-based (`117559589 117559590`).
</div>
</div>
</div>

Note:
Half-open intervals look odd but compute well: lengths need no +1, two adjacent intervals share a number (the end of one is the start of the next), and an empty interval (start = end) can mark an insertion point between two bases. SAM and BAM hold the same alignments, yet the text form is 1-based and the binary form is 0-based; the tools convert for you. Coordinates always count along the + strand, whichever strand a gene is on (Day 1).

---

## Annotation: putting labels on the map

<div class="cols" markdown="1">
<div markdown="1">

- **Annotation** = which coordinates are genes, exons, transcripts, regulatory elements…
- Built from **evidence**: RNA sequenced from many tissues, known proteins, conservation, then checked by curators
- Two main human gene sets:
  - **GENCODE / Ensembl** (ENSG, ENST)
  - **RefSeq** (NM_, NR_, XM_) from NCBI
- They mostly agree, but not exactly: different transcript counts and UTR ends
</div>
<div markdown="1">
<div class="stats">
<div class="stat"><b>~20,000</b><span>protein-coding genes (GENCODE)</span></div>
<div class="stat plum"><b>~19,000+</b><span>long non-coding RNA genes</span></div>
<div class="stat coral"><b>250,000+</b><span>annotated transcripts</span></div>
</div>
<p class="tiny">Approximate; numbers shift with each GENCODE release.</p>
<div class="why small" markdown="1">
Annotation **versions change** results: the same VCF annotated with GENCODE v38 and with v46 can give different consequences. Record the version.
</div>
</div>
</div>

---

## A gene model, as a file sees it

```text
chr7  HAVANA  gene         117480025  117668665  .  +  .  gene_name "CFTR";
chr7  HAVANA  transcript   117480025  117668665  .  +  .  transcript_id "ENST00000003084";
chr7  HAVANA  exon         117480025  117480147  .  +  .  exon_number 1;
chr7  HAVANA  CDS          117480095  117480147  .  +  0  exon_number 1;
chr7  HAVANA  start_codon  117480095  117480097  .  +  0  exon_number 1;
chr7  HAVANA  exon         117504253  117504363  .  +  .  exon_number 2;
chr7  HAVANA  exon         117559464  117559655  .  +  .  exon_number 11;
```

<p class="tiny">GTF for <i>CFTR</i>, shortened: the gene has 27 exons, real lines carry more attributes, and every coding exon has a CDS line.</p>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- A **gene** holds one or more **transcripts**; a transcript is a list of **exons**
- **CDS** = the part of an exon that is translated. Exon minus CDS = **UTR**
- Introns are not written down: they are the gaps between exons

</div>
<div class="why small" markdown="1">
Exon 1 starts at 117,480,025 but its CDS at 117,480,095: the 70 bases between are the 5′ UTR. Column 7 is the **strand**.
</div>
</div>

Note:
HAVANA is the manual annotation group whose curated models go into GENCODE. For a gene on the − strand the same columns are used, still counting along the + strand, so exon 1 has the highest coordinates (Day 1).

---

## One gene, many transcripts: which one?

<div class="cols" markdown="1">
<div markdown="1">

- Most genes have several transcripts (Day 1: alternative splicing)
- A variant's consequence is worked out **per transcript**: the same base can be coding in one and intronic in another
- A report has to pick one, and say which

<div class="why" markdown="1">
"Missense in *GENE*" means nothing until you say **which transcript**. Give the ID **and its version**: NM_000492**.4**.
</div>
</div>
<div markdown="1">
<div class="card teal" markdown="1">
### MANE Select

One transcript per protein-coding gene, chosen jointly by Ensembl and RefSeq, **identical** in both sets and matching GRCh38 exactly.

*CFTR*: ENST00000003084.11 = NM_000492.4
</div>
<div class="small muted" markdown="1">
**MANE Plus Clinical** adds a second transcript for the few genes where known disease variants fall outside the Select one.
</div>
</div>
</div>

Note:
MANE = Matched Annotation from NCBI and EMBL-EBI. Before MANE, each lab chose its own "canonical" transcript, often the longest, so the same variant could carry different names in different reports. Tools that report "the most severe consequence across all transcripts" can make a variant look worse than it is in the transcript that is actually expressed.

---

## Annotation is more than genes

<div class="small" markdown="1">

| Track | What it marks | Where it comes from |
|---|---|---|
| **Repeats** | *Alu*, L1, satellites, simple repeats (Day 1) | RepeatMasker: similarity to known repeat families |
| **CpG islands** | CpG-rich stretches, mostly at promoters (Session 2) | counted from the sequence |
| **Regulatory elements** | about a million candidate promoters and enhancers | ENCODE: open chromatin and histone marks in many cell types |
| **Conservation** | bases that have changed little across species | alignment of many genomes |
| **Known variants** | where people are known to differ, and how often | dbSNP, gnomAD, ClinVar |
| **Difficult regions** | duplications, low mappability, divergent regions | Genome in a Bottle "stratifications" |

</div>

<div class="why" markdown="1">
All of these are **interval files on one build**: BED, GTF or VCF. The "difficult regions" file is the one to reach for before you trust a variant call.
</div>

Note:
Genome in a Bottle (GIAB) is the consortium that publishes benchmark variant calls for reference samples, including NA12878 from today's practical and HG008 from Days 3 and 4. Its stratification files divide the genome into easy and hard contexts, so that a pipeline's accuracy can be reported separately for each.

---

## File formats you'll see all module

<div class="cols" markdown="1">
<div markdown="1">

**FASTA**: sequence
```text
>chr7
NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN
...GCACCATTAAAGAAAATATCATCTTTGG...
```

**BED**: intervals (0-based). Exome *target* files are BED!
```text
chr7  117559463  117559655  CFTR_exon11  0  +
```
</div>
<div markdown="1">

**GTF / GFF3**: gene models (1-based)
```text
chr7 HAVANA exon 117559464 117559655 . + . gene_name "CFTR"; transcript_id "ENST00000003084"; exon_number 11;
```

**VCF**: variants (1-based). Day 4 in detail
```text
#CHROM POS       ID          REF  ALT QUAL FILTER INFO FORMAT SAMPLE
chr7   117559590 rs113993960 ATCT A   .    PASS   .    GT     0/1
```
</div>
</div>

Note:
Compare the BED start 117559463 with the GTF start 117559464 for the same exon: that is the off-by-one in real files. Day 4 goes through each format field by field.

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
| Look at my own reads | **IGV**, **GW**, **JBrowse 2** |
| Protein function, domains | **UniProt**, **InterPro**, AlphaFold DB |

</div>

---

## Checkpoint

<div class="tasks" markdown="1">
<div class="task fragment" markdown="1">You aligned to GRCh38 but annotate with a GRCh37 GTF. What goes wrong? <span class="fragment">→ coordinates don't match: wrong genes, wrong exons, silently</span></div>
<div class="task fragment" markdown="1">Everyone in a study is "homozygous variant" at one site. What is the likely explanation? <span class="fragment">→ the reference carries a rare allele there</span></div>
<div class="task fragment" markdown="1">Why do reads from HLA genes align so badly to GRCh38? <span class="fragment">→ the person's versions differ too much from the one version in the reference</span></div>
<div class="task fragment" markdown="1">A read has mapping quality 0. What does that tell you? <span class="fragment">→ it fits at least one other place equally well</span></div>
<div class="task fragment" markdown="1">What does a pangenome graph store that a linear reference cannot? <span class="fragment">→ many versions of each region, as alternative paths</span></div>
</div>

---


<!-- .slide: class="divider practical" data-background-color="#c4553a" -->
<div class="kicker">Session 1 · Practical · 30 min</div>

## Finding your way in IGV

Builds, coordinates and real reads in **IGV Desktop**, the browser you will use for your own data.


---


## Finding your way in IGV · builds and coordinates <span class="timer" data-min="12"></span>

<div class="cols wide-left" markdown="1">
<div class="tasks" markdown="1">
<div class="task" markdown="1">Open IGV. In the genome menu (top left) choose **Human (GRCh38/hg38)**. Type `CFTR` in the locus box and press Enter. Which tracks do you see?</div>
<div class="task" markdown="1">Go to `chr1:169,549,811` and zoom in until the sequence shows as letters. Which base is under the centre line?</div>
<div class="task" markdown="1">Switch the genome to **Human (hg19)** and go to `chr1:169,519,049`. Which base is the reference here? This is rs6025 from the lecture: which build carries the Factor V Leiden allele?</div>
<div class="task" markdown="1">Back in **hg38**: *File ▸ Load from File*, choose `cftr_exon11_two_ways.bed`, and go to `chr7:117,559,400-117,559,700`. The file describes *CFTR* exon 11 twice. Zoom in on the exon's left edge: which one matches the gene track exactly?</div>
<div class="task" markdown="1">Click the correct feature. Which start does IGV report, and which is in the file? How long is the exon?</div>
</div>
<div markdown="1">
<a class="btn" href="downloads/met995_day2_practical.zip" download>Download today's data · 5 MB</a>
<a class="btn ghost" href="https://igv.org/doc/desktop/#DownloadPage/" target="_blank">Get IGV Desktop</a>

<div class="card gold small" markdown="1">
### Getting around IGV
- The **locus box** takes a gene name or `chr:start-end`
- Zoom with **+ / −** (top right) or double-click
- Click and drag to slide along
- Click anything to see its details
</div>
<div class="card teal small" markdown="1">
### Reminder
A BED interval is 0-based and half-open: its length is end − start, and its first base is start + 1.
</div>
</div>
</div>

Note:
Try the tasks before reading on.
With hg38 loaded IGV shows the reference sequence (as letters once you zoom in) and a gene track. chr1:169,549,811 in hg38 is C; chr1:169,519,049 in hg19 is T, with the same letters either side, so it is the same place in the genome. T is the Factor V Leiden allele, so hg19 carries it.
`exon11_A` (117559463–117559655) is the correct BED interval and lines up with the exon. `exon11_B` starts at 117559464: whoever wrote it copied the 1-based start without subtracting 1, so it begins one base late. IGV reports positions 1-based, so the correct feature is shown starting at 117,559,464 although the file says 117559463; the exon is 192 bases.


---


## Finding your way in IGV · reads and repeats <span class="timer" data-min="18"></span>

<div class="cols wide-left" markdown="1">
<div class="tasks" markdown="1">
<div class="task" markdown="1">**Load the reads.** In hg38, *File ▸ Load from File* and select the three `.bam` files: a daughter and her parents.</div>
<div class="task" markdown="1">**An ordinary place.** `chr11:66,559,600-66,561,600`. Click a few reads: what is their mapping quality? Roughly what is the coverage?</div>
<div class="task" markdown="1">**A gene with a twin.** `chr15:43,601,000-43,617,000` (*STRC*). How do the reads on the left differ from those on the right? Click some on each side.</div>
<div class="task" markdown="1">**Too many reads.** `chr17:21,704,300-21,705,000` (*KCNJ18*). Compare the coverage with the ordinary place. Pick three coloured columns: what is each person's genotype? Is that believable for a family?</div>
<div class="task" markdown="1">**A microsatellite.** `chr11:2,171,040-2,171,160`. Which four bases repeat? Do all the reads agree on how many times? Compare the father with the daughter.</div>
<div class="task" markdown="1">**If there's time.** `chr6:32,578,000-32,590,000` (*HLA-DRB1*, from the lecture). What is the mapping quality of these reads?</div>
</div>
<div markdown="1">
<div class="card gold small" markdown="1">
### Reading IGV
- Click a read for its details: look for **Mapping** (the mapping quality)
- **Pale, see-through reads** have mapping quality 0
- The grey histogram is **coverage**: hover or click it for the count
- **Purple mark** = bases inserted; **black line** = bases deleted
- Nothing on screen? You are outside the places the files cover
</div>
</div>
</div>

Note:
Try the tasks before reading on.
The ordinary place: mapping quality 60 on nearly every read, coverage about 45 to 55 (the genome-wide average for these samples is in the 30s; coverage wanders).
*STRC*: on the left the reads are solid with mapping quality 60; on the right, from about 43,610,000, most are pale with mapping quality 0. The right-hand part of *STRC* has a near-identical copy about 100 kb away (the pseudogene *STRCP1*), so reads fit both. Variants there are invisible to a standard short-read analysis, and *STRC* is one of the commoner genes behind inherited hearing loss.
*KCNJ18*: coverage is about 85 to 90, nearly double, in all three people, and most reads still have a high mapping quality. There are dozens of coloured columns, and at almost every one all three people look heterozygous. Two heterozygous parents should give some homozygous children, and no real stretch of DNA is heterozygous at every site in everybody. These are reads from two near-identical copies of the gene stacked on the single copy GRCh38 has here: the third panel of the mapping quality slide.
The microsatellite (TH01, in an intron of the *TH* gene): the reference has TGAA seven times. Some reads match it; some have a four-base deletion (six repeats); some have an 11-base insertion (nearly three more). Daughter and mother: reference length and the insertion. Father: the deletion and the insertion. Only reads that cross the whole repeat can tell you its length, so far fewer reads are informative than the coverage suggests.
*HLA-DRB1*: mostly high mapping quality in spite of all the mismatches. The reads have no better place to go.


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
- **DNA damage**: UV, chemicals, oxygen, water
- **Repair that fails or guesses wrong**
- **Recombination errors** and transposon insertions

<div class="why small" markdown="1">
A mutation is damage or a copying error that **was not repaired before the next replication**. To understand variants, look at the repair.
</div>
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
Why the paternal bias? Male germ cells divide continuously from puberty (~23 divisions/year, reaching hundreds of divisions by age 40), whereas oocytes complete their divisions before birth.

---

## Each kind of damage has its own repair pathway

<div class="svgfile" data-file="figures/dna_damage_pathways.svg" data-style="max-height:250px"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- Day 1 showed this map. Today: **how** four of the pathways work
- Three of them share one trick: cut out the faulty piece of **one strand**, then copy the other strand to fill the gap
- A double-strand break has no intact strand to copy, so it needs a different answer

</div>
<div class="why small" markdown="1">
Each pathway, when it fails, leaves its own pattern of mutations in the genome. Read the pattern and you can tell which pathway a tumour has lost.
</div>
</div>

---

## Base excision repair: one damaged base

<div class="svgfile" data-file="figures/repair_ber.svg" data-style="max-height:262px"></div>

<div class="cols wide-left" markdown="1">
<div class="small" markdown="1">

- For **small** damage that does not bend the helix: an oxidised G (8-oxoG), a deaminated C (uracil), a base that has fallen off
- A **glycosylase** recognises one kind of damaged base; humans have 11 of them
- By far the busiest pathway: tens of thousands of repairs per cell per day

</div>
<div class="why small" markdown="1">
Lose *MUTYH* and oxidised G is left to pair with A: a genome full of **C>A** changes, and bowel polyps. **PARP1** senses the nicked intermediate, which is the step PARP inhibitors exploit.
</div>
</div>

Note:
8-oxoguanine pairs with A instead of C. OGG1 removes 8-oxoG opposite C; MUTYH removes the A that was wrongly put opposite 8-oxoG. Either way the gap is filled correctly by Pol β and sealed by ligase 3 with XRCC1. When more than one nucleotide is replaced ("long-patch" repair) Pol δ/ε, FEN1 and ligase 1 do the work. MUTYH-associated polyposis is recessive: both copies must be lost.

---

## Nucleotide excision repair: a lesion that bends the helix

<div class="svgfile" data-file="figures/repair_ner.svg" data-style="max-height:262px"></div>

<div class="cols wide-left" markdown="1">
<div class="small" markdown="1">

- For **bulky** damage: two neighbouring pyrimidines fused by **UV** light, or a base carrying a large **chemical adduct** (tobacco smoke, cisplatin)
- It does not recognise the lesion itself, only the **distorted helix**, so one pathway handles many kinds of damage
- Two ways in: a patrol across the whole genome, or an **RNA polymerase that has stalled** at the lesion

</div>
<div class="why small" markdown="1">
Because stalled polymerases call for repair, the **transcribed strand of active genes is repaired first**. Tumours show fewer UV and smoking mutations on that strand.
</div>
</div>

Note:
Global-genome repair starts with XPC; transcription-coupled repair with CSA and CSB at a stalled Pol II. Both hand over to TFIIH, whose helicases XPB and XPD open about 30 nucleotides; XPA checks the lesion; XPF–ERCC1 cuts on the 5′ side and XPG on the 3′ side. Xeroderma pigmentosum (XPA–XPG) gives a more than 1,000-fold higher risk of skin cancer; Cockayne syndrome (CSA, CSB) affects only the transcription-coupled branch. TFIIH is the same complex that opens promoters for transcription (Day 1).

---

## Mismatch repair: fixing the copy, not the template

<div class="svgfile" data-file="figures/repair_mmr.svg" data-style="max-height:262px"></div>

<div class="cols wide-left" markdown="1">
<div class="small" markdown="1">

- Neither base in a mismatch is damaged. The problem is knowing **which one is wrong**
- The answer: the **newly made strand** is the wrong one. It still has nicks and a replication clamp that mark it as new
- Also fixes small loops where the polymerase **slipped in a repeat** (AAAAAAA, CACACACA)
- Makes replication 100 to 1,000 times more accurate

</div>
<div class="why small" markdown="1">
Without it, repeats change length at every division: **microsatellite instability**, thousands of small indels. Inherited loss = Lynch syndrome. Many sporadic bowel cancers switch *MLH1* off by **methylating its promoter**.
</div>
</div>

Note:
MutSα (MSH2–MSH6) recognises single mismatches and one-base loops; MutSβ (MSH2–MSH3) larger loops. MutLα (MLH1–PMS2) is an endonuclease: directed by the clamp PCNA, it nicks the new strand, EXO1 removes a stretch of it, and Pol δ resynthesises. *E. coli* marks the old strand by methylating GATC sites; humans do not use that system. Mismatch-repair-deficient tumours carry so many mutations that they respond well to immune checkpoint inhibitors (Day 1).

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

## Mutational signatures: reading the damage back

<div class="svgfile" data-file="figures/signatures_counting.svg" data-style="max-height:235px"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- Each cause of mutation prefers certain changes in certain **sequence contexts**. That preference is its **signature**
- Sort every SNV in a genome by its change and by the base on either side: **96 classes**
- A real genome is a **mixture**: software works out how much each known signature contributed

</div>
<div class="why small" markdown="1">
A signature is evidence about the **past** of a sample: what it was exposed to, and which repair pathway it lacks.
</div>
</div>

Note:
Only six kinds of change, not twelve, because a C>T on one strand is a G>A on the other: by convention the change is named from the pyrimidine (C or T). T[C>T]G means a C that became T, with a T before it and a G after. Signatures are catalogued in COSMIC, which lists more than 80 single-base substitution (SBS) signatures; for about a third the cause is still unknown. The method came from Alexandrov et al. 2013 (Nature).

---

## Signatures of age, sunlight, smoke and a lost repair pathway

<div class="svgfile" data-file="figures/signatures_exposure.svg" data-style="max-height:345px"></div>

<div class="small" markdown="1">

| | Cause | Where you see it |
|---|---|---|
| **SBS1** | methylated C deaminates (later this session) | every tissue; the count rises steadily with **age** |
| **SBS7** | UV fuses neighbouring pyrimidines; not all are repaired | skin cancers |
| **SBS4** | bulky adducts from tobacco smoke on G | lung cancers of smokers |
| **SBS3** | double-strand breaks repaired without HR | *BRCA1/2*-deficient breast, ovarian, pancreatic cancers |

</div>

Note:
SBS1 and SBS5 are called "clock-like": their counts track the number of years (and cell divisions) a tissue has lived, in normal cells as well as tumours. SBS7 and SBS4 show transcriptional strand bias, the footprint of transcription-coupled nucleotide excision repair from the last slides. SBS3 has no peaks, so it cannot be recognised from a handful of mutations: it needs a whole genome.

---

## Signatures the cell makes itself

<div class="svgfile" data-file="figures/signatures_internal.svg" data-style="max-height:345px"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- **APOBEC** enzymes defend against viruses by deaminating C in single-stranded DNA. Sometimes they hit the cell's own DNA, always at a C that follows a **T**
- APOBEC mutations often come in tight clusters on one strand

</div>
<div class="small" markdown="1">

- **Mismatch repair lost**: copying errors stay. Many C>T, and thousands of indels in repeats
- ***POLE* proofreading lost**: the polymerase's own errors stay. Over 100 mutations per Mb

</div>
</div>

Note:
APOBEC3A and APOBEC3B are the main culprits; SBS2 and SBS13 usually occur together and are common in breast, bladder, cervical and head-and-neck cancers. The clusters are called kataegis ("thunderstorm"). Mismatch-repair deficiency has several related signatures (SBS6, 15, 21, 26, 44). *POLE*-mutant tumours are "ultramutated" yet have a good prognosis, probably because so many altered proteins make them visible to the immune system.

---

## Signatures beyond single bases

<div class="cols" markdown="1">
<div class="small" markdown="1">

| Type | Pattern | Cause |
|---|---|---|
| **Indel** | one base gained or lost in a run of A or T | polymerase slips in a repeat; huge numbers when mismatch repair is lost |
| **Indel** | deletion of 5+ bases, a few matching bases at the join | break repaired by microhomology joining: HR is lost |
| **Doublet** | CC>TT | UV light |
| **Doublet** | CC>AA | tobacco smoke |
| **Structural** | many small tandem duplications | *BRCA1* loss |
| **Structural** | one chromosome shattered and rejoined | chromothripsis: a single catastrophic event |

</div>
<div markdown="1">
<div class="card teal" markdown="1">
### Other clues in the same data

- **Strand**: fewer mutations on the transcribed strand of active genes (repair is called there first)
- **Timing**: more mutations in late-replicating DNA
- **Clusters**: APOBEC storms near rearrangements
</div>
<div class="why small" markdown="1">
Each variant class from the next slides has its own signatures. Homologous-recombination loss is recognised by combining three of them.
</div>
</div>
</div>

Note:
COSMIC names these ID (indel), DBS (doublet base substitution), SV and CN (copy number) signatures. HR deficiency scores such as HRDetect combine SBS3, microhomology deletions and rearrangement signatures. How structural variants look in reads is Day 3.

---

## What signatures are used for

<div class="small" markdown="1">

| Question | Signature evidence | What follows |
|---|---|---|
| Will this tumour respond to a PARP inhibitor? | HR-deficiency pattern (SBS3, microhomology deletions) | olaparib; platinum chemotherapy |
| Will it respond to immunotherapy? | mismatch-repair or *POLE* pattern, very many mutations | checkpoint inhibitors |
| Where did this cancer of unknown origin start? | UV signature | it began in skin |
| What caused this cancer? | aristolochic acid (SBS22), aflatoxin (SBS24) | public-health action on herbal remedies, food storage |
| What has treatment done? | temozolomide (SBS11), platinum (SBS31, SBS35) | explains new mutations at relapse |

</div>

<div class="cols" markdown="1">
<div class="card coral small" markdown="1">
### Read with care

- It needs **enough mutations**: a genome gives thousands, a gene panel a few dozen
- Fitting is statistics. Similar signatures get confused
- **Artefacts have signatures too**: formalin-fixed samples gain C>T; oxidised DNA gains C>A
</div>
<div class="why small" markdown="1">
Signatures are found in **normal** tissue as well. Sequencing single cells and small clones shows every tissue collecting mutations through life, each with its own mix.
</div>
</div>

Note:
The fixation artefact (deaminated cytosines in formalin-fixed, paraffin-embedded tissue) and the oxidation artefact (8-oxoG created during library preparation) are the reason for the question from Day 1: what is this sample, and how was it handled? Aristolochic acid, from *Aristolochia* plants used in some herbal medicines, causes kidney and urinary-tract cancers with a distinctive T>A signature.

---

## DNA methylation: marking a base without changing it

<div class="svgfile" data-file="figures/methylation_maintenance.svg" data-style="max-height:255px"></div>

<div class="cols wide-left" markdown="1">
<div class="small" markdown="1">

- A methyl group on carbon 5 of cytosine: **5-methylcytosine (5mC)**. It still pairs with G, so the sequence is unchanged
- In human cells almost only at **CpG**: a C followed by a G. The other strand reads CG too, so the mark sits on **both strands**
- **DNMT3A / DNMT3B** write new marks. **DNMT1** copies them at every replication. **TET** enzymes start their removal

</div>
<div class="why small" markdown="1">
Because DNMT1 copies the pattern, a daughter cell **inherits** which CpGs were marked. This is how a liver cell's daughters remember to be liver cells: information passed on without any change to the DNA sequence.
</div>
</div>

Note:
"CpG" is written with a p (the phosphate between the two bases) to distinguish a C followed by a G on one strand from a C·G base pair. DNMT1 is brought to half-methylated DNA behind the replication fork by UHRF1. TET1–3 oxidise 5mC to 5-hydroxymethylcytosine (5hmC) and further; the oxidised base is then diluted out at replication or removed by base excision repair (the glycosylase TDG). *DNMT3A* and *TET2* are the two genes most often mutated in clonal haematopoiesis, later in this session.

---

## Where methylation sits, and what it does

<div class="svgfile" data-file="figures/methylation_landscape.svg" data-style="max-height:240px"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- ~28 million CpGs in the genome; **70–80% are methylated**
- **CpG islands**: ~1 kb stretches rich in CpG, at about two thirds of promoters, normally **unmethylated**
- A methylated island = a gene that is **switched off**, and stays off through cell division

</div>
<div class="small" markdown="1">

| Used for | Example |
|---|---|
| Silencing repeats | L1 and *Alu* promoters kept methylated |
| X inactivation | islands on the inactive X |
| Imprinting | one parent's copy silenced: *H19 / IGF2* |
| Cell identity | each cell type has its own pattern |
| Gone wrong in cancer | *MLH1*, *BRCA1* promoters methylated |

</div>
</div>

Note:
How methylation silences: the methyl groups sit in the major groove, where they block some transcription factors and attract methyl-CpG-binding proteins (such as MeCP2) that recruit histone deacetylases, so the region ends up in closed chromatin (Day 1: histone marks). Methylation inside gene bodies does not silence; it accompanies transcription. Patterns are erased and rewritten twice per generation, in the early embryo and in the cells that will become eggs or sperm; imprinted regions escape the first wave, which is how a parent-of-origin mark survives. Cancers typically lose methylation across the genome (repeats wake up) while gaining it at particular islands. Day 3 covers how methylation is sequenced.

---

## CpG: a mutation hotspot written into the genome

<div class="svgfile" data-file="figures/cpg_deamination.svg" data-style="max-height:290px"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- Cytosine loses its amine group spontaneously, in water, hundreds of times a day per cell
- **C>T at CpG** happens **~10–15× more often** than any other single-base change
- Over evolutionary time CpGs have been mutated away: the genome has only **~1/5** of the CpGs expected by chance

</div>
<div class="why small" markdown="1">
About a third of the single-base changes that cause inherited disease are C>T at a CpG. CpG islands survive because they are **not** methylated in the germline.
</div>
</div>

Note:
Repair is not blind to T·G: the glycosylases TDG and MBD4 remove a T opposite G at CpG sites, but they are slow and the next replication often gets there first. Arginine codons (CGN) contain a CpG, which is why "Arg to something" is the commonest amino-acid change in disease databases, and why CGA → TGA (Arg → stop) is the commonest nonsense mutation. This is signature SBS1.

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

<div class="why" markdown="1">
Blood becomes a mosaic with age. In **clonal haematopoiesis**, a blood stem cell with a mutation (often in *DNMT3A* or *TET2*) outgrows its neighbours: found in **over 10% of people over 70**. In a blood-derived exome it can pass for a germline variant.
</div>

Note:
Clonal haematopoiesis of indeterminate potential (CHIP): Jaiswal et al. 2014 (NEJM); Genovese et al. 2014 (NEJM). It raises the risk of blood cancer and of heart disease. In cancer sequencing, using blood as the "matched normal" can miss or misclassify CHIP variants (especially in *TP53*, *DNMT3A*, *TET2*, *ASXL1*) as germline or tumour-derived.

---

## Variant classes: from one base to whole chromosomes

<div class="svgfile" data-file="figures/variant_classes.svg"></div>

<div class="small" markdown="1">
How short and long reads are made is Day 3. Also: **MNVs** (adjacent SNVs on the same haplotype), **repeat expansions** (e.g. *HTT* CAG ≥36 in Huntington disease), **mobile element insertions** (new *Alu* / L1 copies).
</div>

---

## Variants in real reads: what to look for

<div class="cols wide-right middle" markdown="1">
<div class="small" markdown="1">

Session 1: reads are short pieces of a person's DNA, placed where they match the reference. Now what variants look like in them.

- **Coverage** (grey histogram): how many reads overlap each base, ~30 here
- **Grey reads** match the reference; a **coloured letter** is a mismatch
- **Heterozygous**: ~half the reads show the other base. **Homozygous**: nearly all
- A few scattered mismatches = sequencing errors; a **column** of them = a real variant
- A **deletion** is a thin black line across the missing bases; an **insertion** is a purple mark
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
The next slide, and the practical, use a real family from the 1000 Genomes Project: a daughter (NA12878) and her parents, each sequenced to 30× on Illumina and aligned to GRCh38. Day 1's question applies: what is this sample? These are lymphoblastoid cell lines, so blood-derived B cells immortalised in culture. Day 3 covers how the reads are made and Day 4 the SAM fields behind the picture.

---


## A SNV and a deletion in a real family

<div class="gw-embed" data-set="family"></div>

Note:
Daughter, father and mother from the 1000 Genomes Project, shown in GW.
First button, chr11:5,227,013 (reference A). Read the coverage track first: a two-coloured bar marks a site where the reads disagree. The daughter has G in about half her reads, so she is heterozygous, 0/1; her father has none, 0/0; her mother is 0/1. So the daughter's G came from her mother. The reference base is A, so G is "the variant", yet about 7 chromosomes in 10 worldwide carry G: reference does not mean common. (This is rs713040, a synonymous change in the third codon of β-globin.)
Second button, chr11:5,212,218–5,212,221: four bases, TTGT, missing from about half the reads of the daughter and her mother and from none of her father's. The coverage dips but not to zero. Reads that end inside the deletion can show mismatches instead, because the aligner had too little sequence beyond it to open a gap. The deleted bases sit in a short TTGT repeat, so the gap could be drawn in more than one place: the "which base is missing?" slide later.
With three people you can check a genotype against inheritance: a child's two alleles must be one from each parent.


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
In a rare-disease exome (the protein-coding ~1–2% of the genome), the job is to find the **1–2 causal variants among ~25,000**.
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
Annotation tools such as **VEP** group these into **HIGH / MODERATE / LOW / MODIFIER** impact. You'll filter on them in the variant-calling block.
</div>
</div>
</div>

---

## The most famous missense variant

<div class="cols wide-left middle" markdown="1">
<div markdown="1">

**Sickle cell disease**: *HBB* c.20A>T, p.Glu7Val

- One base: **GAG → GTG**, glutamate → valine
- Glutamate is charged; valine is not. The change makes a sticky patch on the protein's surface
- Haemoglobin polymerises when deoxygenated → sickle-shaped red cells
- Homozygous → sickle cell disease. Heterozygous → **sickle cell trait**: mostly healthy, *and* protected against severe malaria

</div>
<figure class="struct"><img src="img/photo/sickle_blood_film.jpg" alt="Blood film from a person with sickle cell disease" style="max-height:330px;border-radius:6px"><figcaption>Blood film in sickle cell disease: long, curved <b>sickle cells</b> among normal round red cells. Graham Beards, CC BY-SA 3.0</figcaption></figure>
</div>

---

## Splicing variants: moving the exon boundary

<div class="cols" markdown="1">
<div markdown="1">

- Nearly every intron starts with **GT** (the donor site) and ends with **AG** (the acceptor site): Day 1
- Change one of those four bases and the spliceosome cannot use the site: the exon is skipped, or part of the intron is kept
- A variant elsewhere can **create** a new site that competes with the real one

<div class="why small" markdown="1">
A splicing variant may sit in an intron, or look "synonymous" in an exon. Its effect is on the **RNA**, so only RNA can prove it.
</div>
</div>
<div class="small" markdown="1">

Two β-thalassaemia variants in *HBB* intron 1:

| Variant | What it does |
|---|---|
| `c.92+1G>A` | destroys the donor **GT**: no normal mRNA, no β-globin |
| `c.93-21G>A` | **creates** an AG 19 bases before the real acceptor. Most mRNA keeps 19 extra bases: frameshift |

`c.92+1` = one base into the intron after coding base 92. `c.93-21` = 21 bases before coding base 93.

</div>
</div>

Note:
The second variant leaves about 10% normal splicing, so some β-globin is still made (β⁺ thalassaemia); the first leaves none (β⁰). The older names are IVS-I-1 and IVS-I-110. Beyond the GT and AG, the branch point, the polypyrimidine tract and exonic splicing enhancers all matter, which is why splice effects are now predicted with trained models such as SpliceAI and confirmed with RNA-seq.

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

Introns: `c.92+1G>A` (1 base into the intron after c.92), `c.93-21G>A`

Deletions: `c.1521_1523del` → **p.(Phe508del)** (*CFTR*, three bases gone)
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
HGVS (Human Genome Variation Society) nomenclature is maintained at hgvs-nomenclature.org. NC_000011.10 is chromosome 11 in GRCh38: the build is part of the name too.

---


## Indels in repeats: which base is missing?

<div class="svgfile" data-file="figures/indel_left_align.svg" data-style="max-height:300px"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- A read is one **A** short in a run of four. Which A was lost? There is no way to tell: every choice gives the same read
- So files need a rule. **VCF** writes the **leftmost** choice; **HGVS** names the one nearest the gene's 3′ end

</div>
<div class="why small" markdown="1">
The same indel can sit at different positions in two files, and look like two variants. Tools put indels in a standard form (**normalise**: `bcftools norm`) before comparing.
</div>
</div>

Note:
The deletion on the GW slide is a real case: four bases missing from a TTGT repeat. Another: the commonest cystic fibrosis variant removes three bases from *CFTR*. A VCF writes it at chr7:117,559,590 (leftmost); HGVS calls it c.1521_1523del (shifted towards the 3′ end); the protein name, p.Phe508del, is the same either way.


---


## Genotypes: two copies, three possibilities

<div class="cols" markdown="1">
<div markdown="1">

You have two copies of each chromosome, so at any site you carry **two alleles**. A VCF writes the reference allele as `0` and the other as `1`.

| Genotype | VCF | In the reads |
|---|---|---|
| Homozygous reference | `0/0` | all reads match the reference |
| **Heterozygous** | `0/1` | about half show the other allele |
| Homozygous alternate | `1/1` | nearly all show the other allele |

</div>
<div markdown="1">
<div class="card teal" markdown="1">
### One allele from each parent

A child's genotype is one allele from the mother and one from the father.

Father `0/0`, mother `0/1` → the child is `0/0` or `0/1`, never `1/1`.
</div>
<div class="why small" markdown="1">
Sequence a child and both parents (a **trio**) and every genotype can be checked against this rule. An allele in the child that neither parent has is a new mutation, or far more often an error.
</div>
</div>
</div>

Note:
This is the family on the last GW slide, and the rule you will apply in the practical. Whether one changed copy is enough to cause a condition (dominant) or both copies must be changed (recessive) belongs with variant interpretation, later in the module.


---

## Checkpoint

<div class="tasks" markdown="1">
<div class="task fragment" markdown="1">Name the consequence: CAG → TAG in codon 50 of a 10-exon gene. <span class="fragment">→ nonsense (stop-gained), likely NMD</span></div>
<div class="task fragment" markdown="1">A tumour has thousands of small indels in runs of A. Which repair pathway has it lost? <span class="fragment">→ mismatch repair</span></div>
<div class="task fragment" markdown="1">A melanoma genome is dominated by C>T after a T or C. What caused it? <span class="fragment">→ UV light (SBS7)</span></div>
<div class="task fragment" markdown="1">Why is a deaminated 5-methylcytosine harder to repair than a deaminated cytosine? <span class="fragment">→ it becomes T, a normal base; plain C becomes U, which is always removed</span></div>
<div class="task fragment" markdown="1">Variant allele fraction 18% in a blood exome. Three explanations? <span class="fragment">→ mosaic, clonal haematopoiesis, contamination (or artefact)</span></div>
</div>

---


<!-- .slide: class="divider practical" data-background-color="#c4553a" -->
<div class="kicker">Session 2 · Practical · 30 min</div>

## Variant consequence lab

One real family, five places in their genomes, in **IGV Desktop**: genotype them, then work out what each variant does.


---


## Part A · What does this family carry? <span class="timer" data-min="20"></span>

<div class="cols" markdown="1">
<div class="small" markdown="1">
<div class="card teal" markdown="1">
### Set up
1. In IGV choose **Human (GRCh38/hg38)**
2. *File ▸ Load from File*: select the three `.bam` files from today's download (daughter, father, mother)
3. Paste a location into the locus box
</div>

| | Gene | Go to |
|---|---|---|
| 1 | *ACTN3* | `chr11:66,560,604-66,560,644` |
| 2 | *FUT2* | `chr19:48,703,397-48,703,437` |
| 3 | *ABCC11* | `chr16:48,224,267-48,224,307` |
| 4 | *ABO* | `chr9:133,257,501-133,257,541` |
| 5 | *HERC2* | `chr15:28,120,452-28,120,492` |

<a class="btn" href="downloads/met995_day2_practical.zip" download>Download today's data · 5 MB</a>
</div>
<div class="tasks" markdown="1">
<div class="task" markdown="1">At each place, find the variant and genotype all three people: `0/0`, `0/1` or `1/1`.</div>
<div class="task" markdown="1">Is the daughter's genotype possible, given her parents'?</div>
<div class="task" markdown="1">At 1–3, zoom in until the gene track shows amino acids. Which codon holds the variant? What does the new codon code for? (Codon table: next slide. Check the gene's strand.)</div>
<div class="task" markdown="1">At 4, what kind of variant is it? What does it do to the reading frame?</div>
<div class="task" markdown="1">At 5 there are no amino acids. Why?</div>
</div>
</div>

Note:
Work through the five places before reading on. Genotypes are daughter / father / mother.

1. *ACTN3*, chr11:66,560,624 C>T: 1/1, 1/1, 1/1. + strand gene, CGA → TGA, Arg577Ter: stop-gained. rs1815739.
2. *FUT2*, chr19:48,703,417 G>A: 1/1, 1/1, 1/1. + strand, TGG → TAG, Trp154Ter: stop-gained. rs601338.
3. *ABCC11*, chr16:48,224,287 C>T: 0/0, 0/0, 0/1. − strand gene, so read the reverse complement: GGG → AGG, Gly180Arg: missense. rs17822931.
4. *ABO*, chr9:133,257,521: one extra C in the reads compared with the reference (an insertion): 0/1, 1/1, 0/0. One base in a coding exon shifts the reading frame. rs8176719.
5. *HERC2*, chr15:28,120,472 A>G: 1/1, 1/1, 0/1. It is in an intron, so there is no codon to read. rs12913832.

Every genotype is consistent with inheritance: for example at *ABO* the father can only give the insertion and the mother cannot give it, so the daughter must be 0/1.


---

## Part A · Codon table, and what to discuss

<div class="cols wide-right" markdown="1">
<div markdown="1">
<div class="card gold small" markdown="1">
### Pool the results

- All three people carry **two** stop-gained variants on **both** copies, and are healthy. How can that be?
- At *ABO* the reads have a base the reference lacks. Which is the "broken" version: theirs, or the reference's?
- Which of the five would an **exome** miss?
- Variant 5 is 21 kb from the gene it controls. How would you find out what it does?
</div>
</div>
<div class="widget-codons"></div>
</div>

Note:
*ACTN3*: α-actinin-3 is made only in fast muscle fibres and the closely related α-actinin-2 covers for it; about one person in five has no working copy. *FUT2*: people without it do not secrete blood-group sugars into saliva and the gut ("non-secretors", about one European in five) and are resistant to some norovirus strains. "Stop-gained" describes what happens to the protein, not whether a person is ill.
*ABO*: the reference carries the O version of the gene, in which a single G is missing from the coding sequence (c.261delG) and the frame is lost. Reads with the extra base are the working A or B version. So the mother, 0/0, is blood group O; the father is not; the daughter carries one of each. *ABO* is on the − strand, so the missing G appears as a C in IGV.
*ABCC11*: two copies of the T allele give dry earwax; the mother carries one. *HERC2*: this intronic variant sits in an enhancer of the neighbouring pigment gene *OCA2*; G on both copies usually means blue eyes. An exome would miss it.

---


## Part B · Something is missing <span class="timer" data-min="8"></span>

<div class="cols" markdown="1">
<div markdown="1">

Same three files. Go to the ***GSTM1*** gene:

`chr1:109,680,000-109,700,000`

At 20 kb IGV may show only coverage: zoom in a little, or raise the visibility range in *View ▸ Preferences ▸ Alignments*.

</div>
<div class="tasks" markdown="1">
<div class="task" markdown="1">One person has **no reads at all** over the gene. What kind of variant is this? Genotype?</div>
<div class="task" markdown="1">What must the daughter's genotype be? Can you *see* that in her coverage?</div>
<div class="task" markdown="1">Why are there so many coloured mismatches in everyone's reads here?</div>
</div>
</div>

Note:
The father (NA12891) is homozygous for the common GSTM1 whole-gene deletion ("GSTM1 null", ~50% of Europeans are homozygous null). The daughter must be heterozygous for the deletion, but a 50% depth drop is hard to see by eye, which is why CNV callers use statistics across many bins. The mismatches come from paralogous GSTM2/GSTM4/GSTM5 reads misplaced in this gene family: one of the copy-number-variable regions from Session 1. Read depth is the evidence for deletions.


---

## Day 2 recap

<div class="cols wide-left" markdown="1">
<div markdown="1">

- A reference is a **coordinate system**, not a healthy genome. **Build** and **naming** must match everywhere
- **BED is 0-based**, VCF/GTF/HGVS are 1-based
- Use **MANE Select** and record transcript **versions**
- **Divergent regions** defeat a single reference; a **pangenome graph** holds every version
- Each kind of DNA damage has its own **repair pathway**; a lost pathway leaves a **signature**
- **Methylated CpGs** silence genes, are copied at replication, and mutate to T
- Consequence depends on **location**, **transcript** and **mechanism** (NMD, splicing, enhancers)
- ~100 LoF variants per genome: **damaging ≠ disease**
</div>
<div markdown="1">
<div class="card plum small" markdown="1">
### Before Day 3

- Think: a sequencer reads 150 bases at a time. How would you notice that 20,000 bases are **missing** from a sample?
- Look back at the IGV practical: click a read. What does IGV tell you about it?
- Optional reading: Nurk et al. (2022) *Science* 376:44, "The complete sequence of a human genome"
</div>
</div>
</div>
