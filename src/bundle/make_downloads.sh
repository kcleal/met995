#!/usr/bin/env bash
# Zip the teaching data for students who want it on their own disk (desktop GW or IGV,
# command-line samtools) rather than in the browser. Writes reveal/downloads/.
#
#   bash src/bundle/make_downloads.sh
#
# Each archive stays under 100 MB (GitHub's per-file limit). BAMs are already compressed,
# so files are stored, not deflated.
set -euo pipefail
cd "$(dirname "$0")/../.."
OUT=$PWD/reveal/downloads
mkdir -p "$OUT"
tmp=$(mktemp -d)
readme() { cat > "$1/README.txt" <<TXT
MET995 teaching data: GIAB HG008 (pancreatic cancer cell line HG008-T, matched normal HG008-N-D), GRCh38.
Reads are slices of the public GIAB BAMs at the teaching loci, downsampled to ~40x (Illumina) and ~30x (PacBio HiFi).

Open in a genome browser (choose the hg38 / GRCh38 reference):
  GW    https://kcleal.github.io/gw/install.html      gw hg38 -b tumour.bam -b normal.bam -r chr12:25245300-25245400
  IGV   https://igv.org/doc/desktop/#DownloadPage/    Genomes > hg38, then File > Load from File
Keep each .bai index next to its .bam.
$2
TXT
}
# 1. Day 4 practical: the sandbox files, the challenge VCFs, and the reads they refer to
d="$tmp/met995_day4_practical"; mkdir -p "$d"
cp reveal/bundle/practice/* "$d/"
for s in T N; do n=$([ $s = T ] && echo tumour || echo normal)
  cp "reveal/bundle/reads/kras.illumina.$s.bam" "$d/kras_region_$n.bam"; cp "reveal/bundle/reads/kras.illumina.$s.bam.bai" "$d/kras_region_$n.bam.bai"; done
for s in T N; do n=$([ $s = T ] && echo tumour || echo normal)
  cp "reveal/bundle/reads/svchal.illumina.$s.bam" "$d/sv_challenge_$n.bam"; cp "reveal/bundle/reads/svchal.illumina.$s.bam.bai" "$d/sv_challenge_$n.bam.bai"; done
readme "$d" "tumour.bam, normal.bam, hifi.bam: ~1 kb around KRAS G12V (chr12:25,245,350), as in the samtools sandbox.
kras_region_tumour.bam, kras_region_normal.bam: 200 kb around KRAS, for challenge.vcf (true or false?).
sv_challenge_tumour.bam, sv_challenge_normal.bam: a few kb around each breakpoint in challenge_sv.vcf."
# 2 and 3. All loci, by technology (see loci.tsv for what each shows)
for tech in illumina hifi; do
  d="$tmp/met995_reads_$tech"; mkdir -p "$d"
  cp reveal/bundle/reads/*."$tech".* "$d/"
  cp src/bundle/loci.tsv "$d/loci.tsv"
  readme "$d" "File names: <locus>.$tech.<T tumour | N normal>.bam; loci.tsv lists the regions and what each shows."
done
for d in "$tmp"/met995_*; do
  name=$(basename "$d")
  [ ! -f "$OUT/$name.zip" ] || mv "$OUT/$name.zip" "$tmp/old_$name.zip"
  (cd "$tmp" && zip -q -0 -r "$OUT/$name.zip" "$name")
done
rm -rf "$tmp"
ls -la "$OUT"
