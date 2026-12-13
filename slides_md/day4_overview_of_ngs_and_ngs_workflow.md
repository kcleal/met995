+++
title: Overview of NGS and NGS Workflow
footer: MET995 Next Generation Sequencing I · Day 4 · Overview of NGS and NGS Workflow
+++

<!-- .slide: class="title" -->
<div class="cols wide-left middle" markdown="1">
<div markdown="1">
<div class="kicker">MET995 · Day 4 of 4</div>

# Overview of NGS and the NGS Workflow

<p class="sub">From reads to variants: the file at every step, what is inside it, and the decisions in between.</p>

<div class="chips"><span class="chip">FASTQ</span><span class="chip">SAM · BAM · CRAM</span><span class="chip">BED · GFF · VCF</span><span class="chip">samtools</span><span class="chip">GW · IGV</span></div>

<p class="links">Before we start: <a href="downloads/met995_day4_practical.zip" download>Download today's data (8 MB zip)</a> <a href="https://kcleal.github.io/gw/install.html" target="_blank">Install GW</a> <a href="https://igv.org/doc/desktop/#DownloadPage/" target="_blank">Install IGV</a> <a href="index.html#data" target="_blank">All course data</a></p>
</div>
<figure class="struct"><img src="img/seq/reads_in_browser.png" alt="Sequencing reads aligned to the genome in a browser" style="border-radius:8px"></figure>
</div>

---

## Day 3 in pictures

<div class="cols wide-left middle" markdown="1">
<div markdown="1">
<div class="svgfile" data-file="figures/library_molecule.svg"></div>
<div class="svgfile" data-file="figures/sv_clues.svg" data-style="max-height:270px"></div>
</div>
<div markdown="1">
<figure class="struct"><img src="img/photo/novaseq_flowcell.jpg" alt="An Illumina flow cell" style="max-height:190px;border-radius:8px"></figure>
<figure class="struct" style="margin-top:10px"><img src="img/photo/visium_mouse_brain.png" alt="Spatial transcriptomics of a mouse brain section" style="border-radius:8px"></figure>
</div>
</div>

Note:
A reminder of Day 3, in place of questions: what a library molecule is made of; the flow cell it is read on; how read pairs, split reads and depth give a structural variant away; and that the library decides what a read means (here, where in a tissue section an RNA came from).

---

## Today

<div class="cols" markdown="1">
<div class="card teal" markdown="1">
### Session 1
**File formats, read carefully**

- The workflow as a chain of files
- FASTA, FASTQ and base quality
- samtools; SAM, BAM, CRAM: header, records, FLAG, CIGAR
- BED, GFF and VCF
- Practical: *samtools in your browser*
</div>
<div class="card coral" markdown="1">
### Session 2
**The NGS workflow**

- QC, alignment, duplicates
- Day 3's variant signals, in file terms
- How variant callers think; benchmarks
- Reproducibility, Nextflow
- Practical: *Read the evidence*
</div>
</div>

<div class="why" markdown="1">
Today is the **bridge** into the alignment (5–8), NGS processing and variant calling (9–10), variant annotation (11), advanced NGS analysis (12) and Nextflow (13–14) blocks. Every file you open today, you will make yourself in those lectures.
</div>

---

<!-- .slide: class="divider" data-background-color="#1f6468" -->
<div class="kicker">Session 1 · Lecture</div>

## File formats, read carefully

Every step of a pipeline reads one file and writes another. Know what is in them and most errors explain themselves.

---

## The workflow as a chain of files

<div class="svgfile" data-file="figures/workflow_files.svg"></div>

Note:
This is the map for the day: session 1 opens each file in turn, session 2 covers the steps between them. BCL is the sequencer's own per-cycle format; you normally receive FASTQ.

---

## FASTA: the reference sequence

<div class="cols" markdown="1">
<div markdown="1">

<pre class="filebox short" data-file="examples/fasta.txt" data-label="kras_exon2.fa"></pre>

- A `>` line names the sequence; the lines after it are the sequence, wrapped at a fixed width
- A genome FASTA has one record per chromosome, plus unplaced pieces: ~3 GB
- **Lower-case** bases are repeats (soft-masked, Day 1); **N** is unknown sequence
</div>
<div markdown="1">

<pre class="filebox short" data-file="examples/fai.txt" data-label="kras_exon2.fa.fai  (made by: samtools faidx kras_exon2.fa)"></pre>

- The **index** (`.fai`) lists each sequence's name, length and where it starts in the file
- With it, a tool jumps straight to any region instead of reading 3 GB

<div class="why small" markdown="1">
Everything downstream is measured against this file. Use **exactly** the reference the reads were aligned to: same build, same chromosome names (Day 2).
</div>
</div>
</div>

Note:
.fai columns: name, length, byte offset of the first base, bases per line, bytes per line. Aligners need their own, larger indexes of the same FASTA (BWA: .bwt, .sa, …), built once per reference.

---

## Which reference? Builds in practice

<div class="cols" markdown="1">
<div markdown="1">

- The human reference comes in **builds** (Day 2). Same genome, **different coordinates**
- Each build also comes in **flavours**: `chr1` or `1`, with or without extra contigs (alt, decoy, HLA)
- File names lie. The **sequence lengths** do not:

| Build | Also called | Length of chr1 |
|---|---|---|
| **GRCh37** | hg19, b37 | 249,250,621 |
| **GRCh38** | hg38 | 248,956,422 |
| **T2T-CHM13** | hs1 | 248,387,328 |
</div>
<div markdown="1">
<div class="card teal" markdown="1">
### Where a file records its reference

- FASTA: the `.fai` index, names and lengths
- BAM / CRAM: the `@SQ` header lines (coming up)
- VCF: the `##contig` and `##reference` header lines (coming up)
</div>

<div class="why small" markdown="1">
Reads aligned to one build but called or annotated against another: some tools stop with an error, others run and give **wrong answers**. This week's HG008 files are all **GRCh38** with `chr` names.
</div>
</div>
</div>

Note:
Day 2 covered why there are several builds and how liftover converts coordinates between them. This slide is the practical side: before you use any file, find out which reference it was made with.
Common GRCh38 flavours: the "no-alt analysis set" (primary chromosomes, unplaced contigs, decoys, EBV; recommended for most short-read pipelines), and the full set with alt contigs and HLA alleles, which needs an alt-aware aligner. GRCh37 flavours: hg19 (`chr1`, `chrM`), b37 and hs37d5 (`1`, `MT`, with decoys). The mitochondrial sequence also differs between hg19 (an older sequence) and b37/GRCh38 (rCRS, 16,569 bp).
CRAM stores each read as its differences from the reference, so you need the exact FASTA to read it back; the header's `M5` tag (a checksum of each sequence) lets tools check.

---

## Beyond one reference: pangenomes

<div class="svgfile" data-file="figures/pangenome_graph.svg" data-style="max-height:290px"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- A linear reference holds **one version** of every region. Sequence you carry that it lacks has nowhere to align: **reference bias**
- A **pangenome** stores many genomes as a **graph**: shared sequence once, differences as alternative paths
</div>
<div class="small" markdown="1">

- The Human Pangenome Reference Consortium released 47 genomes in 2023 and 232 in 2025
- New formats: **GFA** for the graph, **GAF** for reads aligned to it. Results are usually projected back to GRCh38 so BAM and VCF still work
</div>
</div>

<div class="why small" markdown="1">
You will use a linear GRCh38 throughout this module. Expect to meet graphs where a single reference does worst: structural variants and under-represented populations.
</div>

Note:
Liao et al. 2023 (Nature) is the first draft human pangenome. Tools you may meet: minigraph and Minigraph-Cactus (build the graph), vg giraffe (align short reads to it), DeepVariant and PanGenie (call or genotype variants using it). GFA = Graphical Fragment Assembly format: `S` lines are segments (nodes of sequence), `L` lines are links between them, `P` or `W` lines are the path each genome takes. GAF = Graph Alignment Format: it records which nodes each read passes through.

---

## FASTQ: reads plus confidence

<pre class="filebox xs" data-file="examples/fastq_r1.txt" data-label="sample_R1.fastq  (first 4 reads)"></pre>

<div class="cols" markdown="1">
<div class="small" markdown="1">

Four lines per read:

1. **`@` name**: instrument : run : flow cell : lane : tile : x : y
2. **Sequence**
3. **`+`** separator
4. **Quality**: one character per base

</div>
<div markdown="1">
<div class="q small" markdown="1">
Reads 2 and 3 share an instrument, flow cell and lane. Which part of the name differs?
<span class="fragment"><br>→ only the tile and x:y: where the cluster sat. Read 1 came from another machine: one sample, several runs</span>
</div>
<div class="why small" markdown="1">
No positions, no genome: just what the machine saw. Gzipped, **no index**.
</div>
</div>
</div>

Note:
These reads are from the HG008 tumour (Illumina NovaSeq 6000, instrument A00529 etc.). Files straight from the sequencer also carry a comment after the name, e.g. `1:N:0:ACGTACGT` = read 1, not filtered, sample index ACGTACGT. Counting reads: lines ÷ 4.

---

## Base quality: the Phred scale

<div class="cols" markdown="1">
<div class="chart short" data-chart="phred"><canvas></canvas></div>
<div markdown="1">

**Q = −10 log₁₀(P<sub>error</sub>)**

| Q | Error rate | Character |
|---|---|---|
| 11 | 1 in 13 | `,` |
| 20 | 1 in 100 | `5` |
| 25 | 1 in 316 | `:` |
| **30** | **1 in 1,000** | `?` |
| 37 | 1 in 5,000 | `F` |

Character = the symbol with ASCII code **Q + 33**.
</div>
</div>

<div class="why" markdown="1">
Modern Illumina machines report only a few quality values (here `F`, `:` and `,`), which makes files smaller. "% of bases ≥ Q30" is the headline quality figure for a run.
</div>

Note:
In the FASTQ on the previous slide a comma means Q11: about a 1 in 13 chance the base is wrong. Variant callers use these values directly: a mismatch at Q11 counts for much less than one at Q37.

---

## Paired reads: two files, same order

<div class="cols" markdown="1">
<pre class="filebox short" data-file="examples/fastq_r1.txt" data-label="sample_R1.fastq"></pre>
<pre class="filebox short" data-file="examples/fastq_r2.txt" data-label="sample_R2.fastq"></pre>
</div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- Read 1 and read 2 of each fragment (Day 3) arrive in **two files**; the *n*th record in R1 pairs with the *n*th in R2
- The two names match. Many files mark the mate at the end of the name: **`/1`** and **`/2`**, or ` 1:N:0:…` and ` 2:N:0:…` after a space
- One sample is often split over several lanes: several R1/R2 pairs per sample
</div>
<div class="why small" markdown="1">
Never filter, sort or trim one file without the other. If the files fall out of step, every pair is wrong, and the aligner may not complain.
</div>
</div>

Note:
Our practice files were written by `samtools fastq -n`, which leaves the names bare, so R1 and R2 names are identical. Without `-n` samtools adds /1 and /2. Older Illumina pipelines and many SRA/ENA downloads use `@name/1` and `@name/2`; Illumina since 2011 (CASAVA 1.8) writes `@name 1:N:0:ACGTACGT` and `@name 2:N:0:ACGTACGT` (read number : filtered? : control bits : sample index). Aligners strip these so both mates share one QNAME in the BAM, and the FLAG (bits 64 and 128) records which mate is which.

---

## samtools: the toolkit for these files

<div class="cols wide-left" markdown="1">
<div class="small" markdown="1">

| Sub-command | What it does |
|---|---|
| `samtools view` | read, convert and **filter** SAM / BAM / CRAM; `-H` header, `-c` count |
| `samtools sort` | order reads by coordinate (or by name) |
| `samtools index` | build the `.bai` so a region can be fetched |
| `samtools flagstat`, `stats` | summarise a file: mapped, paired, duplicates |
| `samtools depth`, `coverage` | reads per base; coverage per chromosome |
| `samtools faidx`, `fastq` | index a FASTA; turn alignments back into FASTQ |

</div>
<div markdown="1">

- One program, many **sub-commands**: `samtools <command> [options] <file>`
- Written with the SAM format itself (Li et al. 2009); in almost every pipeline
- **`bcftools`** is its sibling for VCF
- Typed alone, `samtools` and `samtools view` **print their own help**

<div class="why small" markdown="1">
A BAM is binary: no text editor will open it. samtools is how you look inside.
</div>
</div>
</div>

Note:
The file-box labels on the next slides are samtools commands: `samtools view -H tumour.bam` printed the header you are about to read. You run all of these in the practical. Documentation: www.htslib.org/doc/samtools.html. Li H. et al. (2009) Bioinformatics 25:2078 is among the most cited papers in genomics.

---

## SAM: the header

<div class="cols" markdown="1">
<div markdown="1">
<pre class="filebox tall t12" data-file="examples/bam_header.txt" data-label="samtools view -H tumour.bam"></pre>
<p class="scroll-hint">Scroll down past the @SQ lines, and sideways along the @PG lines.</p>
</div>
<div class="small" markdown="1">

Aligned reads live in **SAM** (text) or its compressed forms. The file starts with a header:

| Line | Says |
|---|---|
| `@HD` | format version; **`SO:`** how the reads are sorted |
| `@SQ` | one per reference sequence: name and length. A fingerprint of the reference used |
| `@RG` | **read group**: one batch of reads (a lane of a flow cell). `SM:` names the **sample** |
| `@PG` | every **program** that touched the file, with its full command line |

<div class="q" markdown="1">
Which aligner and version made this file? Over how many lanes was the sample sequenced?
<span class="fragment"><br>→ `bwa mem` 0.7.17; four read groups, so four lanes, later merged</span>
</div>
</div>
</div>

Note:
This is the real header of the practice file: BCM's pipeline (bwa mem → samtools sort, per lane → samtools merge), then our own slicing commands. Three things to notice: (1) chr12 LN:133275309 identifies GRCh38; a GRCh37 file would say 133851895. (2) Callers group reads by the SM field, so a wrong or missing @RG breaks multi-sample calling. (3) @PG is free provenance: when you inherit a BAM, read it before asking how it was made.

---

## SAM: one alignment per line

<pre class="filebox xs" data-file="examples/sam_records.txt" data-label="samtools view tumour.bam chr12:25245350-25245350"></pre>

<div class="cols" markdown="1">
<div class="small" markdown="1">

| # | Field | First line | Meaning |
|---|---|---|---|
| 1 | QNAME | A00900:…:26694 | read name, as in the FASTQ |
| 2 | **FLAG** | 163 | yes/no facts about the read (next slide) |
| 3, 4 | RNAME, POS | chr12, 25245202 | where its leftmost base aligns (1-based) |
| 5 | **MAPQ** | 60 | confidence in that placement |
| 6 | **CIGAR** | 151M | how the read lines up |

</div>
<div class="small" markdown="1">

| # | Field | First line | Meaning |
|---|---|---|---|
| 7, 8 | RNEXT, PNEXT | =, 25245451 | where the **mate** aligned (`=` same chromosome) |
| 9 | TLEN | 400 | length of the whole fragment |
| 10, 11 | SEQ, QUAL | … | bases and qualities from the FASTQ |
| 12+ | tags | `NM:i:1` … | optional extras |

Eleven fixed columns, tab-separated, then tags. The sequence is always written as the **forward reference strand**.
</div>
</div>

Note:
The paired-end picture from Day 3 is now three columns: the mate is 249 bases downstream and the fragment is 400 bp. MAPQ is on the Phred scale: 60 means about a 1 in a million chance the placement is wrong; 0 means the read fits equally well elsewhere. A read that aligned to the reverse strand is stored reverse-complemented, with FLAG bit 16 set.

---

## FLAG: twelve yes/no answers in one number

<div class="cols wide-left" markdown="1">
<div class="widget widget-flag" data-flag="163"></div>
<div class="small" markdown="1">

- Each fact about a read is one **bit**: 0 = no, 1 = yes. The FLAG is the bits read as one number
- A normal pair is **99 + 147** or **83 + 163**
- `samtools view -f 16` keeps reads with that bit set; `-F 1024` drops them

<div class="q" markdown="1">
The boxes show 163. Click the **1024** box. What is the FLAG now, and what changed?
<span class="fragment"><br>→ 1187 = 163 + 1024: the same read, now marked as a duplicate</span>
</div>

<p class="links"><a href="https://broadinstitute.github.io/picard/explain-flags.html" target="_blank">Explain SAM Flags (Broad Institute)</a></p>
</div>
</div>

Note:
If binary numbers are new to you: start from all zeros, click 1, then 2, then both (3). Every combination gives a different total, so one number can store twelve independent answers. Then type 99 and 147. `-f 16` keeps reverse-strand reads; `-F 1024` drops duplicates. 163 = 128 + 32 + 2 + 1. "Properly paired" is the aligner's judgement that orientation and distance fit the library. Supplementary (2048) marks the second piece of a split read: the signature of a structural variant breakpoint in session 2. The Broad page does the same decoding online and is worth bookmarking.

---

## CIGAR and tags

<div class="cols" markdown="1">
<div class="small" markdown="1">

**CIGAR**: runs of operations, read left to right.

| Op | Meaning | Example |
|---|---|---|
| `M` | aligned (match **or** mismatch) | `151M` |
| `I` | insertion in the read | `60M2I89M` |
| `D` | deletion from the read | `70M3D81M` |
| `S` | **soft clip**: bases present but not aligned | `30S121M` |
| `N` | skipped reference (introns in RNA-seq) | `50M900N101M` |
| `=` `X` | match, mismatch (some long-read aligners) | `42=1X31=` |

A soft clip often marks the edge of a structural variant, or leftover adapter.
</div>
<div class="small" markdown="1">

**Tags** (`name:type:value`) carry everything else. One PacBio read, one field per line:

<pre class="filebox mid" data-file="examples/hifi_record.txt" data-label="samtools view hifi.bam | head -1"></pre>

`NM` edit distance · `RG` read group · `SA` where the rest of a split read aligned · `MM`/`ML` modified bases and their probabilities (Day 3) · `HP` haplotype
</div>
</div>

Note:
The PacBio record is one 32,891-base read; its CIGAR alone is 960 characters, using = and X. MM says "C+m": 5mC on cytosines, then how many Cs to skip between calls; ML gives each call's probability on a 0–255 scale. HP:i:2 = haplotype 2, PS = the phase block.

---

## BAM, CRAM and the index

<div class="cols" markdown="1">
<div markdown="1">

- **SAM**: text. Readable, huge
- **BAM**: the same records, binary and compressed in small blocks
- **CRAM**: stores only each read's **differences from the reference**. Smallest, but unreadable without that exact reference
- **Sorted by coordinate + index** (`.bai`, `.crai`): a tool can fetch the reads over one gene from a 100 GB file in a moment. That is how a browser streams reads over the internet
</div>
<div markdown="1">
<div class="small" markdown="1">

| One 30× genome | Size |
|---|---|
| FASTQ (gzipped) | ~50–100 GB |
| BAM | ~50–100 GB |
| CRAM | ~15–30 GB |
| VCF (gzipped) | ~0.1–1 GB |

</div>
<div class="why small" markdown="1">
Reads leave the aligner in FASTQ order, not genome order. **Sort, then index** before anything can look up a region: you will do exactly that in the practical.
</div>
</div>
</div>

Note:
BAM blocks are BGZF: gzip in 64 kb chunks, so the index can point at a chunk and decompress only that. The same trick (bgzip + tabix) indexes VCF, BED and GFF. Storage and compute now cost more than sequencing in many projects, hence CRAM.

---

## BED and GFF: intervals and gene models

<div class="cols" markdown="1">
<div markdown="1">
<pre class="filebox short" data-file="examples/bed.txt" data-label="kras_exons.bed"></pre>

<div class="small" markdown="1">

**BED**: chromosome, start, end, then optional name, score, strand. **0-based, end excluded** (Day 2). Exome target lists and "regions to analyse" are BED files.
</div>
</div>
<div markdown="1">
<pre class="filebox short" data-file="examples/gff3.txt" data-label="kras.gff3  (MANE Select transcript)"></pre>

<div class="small" markdown="1">

**GFF3 / GTF**: nine columns: sequence, source, **type**, start, end, score, strand, phase, **attributes**. **1-based, end included**. The `Parent=` attribute links exons to their transcript.
</div>
</div>
</div>

<div class="q small" markdown="1">
Find *KRAS* exon 2 in both boxes. What are its start coordinates?
<span class="fragment">→ BED 25245273, GFF 25245274: the same exon. The off-by-one from Day 2, in real files.</span>
</div>

Note:
KRAS is on the minus strand, so exon 1 has the highest coordinates. GTF is an older dialect of GFF with a different attribute syntax (gene_id "…"; transcript_id "…";); most tools read both. Phase (column 8) says where the first complete codon starts in a CDS feature.

---

## VCF: the header

<div class="cols" markdown="1">
<div markdown="1">
<pre class="filebox tall" data-file="examples/vcf_header.txt" data-label="bcftools view -h variants.vcf"></pre>
</div>
<div class="small" markdown="1">

Variants live in **VCF**. As with SAM, read the header first:

| Line | Says |
|---|---|
| `##fileformat` | VCF version |
| `##reference`, `##contig` | which genome, which sequences |
| `##INFO` | fields describing the **site** |
| `##FORMAT` | fields describing each **sample** at that site |
| `##FILTER` | names of the filters applied |
| `##…Command` | how the file was made |
| `#CHROM …` | column names; **sample names** come last |

<div class="why" markdown="1">
Every abbreviation in the body is **defined here**: ID, how many values, type, description. Two tools can use the same letters for different things, so check before you trust a field.
</div>
</div>
</div>

Note:
Real header from the NIST HG008 somatic benchmark (draft v0.4), two sample columns: HG008-N (normal) and HG008-T (tumour). Good example of "read the definition": scroll to FORMAT VAF, which here is the *expected* allele fraction from assembly copy numbers, not a measured read fraction as in most callers' output.

---

## VCF: one variant per line

<pre class="filebox short t12" data-file="examples/vcf_with_header.txt" data-label="variants near KRAS: part of the header, then the records  (normal and tumour columns)"></pre>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- `##` lines define the fields; `#CHROM` names the columns: eight fixed, then **FORMAT** (the keys) and one column per sample
- **GT**: `0` = REF, `1` = ALT (`2…` for multiallelics), `.` = unknown; `/` unphased, `|` phased
</div>
<div markdown="1">
<div class="q small" markdown="1">
Which line is the **somatic** variant, and how do you know?
<span class="fragment"><br>→ chr12:25245350 C>A (*KRAS* G12V): `0|0` in the normal, `1|0` in the tumour.</span>
</div>
<div class="why small" markdown="1">
**TCN 3, TAC 2** (defined in the header): three copies in the tumour, two mutated.
</div>
</div>
</div>

Note:
Indels are written with the base before them: `C → CAAAAAAAAAAAAA` inserts thirteen A's after that C. Fixed columns: CHROM POS ID REF ALT QUAL FILTER INFO. Scroll right for the sample columns. Phased genotypes say which haplotype (Day 1) carries the ALT allele. chr12:25249591 C→CAAAAAAAAAAAAA is a 13-base insertion in a homopolymer, homozygous in both: germline, and exactly the kind of site where indel calls are least reliable. The trio view of genotypes (child, mother, father columns) works the same way: one column per sample.

---

## Formats at a glance

<div class="small" markdown="1">

| Format | Holds | Text or binary | Index | Coordinates | Open it with |
|---|---|---|---|---|---|
| **FASTA** | reference sequence | text | `.fai` | — | `samtools faidx` |
| **FASTQ** | reads + qualities | text, gzipped | none | — | `zcat`, FastQC |
| **SAM / BAM / CRAM** | aligned reads | text / binary / binary | `.bai` `.csi` / `.crai` | 1-based | `samtools view` |
| **BED** | intervals | text | `.tbi` if bgzipped | 0-based, end excluded | any text tool, `bedtools` |
| **GFF3 / GTF** | gene models | text | `.tbi` if bgzipped | 1-based | any text tool |
| **VCF / BCF** | variants | text / binary | `.tbi` `.csi` | 1-based | `bcftools view` |

</div>

<div class="why" markdown="1">
Three habits: **read the header**, **check the reference and chromosome names match** across files, and **keep the index next to the file**.
</div>

---

## Checkpoint

<div class="tasks" markdown="1">
<div class="task fragment" markdown="1">A FASTQ has 2,060 lines. How many reads? <span class="fragment">→ 515</span></div>
<div class="task fragment" markdown="1">A read has FLAG 99 and CIGAR `30S121M`. Describe it. <span class="fragment">→ read 1 of a proper pair, forward strand; its first 30 bases did not align (soft clip)</span></div>
<div class="task fragment" markdown="1">`samtools view reads.bam chr12:25245350-25245350` fails with "random alignment retrieval only works for indexed files". Fix? <span class="fragment">→ sort by coordinate if needed, then `samtools index`</span></div>
<div class="task fragment" markdown="1">Three samples have genotypes `0/0`, `0/1` and `1/1` at one site. Who carries the ALT allele, and on how many chromosomes? <span class="fragment">→ nobody (homozygous REF); one copy (heterozygous); both copies (homozygous ALT)</span></div>
</div>

---

<!-- .slide: class="divider practical" data-background-color="#c4553a" -->
<div class="kicker">Session 1 · Practical · 30 min</div>

## samtools in your browser

Real HG008 reads around *KRAS*. Read headers, count, filter, sort, index and convert.

<a class="btn ghost" style="color:white !important;border-color:white" href="samtools.html" target="_blank">Open the samtools sandbox</a>

---

## Your turn <span class="timer" data-min="25"></span>

<div class="cols wide-left" markdown="1">
<div class="tasks" style="font-size:0.74em" markdown="1">
<div class="task" markdown="1">**Help first.** Type `samtools`, then `samtools view`, on their own. Which options select by FLAG?</div>
<div class="task" markdown="1">**Header.** Which aligner, which sample, and how is `tumour.bam` sorted?</div>
<div class="task" markdown="1">**Count.** How many reads? How many on the reverse strand?</div>
<div class="task" markdown="1">**Region.** Print the reads covering chr12:25245350. Depth in tumour and normal?</div>
<div class="task" markdown="1">**Sort and index.** Try to index `unsorted.bam`. Why does it fail? Fix it.</div>
<div class="task" markdown="1">**Filter.** Make a BAM of reverse-strand reads only. Check it with `flagstat`.</div>
<div class="task" markdown="1">**Convert.** Turn `tumour.bam` back into FASTQ. How many lines per read?</div>
<div class="task" markdown="1">**Variants.** In `somatic.vcf`, what are the tumour and normal genotypes?</div>
</div>
<div markdown="1">
<a class="btn" href="samtools.html" target="_blank">Open the sandbox</a>

<div class="card gold small" markdown="1">
### In the sandbox

- **Tasks** lists these steps with commands to click
- `help` says what works here
- It is a teaching shell: pipes and `>` work, loops do not
</div>

<p class="small" markdown="1">**Extension:** find the `MM`, `ML` and `HP` tags of a read in `hifi.bam`.</p>
</div>
</div>

Note:
The sandbox opens in a new tab. samtools and bcftools run inside the browser (WebAssembly); nothing is installed or uploaded. Files made in the sandbox appear in the Files strip in orange. The sandbox is samtools and bcftools only: you look at these reads in GW in Session 2.
Answers (try the tasks first): (1) `-f` requires bits, `-F` excludes them (and `-G`, `--rf` in newer versions). (2) bwa mem 0.7.17; SM:HG008-T; SO:coordinate. (3) 515 reads; 258 reverse (`samtools view -c -f 16`). (4) `samtools depth -r chr12:25245350-25245350 tumour.bam normal.bam` → 72 and 43. (5) index fails: "Unsorted positions", because an index needs reads in coordinate order; `samtools sort -o sorted.bam unsorted.bam`, then `samtools index sorted.bam`. (6) `samtools view -b -f 16 -o reverse.bam tumour.bam`; flagstat shows 258 reads. (7) `samtools fastq tumour.bam | head -8`: four lines per read. (8) `bcftools view -H somatic.vcf`: normal 0|0, tumour 1|0. Extension: `samtools view hifi.bam | head -1 | cut -f 12- | tr '\t' '\n'`.

---

<!-- .slide: class="divider" data-background-color="#264653" -->
<div class="kicker">Break · 15 min</div>

## Coffee break

After the break, Session 2: *The NGS workflow*.

---

<!-- .slide: class="divider" data-background-color="#1f6468" -->
<div class="kicker">Session 2 · Lecture</div>

## The NGS workflow

You know the files. Now the steps that turn one into the next, and how to check each.

---

## Quality control

<div class="cols wide-left" markdown="1">
<div class="chart short" data-chart="qualbyposition"><canvas></canvas></div>
<div class="small" markdown="1">

**FastQC** reports on one FASTQ; **MultiQC** gathers many reports into one page:

- Per-base **quality** (drops at read ends)
- **Adapter** content (insert shorter than read)
- **GC** distribution (contamination, bias)
- **Duplication** level (low input, over-amplified)

**fastp / Trimmomatic** trim adapters and low-quality tails.
</div>
</div>

<p class="links">Real reports, HG008 tumour and normal: <a href="reports/multiqc_report.html" target="_blank">MultiQC (all four files)</a> <a href="reports/HG008-T_R1_fastqc.html" target="_blank">FastQC tumour R1</a> <a href="reports/HG008-T_R2_fastqc.html" target="_blank">tumour R2</a> <a href="reports/HG008-N_R1_fastqc.html" target="_blank">normal R1</a> <a href="reports/HG008-N_R2_fastqc.html" target="_blank">normal R2</a></p>

<div class="why small" markdown="1">
QC failures should trigger **explanation**, not just trimming. Over-trimming throws away real signal; under-trimming leaves adapters that misalign.
</div>

Note:
The chart is an illustrative per-position quality profile. In the MultiQC report, look at: General Statistics (reads, %GC, % duplicates), Sequence Quality Histograms (R2 is a little worse than R1, as usual), Per Sequence GC Content, Adapter Content. Read the four FastQC reports in your own time: each module has a pass / warn / fail mark, and a "fail" is a prompt to think, not a verdict.
A caveat: these reports are made from the read pairs in our teaching bundle (about 200,000 tumour and 350,000 normal pairs from the teaching loci), not from the whole 195x and 169x runs, and only from reads that aligned. Quality, GC and adapter plots are representative; duplication and over-represented-sequence figures are not, because we sampled a few regions.

---

## Alignment: finding each read's home

<div class="cols" markdown="1">
<div markdown="1">

- ~600 million reads, each searched against 3.1 Gb: brute force is hopeless
- **Index** the reference once, then *seed and extend*: find short exact matches, then extend them into a full alignment that allows gaps
- **BWA-MEM** for short-read DNA, **minimap2** for long reads, **STAR** for RNA (it must jump introns)
- For each read: position, strand, **CIGAR** and **MAPQ**, written as SAM
</div>
<div markdown="1">
<div class="why" markdown="1">
**MAPQ 0** = the read fits equally well in several places: repeats (Day 1) and near-identical genes such as *SMN1/SMN2*. Most callers ignore such reads, so those regions go dark.
</div>
</div>
</div>

---

## After alignment: sort, mark duplicates, check

<div class="cols" markdown="1">
<div markdown="1">

- **Sort** by coordinate and **index** (the practical you just did)
- **Mark duplicates**: PCR copies of one fragment align to the **same start and end**. They are flagged (FLAG 1024), not deleted; callers skip them

Then check the BAM before calling anything:

- % of reads **mapped** and **properly paired**; **duplication** rate
- **Mean depth**, and % of the target above 20×
- Does the sample's **sex** match the paperwork?
</div>
<div markdown="1">
<pre class="filebox mid" data-file="examples/flagstat.txt" data-label="samtools flagstat tumour.bam"></pre>
<div class="why small" markdown="1">
A duplicate is one molecule counted twice. Without marking, ten copies of one PCR error look like ten reads supporting a variant.
</div>
</div>
</div>

Note:
GATK pipelines add base quality score recalibration (BQSR) here, correcting systematic errors in reported qualities (exome block). Tools: samtools sort/index/markdup, Picard or GATK MarkDuplicates, GATK BaseRecalibrator; mosdepth for coverage; MultiQC to gather it all. UMIs (Day 3, ctDNA) are the stronger way to recognise copies of one molecule. Sample swaps are common enough that sex and genotype-fingerprint checks are standard in clinical pipelines.

---

## Yesterday's signals, in today's files

<div class="cols wide-left" markdown="1">
<div class="small" markdown="1">

| What you saw in the reads (Day 3) | Where the BAM records it |
|---|---|
| A column of mismatches (SNV) | the read's bases in `SEQ`, their confidence in `QUAL` |
| A small gap or extra bases (indel) | `D` or `I` in the **CIGAR** |
| A pair too far apart, facing the wrong way, or on two chromosomes | **FLAG** (proper-pair bit off; strand bits), mate position `RNEXT` `PNEXT`, template length `TLEN` |
| A clipped read | `S` in the **CIGAR** |
| The rest of a split read, aligned elsewhere | a **supplementary** record (FLAG 2048) and the `SA` tag |
| A pale read that fits in several places | **MAPQ 0** |
| A copy of another fragment | duplicate bit (FLAG 1024) |
| Depth | how many records cover the position |

</div>
<div markdown="1">
<div class="why" markdown="1">
A variant caller sees only these fields. Each picture from Day 3 is a pattern in columns you can now read.
</div>
<a class="btn" href="genome-explorer.html?set=short" target="_blank">The Day 3 variants in GW</a>
<div class="q small" markdown="1">
Which fields would you check for a tandem duplication?
<span class="fragment"><br>→ pairs facing outwards (strand bits in FLAG, negative-looking `TLEN`), clipped reads with an `SA` tag pointing back to the start of the copy, and higher depth</span>
</div>
</div>
</div>

Note:
The Day 3 slides on what each variant type looks like (deletion, insertion, duplication, inversion, translocation, and the hard regions) are the reference for the practical at the end of this session. Day 3 also has the depth simulator: at 10× with a 3-read minimum about 5% of true heterozygotes are missed, which is why a caller also needs to know the depth before it can say a variant is absent.

---

## How a variant caller thinks

<div class="cols" markdown="1">
<div markdown="1">

At each position, weigh the **evidence**:

- How many reads support REF and ALT (**allele depth**, `AD`)?
- **Base qualities** of those bases
- **Mapping qualities** of those reads
- Both **strands**? Spread along the reads, or only at their ends?
- What fractions does the **sample** predict? 0, 50, 100% for a diploid germline; anything for a tumour (Day 1)

→ a likelihood for each genotype → the best genotype and its confidence (**GQ**), written to the VCF
</div>
<div markdown="1">
<div class="card coral" markdown="1">
### Classic artefacts

- **Strand bias**: ALT only on forward reads
- **Low MAPQ**: repeats and near-identical genes
- **Homopolymers** and short repeats: indel errors
- **Fixation / oxidation damage**: C>T, G>T
- **PCR duplicates** inflating support
</div>
<div class="why small" markdown="1">
**Somatic** callers compare tumour with normal and must call variants at a few percent. **Germline** callers assume a ploidy. Choosing the right kind of caller is a "what is this sample?" decision.
</div>
</div>
</div>

Note:
Germline: GATK HaplotypeCaller, DeepVariant (which turns read pile-ups into images for a neural network), bcftools. Somatic: Mutect2, Strelka2, ClairS/DeepSomatic for long reads. SV callers (Manta, Delly, dysgu, Sniffles) use the depth, pair and split-read signals from Day 3.

---

## Benchmarks: how do we know a pipeline works?

<div class="cols" markdown="1">
<div markdown="1">

- **Genome in a Bottle (GIAB, NIST)**: reference samples with high-confidence "truth" variant sets
  - **HG001** = NA12878 (our trio daughter!)
  - **HG002** = Ashkenazi son (+ parents HG003/HG004)
  - **HG008**: a **tumour–normal** pair (pancreatic cancer), the data behind this module's later practicals
- Compare your calls to the truth: **precision** (how many calls are right) and **recall** (how many true variants you found), with tools like `hap.py`
</div>
<div markdown="1">
<div class="stats">
<div class="stat"><b>Precision</b><span>TP / (TP + FP): "when I call a variant, am I right?"</span></div>
<div class="stat coral"><b>Recall</b><span>TP / (TP + FN): "did I find them all?"</span></div>
</div>
<div class="why small" markdown="1">
Your coursework asks you to **evaluate** a pipeline. Benchmarking against GIAB truth sets is exactly how professional labs validate.
</div>
</div>
</div>

---

## Reproducibility and workflows

<div class="cols" markdown="1">
<div markdown="1">

A result is only as good as your ability to **re-run** it:

- Record **tool versions**, **parameters**, **reference build** and **annotation versions**
- **Containers** (Docker / Singularity / Apptainer) freeze software environments
- **Workflow managers** chain steps, resume after failures, and scale to HPC/cloud
- **Nextflow** + **nf-core** community pipelines, e.g. `nf-core/sarek` for germline & somatic variant calling
</div>
<div markdown="1">
```groovy
process ALIGN {
  container 'biocontainers/bwa:0.7.17'
  input:  tuple val(id), path(reads)
  output: path "${id}.bam"
  script:
  """
  bwa mem ref.fa ${reads} | samtools sort -o ${id}.bam
  """
}
```
<p class="tiny">A taste of Lectures 13–14 (simplified).</p>
</div>
</div>

---

## Data governance and the future

<div class="cols" markdown="1">
<div markdown="1">

**Governance**

- Genomes are **identifiable** and **special category** data (UK GDPR)
- Consent covers specific uses; secondary findings need policy
- Large datasets live in **Trusted Research Environments** (Genomics England, UK Biobank RAP): you bring the code to the data
</div>
<div markdown="1">

**Where it's heading**

- Routine **WGS** in healthcare; newborn genomes (Generation Study)
- **Long reads** and **pangenome** references entering clinical use
- AI predictors (AlphaMissense, SpliceAI) inside annotation
- Multi-omics: genome + transcriptome + methylome + records
- **Equity**: diverse reference data so tools work for everyone
</div>
</div>

---

## Checkpoint

<div class="tasks" markdown="1">
<div class="task fragment" markdown="1">Paired-end reads across a locus have normal depth, but mates align on the **same strand** (`→ →` or `← ←`). What SV is this? <span class="fragment">→ an **inversion**</span></div>
<div class="task fragment" markdown="1">Why might a variant call marked `PASS` with `QUAL 50` still be a false positive? <span class="fragment">→ misalignment near an indel, homopolymer slippage, strand bias, or very low depth: always inspect the reads</span></div>
<div class="task fragment" markdown="1">What is the difference between **precision** and **recall** when benchmarking against a GIAB truth set? <span class="fragment">→ precision = fraction of your calls that are true; recall = fraction of true variants that you found</span></div>
</div>

---

<!-- .slide: class="divider practical" data-background-color="#c4553a" -->
<div class="kicker">Session 2 · Practical · 30 min</div>

## Read the evidence

A variant call is a claim. Check it against the reads. This is **practice** for coursework part 1: the answers are in the notes.

<a class="btn ghost" style="color:white !important;border-color:white" href="genome-explorer.html?view=challenge" target="_blank">Open the reads in GW</a>

---

## Part A · Decode the files <span class="timer" data-min="4"></span>

<div class="cols" markdown="1">
<div class="small" markdown="1">

```text
@A00123:8:H5KVYDSXX:2:2207:15013:3317 2:N:0:TTAGGCAT
GGCAGGTTGGTATCAAGGTTACAAGACAGGTTTAAGGAGACCAATAGAAACTGGG
+
FFFF:FFFF,FFFFFFFFFF:FFFFFFFF,FFFF:FFFFFFFFFFFFFFF:FFFF
```

1. Which **read of the pair** is this, and how many bases are below **Q20**?
</div>
<div class="small" markdown="1">

```text
##FILTER=<ID=LowQual,Description="QUAL < 30">
##FORMAT=<ID=AD,Number=R,Type=Integer,Description="Allelic depths">
#CHROM POS       ID  REF ALT QUAL FILTER   INFO  FORMAT    S1
chr2   135851076 .   G   A   25   LowQual  DP=6  GT:AD:GQ  0/1:5,1:12
```

2. What is the genotype, and what does `AD` say?
3. Why was the call **filtered**? Would you trust it?
</div>
</div>

Note:
Answers (try the questions first). 1. Read 2 (the `2:` after the space); the two commas (`,` = Q11) are below Q20, the colons are Q25. 2. 0/1, heterozygous; AD is defined in the ##FORMAT header line: allelic depths, 5 reads REF and 1 ALT, very unbalanced for a het. 3. QUAL 25 is below the LowQual threshold of 30 defined in the ##FILTER line; depth 6, one ALT read, GQ 12: possibly a sequencing error or an under-sampled het. Get more depth before trusting it.

---

## Part B · True or false? <span class="timer" data-min="26"></span>

<div class="cols" markdown="1">
<div markdown="1">
<pre class="filebox tall t12" data-file="examples/challenge_vcf.txt" data-label="challenge.vcf  (bcftools calls, HG008 normal and tumour)"></pre>

<a class="btn" href="genome-explorer.html?view=challenge" target="_blank">Open the reads in GW</a> <a class="btn ghost" href="bundle/practice/challenge.vcf" download>challenge.vcf</a>
</div>
<div class="small" markdown="1">

Eight calls from a variant caller run with loose settings. Some are real, some are not.

<div class="tasks" markdown="1">
<div class="task" markdown="1">**Go there.** Click the viewer, type `/` then the position, e.g. `chr12:25245350`, and press Enter. Zoom until you can see single bases.</div>
<div class="task" markdown="1">**Judge each call**: real germline, real somatic, or false? Use depth, the number of ALT reads, both strands, and what the sequence around it looks like.</div>
<div class="task" markdown="1">**Compare** with `FILTER` and `QUAL`. Does `PASS` always mean real?</div>
</div>

<div class="why" markdown="1">
Prefer IGV or desktop GW? The same reads are in today's download (`kras_region_tumour.bam`, `kras_region_normal.bam`).
</div>
</div>
</div>

Note:
The VCF box scrolls: header first, then eight records; the columns after FORMAT are normal (HG008-N-D) then tumour (HG008-T), each GT:DP:AD. In GW, `/` opens the command box; a position or region typed there moves the view. Answers, against the NIST benchmark (judge the calls yourself first):

- 25202389 TGAGGAGG>TGAGG: real, germline, homozygous 3 bp deletion (32/34 and 58/60 reads).
- 25204642 A>C: FALSE, although it says PASS with QUAL 50. Only 2 reads cover the base, because it sits inside a real homozygous 2 bp deletion (chr12:25204640 CAA>C); the two reads are misaligned around it. Depth 2 is the giveaway.
- 25221028 A>C: false. LowQual; 3 ALT reads in the tumour, all on one strand, inside a run of A's.
- 25231092 T deletion in a run of 27 T's: false (not in the benchmark). LowQual; a few reads of every length is what polymerase slippage in a homopolymer looks like.
- 25244129 G>A: real, germline heterozygote in both (18/46 and 25/66).
- 25245350 C>A: real, somatic: KRAS G12V. 0 of 43 normal reads, 44 of 66 tumour reads.
- 25246540 G>A: real, germline heterozygote. Normal 19/34 (about half) but tumour 46/69 (two thirds): the tumour has three copies of this region, two of them carrying A. Same 2:1 ratio as KRAS G12V next door.
- 25249591 13 bp insertion in a run of A's: a real variant, but the call is wrong. The caller says heterozygous with 4 supporting reads; the benchmark (from long-read assemblies) says homozygous in both samples. Short reads rarely span a 30-base homopolymer cleanly.

Take-home: FILTER is a hint, not a verdict; one false call passed, and the hardest sites are homopolymers.

---

## Part C · True or false? Structural variants <span class="timer" data-min="15"></span>

<div class="cols" markdown="1">
<div markdown="1">
<pre class="filebox tall t12" data-file="examples/challenge_sv_vcf.txt" data-label="challenge_sv.vcf  (SV calls, HG008 normal and tumour)"></pre>

<a class="btn" href="genome-explorer.html?view=svc1" target="_blank">Open the reads in GW</a> <a class="btn ghost" href="bundle/practice/challenge_sv.vcf" download>challenge_sv.vcf</a>
</div>
<div class="small" markdown="1">

Six structural variant calls. **Every one is `PASS`.** Some are real, some are not.

- `<DEL>`, `<DUP>`, `<INV>`: the variant runs from `POS` to `END`
- `C[chrX:95812869[` is a **breakend** (`BND`): the sequence here is joined to chrX at that position
- `PE` / `SR`: read pairs and split reads that support the call

<div class="tasks" markdown="1">
<div class="task" markdown="1">**Look at both ends.** One button per call; two-ended calls open with a pane for each end.</div>
<div class="task" markdown="1">**Judge each call**: real somatic, or false? Count *independent* supporting reads, click reads for mapping quality, read the RepeatMasker track at each end, check the normal, and ask whether coverage changes the way the call predicts.</div>
<div class="task" markdown="1">**One call is real but is not what the caller says it is.** Which one, and what else is going on there?</div>
</div>

<div class="why" markdown="1">
Prefer IGV or desktop GW? The same reads are in today's download (`sv_challenge_tumour.bam`, `sv_challenge_normal.bam`).
</div>
</div>
</div>

Note:
The VCF box scrolls: header first, then six records. All six passed a caller's filters, so `FILTER` cannot help here; the reads have to. A real somatic SV is supported by many different reads (different start positions), with high mapping quality, at both ends, in the tumour only. Answers (judge the calls yourself first). "Real" means every caller found it in Illumina, PacBio and Nanopore data from the same tumour; "false" means one short-read caller reported it and no long-read caller did.

- sv1, chr1 to chr6: FALSE. `PE` 2, `SR` 2 looks like four pieces of evidence, but the two pairs start and end at exactly the same bases with the same clipping. They are duplicates: one chimeric DNA fragment made during library preparation, copied by PCR. One molecule out of ~45 is not a variant.
- sv2, 242 kb duplication on chr8: FALSE. No split reads at either end. Both ends sit in copies of the same repeat (THE1D, a retrotransposon LTR) inside the beta-defensin segmental duplications; mapping quality is lower than elsewhere and the normal has a matching pair too. Coverage is uneven at both ends in the normal as well as the tumour, so depth cannot settle it. Pairs here join one repeat copy to another because the aligner cannot tell the copies apart.
- sv3, chr10 to chr19: FALSE. Both ends are alpha satellite (ALR/Alpha) beside a centromere. Many reads have mapping quality 0, the reads are full of mismatches, there are no split reads, and the normal shows the same pairs (3). Centromeric satellite on different chromosomes is nearly identical, so mates land on the wrong chromosome.
- sv4, 1.8 kb deletion on chr10 (in CUZD1): real, somatic. Tumour coverage falls from ~25 to ~10 inside it, so one copy is lost; ~20 pairs span the gap with too large an insert, 9 reads are split exactly at the two edges; the normal is flat with nothing.
- sv5, chr18 to chrX: real, somatic. Clipped reads pile up at one base on each side and their mates sit on the other chromosome; nothing in the normal. Look right of the chr18 breakpoint: tumour coverage is zero for ~1.1 kb, then returns. That is the other half of a reciprocal translocation, which lost a little DNA at the break; its second junction lands in an L1 repeat on chrX, where short reads map poorly, so only long-read callers reported it.
- sv6, "inversion" on chr20: a real somatic rearrangement, but not a simple inversion. An inversion has two junctions, one at each end; here only one exists (the same-strand pairs all point the same way). Tumour coverage steps up at the breakpoint instead of staying flat, and 500 bp further on (chr20:38,430,138) another set of clipped reads has mates on chr2. Several breaks joined together in one event: a complex rearrangement that the caller reported as the nearest simple type.

Take-home: count molecules, not reads; check mapping quality and the repeat track before believing a pair; and treat the SV type in a VCF as the caller's best guess at a simple label.

---

## Coursework part 1: read the evidence

<div class="cols three" markdown="1">
<div class="card teal" markdown="1">
### What you get

- **`coursework.vcf`**, on **Learning Central**: twelve new calls, ten small variants and two SVs. **Not** today's files
- **BAM** files for HG008, tumour and matched normal, around each call
- Open them in GW or IGV with the **hg38** reference; the bundle has a README
</div>
<div class="card gold" markdown="1">
### What you hand in
For **each call**:

- A verdict: **germline**, **somatic** or **false**, and how sure you are
- A **genome browser view** (GW or IGV) of tumour and normal at the site
- A short discussion of what that view shows
</div>
<div class="card coral" markdown="1">
### What to discuss

- **Context**: homopolymer, repeat, a nearby indel, the gene and exon
- **Read evidence**: depth, ALT reads in each sample, both strands, base and mapping quality
- **Read pairs**: orientation, insert size, soft clips, mates mapped elsewhere
</div>
</div>

<div class="card plum small" markdown="1">
**Marks go to the reasoning**, not the verdict alone: point at what you see in the browser, back the numbers with `samtools` or `bcftools` commands, and say what extra data would settle a call you are unsure of. Today's practical (Parts B and C) was the rehearsal, with answers in the notes; the coursework is the same task on **different calls that you have not seen**, in about 1,000 words. Be ready to open any of them at your presentation on **Fri 5 Feb**. Report and slides are due **Thu 4 Feb 2027, 1 pm**.
</div>

Note:
This is part 1 of the single module report, worth 20% of the module, about 1,000 of its 4,000 words. The calls you checked in class today are not the coursework: they were practice, and their answers are in the notes of those slides. The coursework VCF holds different calls from the same HG008 tumour and normal. It tests what Day 4 taught: reading FASTQ/SAM/BAM/VCF fields, using a genome browser and samtools to pull out evidence, and knowing the classic artefacts (low depth, strand bias, homopolymers, misalignment next to an indel, low MAPQ). Learning outcomes: MLO-1 (apply tools and formats to handle NGS data) and MLO-3 (manipulate SAM/BAM/VCF with command-line tools).
The browser view is the centre of each answer. A good answer reads like the Part B answers: "0 of 43 normal reads and 44 of 66 tumour reads carry A, on both strands, MAPQ 60, not in a repeat: real, somatic". A weak one repeats QUAL and FILTER from the VCF. Show tumour and normal together, zoomed in far enough to see bases, and annotate or caption the screenshot so the marker knows where to look. The coursework has twelve calls, `cw1` to `cw12`: ten small variants (nine substitutions and one indel) and two structural variant calls (`cw11` and `cw12`, both written as `<DEL>` with `END` and `SVLEN`, and `PE` and `SR` counts in place of `AD`). For the structural calls the read-pair signals from the SV slides apply: insert size, orientation, split and soft-clipped reads, and depth across the call. Depth across the region, soft clips and what the two samples show together matter at several of the small variants too.
FILTER and QUAL are hints, as Part B showed. A wrong verdict with careful, checkable reasoning scores better than a right one with none. Expect to be asked about one of your calls on the Friday.
Parts 2 and 3 (alignment; exome pre-processing, calling and annotation) are briefed in their own blocks and go into the same report.

---

## Four-day recap

<div class="cols four" markdown="1">
<div class="card teal" markdown="1">
### Day 1
What a sample is: cells, tissues, mixtures. The genome as molecule and map; genes to proteins.
</div>
<div class="card gold" markdown="1">
### Day 2
Builds and coordinates. Variant classes, consequences, HGVS. VEP, IGV.
</div>
<div class="card coral" markdown="1">
### Day 3
How reads are made: libraries, short and long reads, errors, modified bases. Choosing an assay. What SNVs and structural variants look like in reads.
</div>
<div class="card plum" markdown="1">
### Day 4
The files, opened: FASTQ, BAM, VCF. samtools. The workflow from reads to calls; callers and benchmarks; checking calls against the reads.
</div>
</div>

<div class="why" markdown="1">
Next: **NGS Sequence Alignment** with Rob Andrews. You'll run BWA and SAMtools on real data, and every FLAG, CIGAR and MAPQ you see will already mean something.
</div>

<div class="card small" markdown="1">
**Reading:** Goodwin, McPherson & McCombie (2016) *Nat Rev Genet* 17:333 · Li et al. (2009) *Bioinformatics* 25:2078 (SAM and samtools) · Danecek et al. (2011) *Bioinformatics* 27:2156 (VCF) · the SAM and VCF specifications at *samtools.github.io/hts-specs*
</div>
