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
- Practical: *Find the structural variants*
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

<div class="svgfile" data-file="figures/sanger_method.svg" data-style="max-height:335px"></div>

<div class="cols small" markdown="1">
<div markdown="1">

- **~800–1,000 bases** per read, ~99.99% accurate, but **one fragment at a time**
- The Human Genome Project (1990–2003) was mostly Sanger: 13 years, about US$2.7 billion
- Still the usual way to **confirm** a single variant found by NGS
</div>
<div class="why" markdown="1">
The limit is the gel: each lane (later, each capillary) reads **one fragment**. Everything since reads millions of fragments side by side.
</div>
</div>

Note:
Chain termination (Sanger, 1977). A terminator is a dideoxynucleotide: a base with no 3′-OH group, so nothing can be joined after it. Only a small share of the bases in the tube are terminators, so by chance copies stop at every possible position. The original method ran four separate reactions, one per terminator, in four lanes of a gel, as drawn. Automated machines put all four terminators in one tube, each with its own dye, and run the fragments through a thin capillary past a laser: the colours come out in order of length, which is the trace (chromatogram) you may have seen.

---

## From one fragment to billions

<div class="cols wide-right" markdown="1">
<figure class="struct"><img src="img/photo/sequencer_novaseq.jpg" alt="An Illumina NovaSeq 6000 sequencer in a laboratory" style="max-height:440px;border-radius:8px"><figcaption>An Illumina NovaSeq 6000. Magnus Manske, CC BY-SA 4.0</figcaption></figure>
<div markdown="1">

A modern sequencer does not read fragments one by one. It reads **all of them at the same time**, on a glass slide called a flow cell.

<div class="stats">
<div class="stat"><b>~26 billion</b><span>fragments read on the largest Illumina flow cell</span></div>
<div class="stat coral"><b>~2 days</b><span>for one run</span></div>
<div class="stat plum"><b>~60</b><span>human genomes at 30× from that one flow cell</span></div>
</div>

<div class="why small" markdown="1">
Reading billions of fragments side by side needs three things: a **library** (fragments with known ends), a **signal** from each fragment, and a **surface** to hold them all. The next slides take Illumina through each step.
</div>
</div>
</div>

Note:
Figures are for the NovaSeq X Plus with a 25B flow cell: about 26 billion clusters and up to 8,000 Gb of sequence per flow cell (the machine runs two at once). A human genome at 30× is roughly 100 Gb. The Human Genome Project produced one genome in 13 years; this is about 60 in two days, from one flow cell.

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

## Illumina: what limits a read

<div class="cols three" markdown="1">
<div class="card teal small" markdown="1">
### Copying
Library PCR and cluster growth copy some sequences better than others. Very **GC-rich or AT-rich** DNA ends up with low coverage.

A mistake made in an early copy is in every later copy of that molecule.
</div>
<div class="card gold small" markdown="1">
### Colours
Four dyes need four images per cycle. Most current machines take **two**: each base is a combination, and **G is "no signal"**.

<div class="svgfile" data-file="figures/two_colour.svg" data-style="max-height:195px"></div>

A dead cluster is also dark in both, so it reads as **GGGG…** with high quality.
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
Because the loop has no end, the polymerase reads the forward strand, a hairpin, the reverse strand, the other hairpin, and round again.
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

<div class="cols" style="grid-template-columns:0.62fr 1.15fr 1fr" markdown="1">
<figure class="struct"><img src="img/photo/sequencer_pacbio_sequel.jpg" alt="A PacBio Sequel sequencer" style="max-height:330px;border-radius:8px"><figcaption>A PacBio Sequel, the machine before today's Revio. Owlmonkey, CC BY-SA 4.0</figcaption></figure>
<div class="small" markdown="1">

- **15–25 kb reads at >99.9% accuracy**: long and accurate in the same read
- Remaining errors are mostly small **indels in homopolymers**
- The polymerase **slows down at modified bases**, so DNA methylation comes with every run
- About one 30× human genome per SMRT cell; cost per genome several times that of short reads
</div>
<div markdown="1">
<div class="card plum small" markdown="1">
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

<div class="cols" style="grid-template-columns:0.8fr 1fr 1fr" markdown="1">
<figure class="struct"><img src="img/photo/sequencer_minion.jpg" alt="A MinION nanopore sequencer held in two hands, plugged into a USB cable" style="border-radius:8px"><figcaption>A MinION: a whole sequencer, powered from a laptop. Mongan A.E., CC BY 4.0</figcaption></figure>
<div markdown="1">
<div class="card teal small" markdown="1">
### Ultra-long reads
With careful extraction, half the data can be in reads over **100 kb**. These crossed the centromeres and finished the T2T genome (Day 2).
</div>
<div class="card coral small" markdown="1">
### Native molecules
**Modified bases** change the current, so 5mC is read directly. RNA can go through the pore too, with no copying.
</div>
</div>
<div markdown="1">
<div class="card gold small" markdown="1">
### Real time
Reads arrive while the run continues. Software can read the start of a molecule and **eject** it if it is not wanted: targeting with no lab step.
</div>
<div class="card plum small" markdown="1">
### Any scale
From the hand-held MinION to a PromethION running 48 flow cells. Outbreaks in the field; a diagnostic genome in **hours**.
</div>
</div>
</div>

<div class="why small" markdown="1">
Per-read accuracy is now above 99%, lower than Illumina or HiFi, and it changes with every pore and software release. For any Nanopore dataset, check the **chemistry and basecaller version** before you judge its errors.
</div>

Note:
Ejecting unwanted molecules is called adaptive sampling: the software reads the first few hundred bases, and if the molecule is not from a wanted region it reverses the voltage on that pore. It enriches a target roughly 5–10 fold, because rejected molecules still occupy the pore briefly. Records: a rapid nanopore genome diagnosed a critically ill patient in under 8 hours (Gorzynski et al. 2022, NEJM). "Duplex" reads sequence both strands of one molecule and combine them, reaching about Q30.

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
| Rough cost of a 30× human genome (reagents only) | ~$200 | ~$500–1,000 | ~$1,000 |
| Rough price of the machine | ~$1 million (NovaSeq X) | ~$0.8 million (Revio) | ~$5,000 (MinION) to ~$0.5 million (PromethION) |
| Sweet spot | SNVs/indels at scale: **exomes, panels, genomes, RNA-seq, single-cell** | SVs, phasing, assembly, methylation | SVs, speed, field work, methylation, direct RNA |

</div>

<div class="why" markdown="1">
This module focuses on **Illumina short-read exomes**, still the workhorse of clinical genomics. But you should be able to argue *when* you'd switch.
</div>


Note:
The costs are rough list prices in US dollars for the largest machines run full, and they fall every year. They leave out library preparation, staff, storage and analysis, which together often cost more than the sequencing. A small machine or a part-filled run costs several times more per genome. As a rule of thumb: short reads about $2 per gigabase, long reads about $5 to $10.

---

## Beyond A, C, G, T: base modifications

<div class="cols" markdown="1">
<div markdown="1">

- Cells add chemical marks to bases **without changing the sequence**, and copy them when they divide: **epigenetic** information
- The main one in humans: **5-methylcytosine (5mC)** at **CpG** sites (Day 2's mutation hotspot)
- Most CpGs are methylated. **CpG islands at promoters** usually are not; methylating one **switches the gene off**
</div>
<div markdown="1">
<div class="svgfile" data-file="figures/cytosine_methyl.svg" data-style="max-height:225px"></div>
<div class="card teal small" markdown="1">
### Where it matters

- **Cell identity**: one genome, many cell types (Day 1), each with its own methylation pattern
- **X-inactivation** and **imprinting**: one parental copy silenced
- **Cancer**: tumour suppressors switched off by promoter methylation (*MLH1* in bowel cancer)
</div>
</div>
</div>

<div class="why small" markdown="1">
A standard variant pipeline reports none of this. Whether you can see modifications is decided when you choose the assay.
</div>

Note:
Other modifications: 5hmC (brain, stem cells), 6mA (mainly bacteria), and many RNA modifications such as m6A. MGMT promoter methylation predicts response to temozolomide in glioblastoma. 5mC = a methyl group (one carbon, three hydrogens) on carbon 5 of the cytosine ring, added by DNMT enzymes. It sits in the major groove and does not touch the face that pairs with G, which is why the sequence reads the same; DNMT1 copies the pattern onto the new strand after replication. Imprinting disorders: Beckwith–Wiedemann, Silver–Russell, Prader–Willi, Angelman. Tissue-of-origin from methylation is the basis of several cell-free DNA tests (Session 2).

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

One sample: normal tissue. Each row is one PacBio read; marks show **methylated CpGs** on that molecule.

Reads are grouped by **haplotype** (Day 1): which parental copy each came from.

At the *H19/IGF2* control region, **one parental copy is methylated and the other is not**. That is **imprinting**: the gene's activity depends on which parent it came from.

Short reads plus bisulfite could measure "about 50% methylated" here. Only single long molecules show it is **all of one copy and none of the other**.
</div>
<div class="gw-embed" data-views="mods"></div>
</div>

Note:
Measured from these reads (normal tissue, chr11:1,997,500–2,003,500): haplotype 1 ~70% of CpG calls methylated, haplotype 2 ~25–30%; outside the control region both ~60%.
Normally the paternal H19 control region is methylated (we can't tell which haplotype is paternal without the parents). Loss or gain of methylation here causes Beckwith–Wiedemann and Silver–Russell syndromes.

---

## Checkpoint

<div class="tasks" markdown="1">
<div class="task fragment" markdown="1">Illumina reads come in pairs. What is a pair? <span class="fragment">→ two reads from the two ends of one DNA fragment</span></div>
<div class="task fragment" markdown="1">Which platform gives the longest reads? <span class="fragment">→ Oxford Nanopore: the read is as long as the molecule</span></div>
<div class="task fragment" markdown="1">Name one thing long reads do better than short reads. <span class="fragment">→ cross repeats and structural variants; tell the two chromosome copies apart; read methylation</span></div>
<div class="task fragment" markdown="1">The reference has twelve A's in a row. Some Nanopore reads show eleven. A variant? <span class="fragment">→ probably an error: runs of one base are where it miscounts. See whether another platform agrees</span></div>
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
<div class="task" markdown="1">**Measure.** Click a read to see its details. Roughly how long are the reads in each track?</div>
<div class="task" markdown="1">**Homopolymers.** The second view shows two runs of T. Which track disagrees with the reference most, and how? **One** of the two runs holds a real variant: which, and how do you know?</div>
<div class="task" markdown="1">**A real variant.** The third view is *KRAS* G12V. What fraction of reads carry it in each track? Do the platforms agree?</div>
<div class="task" markdown="1">**Modified bases.** In the fourth view, which tracks show methylation marks? Why does the other one show none?</div>
<div class="task" markdown="1">**An insertion.** The fifth view is a run of A's inside *KRAS*. Does every track show extra bases? How many? Which track is the least clear?</div>
</div>
<div markdown="1">
<a class="btn" href="genome-explorer.html?view=mystery-reads" target="_blank">Open GW</a>
<a class="btn ghost" href="downloads/met995_day3_practical.zip" download>Download the data for IGV · 16 MB</a>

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
6. A real insertion, in every track. The reference has seventeen A's (chr12:25,249,592, the tail of an Alu in intron 1 of KRAS); this sample has about thirty, on both chromosome copies. HiFi is the clearest: nearly every read carries an insertion of 12 to 15 A's, most often 13. Nanopore reads all show an insertion but disagree about its size (3 to 14 bases). Illumina is the least clear: only about one read in ten spans the whole run and shows the 13-base insertion; most reads stop inside the run and are soft-clipped there, so they look like errors. The variant is real, but its exact length is at the limit of all three: a 30-base run of one letter is hard to copy and hard to count.

---

## Debrief

<div class="cols" markdown="1">
<div markdown="1">

- What was the **quickest** way to tell the three apart?
- In the homopolymer, how did you decide it was **error and not a variant**?
- The SNV looked the same in all three. So why would anyone pay for long reads?
- In the run of A's, why did the three platforms give three different-looking answers to the same insertion?
</div>
<div class="why" markdown="1">
A variant caller has to make the same judgement you just made by eye. To do it well it must know **which sequencer produced the reads**, because each one makes its own kind of mistake.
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

Choosing the assay comes first. Then the same tumour and normal you will use for Assessment 1, one variant type at a time.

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

## Target enrichment I: hybrid capture

<div class="svgfile" data-file="figures/target_capture.svg"></div>

<div class="cols small" markdown="1">
<div markdown="1">

- How **exomes** and large gene panels are made: one bait for every exon, all in the same tube
- A bait still sticks to a fragment that differs by a base or two, so **new variants are found**
</div>
<div markdown="1">

- Typically **60–80% of reads are on target**; the rest are fragments that came along anyway
- Baits cannot tell **near-identical genes** apart (Day 1)
</div>
</div>

Note:
The tag on a bait is biotin, a small vitamin. The magnetic beads are coated in streptavidin, a protein that grips biotin very tightly, so whatever a bait has paired with comes out with the bead. Exome kits use hundreds of thousands of baits, each about 120 bases, and different kits target slightly different regions: always record which kit was used, because its BED file (Day 4) defines where a variant could have been seen at all.

---

## Target enrichment II: amplicons

<div class="svgfile" data-file="figures/target_amplicon.svg"></div>

<div class="cols small" markdown="1">
<div markdown="1">

- For **small panels**: a few genes or hotspots, each with its own primer pair
- Quick and cheap, and works from **tiny or damaged** samples: fixed tissue, cell-free DNA
</div>
<div markdown="1">

- A variant **under a primer** can stop one allele being copied, so it goes unseen: *allele dropout*
- Copies of one molecule look identical, so duplicates cannot be spotted. **UMIs** (later this session) solve that
</div>
</div>

Note:
PCR (the polymerase chain reaction) copies the stretch between two primers over and over, doubling it each cycle. A third route to a target needs no lab step at all: nanopore adaptive sampling (Session 1).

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

<div class="svgfile" data-file="figures/rnaseq_cdna.svg"></div>

<div class="cols small" markdown="1">
<div markdown="1">

- The result is a table of **counts per gene**: how strongly each gene is expressed in that sample
- Long-read platforms can also sequence cDNA: one read then covers a **whole transcript**
</div>
<div class="why" markdown="1">
For a genome scientist RNA is also **evidence about DNA variants**: does a splice variant change splicing, is one allele silent, has a rearrangement fused two genes? Expression analysis itself is in MET998.
</div>
</div>

Note:
Reverse transcriptase comes from retroviruses, which use it to copy their RNA genome into DNA. Ribosomal RNA is over 80% of the RNA in a cell, so it has to be removed or avoided: poly-A selection keeps mRNA; rRNA depletion keeps everything else and also works on degraded samples. "Stranded" library kits keep track of which DNA strand the RNA came from. Short RNA reads that cross an exon–exon junction do not match the genome in one piece, which is why RNA needs its own aligners (Day 4).

---

## Single cells: one expression profile per cell

<div class="svgfile" data-file="figures/droplet_capture.svg"></div>

<div class="cols small" markdown="1">
<div markdown="1">

- Ordinary (bulk) RNA-seq gives one averaged profile for a whole piece of tissue
- Here all the droplets are pooled and sequenced together; the **cell barcode** in each read says which cell it came from
</div>
<div class="why" markdown="1">
The result is a **cells × genes table of counts**, for thousands of cells at a time. Each cell yields only a few thousand molecules, so most genes read **zero** in most cells. The analysis is in MET998.
</div>
</div>

Note:
10x Genomics Chromium is the common droplet platform. Read 1 holds the cell barcode and UMI, read 2 the transcript. Two standard artefacts: doublets (two cells in one droplet, so two cells share a barcode) and ambient RNA (loose RNA in the liquid that ends up in every droplet).

---

## Spatial transcriptomics: keeping the map

<div class="svgfile" data-file="figures/spatial_spots.svg"></div>

<div class="cols small" markdown="1">
<div markdown="1">

- Single-cell methods break the tissue apart, so **where each cell was** is lost. Here the tissue stays whole
- Every gene is measured, at spots 55 µm across (a few cells each); newer slides go down to 2 µm
</div>
<div class="why" markdown="1">
The same trick a third time: a barcode for the **sample** (index), for the **cell** (droplet), and now for the **position**.
</div>
</div>

Note:
Platforms that work this way: Visium, Visium HD, Stereo-seq. A second family (MERFISH, Xenium, CosMx) uses a microscope instead of a sequencer: fluorescent probes bind RNA inside the tissue and rounds of imaging identify each molecule, for a chosen panel of genes. The files from a sequencing-based run are FASTQ plus an image of the tissue and a table of barcode positions. Analysis belongs to MET998.

---

## Spatial transcriptomics: what the data look like

<figure class="struct"><img src="img/photo/visium_mouse_brain.png" alt="A mouse brain section: stained tissue, expression of two genes at each spot, and spots grouped by expression profile" style="max-height:330px;border-radius:8px"><figcaption>One section of mouse brain on a capture slide: 2,702 spots of 55 µm, about 32,000 genes measured at each. Drawn from the 10x Genomics Visium "Mouse Brain Section (Coronal)" demonstration dataset, CC BY 4.0</figcaption></figure>

<div class="cols small" markdown="1">
<div markdown="1">

- ***Hpca*** is switched on in the hippocampus; ***Mbp*** (myelin) follows the white-matter tracts
- Grouping spots by their **whole expression profile**, with no knowledge of position, redraws the brain's anatomy
</div>
<div class="why" markdown="1">
Each dot is one spot from the previous slide: its own set of reads, placed back on the tissue by its barcode.
</div>
</div>

Note:
The grouping is a simple one (k-means on the main axes of variation of 2,000 variable genes); the methods used in practice are covered in MET998. The picture is made by `src/figures/spatial_visium.py`.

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

<div class="svgfile" data-file="figures/umi_consensus.svg" data-style="max-height:300px"></div>

<div class="cols small" markdown="1">
<div markdown="1">

- After surgery, tumour DNA may be **0.01%** of the cell-free DNA: one molecule in 10,000
- A sequencer gets about one base in 1,000 wrong: **errors outnumber the signal ten to one**
- **UMIs** remove them: a change only counts if every copy of a tagged molecule carries it
</div>
<div class="why" markdown="1">
Even with no errors, a tube of blood may hold **no** mutant molecule at one particular site. So the tumour is sequenced first, and then **many of its mutations** are looked for in the blood at once.
</div>
</div>

Note:
UMI = unique molecular identifier: a short random sequence added to each DNA molecule before any copying. The numbers: with tumour DNA at 0.01% and about 10,000 genome copies in the tube, one mutant molecule is expected at any one site, and the chance of finding none is about 37%. Following 16 sites, the chance that all are missing is about 1 in 10 million. Tests that sequence the tumour first are called tumour-informed and follow tens to thousands of its mutations; tumour-agnostic tests use a fixed gene panel plus methylation patterns, need no tissue, and are usually less sensitive. Mutations from blood-cell clones (clonal haematopoiesis, Day 2) also appear in cell-free DNA; sequencing the white cells from the same tube tells them apart from tumour.

---

## The library decides what a read means

<div class="small" markdown="1">

| Assay | What is put into the library | A pile of reads means |
|---|---|---|
| **WGS, exome, panel** | the DNA itself | sequence and variants |
| **RNA-seq** | RNA, as cDNA | this gene is expressed |
| **ChIP-seq** (extra reading) | DNA attached to one chosen protein | a transcription factor binds here, or a histone carries this mark |
| **ATAC-seq** (extra reading) | DNA a transposase can reach | chromatin is open here |
| **Hi-C** | pairs of DNA segments that were touching in the nucleus, joined together | these two places are close in 3D: loops and TADs (Day 1) |
| **Bisulfite, EM-seq** | DNA with unmethylated C converted | this C was methylated (Session 1) |

</div>

<div class="why" markdown="1">
The sequencer and the files are the same every time. What changes is the experiment done **before** the library is made. Analysing these is MET998; here the point is that "sequencing" is a way of **counting DNA molecules**, whatever they stand for.
</div>

Note:
Hi-C read pairs also carry long-range information about the genome itself: they are used to order assembled contigs into chromosomes, to phase variants, and to find large rearrangements (a translocation shows up as contact between two chromosomes). HG008 has Hi-C data for exactly this reason.

---

<!-- .slide: class="divider" data-background-color="#1f6468" -->
<div class="kicker">Session 2 · Lecture, continued</div>

## What variants look like in reads

A variant call is a claim about a sample. The reads are the evidence.

---

## Our data: one tumour, one normal

<div class="cols" markdown="1">
<div markdown="1">

**GIAB HG008**, the dataset for Assessment 1. **What is this sample?**

- The **tumour** is a cell line grown from a pancreatic cancer: nearly pure cancer cells, after many passages in culture
- The **normal** is duodenal tissue from the same patient: a mixture of cell types
- Both were sequenced on many platforms. We use Illumina (short reads) and PacBio HiFi (long reads)
</div>
<div markdown="1">
<div class="card teal" markdown="1">
### Reading the next slides

- In **both** samples: **germline**, inherited
- In the tumour only: **somatic**, it arose in the cancer
- A real variant is a **column** of reads that disagree with the reference; a single odd base is an error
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

<div class="svgfile" data-file="figures/sv_clues.svg" data-style="max-height:400px"></div>

<div class="cols three small" markdown="1">
<div markdown="1">**Discordant pairs**: R1 and R2 align at a distance, or facing a direction, that the library cannot produce.</div>
<div markdown="1">**Soft-clipped (split) reads**: a read crosses a breakpoint, so only part of it matches here. The rest is kept but marked as not aligned.</div>
<div markdown="1">**Depth**: more or fewer reads than the neighbours. **Long reads** usually cross the whole event, so one read shows it.</div>
</div>

Note:
R1 and R2 are the two reads of a pair (read 1 and read 2). A soft clip is not an error message: the bases are real and kept in the BAM, the aligner is just saying "this part of the read does not belong at this position". A genome browser draws clipped bases as coloured mismatches, as in the picture. Clips that all start at exactly the same base, in many reads, mark a breakpoint. Clips scattered at random are usually adapter or low-quality tails. If the clipped part matches somewhere else, that is recorded as a second alignment of the same read. Insert size for an Illumina library is ~300–500 bp, so a pair mapping 20 kb apart cannot come from the reference arrangement. Day 4 shows how the alignment file records each of these: the clip in the CIGAR string, the second alignment as a "supplementary" record, the pair's distance and orientation in the mate fields.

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
</div>
</div>

Note:
Keep this slide open for the practical: the same deletion, duplication, inversion and translocation in real HG008 reads, first Illumina, then PacBio HiFi. SV callers (Manta, Delly, dysgu, Sniffles) automate exactly this reasoning.

---

## Hard places for short reads

<div class="gw-embed" data-set="tricky"></div>

Note:
Normal tissue only (germline). Measured in these slices: ~65–95% of Illumina reads in the chr1 subtelomere and ~80% across SMN1/SMN2 have MAPQ 0; no HiFi reads do. GW draws MAPQ-0 reads pale. Callers skip them by default, so variants here are invisible to a standard short-read pipeline: the near-identical genes from Day 1 (SMN1/SMN2; also PMS2, GBA1, CYP2D6). Repeat expansions (HTT, FMR1, C9orf72) need reads, or methods, longer than the repeat.

---

## Checkpoint

<div class="tasks" markdown="1">
<div class="task fragment" markdown="1">A variant is in the tumour reads and not in the normal. Germline or somatic? <span class="fragment">→ somatic: it arose in the tumour</span></div>
<div class="task fragment" markdown="1">A stretch of the tumour has no reads at all; the normal is covered as usual. What happened? <span class="fragment">→ a deletion, on both chromosome copies</span></div>
<div class="task fragment" markdown="1">Half of a read matches the reference; a browser draws the other half in colour. What is that, and what does it mark? <span class="fragment">→ a soft clip: the read crosses a breakpoint</span></div>
<div class="task fragment" markdown="1">A read is on chr12, its mate is on chr15, and thirty other pairs at the same place do the same. What does that suggest? <span class="fragment">→ a translocation joining chr12 to chr15</span></div>
</div>

---

<!-- .slide: class="divider practical" data-background-color="#c4553a" -->
<div class="kicker">Session 2 · Practical · 30 min</div>

## Find the structural variants

Four rearrangements in the HG008 tumour. The lecture showed the cartoons; now find the evidence in real reads.

<a class="btn ghost" style="color:white !important;border-color:white" href="genome-explorer.html?set=short" target="_blank">Open the short reads in GW</a>

---

## Your turn <span class="timer" data-min="20"></span>

<div class="cols wide-left" markdown="1">
<div class="tasks small" markdown="1">
<div class="task" markdown="1">**Discordant pairs.** For the deletion, duplication, inversion and translocation: click a read next to a breakpoint. Where is its mate, and which way does it face?</div>
<div class="task" markdown="1">**Soft clips.** Find reads whose ends turn to colour at the same base. Write down the position of each breakpoint.</div>
<div class="task" markdown="1">**Depth.** Compare tumour with normal. Which variants change the coverage, and which leave it flat?</div>
<div class="task" markdown="1">**Mapping quality.** Click reads at the breakpoints. What is their MAPQ? Can their position be trusted?</div>
<div class="task" markdown="1">**Genes.** Which gene does each variant hit, and which part of it: exons, an intron, or nothing?</div>
<div class="task" markdown="1">**Repeats.** Press **+ RepeatMasker**. Does any breakpoint sit inside a repeat? What kind?</div>
<div class="task" markdown="1">**Long reads.** Open the long-read views. How does a single read show each variant?</div>
</div>
<div markdown="1">
<a class="btn" href="genome-explorer.html?set=short" target="_blank">Short reads in GW</a>
<a class="btn" href="genome-explorer.html?set=long" target="_blank">Long reads in GW</a>
<a class="btn ghost" href="downloads/met995_day3_practical.zip" download>Download the data for IGV · 16 MB</a>

<div class="card teal small" markdown="1">
### In GW

- Buttons along the top switch variant
- Click a read: its position, MAPQ and where its mate aligned
- The gene track is under the reads; **+ RepeatMasker** adds the repeat track
- Scroll or drag to pan; arrow keys up and down to zoom
</div>
</div>
</div>

Note:
The four variants are the ones drawn in the lecture. Work through the short-read views first, then the long-read views. The next two slides hold the same views, with answers in their notes: try it before you look.

---

## Structural variants in paired-end reads

<div class="gw-embed" data-views="del,del-bp,dup,inv,tra" data-addtracks="repeats"></div>

Note:
What each button shows:

- Deletion (CDKN2A, ~19.9 kb, homozygous): tumour coverage drops to zero; normal untouched. "Breakpoints" shows both edges in two panes: soft-clipped split reads and pairs ~20 kb apart. Reads are drawn unlinked; click one to see where its mate aligned.
- Duplication (15 kb, tandem): coverage doubles (~43× vs ~22× around it), and the pairs crossing the junction point outwards.
- Inversion (~2.7 kb): coverage flat. Only the pairs give it away: both mates on the same strand across each breakpoint.
- Translocation t(12;15), balanced: clipped reads at both breakpoints, mates mapping to the other chromosome.

A CNV or read-depth caller would miss two of these: the inversion and the balanced translocation.

Answers, measured from these reads:

- Pairs and clips. Deletion: pairs about 20 kb apart, clips at chr9:21,952,492 and 21,972,343. Duplication: pairs facing outwards, clips at chr12:106,703,367 and 106,718,427. Inversion: both mates on the same strand, clips at chr3:184,714,592 and 184,717,315. Translocation: about forty pairs with one mate on chr12 and the other on chr15, clips at chr12:121,442,781 and chr15:40,450,789. The normal has none of these.
- Mapping quality: 60 for every read at all eight breakpoints. These reads are placed with confidence, which is part of why the calls can be believed. Compare "Hard places for short reads".
- Genes. Deletion: removes exons 2 and 3 of CDKN2A (the gene is read right to left, so these are its last two exons); exon 1 is left behind. Duplication: inside RFX4, copying exons 9 to 11; both breakpoints are in introns. Inversion: no gene in the track. Translocation: breaks inside an exon of KDM2B on chr12, and in the first intron of BAHD1 on chr15.
- Repeats. Deletion: the left edge is where an old LTR element (MSTA) meets a LINE (L1MC3), the right edge is in another LTR element (MLT1D). Duplication: left edge in a LINE fragment (L1ME4a), right edge in a SINE (MIR). Inversion and translocation: no repeat at either breakpoint. These are old, worn copies, different enough from their relatives for reads to map uniquely, which is why MAPQ is still 60.

---

## The same variants in long reads

<div class="gw-embed" data-views="del-hifi,dup-hifi,inv-hifi,tra-hifi,kras-hifi,smad4-hifi" data-addtracks="repeats"></div>

Note:
The same loci as the previous slide, now in PacBio HiFi reads (15–25 kb, >99.9% accurate). SNV and indel look the same as in Illumina. The SVs look completely different: single reads cross the deletion (split around a 20 kb gap), run through the duplication and jump back, contain the inverted segment, or start on chr12 and finish on chr15. The HP tag (haplotype) comes from phasing heterozygous SNPs along each long read.

---

## Debrief <span class="timer" data-min="8"></span>

<div class="cols" markdown="1">
<div markdown="1">

- Which variant was **easiest** to see in short reads, and which was hardest?
- Coverage was flat over the inversion and the translocation. What would a method that only counts depth have reported?
- Every breakpoint read had MAPQ 60. How would your confidence change if they were MAPQ 0?
- Which of the four is most likely to **matter** to the tumour, and what did you use to decide?
</div>
<div class="why" markdown="1">
This is the reasoning Assessment 1 asks for: a call is believed because of **evidence you can point to** in the reads (pairs, clips, depth, mapping quality) and understood through **what it overlaps** (genes, repeats).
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
- The **library** decides what a read means; **barcodes** label the sample, the cell or the position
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

---

<!-- .slide: class="divider" data-background-color="#264653" -->
<div class="kicker">Additional reading</div>

## Extra: reading the state of chromatin

Not covered in the session. Two more assays that use a sequencer to count something other than variants.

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
