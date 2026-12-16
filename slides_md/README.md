# MET995 Genomics decks: editing and building

| Day | Session 1 | Session 2 |
|---|---|---|
| 1 | The cell, what a sample is, DNA, chromosomes, the genome | Genes to proteins |
| 2 | Reference genomes, annotation, coordinates | Genetic variation |
| 3 | How sequencers work (libraries, Illumina, other short-read platforms, PacBio HiFi, Nanopore, error profiles, base modifications) + *Which platform made these reads?* | What to sequence (enrichment, depth, RNA, single-cell, spatial, ctDNA/MRD) and what variants look like in reads (SNVs, indels, SV signals) + *Design a sequencing strategy* |
| 4 | File formats in detail (FASTA, FASTQ, SAM/BAM/CRAM, BED, GFF, VCF) + samtools sandbox | The NGS workflow (QC, alignment, Day 3's signals in file terms, callers, benchmarks) + *Read the evidence* |

The Day 3 and Day 4 decks from before the 2026-12-08 restructure are in `../old/slides_md_2026-12-08/`. The old Day 3 Session 1 (allele frequency, gnomAD, ClinVar, ACMG/AMP) is not part of this teaching block and was removed on 2026-12-09; it is in the old Day 3 deck there and in the git history.

The decks as they were before the November 2026 restructure (including the population-genetics session dropped from Day 3) are in `../old/slides_md_2026-11-27/`.

The markdown files here are the **source of truth**. The reveal.js decks in `../reveal/` are generated from them.

## Build

```bash
cd lectures_kez
python3 src/build_reveal.py            # all four days
python3 src/build_reveal.py slides_md/day2_overview_of_genomics_ii.md   # just one
```

The build warns if a slide has unbalanced `<div>` tags. That mistake pushes later slides out of the deck.

## Present

The decks load reveal.js, Chart.js and igv.js from CDNs, IGV streams reads from the 1000 Genomes S3 bucket, and GW streams the hg38 reference from igv.org, so **you need internet access** in the room. ("Fetch bundle" on the index page also stores the reference under each prepared view, about 24 MB, so those open without igv.org; other regions still stream.) Serve the folder over HTTP with Range support (GW and IGV read files in byte ranges; `python3 -m http.server` can't):

```bash
python3 lectures_kez/src/serve.py          # http://localhost:8765/
```

`reveal/index.html` is the course front page: links to the decks and browsers, and the **Fetch bundle** button.

| Key | Action |
|---|---|
| `S` | Speaker view (notes, timer, next slide) |
| `F` | Full screen |
| `Esc` / `O` | Slide overview |
| `Ctrl/⌥ + click` | Zoom into part of a slide |
| `Ctrl+Shift+F` | Search |

Practical slides have a **countdown timer** in the top right: click to start or pause, double-click to reset.

`reveal/igv.html` is a standalone **Trio Read Explorer** for students' laptops: `igv.html?locus=chr11:5,226,990-5,227,035`. Host the `reveal/` folder somewhere students can reach it (e.g. GitHub Pages or a university web space), or project it from your machine.

## Markdown conventions

```markdown
+++
title: Deck title
footer: Footer text
+++

## A normal slide
Content…

Note:
Notes for students (everything after `Note:` until the next `---`): extra detail, sources and
answers, addressed to the reader. No timings or presenter directions.

---

<!-- .slide: class="divider" data-background-color="#1f6468" -->
## A section divider
```

- `---` on its own line separates slides.
- Use `<div markdown="1">` to write markdown inside HTML blocks.
- Leave a **blank line before every list** (Python-Markdown requirement).

### Components

| Markup | What it does |
|---|---|
| `<div class="cols">` (+ `wide-left`, `wide-right`, `three`, `four`, `middle`) | column layouts |
| `<div class="fact">` / `class="fact myth"` | coral "Did you know?" / "Myth-buster" box |
| `<div class="why">` | teal "Why this matters for NGS" box |
| `<div class="q">` | gold question box (put the answer in `<span class="fragment">`) |
| `<div class="stats"><div class="stat"><b>42</b><span>label</span></div></div>` | big-number tiles (`coral`, `plum`, `gold`) |
| `<div class="card teal">` (`coral`, `gold`, `plum`) | card with coloured top edge |
| `<div class="tasks"><div class="task">…</div></div>` | numbered practical tasks |
| `<span class="timer" data-min="15"></span>` | countdown timer (put it in the `##` heading) |
| `<a class="btn" href="…" target="_blank">` (`ghost`, `coral`) | link button |
| `<div class="chart" data-chart="cost"><canvas></canvas></div>` | charts: `cost`, `genomesize`, `composition`, `phred`, `effectfreq`, `qualbyposition` (data in `reveal/assets/deck.js`) |
| `<div class="igv-embed" data-locus="chr11:…" data-samples="NA12878,NA12891,NA12892"></div>` | live IGV with the 1000G CEU trio; optional `data-track-height`, `data-blind="true"` |
| `<div class="widget widget-seq" data-seq="ATG…"></div>` | reverse complement + 3-frame translation |
| `<div class="widget-codons"></div>` | codon table |
| `<span class="lock" data-key="…"></span>` | answer box with a padlock that opens on the right answer (kept in the browser); `data-key` is `MET995.lockKey("answer")` run in the deck's console; optional `data-hint`. `<span class="lock-tally" data-done="…"></span>` counts open locks |
| `<div class="widget widget-hwe" data-q="0.2"></div>` | Hardy–Weinberg slider + carrier calculator |
| `<div class="widget widget-depth" data-depth="10"></div>` | binomial depth-vs-het-detection simulator |
| `<div class="widget widget-flag" data-flag="163"></div>` | SAM FLAG decoder: type a number or tick bits |
| `<div class="widget-repl"></div>` | animated DNA replication fork (helicase, primase, leading Pol ε, lagging Okazaki fragments Pol δ, ligase) with Play/Pause, step buttons and scrubber |
| `<pre class="filebox short" data-file="examples/x.txt" data-label="caption"></pre>` | scrollable box filled at build time with `slides_md/examples/x.txt` (real file excerpts). Sizes: `xs`, `short`, `mid`, default, `tall`; add `t12` for wide tab stops. Write the tag exactly in this attribute order, empty |
| `<iframe class="sandbox" data-src="samtools.html?embed=1"></iframe>` | the samtools sandbox inside a slide (loads when the slide is shown) |

## GW views and the teaching bundle

`<div class="gw-embed" data-set="short"></div>` (or `data-views="kras,smad4" data-view="kras"`) embeds GW with a row of view buttons. Views are defined in `reveal/bundle/views.json` (files, regions, commands, caption); sets: `genome`, `short`, `long`. The viewer starts when its slide is shown and is destroyed when you leave it. Click GW to drive it; click outside it to get the arrow keys back. `reveal/genome-explorer.html?set=…&view=…` is the full-screen version for students.

| Path | What |
|---|---|
| `reveal/gw/` | course copy of GW's WebAssembly build (`bash src/bundle/vendor_gw.sh`) |
| `reveal/bundle/annotations/` | hg38 RepeatMasker and MANE genes (named by gene symbol) as bgzipped BED + tabix index (`bash src/bundle/build_annotations.sh`) |
| `reveal/bundle/reads/` | GIAB HG008 tumour/normal Illumina + PacBio HiFi, ±100 kb around each locus in `src/bundle/loci.tsv`, plus normal-only hard regions (chr1 subtelomere, SMN1/SMN2, HTT) (`bash src/bundle/build_reads.sh`; retries when the GIAB server is busy) |
| `reveal/bundle/practice/` | ~1 kb of HG008 reads around *KRAS* G12V (sorted, unsorted, HiFi, FASTQ), the NIST benchmark VCF records, *KRAS* exons as BED/GFF3: the files mounted by the samtools sandbox. `bash src/bundle/build_practice.sh` makes them and the excerpts in `slides_md/examples/` |
| `reveal/samtools.html` | samtools + bcftools in the browser (WebAssembly via biowasm's Aioli, loaded from biowasm.com) and a small teaching shell (pipes, `>`, head/grep/cut/sort/uniq/wc) over the practice files |
| `reveal/bundle/annotations/hg38_gaps.bed.gz`, `reveal/bundle/trio/`, `reveal/downloads/met995_day2_practical.zip` | Day 2: UCSC assembly gaps as BED; 1000 Genomes CEU trio reads round *HBB* and *HLA-DRB1* for the GW lecture views (sets `gaps`, `divergent`, `family`); the zip students open in IGV Desktop (`REF=hg38.fa bash src/bundle/build_day2.sh`) |
| `reveal/bundle/manifest.json` | file list for Fetch bundle (`python3 src/bundle/make_manifest.py`; rerun after any change) |
| `reveal/sw.js` | service worker: serves fetched bundle files (with byte ranges) from the browser cache |

The bundle is ~200 MB (GW 14 MB, annotation 67 MB, short reads 63 MB, long reads 54 MB); students can untick parts. Without Fetch bundle everything still streams from the site. BGZF + tabix is ~25% smaller than bigBed for these tracks and keeps every column; the largest file (RepeatMasker, 65 MB) is under GitHub Pages' 100 MB limit. View sets: `genome`, `short`, `long`, `tricky`.

Images are in `reveal/img/bioart/` (NIAID BioArt; see `reveal/img/CREDITS.md`).

## Added 2026-12-01

| What | Where | Rebuild with |
|---|---|---|
| GW viewer copy | `reveal/gw/` (see `VERSION`) | `make -C ~/CLionProjects/gw/deps/wasm`, then any `build_reveal.py` or `serve.py` run copies it in (`vendor_gw.sh --if-newer`) |
| SV cartoons | `slides_md/figures/sv_*.svg`, used as `<div class="svgfile" data-file="figures/x.svg"></div>` | `python3 src/figures/sv_cartoons.py` |
| Challenge VCF (Day 4, Part B) | `reveal/bundle/practice/challenge.vcf`, `examples/challenge_vcf.txt`; GW view `challenge` | `REF=hg38.fa bash src/bundle/build_challenge.sh` |
| FastQC / MultiQC reports | `reveal/reports/` | `bash src/bundle/build_qc.sh` (needs fastqc, multiqc) |
| Zip downloads | `reveal/downloads/` | `bash src/bundle/make_downloads.sh` |

GW embeds use the dark theme (`"theme"` in `bundle/views.json`), draw reads unlinked, and can be resized by dragging the grip under the viewer. The samtools sandbox has no genome browser (removed 2026-12-02): it is samtools and bcftools only.

## Dark theme (2026-12-02)

The decks are dark, with the palette of the front page in dark mode; colours are variables at the top of `reveal/assets/theme.css`. Images sit on a white plate. Drawings are separate SVG files, already in the dark palette (see below).

## Drawings (2026-12-03)

Every hand-drawn diagram is its own file in `slides_md/figures/` and is placed with

```html
<div class="svgfile" data-file="figures/gene_overview.svg"></div>
<div class="svgfile" data-file="figures/tads_loops.svg" data-style="max-height:255px"></div>
```

`build_reveal.py` inlines the file, so it picks up the slide font. The files are plain SVG in the dark palette (page colour `#12191f`, set as the Inkscape page background, not drawn) and can be edited in Inkscape and saved as Inkscape or plain SVG; the build drops the XML header and editor metadata. Keep the `viewBox`. Text is set in Inter: install the font to see the same line lengths in Inkscape as on the slide. The `sv_*.svg` files are generated by `src/figures/sv_cartoons.py`, so hand edits to those are overwritten when it is re-run. Rebuild the decks after editing a figure.

## 3D structure pictures (2026-12-02)

`reveal/img/structures/*.png` are PyMOL renders with a transparent background, used as `<figure class="struct">` (no white canvas, light caption). AlphaFold models are coloured by confidence (pLDDT); add the legend with `<div class="plddt">…</div>` as on Day 1 "Transcription factors". Cryo-EM and crystal complexes are one pastel per chain with DNA orange and RNA red. To add or re-render one, see the header of `src/figures/structures.py`; sources and licences are in `reveal/img/CREDITS.md`.

Adding `data-pdb="1KX5"`, `data-cif="6T90"` or `data-af="P04637"` to a `<figure class="struct">` adds a **3D ↻** button that lazy-loads [3Dmol.js](https://3dmol.csb.pitt.edu/) in place on the dark slide background (coloured in the same palette, with Spin, Static toggle, and a `3Dmol ↗` link to `3dmol.csb.pitt.edu/viewer.html`). Optional `data-style="dna"` (for B-DNA with Sticks/Spheres toggle) and `data-highlight="K:#ff5fa2,L:#7c5cff"` (chain highlights). Leaving a slide automatically closes WebGL and restores the static PNG.

In hand-drawn diagrams, a box that should be a dark card needs `fill="#fff"` (repainted by the theme), not `#ffffff`.

## Day 3 restructure (2026-12-08)

| What | Where | Rebuild with |
|---|---|---|
| Three platforms around *KRAS* (Illumina, HiFi, Nanopore), under neutral names | `reveal/bundle/reads/mystery.{A,B,C}.bam`; GW sets `platforms` (labelled, lecture) and `mystery` (unlabelled, practical) | `bash src/bundle/build_platform.sh` (streams the Nanopore slice from GIAB) |
| New drawings | `figures/library_molecule.svg`, `hifi_ccs.svg`, `nanopore_signal.svg`, `target_enrichment.svg` | hand-editable |

A = Nanopore, B = Illumina, C = HiFi. The SV cartoon slides and the HG008 variant views moved from Day 4 to Day 3 Session 2; Day 4 keeps a one-slide table mapping each signal to its BAM field.

## Day 3 revisions (2026-12-09)

- **Animations.** `<div class="widget-anim" data-anim="NAME"></div>` plays an animation with Play/Pause, step buttons and a scrubber. Names: `library`, `cluster`, `sbs`, `paired`, `hifi`, `nanopore`. The code is `reveal/assets/seq-anim.js` (one function per animation; timings and captions are the `steps`, `stages` and `duration` set after each). The still pictures `library_molecule.svg`, `hifi_ccs.svg` and `nanopore_signal.svg` are kept in `figures/`.
- **Recap slides.** The warm-up question slides on Days 2 to 4 are replaced by "Day N in pictures": existing figures, no questions.
- **Generated figures (2026-12-16).** `src/figures/day3_extra.py` writes `sanger_method.svg`, `cytosine_methyl.svg`, `target_capture.svg`, `target_amplicon.svg`, `rnaseq_cdna.svg`, `droplet_capture.svg`, `spatial_spots.svg` and `umi_consensus.svg` (re-running overwrites hand edits). `target_enrichment.svg` is no longer used by a slide.
- **GW track buttons.** `<div class="gw-embed" data-set="short" data-addtracks="repeats"></div>` adds a "+ RepeatMasker" button to the viewer bar (any track key from `views.json`); `genome-explorer.html` always offers genes and repeats.
- **Generated figures.** `src/figures/day3_assays.py` writes `target_enrichment.svg`, `chip_atac.svg`, `pacbio_library.svg` and `nanopore_library.svg` (re-running overwrites hand edits); `src/figures/spatial_visium.py` draws `img/photo/visium_mouse_brain.png` from the 10x Visium mouse brain demonstration data (the paths at the top of that script point at a local download).
- **Genome explorer page.** The grip under GW can be dragged past the bottom of the window; the page then scrolls.
- **My notes (students' own text on slides).** Every deck has a "✎ Notes" button, top right (or the `N` key). With it on, clicking a slide adds a text box; boxes can be dragged, resized and deleted. "Clear slide" removes that slide's notes, "Download" saves all of a deck's notes as a Markdown file, and "Clear all" appears on the first slide only. Notes are stored in the browser (`localStorage`, key `met995-notes:<deck>`), keyed by slide title, so they survive slides being added or reordered but not a title being renamed (those still appear in the download). Code: `reveal/assets/mynotes.js`; styles at the end of `theme.css`.
- **GW on a slide.** A viewer dragged taller than its slide makes the slide scroll (scrollbar on the right); double-click the grip to reset.
- **Coursework part 1 data.** Not in this repository or on the site: it is released to students as a bundle on Learning Central. The build script, data and marking material are kept privately.
