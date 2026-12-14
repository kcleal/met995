+++
title: Overview of Genomics III
footer: MET995 Next Generation Sequencing I · Day 3 · Overview of Genomics III
+++

<!-- .slide: class="title" -->
<div class="cols wide-left middle" markdown="1">
<div markdown="1">
<div class="kicker">MET995 · Day 3 of 4</div>

# Overview of Genomics III

<p class="sub">Sequencing technologies: how a tube of DNA becomes reads, what each machine gets right and wrong, and what variants look like in the result.</p>

<div class="chips"><span class="chip">Illumina</span><span class="chip">Element · MGI · Ultima</span><span class="chip">PacBio HiFi</span><span class="chip">Oxford Nanopore</span><span class="chip">base modifications</span><span class="chip">single-cell · spatial · ctDNA</span><span class="chip">SVs in reads</span></div>
</div>
<figure class="struct"><img src="img/photo/novaseq_flowcell.jpg" alt="An Illumina NovaSeq flow cell" style="border-radius:8px"><figcaption>An Illumina NovaSeq flow cell: billions of DNA fragments are read in these four lanes. Ciro Santilli, CC BY-SA 4.0</figcaption></figure>
</div>

---

## Day 2 in pictures

<div class="pictures-only" markdown="1">
<div class="cols middle" markdown="1">
<div class="svgfile" data-file="figures/pangenome_graph.svg" data-style="max-height:230px"></div>
<div class="svgfile" data-file="figures/mapq_repeats.svg" data-style="max-height:230px"></div>
</div>
<div class="cols middle" markdown="1">
<div class="svgfile" data-file="figures/signatures_exposure.svg" data-style="max-height:230px"></div>
<figure><img src="img/seq/browser_het_snp.png" alt="" style="max-height:230px"></figure>
</div>
</div>

Note:
A reminder of Day 2. The labels are hidden on purpose: what does each picture show? Top left, a pangenome graph, where a variant is an alternative path. Top right, the three cases from the mapping quality slide: unique sequence, two copies in the reference, and a copy missing from the reference. Bottom left, four mutational signatures (ageing, UV light, tobacco smoke, loss of homologous recombination). Bottom right, a heterozygous variant in aligned reads.

---

## Today

<div class="cols" markdown="1">
<div class="card teal" markdown="1">
### Session 1
**How sequencers work**

- Sanger, then the massively parallel idea
- Libraries, indexes, and Illumina in detail
- Other short-read platforms
- Long reads: PacBio HiFi and Oxford Nanopore
- Error profiles and base modifications
- Practical: *Which platform made these reads?*
</div>
<div class="card coral" markdown="1">
### Session 2
**What to sequence, and what variants look like**

- Panels, exomes, genomes; enrichment and depth
- RNA, single cells, tissue sections, cell-free DNA
- SNVs and indels in real reads
- Structural variants: how reads give them away
- Practical: *Design a sequencing strategy*
</div>
</div>

<div class="why" markdown="1">
Day 2 ended with variants as records in a table. Today is where the reads behind them come from, and what a variant looks like in those reads. Day 4 opens the files and runs the workflow.
</div>

---

<!-- .slide: class="divider" data-background-color="#1f6468" -->
<div class="kicker">Session 1 · Lecture</div>

## How sequencers work

Every dataset in this module began as a tube of DNA. Three ways to read it, and what each one gets wrong.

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


<div class="why" markdown="1">
Sanger reads one fragment per capillary. Everything since reads **millions of fragments side by side**, and needs three things: a **library** (fragments with known ends), a **signal** from each fragment, and a surface to read them all at once.
</div>

---

## Making a library

<div class="widget-anim" data-anim="library"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- *Tagmentation* does the first two steps at once: a transposase cuts the DNA and attaches adapters
- With plenty of DNA (about 1 µg) the PCR step can be skipped: a **PCR-free** library
</div>
<div class="why small" markdown="1">
Three things in every file you will open come from this step: **adapter** sequence at read ends, the **distance between the two reads of a pair** (the insert size), and **PCR duplicates** (copies of one molecule counted as several).
</div>
</div>

Note:
P5 and P7 are the names of the two short sequences that bind the oligos on an Illumina flow cell. Other platforms use the same design with their own adapter sequences. If the insert is shorter than the read length, the read runs through the insert into the adapter on the far side: that is the "adapter content" in a QC report (Day 4). PCR-free libraries are standard for clinical whole genomes; exomes, panels, low-input and cell-free DNA libraries all need PCR. The finished molecule is also in `figures/library_molecule.svg` as a still picture.

---

## Indexes: many samples on one run

<div class="cols" markdown="1">
<div markdown="1">

- One large flow cell gives enough reads for about **60 human genomes at 30×**, or thousands of panels
- So samples are **pooled** (multiplexed): each library gets its own index, the pool is sequenced together
- The indexes are read in short extra reads. Software then sorts every read into a per-sample file: **demultiplexing**
- **Unique dual indexes**: each sample has its own pair (i5 + i7), used by no other sample
</div>
<div markdown="1">
<div class="card coral" markdown="1">
### Index hopping

- On patterned flow cells, a small share of molecules (roughly 0.1–1%) pick up the **index of another sample** in the pool
- With unique dual indexes a hopped read has a pair of indexes that matches no sample, so it is **thrown away** instead of landing in the wrong file
</div>
<div class="why small" markdown="1">
A read filed under the wrong sample looks like low-level contamination. It matters most where the real signal is small: tumours, mosaics, cell-free DNA.
</div>
</div>
</div>

Note:
NovaSeq X 25B flow cell: about 26 billion clusters, up to 8 Tb of 2 × 150 bp data. Demultiplexing software: Illumina BCL Convert (formerly bcl2fastq). The output is the pair of FASTQ files per sample that Day 4 starts from. Single-cell and spatial methods (Session 2) use the same trick at a second level: a barcode per cell or per position, inside the read.

---

## Illumina: one molecule becomes a cluster

<div class="widget-anim" data-anim="cluster"></div>

<div class="cols small" markdown="1">
<div markdown="1">

- A single molecule is far too faint to photograph. A thousand copies in one spot, all lighting up together, are not
- Newer flow cells are **patterned**: billions of tiny wells in a grid, one cluster per well, so clusters can be packed closer
</div>
<div class="why" markdown="1">
Each cluster started as **one library molecule**, so each cluster gives **one read** (or one pair). The number of clusters on a flow cell is the number of reads you get.
</div>
</div>

Note:
Patterned flow cells (NovaSeq, NovaSeq X) use a faster variant called exclusion amplification, but the result is the same: a clonal cluster per well. Occasionally one library molecule seeds two neighbouring wells, giving a second kind of duplicate read that did not come from PCR in the library.

---

## Illumina: sequencing by synthesis

<div class="widget-anim" data-anim="sbs"></div>

<div class="cols small" markdown="1">
<div markdown="1">

- Every cluster on the flow cell goes through the same cycle at the same time: **billions of reads in parallel**
- The usual mistake is calling the **wrong base**, a substitution: about 1 base in 1,000
</div>
<div class="q" markdown="1">
Why is one cycle exactly one base, even in a run like AAAA?
<span class="fragment"><br>→ the blocker: nothing more can be added until it is removed, so a run of four A's takes four cycles and its length is counted, not estimated</span>
</div>
</div>

Note:
The chemistry is called reversible-terminator sequencing: each nucleotide carries a dye and a blocking group, and both can be removed. Everything in the animation happens to all ~1,000 strands of a cluster together; the camera sees the cluster as one coloured spot. A NovaSeq X run yields up to ~16 Tb.

---

## Illumina: what limits a read

<div class="cols three" markdown="1">
<div class="card teal small" markdown="1">
### Copying
Library PCR and cluster growth copy some sequences better than others. Very **GC-rich or AT-rich** DNA ends up with low coverage.

A mistake made in an early copy is in every later copy of that molecule.
</div>
<div class="card gold small" markdown="1">
### Colours
Four dyes, one per base, need four images per cycle. Most current machines use **two colours**: each base is a combination, and **G is "no signal"**.

A cluster that has died also gives no signal, so it reads as **GGGGGG…** with high quality.
</div>
<div class="card coral small" markdown="1">
### Staying in step
In each cycle a few copies in a cluster fail to extend, or extend twice. The cluster drifts **out of phase** and the colours mix.

This sets the limit of about **150–300 bases**, and is why read 2 is usually a little worse than read 1.
</div>
</div>

<div class="q small" markdown="1">
Many reads in a FASTQ end in a long run of G with good quality scores. A real sequence?
<span class="fragment"><br>→ almost certainly dark clusters on a two-colour machine. Trimming tools have a "poly-G" option for exactly this.</span>
</div>

Note:
Two-colour chemistry: NextSeq, NovaSeq 6000 and NovaSeq X; MiSeq and HiSeq were four-colour. The newest MiSeq i100 and some iSeq models use one dye with chemistry steps between images. Errors are also more common after particular motifs (e.g. GGC); these are systematic, which matters later in this session.

---

## Paired-end reads

<div class="widget-anim" data-anim="paired"></div>

<div class="cols three small" markdown="1">
<div markdown="1">**Repeats** (Day 1): if one read falls in an *Alu*, its mate in unique DNA anchors it.</div>
<div markdown="1">**Structural variants** (Day 2): pairs too far apart, too close, or facing the wrong way. Session 2 goes through each.</div>
<div markdown="1">**Duplicates**: two pairs with identical positions at both ends are probably copies of one molecule.</div>
</div>

Note:
The fragment (insert) is roughly 300–500 bp, so the two 150-base reads should align about that far apart, facing each other, with unread DNA between them. A 30× genome is roughly 300 million read pairs. Day 4 shows where the pairing is recorded in the alignment file (FLAG, mate position, template length).

---

## Other short-read platforms

<div class="small" markdown="1">

| Platform | How a base is read | What is different |
|---|---|---|
| **Illumina** (NovaSeq X, NextSeq, MiSeq) | One blocked, dye-labelled base per cycle, on PCR clusters | Market leader; the default for clinical genomes and exomes in the UK |
| **MGI / Complete Genomics** (DNBSEQ) | The same idea, on **DNA nanoballs**: each library molecule is a circle copied end to end into a ball | Every copy is made from the original circle, so a copying error is not copied again. Fewer duplicates, little index hopping |
| **Element** (AVITI) | **Avidity**: a dye-carrying particle binds many copies at once to show the base; unlabelled bases then extend the strand | Very high base quality (most bases Q40 or better); low running cost on a benchtop |
| **Ultima** (UG100) | **Flow**: only one kind of nucleotide is offered at a time, unblocked, on a spinning silicon wafer. A run such as AAAA is added in one go and its length judged from signal strength | Very cheap per genome; single reads of ~300 bases; errors in homopolymer length |
| **Roche** (AXELIOS 1) | **Sequencing by expansion (SBX)**: the DNA is first copied into a much longer stand-in molecule with a bulky reporter for each base, which is then read through a nanopore | Launched in 2026. Very fast: a human genome in a few hours. Built for high-throughput clinical labs |

</div>

<div class="why" markdown="1">
All of them produce the same thing: FASTQ files of short reads. The analysis is the same too (Day 4). What differs is **cost, read length, and which errors to expect**.
</div>

Note:
DNA nanoballs are made by rolling-circle amplification: the polymerase goes round the circle many times, always copying the original template. Element also uses rolling-circle copies ("polonies") on its flow cell. Ultima's output is single-end, so there is no read pair to help with structural variants. Roche's stand-in molecule is called an Xpandomer: because its reporters are large and well separated, the nanopore signal is much cleaner than for native DNA, at the cost of reading a copy and not the original molecule (so no base modifications). All of these have been run on HG008, the sample used later today, so they can be compared directly.

---

## PacBio: the library is a closed loop

<div class="svgfile" data-file="figures/pacbio_library.svg"></div>

<div class="cols small" markdown="1">
<div markdown="1">

- The same idea as an Illumina library, **known sequence added to both ends**, but the adapters are hairpins
- No amplification on the instrument either: no clusters. **One molecule, one well, one read**
</div>
<div class="why" markdown="1">
Because the loop has no end, the polymerase reads the forward strand, a hairpin, the reverse strand, the other hairpin, and round again. The next slide shows why that matters.
</div>
</div>

Note:
The loop is called a SMRTbell. Preparation takes a few micrograms of high-molecular-weight DNA: shear, repair the ends, ligate the hairpin adapters, digest anything that did not become a closed loop, and select for size. Samples can be given barcodes in the adapters, as with Illumina indexes. Because nothing is copied by PCR, chemical modifications on the bases are still there when the molecule is sequenced (later this session).

---

## Long reads I: PacBio HiFi

<div class="widget-anim" data-anim="hifi"></div>

<div class="cols small" markdown="1">
<div markdown="1">

- **Single-molecule, real-time (SMRT)** sequencing: no amplification, no cycles. One polymerase is simply watched as it works
- A SMRT cell has **25 million** such wells
</div>
<div markdown="1">

- The trade-off: a polymerase only lasts so long. **Longer inserts get fewer passes**, which is why HiFi reads are 15–25 kb and not 100 kb
</div>
</div>

Note:
The wells are zero-mode waveguides (ZMWs): holes about 100 nm across, narrower than the wavelength of light, so light cannot travel up them and only the bottom few nanometres are illuminated. The consensus step is called circular consensus sequencing (CCS); a real HiFi read uses ten or more passes, not the four drawn. Instruments: Revio (25 million ZMWs per SMRT cell, about a 30× human genome per cell) and the smaller Vega. A still version of this picture is in `figures/hifi_ccs.svg`.

---

## PacBio HiFi: what you get

<div class="cols" markdown="1">
<div markdown="1">

- **15–25 kb reads at >99.9% accuracy**: long and accurate in the same read
- Remaining errors are mostly small **indels in homopolymers**
- The polymerase **slows down at modified bases**, so DNA methylation comes with every run
- About one 30× human genome per SMRT cell; cost per genome several times that of short reads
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

## Nanopore: the library carries its own motor

<div class="svgfile" data-file="figures/nanopore_library.svg"></div>

<div class="cols small" markdown="1">
<div markdown="1">

- Again **adapters on both ends**, but here the adapter's job is to deliver the strand to a pore and control its speed
- The quickest kits use a transposase to cut and attach adapters in one step: **a library in about ten minutes**
</div>
<div class="why" markdown="1">
Without the motor, DNA would shoot through the pore far too fast to read. The motor ratchets it through at about 400 bases per second, and the next slide shows what the pore senses as it passes.
</div>
</div>

Note:
The standard (ligation) preparation takes about an hour and around a microgram of DNA: repair the ends, add a single A overhang, ligate the adapter. The rapid (transposase) kit is faster but cuts the DNA, so reads are somewhat shorter. For the longest reads the limit is the extraction, not the library: pipetting alone breaks very long molecules. RNA can be prepared the same way and sequenced directly, without making cDNA. As with PacBio, no PCR means base modifications survive.

---

## Long reads II: Oxford Nanopore

<div class="widget-anim" data-anim="nanopore"></div>

<div class="cols small" markdown="1">
<div markdown="1">

- The **original strand** of DNA, or **RNA**, is read: nothing is copied
- **Read length = molecule length**: routinely 10–100 kb, the longest over 1 Mb. The limit is how gently the DNA was extracted
</div>
<div class="why" markdown="1">
Typical errors are small **insertions and deletions**, mostly in homopolymers and short repeats, for the reason the animation shows.
</div>
</div>

Note:
A flow cell holds thousands of pores (MinION about 2,000; PromethION about 10,000), each reading one molecule after another at roughly 400 bases per second. The current R10.4.1 pore has two narrow points, which helps with homopolymers. The raw signal is saved (POD5 files) and can be basecalled again later with a better model; basecalling is done on GPUs with ONT's Dorado software, with "fast", "hac" and "sup" models trading speed for accuracy. A still version of this picture is in `figures/nanopore_signal.svg`.

---

## Nanopore: what the design allows

<div class="cols four" markdown="1">
<div class="card teal small" markdown="1">
### Ultra-long reads
With careful extraction, half the data can be in reads over **100 kb**. These crossed the centromeres and finished the T2T genome (Day 2).
</div>
<div class="card gold small" markdown="1">
### Real time
Reads arrive while the run continues. **Adaptive sampling**: software reads the first few hundred bases, and if the molecule is not wanted, reverses the voltage and **ejects** it. Targeting with no lab step.
</div>
<div class="card coral small" markdown="1">
### Native molecules
**Modified bases** change the current, so 5mC and others are read directly. **Direct RNA**: the RNA itself, with its modifications and poly-A tail, no conversion to cDNA.
</div>
<div class="card plum small" markdown="1">
### Any scale
From a USB-powered MinION to a PromethION running 48 flow cells. Outbreak sequencing in the field; a diagnostic genome in **hours**.
</div>
</div>

<div class="why" markdown="1">
Per-read accuracy is now above 99%, lower than Illumina or HiFi, and it has changed with every pore and basecaller release. For any Nanopore dataset, check the **chemistry and basecaller version** before you judge its errors.
</div>

Note:
Records: a rapid nanopore genome diagnosed a critically ill patient in under 8 hours (Gorzynski et al. 2022, NEJM). "Duplex" reads sequence both strands of one molecule and combine them, reaching about Q30. Adaptive sampling enriches a target roughly 5–10 fold, because rejected molecules still occupy the pore briefly.

---

## Every platform has its own errors

<div class="small" markdown="1">

| | Typical error per base | Mostly | Where |
|---|---|---|---|
| **Illumina** | ~0.1–0.5% | substitutions | read ends, read 2, after some motifs, GC-extreme DNA; poly-G tails |
| **Element** | below 0.1% | substitutions | as Illumina, less often |
| **Ultima** | ~0.1–1% | indels | homopolymers |
| **PacBio HiFi** | ~0.1% or less | indels | homopolymers |
| **Nanopore** (R10.4.1) | ~1% | indels, some substitutions | homopolymers, short tandem repeats, some methylated motifs |

</div>

<div class="cols" markdown="1">
<div class="card teal small" markdown="1">
### Random errors
A different base is wrong in each read. At 30× depth, one read disagrees and 29 outvote it. **More depth fixes it.**
</div>
<div class="card coral small" markdown="1">
### Systematic errors
The same base is wrong in many reads, because the sequence itself causes the error. It looks like a variant, and **more depth makes it look more convincing**.
</div>
</div>

<div class="why small" markdown="1">
This is why variant callers are trained or tuned **per platform**, and why a call in a homopolymer or a repeat deserves a second look whatever the quality score says.
</div>

Note:
Figures are rounded and change with each chemistry release; treat them as orders of magnitude. Phred quality scores (Day 4) express the same numbers on a log scale: Q20 = 1%, Q30 = 0.1%, Q40 = 0.01%. A second sequencing technology is a good check on a doubtful call precisely because its systematic errors fall in different places.

---

## Three platforms, one locus

<div class="gw-embed" data-set="platforms"></div>

Note:
The same sample throughout (the HG008 tumour, introduced in Session 2), in three tracks: Illumina 2 × 150 bp at ~40×, PacBio Revio HiFi at ~30×, Oxford Nanopore R10.4.1 at ~30×. Reading the display was introduced on Day 2: grey bars are reads, the histogram is coverage, coloured letters are mismatches, gaps and purple marks are deletions and insertions inside a read.

- Read length: the same depth of coverage, in very different pieces. It takes about 100 short reads to cover one HiFi read; some Nanopore reads are longer than the window.
- An SNV: all three agree. For a single-base change in unique sequence the platform hardly matters, which is why short reads remain the workhorse for small variants.
- A homopolymer (twelve A's): every Illumina read matches the reference; about one HiFi read in five is a base out; about four Nanopore reads in five are, and they disagree with each other about the length of the run. No variant is present here: this is error, and it is systematic.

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
Other modifications: 5hmC (brain, stem cells), 6mA (mainly bacteria), and many RNA modifications such as m6A. MGMT promoter methylation predicts response to temozolomide in glioblastoma. 5mC = a methyl group on carbon 5 of cytosine, added by DNMT enzymes; DNMT1 copies the pattern onto the new strand after replication. Imprinting disorders: Beckwith–Wiedemann, Silver–Russell, Prader–Willi, Angelman. Tissue-of-origin from methylation is the basis of several cell-free DNA tests (Session 2).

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

## Checkpoint

<div class="tasks" markdown="1">
<div class="task fragment" markdown="1">Why does base quality fall towards the end of an Illumina read? <span class="fragment">→ the ~1,000 copies in a cluster drift out of step, blurring the signal</span></div>
<div class="task fragment" markdown="1">One pass of a PacBio polymerase is ~88% accurate; a HiFi read is >99.9%. How? <span class="fragment">→ the same molecule is read many times round a circle; random errors are outvoted</span></div>
<div class="task fragment" markdown="1">A caller reports a 1-base deletion in a run of twelve T's, in Nanopore data, in 40% of reads. Your first thought? <span class="fragment">→ a systematic homopolymer error until shown otherwise: check another platform</span></div>
<div class="task fragment" markdown="1">Two samples in one pool. Sample A carries a variant; a trace of it appears in sample B. Name a cause that happened inside the sequencer. <span class="fragment">→ index hopping (unique dual indexes remove it)</span></div>
</div>

---

<!-- .slide: class="divider practical" data-background-color="#c4553a" -->
<div class="kicker">Session 1 · Practical · 20 min</div>

## Which platform made these reads?

One tumour, one region, three sequencers. The track names have been removed.

<a class="btn ghost" style="color:white !important;border-color:white" href="genome-explorer.html?view=mystery-reads" target="_blank">Open the reads in GW</a>

---

## Your turn <span class="timer" data-min="20"></span>

<div class="cols wide-left" markdown="1">
<div class="tasks small" markdown="1">
<div class="task" markdown="1">**The reads.** Tracks **A**, **B** and **C** are Illumina, PacBio HiFi and Nanopore, in some order. Which is which? Give **two** pieces of evidence for each.</div>
<div class="task" markdown="1">**Measure.** Click a read to see its details. Roughly how long are the reads in each track? What is the longest read you can find?</div>
<div class="task" markdown="1">**Homopolymers.** The second view shows two runs of T. Which track disagrees with the reference most, and how? **One** of the two runs holds a real variant: which, and how do you know?</div>
<div class="task" markdown="1">**A real variant.** The third view is *KRAS* G12V. What fraction of reads carry it in each track? Do the platforms agree?</div>
<div class="task" markdown="1">**Modified bases.** In the fourth view, which tracks show methylation marks? Why does the other one show none?</div>
</div>
<div markdown="1">
<a class="btn" href="genome-explorer.html?view=mystery-reads" target="_blank">Open GW</a>

<div class="card teal small" markdown="1">
### Moving around in GW

- Buttons along the top switch view
- Scroll or drag to pan; arrow keys up and down to zoom
- Click a read for its name, length and position
- Click the viewer, type `/` then a position to jump
</div>
</div>
</div>

Note:
Answers (try it first).

1. A is Nanopore, B is Illumina, C is PacBio HiFi. Illumina: every read is 150 bases and reads come in pairs. HiFi: reads of 10–25 kb, similar to one another in length, very few differences from the reference. Nanopore: the widest spread of lengths, including the longest reads, and many small gaps and insertions scattered along each read.
2. Illumina 150 bases; HiFi 3–34 kb, typically about 18 kb; Nanopore from about 200 bases to 111 kb, typically about 29 kb.
3. Nanopore (track A). In the left-hand run (thirteen T's) about two thirds of its reads are a base or two short or long, and they disagree with each other; HiFi is off in about one read in five; Illumina matches the reference in every read. That is error. In the right-hand run (ten T's) nearly every read in all three tracks has the same one-base deletion: a real variant, on both chromosome copies. The test is agreement: a real variant shows the same change on every platform, in a fraction that makes sense (about half the reads, or all of them, for an inherited variant).
4. Roughly half to three quarters of reads in each (A about 27 of 35, B 44 of 66, C 22 of 43). The differences are sampling, with only 35–65 reads each; all three show the same base change. For a single-base change in unique sequence the platform does not matter.
5. HiFi and Nanopore both carry methylation calls (stored with the reads). Illumina cannot: its library was copied by PCR and by cluster amplification, and copies do not carry the methyl groups. Seeing methylation with short reads needs a conversion step (bisulfite or EM-seq) before the library is made.

---

## Debrief

<div class="cols" markdown="1">
<div markdown="1">

- What was the **quickest** way to tell the three apart?
- In the homopolymer, how did you decide it was **error and not a variant**?
- The SNV looked the same in all three. So why would anyone pay for long reads?
- What would the Illumina track look like if the library had been **PCR-free**? <span class="fragment">→ the same: the clusters are still copies. Methylation is lost either way</span>
</div>
<div class="why" markdown="1">
You have just done by eye what a variant caller has to be told: **which machine made the reads**, and so which disagreements with the reference to trust.
</div>
</div>

---

<!-- .slide: class="divider" data-background-color="#264653" -->
<div class="kicker">Break · 15 min</div>

## Coffee break

After the break, Session 2: *What to sequence, and what variants look like*.

---

<!-- .slide: class="divider" data-background-color="#1f6468" -->
<div class="kicker">Session 2 · Lecture</div>

## What to sequence, and what variants look like

Choosing the assay comes first. Then the same tumour and normal you will use for coursework, one variant type at a time.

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
All four usually start from **bulk** tissue: millions of cells averaged (Day 1: every assay is a slice). Next: how a target is pulled out, how deep to sequence, and assays that change **what is sampled**: single cells, tissue sections, DNA floating in blood.
</div>

---

## Target enrichment: capture or amplicon

<div class="svgfile" data-file="figures/target_enrichment.svg"></div>

<div class="cols small" markdown="1">
<div markdown="1">

- Typically **60–80% of reads on target**; the rest are wasted
- A bait still binds a fragment that carries a variant, so new variants are found
- Baits cannot tell **near-identical genes** apart (Day 1)
</div>
<div markdown="1">

- Works from **tiny or damaged** samples: fixed tissue, cell-free DNA
- A variant **under a primer** can stop one allele amplifying: *allele dropout*
- Copies of one molecule look identical, so duplicates cannot be marked. **UMIs** (later this session) solve that
</div>
</div>

Note:
Exome kits use hundreds of thousands of baits, each about 120 bases, and different kits target slightly different regions: always record which kit was used, because its BED file (Day 4) defines where a variant could have been seen at all. A third route needs no lab step: nanopore adaptive sampling (Session 1). CRISPR–Cas9 cutting followed by long-read sequencing is used for repeat expansions.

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
The next slide shows the statistics behind the first row of the table.

---

## Why depth matters: sampling a heterozygote

<div class="widget widget-depth" data-depth="10"></div>

<p class="small muted">Each read samples one of the two chromosome copies at random, like a coin flip. At low depth, a real heterozygote can easily show too few ALT reads to call. Drag the sliders.</p>

Note:
At 10× with a 3-read minimum, ~5.5% of true hets would be missed; at 30× it's negligible. This is the statistical reason behind the depth targets on the previous slide. Callers use genotype likelihoods rather than a hard cut-off, but the intuition is the same.

---

## Sequencing RNA

<div class="cols three" markdown="1">
<div class="card teal small" markdown="1">
### Short-read RNA-seq
RNA is copied into **cDNA**, fragmented and sequenced on Illumina.

- First choose which RNA: **poly-A selection** (mRNA) or **rRNA depletion** (everything else, including degraded samples)
- 20–50 million reads per sample
- Result: **counts per gene**
</div>
<div class="card plum small" markdown="1">
### Long-read cDNA
A whole transcript, from cap to tail, in **one read** (PacBio or Nanopore).

- No guessing which exons go together: the **isoform** is read directly (Day 1: alternative splicing)
- Fewer reads, so less precise counts
</div>
<div class="card coral small" markdown="1">
### Direct RNA
Nanopore only: the **RNA molecule itself** goes through the pore.

- Modified bases (e.g. m6A) and poly-A tail length
- Lower yield and accuracy than cDNA
</div>
</div>

<div class="why" markdown="1">
For a genome scientist RNA is also **evidence about DNA variants**: does a splice variant change splicing, is one allele silent, has a rearrangement fused two genes? Expression analysis itself is in MET998.
</div>

Note:
Ribosomal RNA is over 80% of the RNA in a cell, so it has to be removed or avoided. "Stranded" library kits keep track of which DNA strand the RNA came from. Short RNA reads that cross an exon–exon junction do not match the genome in one piece, which is why RNA needs its own aligners (Day 4).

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

## Spatial transcriptomics: what the data look like

<figure class="struct"><img src="img/photo/visium_mouse_brain.png" alt="A mouse brain section: stained tissue, expression of two genes at each spot, and spots grouped by expression profile" style="max-height:330px;border-radius:8px"><figcaption>One section of mouse brain on a capture slide: 2,702 spots of 55 µm, about 32,000 genes measured at each. Drawn from the 10x Genomics Visium "Mouse Brain Section (Coronal)" demonstration dataset, CC BY 4.0</figcaption></figure>

<div class="cols small" markdown="1">
<div markdown="1">

- ***Hpca*** is switched on in the hippocampus; ***Mbp*** (myelin) follows the white-matter tracts
- Grouping spots by their **whole expression profile**, with no knowledge of position, redraws the brain's anatomy
</div>
<div class="why" markdown="1">
Each dot is a sequencing library of its own, told apart by a barcode: the same trick as sample indexes, used for **position**.
</div>
</div>

Note:
The grouping is a simple one (k-means on the main axes of variation of 2,000 variable genes); the methods used in practice are covered in MET998. The picture is made by `src/figures/spatial_visium.py`.

---

## ChIP-seq and ATAC-seq: reading the state of chromatin

<div class="svgfile" data-file="figures/chip_atac.svg"></div>

<div class="cols small" markdown="1">
<div markdown="1">

**ChIP-seq**: where does one protein sit?

- Fix proteins to the DNA they are touching, fragment the chromatin
- An **antibody** pulls out one chosen protein, and the DNA stuck to it
- Sequence that DNA: reads pile up where the protein was bound
</div>
<div markdown="1">

**ATAC-seq**: where is the DNA accessible?

- Add a **transposase** carrying sequencing adapters to intact nuclei
- It can only cut and paste where DNA is not wrapped up
- Sequence what it tagged: reads pile up at active promoters and enhancers (Day 1)
</div>
</div>

Note:
Neither assay finds variants: the sequence of the reads is only used to place them on the genome, and the result is the height of the pile at each position. ChIP-seq needs a good antibody and a control ("input") library to show what the pile-up looks like without one; CUT&Tag is a newer variant that works on far fewer cells. The same antibody approach with an antibody to a histone mark (Day 1: H3K27ac, H3K4me3, H3K27me3) maps active and silenced regions. ATAC-seq works from about 50,000 cells, or on single cells. Analysing these data is MET998.

---

## The library decides what a read means

<div class="small" markdown="1">

| Assay | What is put into the library | A pile of reads means |
|---|---|---|
| **WGS, exome, panel** | the DNA itself | sequence and variants |
| **RNA-seq** | RNA, as cDNA | this gene is expressed |
| **ChIP-seq, CUT&Tag** | DNA attached to one chosen protein | a transcription factor binds here, or a histone carries this mark |
| **ATAC-seq** | DNA a transposase can reach | chromatin is open here |
| **Hi-C** | pairs of DNA segments that were touching in the nucleus, joined together | these two places are close in 3D: loops and TADs (Day 1) |
| **Bisulfite, EM-seq** | DNA with unmethylated C converted | this C was methylated (Session 1) |

</div>

<div class="why" markdown="1">
The sequencer and the files are the same every time. What changes is the experiment done **before** the library is made. Analysing these is MET998; here the point is that "sequencing" is a way of **counting DNA molecules**, whatever they stand for.
</div>

Note:
Hi-C read pairs also carry long-range information about the genome itself: they are used to order assembled contigs into chromosomes, to phase variants, and to find large rearrangements (a translocation shows up as contact between two chromosomes). HG008 has Hi-C data for exactly this reason.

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

<!-- .slide: class="divider" data-background-color="#1f6468" -->
<div class="kicker">Session 2 · Lecture, continued</div>

## What variants look like in reads

A variant call is a claim about a sample. The reads are the evidence.

---

## Our data: one tumour, one normal

<div class="cols" markdown="1">
<div markdown="1">

**GIAB HG008**, your coursework dataset. **What is this sample?**

- The **tumour** is a cell line grown from a pancreatic cancer: nearly pure cancer cells, after many passages in culture
- The **normal** is duodenal tissue from the same patient: a mixture of cell types
- Both were sequenced on many platforms. We use Illumina (short reads) and PacBio HiFi (long reads); this morning's practical was the tumour
</div>
<div markdown="1">
<div class="card teal" markdown="1">
### Reading the next slides

- In **both** samples: **germline**, inherited
- In the tumour only: **somatic**, it arose in the cancer
- A real variant is a **column** of reads that disagree with the reference; a single odd base is an error
</div>
<div class="why small" markdown="1">
Expect allele fractions other than 50% and 100% in the tumour: its chromosomes are gained and lost (Day 1).
</div>
</div>
</div>

Note:
Variants come from the NIST HG008-T somatic draft benchmarks (small variants v0.4, SVs v0.6). Reads are downsampled to ~40× (Illumina) and ~30× (HiFi). HG008 is a Genome in a Bottle reference sample: data and draft benchmark variant sets are public, which is why a real cancer genome can be used for teaching.

---

## SNVs and indels: tumour vs normal

<div class="gw-embed" data-views="kras,tp53,smad4"></div>

Note:
Three of the four classic pancreatic cancer genes, all somatic (none in the normal):

- KRAS c.35G>T p.Gly12Val: chr12:25,245,350 C>A on the + strand because KRAS is on the − strand. ~70% of tumour reads (more mutant copies than wild-type).
- TP53 c.395A>C p.Lys132Thr: 100% of tumour reads, and tumour depth is half the normal's: one copy mutated, the other lost (loss of heterozygosity, LOH).
- SMAD4 c.153dup p.Asp52ArgfsTer2: a 1 bp insertion (GW draws insertions as purple I); frameshift, again ~100% with LOH.

The fourth gene, CDKN2A, is on the next slide: deleted outright. "Two hits" (Knudson) for each tumour suppressor.

---

## Structural variants: the sample is rearranged

<div class="svgfile" data-file="figures/sv_overview.svg"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- A **structural variant (SV)** changes 50 bp or more: a block of sequence is lost, gained, copied, flipped or moved
- The reads come from the **sample's** chromosome, but the aligner can only place them on the **reference**
</div>
<div class="why small" markdown="1">
So an SV never appears as a neat picture. It appears as reads that **do not fit**: pairs in the wrong place, reads that stop matching half-way, depth that changes. The next slides take one type at a time.
</div>
</div>

Note:
Read each panel top to bottom: reference above, this sample's chromosome below, ribbons joining the blocks they share. Deletion: B is gone and A now touches C. Insertion: new sequence X sits between A and C. Duplication (tandem): B is there twice in a row. Inversion: B is present but back to front. Translocation: chr12 and chr15 have swapped ends. The new joins (A next to C, B next to B, and so on) are the breakpoints, and reads that cross a breakpoint are the evidence.

---

## How reads give an SV away

<div class="cols wide-left" markdown="1">
<div class="svgfile" data-file="figures/sv_clues.svg"></div>
<div class="small" markdown="1">

Three kinds of evidence:

1. **Discordant pairs**: the two mates align at a distance or in an orientation the library cannot produce
2. **Soft-clipped (split) reads**: a read crosses a breakpoint, so only part of it matches here. The aligner **clips** the rest: the bases are kept but marked as not aligned. If the clipped part matches somewhere else, that is recorded as a second alignment of the same read
3. **Depth**: more or fewer reads than the neighbours

<div class="why" markdown="1">
Long reads usually cross the whole event, so one read shows it directly.
</div>
</div>
</div>

Note:
A soft clip is not an error message: the bases are real and kept in the BAM, the aligner is just saying "this part of the read does not belong at this position". Clips that all start at exactly the same base, in many reads, mark a breakpoint. Clips scattered at random are usually adapter or low-quality tails. Insert size for an Illumina library is ~300–500 bp, so a pair mapping 20 kb apart cannot come from the reference arrangement. Day 4 shows how the alignment file records each of these: the clip in the CIGAR string, the second alignment as a "supplementary" record, the pair's distance and orientation in the mate fields.

---

## Deletion

<div class="svgfile" data-file="figures/sv_del.svg"></div>

<div class="cols three small" markdown="1">
<div markdown="1">**Pairs** straddling the join align **too far apart**: by the length of the deleted block.</div>
<div markdown="1">**Split reads** are clipped exactly at the edge of B; the clipped part aligns at the far edge.</div>
<div markdown="1">**Depth** over B falls: by half if one chromosome copy has the deletion, to zero if both do. A **long read** aligns in two pieces with B missing.</div>
</div>

Note:
Top: the sample's chromosome, with A joined directly to C. Middle: where each of those reads lands on the reference. The pair was ~250 bp apart in the sample; on the reference B is still there, so the mates end up 250 bp plus the length of B apart. A long read is often written as one alignment with a long gap in it instead of two pieces.

---

## Insertion

<div class="svgfile" data-file="figures/sv_ins.svg"></div>

<div class="cols three small" markdown="1">
<div markdown="1">**Pairs**: a mate that falls inside the new sequence has nowhere to align (or aligns to another copy of it, if X is a repeat such as an Alu).</div>
<div markdown="1">**Split reads** are clipped at one position, from both sides. The clipped bases are the start and end of X.</div>
<div markdown="1">**Depth** barely changes. A **long read** carries all of X inside it. Short reads often miss insertions longer than a read.</div>
</div>

Note:
Insertions are the SV type short reads are worst at, because the new sequence is not in the reference for anything to align to. Most insertions in a human genome are mobile elements (Alu, L1) or expansions of tandem repeats (Day 1); long reads roughly doubled the number of SVs found per genome, mostly insertions.

---

## Tandem duplication

<div class="svgfile" data-file="figures/sv_dup.svg"></div>

<div class="cols three small" markdown="1">
<div markdown="1">**Pairs** crossing the join between the two copies align **facing outwards** (← →) instead of inwards.</div>
<div markdown="1">**Split reads** run off the end of B and continue at the **start** of B.</div>
<div markdown="1">**Depth** over B rises by half (three copies instead of two). A **long read** aligns across B, then again across B.</div>
</div>

Note:
The only new join in the sample is "end of B next to start of B". A pair across it has its forward read near the end of B and its reverse read near the start of the next copy; the reference has only one B, so the reverse read lands to the left of the forward read. That everted orientation is the duplication signature.

---

## Inversion

<div class="svgfile" data-file="figures/sv_inv.svg"></div>

<div class="cols three small" markdown="1">
<div markdown="1">**Pairs** crossing either breakpoint align on the **same strand** (→ → or ← ←), with the mate far away inside B.</div>
<div markdown="1">**Split reads** are clipped at the breakpoint; the clipped part aligns at the other end of B, on the opposite strand.</div>
<div markdown="1">**Depth** is flat: nothing is gained or lost. A **long read** aligns forward, reversed, then forward again.</div>
</div>

Note:
Depth-based (copy number) methods cannot see an inversion at all, which is why pairs and split reads matter. In the long read, the middle piece is drawn paler: it aligns to the reverse strand.

---

## Translocation

<div class="svgfile" data-file="figures/sv_tra.svg"></div>

<div class="cols three small" markdown="1">
<div markdown="1">**Pairs**: one mate on chr12, the other on **chr15**.</div>
<div markdown="1">**Split reads** are clipped at the breakpoint; the clipped part aligns on the other chromosome.</div>
<div markdown="1">**Depth** is flat if the exchange is balanced. A **long read** starts on one chromosome and finishes on the other.</div>
</div>

Note:
Only one of the two rearranged chromosomes is drawn; in a balanced translocation the reciprocal join (C next to B) exists too, with the mirror-image evidence. A few pairs with mates on other chromosomes are normal noise (chimeric library molecules, repeats): a real translocation has many, with clips at one shared position.

---

## SV signals at a glance

<div class="cols wide-left" markdown="1">
<div class="small" markdown="1">

| Variant | Depth | Read pairs | Split / clipped reads |
|---|---|---|---|
| SNV, small indel | flat | normal | mismatch / I / D inside the read |
| **Deletion** | ↓ | too far apart | clipped at both edges |
| **Insertion** | flat | mate unaligned | clipped at one position, both sides |
| **Duplication** | ↑ | facing outwards | clipped, continue at the start of the copy |
| **Inversion** | flat | same strand (→→ / ←←) | clipped, rest on the other strand |
| **Translocation** | flat | mate on another chromosome | rest on another chromosome |

</div>
<div markdown="1">
<div class="why" markdown="1">
Short reads see SVs only indirectly, through these signals. Long reads usually **span** them, which is why SV calling is where long reads shine.
</div>
<div class="q small" markdown="1">
Which of these would a method that only measures depth miss?
<span class="fragment"><br>→ insertions, inversions and balanced translocations</span>
</div>
</div>
</div>

Note:
Keep this slide in mind for the next two: the same deletion, duplication, inversion and translocation in real HG008 reads, first Illumina, then PacBio HiFi. SV callers (Manta, Delly, dysgu, Sniffles) automate exactly this reasoning.

---

## Structural variants in paired-end reads

<div class="gw-embed" data-views="del,del-bp,dup,inv,tra"></div>

Note:
What each button shows:

- Deletion (CDKN2A, ~19.9 kb, homozygous): tumour coverage drops to zero; normal untouched. "Breakpoints" shows both edges in two panes: soft-clipped split reads and pairs ~20 kb apart. Reads are drawn unlinked; click one to see where its mate aligned.
- Duplication (15 kb, tandem): coverage doubles (~43× vs ~22× around it), and the pairs crossing the junction point outwards.
- Inversion (~2.7 kb): coverage flat. Only the pairs give it away: both mates on the same strand across each breakpoint.
- Translocation t(12;15), balanced: clipped reads at both breakpoints, mates mapping to the other chromosome.

A CNV or read-depth caller would miss two of these: the inversion and the balanced translocation.

---

## The same variants in long reads

<div class="gw-embed" data-views="kras-hifi,smad4-hifi,del-hifi,dup-hifi,inv-hifi,tra-hifi"></div>

Note:
The same loci as the previous slide, now in PacBio HiFi reads (15–25 kb, >99.9% accurate). SNV and indel look the same as in Illumina. The SVs look completely different: single reads cross the deletion (split around a 20 kb gap), run through the duplication and jump back, contain the inverted segment, or start on chr12 and finish on chr15. The HP tag (haplotype) comes from phasing heterozygous SNPs along each long read.

---

## Hard places for short reads

<div class="gw-embed" data-set="tricky"></div>

Note:
Normal tissue only (germline). Measured in these slices: ~65–95% of Illumina reads in the chr1 subtelomere and ~80% across SMN1/SMN2 have MAPQ 0; no HiFi reads do. GW draws MAPQ-0 reads pale. Callers skip them by default, so variants here are invisible to a standard short-read pipeline: the near-identical genes from Day 1 (SMN1/SMN2; also PMS2, GBA1, CYP2D6). Repeat expansions (HTT, FMR1, C9orf72) need reads, or methods, longer than the repeat.

---

## Checkpoint

<div class="tasks" markdown="1">
<div class="task fragment" markdown="1">Depth falls to about half over 8 kb, and pairs at its edges align 8 kb apart. What is it? <span class="fragment">→ a deletion on one of the two chromosome copies</span></div>
<div class="task fragment" markdown="1">A 3 kb inversion with flat coverage. Which data would show it most directly? <span class="fragment">→ long reads that contain the inverted segment; short reads only through odd pairs at the breakpoints</span></div>
<div class="task fragment" markdown="1">You have frozen brain tissue from a biobank and want expression per cell type. Which assay? <span class="fragment">→ single-nucleus RNA-seq: intact cells cannot be recovered from frozen brain</span></div>
<div class="task fragment" markdown="1">Why can't MRD be solved by sequencing one hotspot ever more deeply? <span class="fragment">→ the tube may hold no mutant molecule at that site, and errors swamp it: track many sites, with error suppression</span></div>
</div>

---

<!-- .slide: class="divider practical" data-background-color="#c4553a" -->
<div class="kicker">Session 2 · Practical · 30 min</div>

## Design a sequencing strategy

You are the genomics core. Eight requests have arrived. Choose, justify, cost.

---

## The requests <span class="timer" data-min="18"></span>

<div class="cols four" markdown="1">
<div class="card teal small" markdown="1">
### 1 · Rare disease
A child with developmental delay and seizures; parents unaffected. Previous gene panel negative.
</div>
<div class="card coral small" markdown="1">
### 2 · Tumour
Lung adenocarcinoma biopsy: small, formalin-fixed, little DNA. Treatable variants needed in **10 days**.
</div>
<div class="card plum small" markdown="1">
### 3 · Repeat disorder
Adult with suspected hereditary ataxia; a repeat expansion is suspected but the gene is unknown.
</div>
<div class="card gold small" markdown="1">
### 4 · Intensive care
Critically ill newborn. Result needed in **under 3 days** to guide treatment.
</div>
<div class="card teal small" markdown="1">
### 5 · After surgery
Bowel cancer removed three weeks ago; tumour tissue is stored. Is any cancer left?
</div>
<div class="card coral small" markdown="1">
### 6 · Brain bank
Frozen cortex from donors with and without Alzheimer's. Which cell types change, and where in the tissue?
</div>
<div class="card plum small" markdown="1">
### 7 · The missing second hit
A recessive disease. The exome found **one** pathogenic variant in the right gene; the second copy looks normal.
</div>
<div class="card gold small" markdown="1">
### 8 · Normal sequence
A child with overgrowth; an imprinting disorder is suspected. Sequencing of the region found no variant.
</div>
</div>

<p class="small">For your request: <strong>assay</strong> · <strong>platform</strong> · <strong>depth / read length</strong> · <strong>samples</strong> (trio? tumour plus normal?) · <strong>relative cost</strong> (£ → ££££) · <strong>what it will miss</strong> · <strong>one question for the requester</strong>.</p>

Note:
Suggested answers (there are several defensible ones):

1. Trio exome or, better, trio genome (new mutations absent from both parents, copy-number changes, non-coding variants); the NHS uses genome sequencing for this indication.
2. Targeted DNA + RNA panel (fusions) on Illumina, deep; amplicon or capture designed for fixed tissue; tumour plus normal, or tumour-only with a germline filter; formalin damage causes C>T artefacts; fast turnaround favours panels.
3. Long-read genome (PacBio HiFi or Nanopore) to size expansions and find the gene; or Nanopore adaptive sampling over known ataxia loci. Methylation comes free.
4. Rapid trio genome (Illumina rapid run or Nanopore); the bottleneck is analysis and interpretation, not sequencing.
5. Tumour-informed ctDNA MRD: exome or genome of the stored tumour plus a blood normal, then a personalised panel on plasma at very high depth with UMIs, repeated every few months. White cells sequenced to exclude clonal haematopoiesis. Tumour-agnostic panel if tissue were unavailable.
6. Single-nucleus RNA-seq (frozen brain; cells cannot be dissociated) for cell types, plus spatial transcriptomics on sections for location. Bulk RNA-seq would confound cell composition with expression.
7. The second variant is probably one an exome cannot see: a structural variant (a deleted exon, an inversion), a deep intronic variant that changes splicing, or a variant in a region where short reads cannot be placed. Short-read genome first (pairs, split reads and depth across the gene), or a long-read genome, which also phases the two variants onto different copies. RNA-seq from a relevant tissue shows whether the second copy is spliced or expressed abnormally.
8. The sequence is normal because the fault is in methylation, not sequence (Session 1: H19/IGF2). Long reads give methylation per parental copy from one library; a targeted methylation test or a methylation array is the cheaper routine choice. Ask which tissue is available: methylation changes can be mosaic.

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
There's rarely one right answer. Real decisions balance **question, sample, time, money, and what's already been done**, and that is the reasoning your coursework report should show.
</div>
</div>

---

## Day 3 recap

<div class="cols" markdown="1">
<div markdown="1">

- Every platform needs a **library**, a **signal** and **parallelism**; they differ in read length, cost and errors
- **Short reads**: cheap, accurate, the default for small variants
- **Long reads** span SVs and repeats, phase haplotypes, read methylation
- **Random** errors fade with depth; **systematic** ones do not
- The **library** decides what a read means; **depth** follows from the lowest allele fraction you must detect
- Structural variants show up as **pairs, split reads and depth** that do not fit the reference
</div>
<div markdown="1">
<div class="card plum" markdown="1">
### Before Day 4

- Open the <a href="samtools.html" target="_blank">samtools sandbox</a> once, so your browser has it ready
- Optional: Goodwin, McPherson & McCombie (2016) *Nat Rev Genet* 17:333 (platforms); Logsdon et al. (2020) *Nat Rev Genet* 21:597 (long reads)
</div>
</div>
</div>
