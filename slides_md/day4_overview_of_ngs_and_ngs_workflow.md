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

<div class="pictures-only" markdown="1">
<div class="cols wide-left middle" markdown="1">
<div markdown="1">
<div class="svgfile" data-file="figures/library_molecule.svg"></div>
<div class="svgfile" data-file="figures/sv_clues.svg" data-style="max-height:270px"></div>
</div>
<div markdown="1">
<figure class="struct"><img src="img/photo/novaseq_flowcell.jpg" alt="" style="max-height:190px;border-radius:8px"></figure>
<figure class="struct" style="margin-top:10px"><img src="img/photo/visium_mouse_brain.png" alt="" style="border-radius:8px"></figure>
</div>
</div>
</div>

Note:
A reminder of Day 3. The labels are hidden on purpose: what does each picture show? Answers: what a library molecule is made of; the flow cell it is read on; how read pairs, split reads and depth give a structural variant away; and that the library decides what a read means (here, where in a tissue section an RNA came from).

---

## Today

<div class="cols" markdown="1">
<div class="card teal" markdown="1">
### Session 1
**File formats, read carefully**

- The workflow as a chain of files
- FASTA, FASTQ and base quality
- Lanes; samtools; SAM and BAM: header, records, FLAG, CIGAR, index
- BED, GFF and VCF
- Practical: *samtools in your browser*
</div>
<div class="card coral" markdown="1">
### Session 2
**The NGS workflow**

- QC, adapter trimming, alignment, duplicates
- Variant calling: how you decide, how software decides
- Benchmarks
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

<pre class="filebox mid" data-file="examples/fasta.txt" data-label="kras_exon2.fa"></pre>

- A `>` line names the sequence; the lines after it are the sequence, wrapped at a fixed width
- A genome FASTA has one record per chromosome, plus unplaced pieces: ~3 GB
- **Lower-case** bases are repeats (soft-masked, Day 1); **N** is unknown sequence
</div>
<div markdown="1">

<pre class="filebox mid" data-file="examples/fai.txt" data-label="kras_exon2.fa.fai  (made by: samtools faidx kras_exon2.fa)"></pre>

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
Day 2 covered why there are several builds and how liftover converts coordinates between them. It also introduced pangenome graphs, which have their own formats (GFA for the graph, GAF for reads aligned to it); their results are usually projected back to GRCh38, so BAM and VCF still apply. This slide is the practical side: before you use any file, find out which reference it was made with.
Common GRCh38 flavours: the "no-alt analysis set" (primary chromosomes, unplaced contigs, decoys, EBV; recommended for most short-read pipelines), and the full set with alt contigs and HLA alleles, which needs an alt-aware aligner. GRCh37 flavours: hg19 (`chr1`, `chrM`), b37 and hs37d5 (`1`, `MT`, with decoys). The mitochondrial sequence also differs between hg19 (an older sequence) and b37/GRCh38 (rCRS, 16,569 bp).
CRAM stores each read as its differences from the reference, so you need the exact FASTA to read it back; the header's `M5` tag (a checksum of each sequence) lets tools check.

---

## What is a lane?

<div class="svgfile" data-file="figures/flowcell_lanes.svg" data-style="max-height:400px"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- A flow cell (Day 3) is split into separate channels called **lanes**. Each lane is loaded and imaged on its own
- One sample is often read in **several lanes**, to get enough reads
</div>
<div class="why small" markdown="1">
A lane is a **batch**. You will meet it three times today: in every read's name, in the FASTQ file names, and as a read group in the BAM header.
</div>
</div>

Note:
The number of lanes depends on the machine and flow cell: one on a MiSeq, two or four on a NovaSeq 6000, eight on the largest NovaSeq X flow cell. Several samples share a lane because each library carries its own index (Day 3); sorting reads by index is called demultiplexing. Lanes are kept apart in the files because problems are often lane-wide: a bubble, a loading error, or a poor run affects every read in that lane and none in the others.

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
<pre class="filebox mid" data-file="examples/fastq_r1.txt" data-label="sample_R1.fastq"></pre>
<pre class="filebox mid" data-file="examples/fastq_r2.txt" data-label="sample_R2.fastq"></pre>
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

## samtools flagstat: the FLAGs, counted

<div class="cols" markdown="1">
<div markdown="1">
<pre class="filebox tall" data-file="examples/flagstat.txt" data-label="samtools flagstat tumour.bam"></pre>
</div>
<div class="small" markdown="1">

`flagstat` reads every record's FLAG and **counts how many reads have each bit set**. It is the quickest health check of a BAM.

| Line | FLAG bit | Here |
|---|---|---|
| in total | every record | 515 |
| mapped | 4 is **off** | 515, 100% |
| properly paired | 2 | 508, 98.6% |
| read1 / read2 | 64 / 128 | 252 / 263 |
| duplicates | 1024 | 0: not marked yet |
| supplementary | 2048 | 0 |

Each line is written `passed + failed`: the second number counts reads with the "failed QC" bit (512).
</div>
</div>

Note:
This is the small practice BAM you will use in the sandbox, so the numbers are tiny; a whole genome has around a billion records. What to expect from a good human short-read BAM: more than 99% mapped and more than 95% properly paired. A low mapped percentage suggests contamination or the wrong reference; a low properly-paired percentage suggests a library problem. "Singletons" are reads whose mate did not map. "Mate mapped to a different chr" is normally a small number; these pairs are one of the structural variant clues from Day 3.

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

<pre class="filebox h300" data-file="examples/hifi_record.txt" data-label="samtools view hifi.bam | head -1"></pre>

`NM` edit distance · `RG` read group · `SA` where the rest of a split read aligned · `MM`/`ML` modified bases and their probabilities (Day 3) · `HP` haplotype
</div>
</div>

Note:
The PacBio record is one 32,891-base read; its CIGAR alone is 960 characters, using = and X. MM says "C+m": 5mC on cytosines, then how many Cs to skip between calls; ML gives each call's probability on a 0–255 scale. HP:i:2 = haplotype 2, PS = the phase block.

---

## Decode a CIGAR

<div class="cols wide-left" markdown="1">
<div class="widget widget-cigar"></div>
<div class="small" markdown="1">

Read the CIGAR, fill in the boxes, then press **Check**. The picture shows the read against the reference.

| Operation | Uses up bases of the… |
|---|---|
| `M` `=` `X` | read **and** reference |
| `I` `S` | read only |
| `D` `N` | reference only |

<div class="why" markdown="1">
**Next one** gives six examples, easy to hard. You can also type your own CIGAR in the box.
</div>
</div>
</div>

Note:
Length of the read = add up M, I, S, = and X. Reference bases covered = add up M, D, N, = and X. An `M` means "aligned", not "matches": a CIGAR written with M cannot tell you how many mismatches there are (the `NM` tag can), so that box is switched off. The last example uses `=` and `X`, where mismatches can be counted. Answers for the six examples (clipped, inserted, deleted, mismatches, read length, reference covered): 151M → 0, 0, 0, –, 151, 151. 30S121M → 30, 0, 0, –, 151, 121. 60M2I89M → 0, 2, 0, –, 151, 149. 70M3D81M → 0, 0, 3, –, 151, 154. 10S50M1I40M2D50M → 10, 1, 2, –, 151, 142. 42=1X31=2I20=1X54= → 0, 2, 0, 2, 151, 149.

---

## SAM and BAM: the same reads, two forms

<div class="cols" markdown="1">
<div markdown="1">

| | **SAM** | **BAM** |
|---|---|---|
| What it is | plain text | the same text, **compressed** |
| Can you read it? | yes, in any text tool | no: it is binary |
| Size | very large | about 4–5× smaller |
| Look inside with | `less`, `head` | `samtools view` |
| Used for | looking, teaching | almost everything |

</div>
<div markdown="1">

- Nothing is lost or added: `samtools view` turns one into the other
  - `samtools view -b reads.sam > reads.bam`
  - `samtools view -h reads.bam` prints it as SAM
- Everything on the last five slides (header, eleven columns, FLAG, CIGAR, tags) is inside a BAM, exactly as you saw it

<div class="why small" markdown="1">
So far we have been reading SAM text that `samtools view` printed from a BAM. On disk you will almost always have the **BAM**.
</div>
</div>
</div>

Note:
**CRAM** is a third form: it stores only each read's differences from the reference, so it is smaller again (a 30× genome is ~50–100 GB as BAM, ~15–30 GB as CRAM), but it cannot be read back without that exact reference FASTA. samtools reads and writes all three. A BAM is compressed in small blocks (BGZF: gzip in chunks of up to 64 kb), which is what makes the index on the next slide possible.

---

## Sorting and the index: `.bam` and `.bam.bai`

<div class="svgfile" data-file="figures/sam_bam_index.svg" data-style="max-height:330px"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- **Sort** first: the index only works when reads are in genome order
- **`samtools index tumour.bam`** writes `tumour.bam.bai`, a small second file
- With it, a tool reads only the part of the BAM it needs: one gene out of 100 GB, in a moment
</div>
<div class="small" markdown="1">
<div class="why" markdown="1">
Keep the two files **together, with matching names**: `tumour.bam` and `tumour.bam.bai`. Genome browsers will not open a BAM without its index. If you change or re-sort the BAM, make the index again.
</div>
</div>
</div>

Note:
The index is like the index at the back of a book: it does not hold the reads, only where to find them. That is also how a browser shows reads from a file on the internet: it downloads the small `.bai`, then asks the server for just the bytes covering the region on screen. The numbers in the drawing are made up. The same idea indexes other formats: `.fai` for FASTA (earlier today), `.crai` for CRAM, and `.tbi` or `.csi` (made by tabix) for compressed VCF, BED and GFF. You sort and index a BAM yourself in the practical.

---

## BED and GFF: intervals and gene models

<pre class="filebox h112" data-file="examples/bed.txt" data-label="kras_exons.bed"></pre>

<p class="small" markdown="1">**BED**: chromosome, start, end, then optional name, score, strand. **0-based, end excluded** (Day 2).</p>

<pre class="filebox h150" data-file="examples/gff3.txt" data-label="kras.gff3  (MANE Select transcript)"></pre>

<p class="small" markdown="1">**GFF3 / GTF**: a **type** for each line (mRNA, exon, CDS); `Parent=` links exons to their transcript. **1-based, end included**.</p>

<div class="gw-embed mini" data-views="bedgff"></div>

Note:
The viewer shows these two files as tracks (no reads here): `kras_exons.bed` (five boxes, one per exon) and `kras.gff3` (the transcript, with exons joined by introns and the coding part drawn thicker). Zoom in on exon 2 and compare its start in the two boxes above: BED says 25245273, GFF says 25245274. It is the same exon: the off-by-one from Day 2, in real files.
BED files are also used for exome target lists and "regions to analyse". GFF has nine columns: sequence, source, type, start, end, score, strand, phase, attributes. KRAS is on the minus strand, so exon 1 has the highest coordinates. GTF is an older dialect of GFF with a different attribute syntax (gene_id "…"; transcript_id "…";); most tools read both. Phase (column 8) says where the first complete codon starts in a CDS feature.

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

<pre class="filebox h270 t12" data-file="examples/vcf_with_header.txt" data-label="variants near KRAS: part of the header, then the records  (normal and tumour columns)"></pre>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- `##` lines define the fields; `#CHROM` names the columns: eight fixed, then **FORMAT** (the keys) and one column per sample
- **GT**: `0` = REF, `1` = ALT (`2…` for multiallelics), `.` = unknown; `/` unphased, `|` phased
</div>
<div markdown="1">
<div class="q small" markdown="1">
How many samples are in this file, and what are they called?
<span class="fragment"><br>→ two: the last two names on the `#CHROM` line, `HG008-N` (normal) and `HG008-T` (tumour).</span>
</div>
</div>
</div>

Note:
The line at chr12:25245350 is *KRAS* G12V; in its tumour column, TCN 3 and TAC 2 (both defined in the header) say the tumour has three copies of this region and two carry the variant.
Indels are written with the base before them: `C → CAAAAAAAAAAAAA` inserts thirteen A's after that C. Fixed columns: CHROM POS ID REF ALT QUAL FILTER INFO. Scroll right for the sample columns. Phased genotypes say which haplotype (Day 1) carries the ALT allele. chr12:25249591 C→CAAAAAAAAAAAAA is a 13-base insertion in a homopolymer, homozygous in both: germline, and exactly the kind of site where indel calls are least reliable. The trio view of genotypes (child, mother, father columns) works the same way: one column per sample.

---

## Genotypes: reading the GT field

<div class="svgfile" data-file="figures/genotypes_gt.svg" data-style="max-height:470px"></div>

Note:
You have two copies of each chromosome (Day 1), so a genotype has two numbers. 0 always means the REF allele and 1 the ALT allele on that line. A `.` means the caller could not tell. The read fractions under each drawing are what you expect in a normal diploid sample; a tumour can show other fractions, because it may have more or fewer than two copies and is mixed with normal cells (Day 1). Day 1's haplotype slide introduced the same notation.

---

## Phasing: which variants sit on the same copy?

<div class="svgfile" data-file="figures/phasing.svg" data-style="max-height:400px"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- **Phasing** joins the variants along one chromosome copy into a **haplotype** (Day 1)
- A read that covers two heterozygous sites shows which alleles travel together. Chains of such reads build a **phase block**
- Blocks end where no read links the next site. `0|1` is only meaningful **within** a block (the `PS` tag names it)
</div>
<div class="why small" markdown="1">
**Cystic fibrosis** needs both copies of *CFTR* broken. Two harmful variants on **different** copies: affected. Both on the **same** copy: a healthy carrier. Same genotypes, different phase.
</div>
</div>

Note:
Long reads phase far better than short reads, because one 15 kb read covers many heterozygous sites; short reads only link sites a few hundred bases apart. Phase blocks from PacBio or Nanopore data are typically hundreds of kilobases to megabases long. Two variants on the same copy are "in cis"; on different copies, "in trans". Two different harmful variants in trans in one gene is called compound heterozygosity, the usual pattern in recessive diseases such as cystic fibrosis. Phase can also be worked out from parents (a trio), or estimated statistically from large reference panels. The `HP` tag you saw on the PacBio read says which haplotype that read belongs to; GW and IGV can sort reads by it, as on the H19 slide on Day 3.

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
<div class="task fragment" markdown="1">A FASTQ has 2,000 lines. How many reads? <span class="fragment">→ 500: four lines per read</span></div>
<div class="task fragment" markdown="1">A read has CIGAR `30S121M`. How many of its bases were soft-clipped, and how long is the read? <span class="fragment">→ 30 clipped; 30 + 121 = 151 bases</span></div>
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

</div>
</div>

<p class="links">Real reports, HG008 tumour and normal: <a href="reports/multiqc_report.html" target="_blank">MultiQC (all four files)</a> <a href="reports/HG008-T_R1_fastqc.html" target="_blank">FastQC tumour R1</a> <a href="reports/HG008-T_R2_fastqc.html" target="_blank">tumour R2</a> <a href="reports/HG008-N_R1_fastqc.html" target="_blank">normal R1</a> <a href="reports/HG008-N_R2_fastqc.html" target="_blank">normal R2</a></p>

<div class="why small" markdown="1">
A QC warning is a prompt to **ask why**, before you change anything. The most common fix, trimming, is next.
</div>

Note:
The chart is an illustrative per-position quality profile. In the MultiQC report, look at: General Statistics (reads, %GC, % duplicates), Sequence Quality Histograms (R2 is a little worse than R1, as usual), Per Sequence GC Content, Adapter Content. Read the four FastQC reports in your own time: each module has a pass / warn / fail mark, and a "fail" is a prompt to think, not a verdict.
A caveat: these reports are made from the read pairs in our teaching bundle (about 200,000 tumour and 350,000 normal pairs from the teaching loci), not from the whole 195x and 169x runs, and only from reads that aligned. Quality, GC and adapter plots are representative; duplication and over-represented-sequence figures are not, because we sampled a few regions.

---

## Adapter trimming

<div class="svgfile" data-file="figures/adapter_trimming.svg" data-style="max-height:345px"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- Every fragment has an adapter at **both ends**. A read starts just inside one and, if the fragment is short, runs into the other: so adapter shows up at the **end** of read 1 and of read 2
- A trimmer knows the adapter sequence, finds it in each read and **cuts from there to the end**
- It can also cut **low-quality tails**. Tools: **fastp**, **cutadapt**
</div>
<div class="small" markdown="1">
<div class="why" markdown="1">
Give the trimmer **both files of a pair together**, so R1 and R2 stay in step. Then run FastQC again: the adapter-content plot should now be flat.
</div>
</div>
</div>

Note:
Why not at the start of a read? Sequencing begins from a primer that sits at the inner edge of the adapter, so the first base read is already the sample. Trimmers also drop reads that end up too short; Trim Galore and Trimmomatic are other common tools. Long reads are different: a Nanopore read is the whole molecule, so it can carry adapter at both ends, and its basecaller removes them. The usual Illumina adapter starts AGATCGGAAGAGC; FastQC's "Adapter Content" plot shows the share of reads containing it at each position. Read-through is common when fragments are short: cell-free DNA (~167 bp), FFPE and ancient DNA, small RNA, and amplicon panels. For whole-genome libraries with ~400 bp inserts only a few percent of reads reach the adapter, and aligners such as BWA-MEM soft-clip what does not match, so some pipelines skip trimming. Trim too hard (a high quality cut-off) and you throw away good bases; do not trim at all and short-insert reads carry adapter into the alignment.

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

## Marking duplicates

<div class="svgfile" data-file="figures/duplicates.svg" data-style="max-height:350px"></div>

<div class="cols" markdown="1">
<div class="small" markdown="1">

- **PCR duplicates** are reads made from copies of the **same original fragment**
- A tool finds pairs with the same start, end and strand, keeps the best one and sets **FLAG 1024** on the rest
- **Optical duplicates**: one cluster on the flow cell read as two. Same fragment, and the read names give neighbouring x:y positions
- Marked reads stay in the file. Callers and browsers **skip** them
</div>
<div class="small" markdown="1">
<div class="why" markdown="1">
We want to count **molecules**, not reads. A high duplicate rate means few different molecules went into the library: low input, or too many PCR cycles.
</div>
</div>
</div>

Note:
Tools: `samtools markdup`, Picard or GATK MarkDuplicates. After marking, `samtools flagstat` reports the number on its "duplicates" line. Two different fragments can start and end at the same bases by chance, but at 30× over a 3 Gb genome that is rare. Typical rates: a few percent for PCR-free whole genomes, 10–30% for exomes and low-input libraries. Optical duplicates come from the instrument, not the library: the camera splits one large cluster into two, or on patterned flow cells a molecule seeds a neighbouring well as well as its own. Tools tell them from PCR duplicates by the tile and x:y coordinates in the read name (session 1): optical duplicates sit a few pixels apart, PCR duplicates anywhere on the flow cell. Do **not** mark duplicates in amplicon data, where every read from one amplicon starts and ends at the same place by design. UMIs (Day 3) are the stronger way to recognise copies of one molecule.

---

## After alignment: the order of steps

<div class="cols" markdown="1">
<div markdown="1">

1. **Sort** by coordinate
2. **Mark duplicates**
3. **Index**
4. **Check the BAM** before calling anything

</div>
<div markdown="1">
<div class="card teal small" markdown="1">
### What to check

- `samtools flagstat`: % **mapped**, % **properly paired**, % **duplicates**
- **Mean depth**: did we get the 30× we paid for?
- Does the sample's **sex** match the paperwork?
</div>
<div class="why small" markdown="1">
Sample swaps happen. A male sample with no reads on chrY is the cheapest warning you will get.
</div>
</div>
</div>

Note:
Tools: samtools sort / markdup / index / flagstat / coverage; mosdepth for depth; MultiQC gathers every report into one page. GATK pipelines add base quality score recalibration (BQSR) at this point, which corrects systematic errors in the reported base qualities (exome block). Clinical pipelines also compare a small genotype fingerprint against an independent test of the same sample.

---

## How did *you* decide what was a variant?

<div class="cols" markdown="1">
<div markdown="1">

On Days 2 and 3 you looked at reads and said "that is a variant" or "that is noise". **What did you look at?**

<div class="tasks small" markdown="1">
<div class="task fragment" markdown="1">**How many** reads show the change: one, or many?</div>
<div class="task fragment" markdown="1">Are those bases **good quality**, and the reads **well mapped** (not pale)?</div>
<div class="task fragment" markdown="1">Is it on reads from **both strands**?</div>
<div class="task fragment" markdown="1">Does the **fraction** make sense: about half, or all? Tumour only?</div>
<div class="task fragment" markdown="1">What is **around it**: a run of one base, a repeat?</div>
</div>
</div>
<div markdown="1">
<a class="btn" href="genome-explorer.html?set=short" target="_blank">Look again: the Day 3 variants in GW</a>

<div class="why" markdown="1">
**Variant calling** is the same decision, written as a program, so it can be made the same way at every one of 3 billion positions.
</div>
<div class="card coral small" markdown="1">
### What fools you also fools the program

- Reads in the **wrong place** (repeats, low MAPQ)
- **Runs of one base**: indel errors
- **Duplicates** counted as separate evidence
- The change on **one strand** only
</div>
</div>
</div>

Note:
Take a minute to write your own list before the points appear. Every item on it has a number in the files from session 1: the count of reads is the allele depth (`AD` in a VCF), base quality is the QUAL string of the read, "pale" is MAPQ, strand is FLAG bit 16, and duplicates are FLAG bit 1024. A caller reads those numbers where you looked at a picture. Other well-known sources of false calls are DNA damage from formalin fixation (C>T) and oxidation (G>T).

---

## Variant calling: two ways to write the program

<div class="svgfile" data-file="figures/calling_two_ways.svg" data-style="max-height:330px"></div>

<div class="cols" markdown="1">
<div class="card teal small" markdown="1">
### Rules written by people
**GATK HaplotypeCaller**, bcftools, Mutect2

For each possible genotype, work out how likely the reads are, using base and mapping qualities. Report the most likely one.
</div>
<div class="card plum small" markdown="1">
### Rules learned from examples
**DeepVariant**, Clair3

Show a neural network millions of read pile-ups from genomes where the true genotype is known. It learns what real variants look like.
</div>
</div>

<div class="why small" markdown="1">
Both write the same thing: a **VCF** line with a genotype and a confidence. Both struggle in the same places: repeats, homopolymers and low depth.
</div>

Note:
The first kind is a statistical model: its assumptions are written down, so you can see why it made a call and tune it, but it is only as good as those assumptions. The second kind (deep learning) is usually more accurate, above all for indels and for new sequencing platforms, but it needs trustworthy training genomes (the benchmarks on the next slide) and a model trained for your kind of data. GATK HaplotypeCaller first rebuilds the reads around a site into candidate haplotypes, which helps with indels. The truth genomes used for training are the benchmark samples on the next slide.
Germline callers (HaplotypeCaller, DeepVariant, bcftools) assume a fixed number of copies, so expect 0, 50 or 100% of reads. Somatic callers (Mutect2, Strelka2, DeepSomatic, ClairS) compare a tumour with its normal and must find variants in a few percent of reads. Structural variant callers (Manta, Delly, dysgu, Sniffles) use the pair, split-read and depth clues from Day 3. Picking the right kind of caller is a "what is this sample?" decision.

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
Benchmarking against GIAB truth sets is how professional labs **validate** a pipeline, and how new variant callers are trained and compared.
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
<div class="task fragment" markdown="1">Which comes first: **sort** or **index**? <span class="fragment">→ sort. An index only works on a sorted BAM</span></div>
<div class="task fragment" markdown="1">Three read pairs start and end at exactly the same positions. What are they likely to be? <span class="fragment">→ duplicates: copies of one fragment. Two of them get FLAG 1024</span></div>
<div class="task fragment" markdown="1">A genotype is `0/1`. About what share of reads should show the variant? <span class="fragment">→ about half</span></div>
<div class="task fragment" markdown="1">"Of the variants I called, how many are real?" Is that precision or recall? <span class="fragment">→ precision. Recall asks: of the real variants, how many did I find?</span></div>
</div>

---

<!-- .slide: class="divider practical" data-background-color="#c4553a" -->
<div class="kicker">Session 2 · Practical · 30 min</div>

## Read the evidence

A variant call is a claim. Check it against the reads. This is **practice** for Assessment 1: the answers are in the notes. The assessment uses different calls.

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
