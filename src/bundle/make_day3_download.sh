#!/usr/bin/env bash
# Day 3 practical data for students who prefer IGV or desktop GW to the browser views.
# Writes reveal/downloads/met995_day3_practical.zip.
#
#   bash src/bundle/make_day3_download.sh
#
# Practical 1: the three unlabelled read sets around KRAS (platform_A/B/C.bam).
# Practical 2: the four structural variants, cut to the regions the views show plus 10 kb each side.
# Needs samtools and zip; run build_reads.sh and build_platform.sh first.
set -euo pipefail
cd "$(dirname "$0")/../.."
READS=reveal/bundle/reads
OUT=$PWD/reveal/downloads
tmp=$(mktemp -d); d="$tmp/met995_day3_practical"; mkdir -p "$d"
for x in A B C; do cp "$READS/mystery.$x.bam" "$d/platform_$x.bam"; cp "$READS/mystery.$x.bam.bai" "$d/platform_$x.bam.bai"; done
# name  locus  regions
SVS="deletion del chr9:21936500-21988500
duplication dup chr12:106690000-106732000
inversion inv chr3:184703000-184729000
translocation tra chr12:121432000-121453000 chr15:40440000-40461000"
echo "$SVS" | while read -r name locus regions; do
  for tech in illumina hifi; do for s in T N; do
    n=$([ $s = T ] && echo tumour || echo normal)
    # shellcheck disable=SC2086
    samtools view --no-PG -b -o "$d/${name}_${tech}_$n.bam" "$READS/$locus.$tech.$s.bam" $regions
    samtools index "$d/${name}_${tech}_$n.bam"
  done; done
done
cat > "$d/README.txt" <<'TXT'
MET995 Day 3 practical data: GIAB HG008 (tumour HG008-T and matched normal HG008-N-D), GRCh38 / hg38.

Open in IGV (https://igv.org/doc/desktop/): choose Human (GRCh38/hg38), then File > Load from File.
Desktop GW (https://kcleal.github.io/gw/install.html) opens the same files.
Keep each .bai index next to its .bam. Paste a position into the browser's location box to jump to it.

Practical 1: which platform made these reads?
  platform_A.bam, platform_B.bam, platform_C.bam   the same tumour, three sequencers
  The reads               chr12:25240000-25260000
  Homopolymers            chr12:25261215-25261295 and chr12:25268055-25268135
  A real variant          chr12:25245290-25245410
  Modified bases          chr12:25249300-25252300   (in IGV: colour alignments by base modification)
  An insertion            chr12:25249540-25249660

Practical 2: find the structural variants
  <variant>_illumina_tumour.bam, <variant>_illumina_normal.bam   short reads, about 40x
  <variant>_hifi_tumour.bam, <variant>_hifi_normal.bam           PacBio HiFi long reads, about 30x
  deletion        chr9:21946500-21978500
  duplication     chr12:106700000-106722000
  inversion       chr3:184713000-184719000
  translocation   chr12:121442631-121442931 and chr15:40450639-40450939

In IGV, the RepeatMasker track is under File > Load from Server (or Tracks) > Annotations.
TXT
rm -f "$OUT/met995_day3_practical.zip"
(cd "$tmp" && zip -q -0 -r "$OUT/met995_day3_practical.zip" met995_day3_practical)
rm -rf "$tmp"
ls -la "$OUT/met995_day3_practical.zip"
