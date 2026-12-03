#!/usr/bin/env bash
# Build the annotation tracks in reveal/bundle/annotations/ as bgzipped BED + tabix index.
#
#   bash src/bundle/build_annotations.sh
#
# Needs bgzip/tabix (htslib) and UCSC bigBedToBed (conda: bioconda::ucsc-bigbedtobed).
# BGZF + .tbi is ~25% smaller than the equivalent bigBed here and streams the same way:
#   hg38_rmsk.bed.gz  RepeatMasker (UCSC rmsk table), primary chromosomes, BED6+3:
#                     name=repeat, score=SW score (capped 1000), repClass, repFamily, divergence %
#   hg38_mane.bed.gz  MANE v1 (UCSC mane.bb) as BED12+3: name=gene symbol,
#                     then Ensembl transcript, RefSeq transcript, MANE status
set -euo pipefail
cd "$(dirname "$0")/../.."
OUT=reveal/bundle/annotations
WORK=${WORK:-${TMPDIR:-/tmp}/met995_annotations}
mkdir -p "$OUT" "$WORK"
UCSC=https://hgdownload.soe.ucsc.edu
BIGBEDTOBED=${BIGBEDTOBED:-bigBedToBed}

[ -s "$WORK/rmsk.txt.gz" ] || curl -fsSL -o "$WORK/rmsk.txt.gz" "$UCSC/goldenPath/hg38/database/rmsk.txt.gz"
gzip -dc "$WORK/rmsk.txt.gz" \
  | awk -F'\t' 'BEGIN{OFS="\t"} $6 ~ /^chr([0-9]+|X|Y|M)$/ {s=$2>1000?1000:$2; printf "%s\t%d\t%d\t%s\t%d\t%s\t%s\t%s\t%.1f\n",$6,$7,$8,$11,s,$10,$12,$13,$3/10}' \
  | LC_ALL=C sort -k1,1 -k2,2n | bgzip -l 9 -c > "$OUT/hg38_rmsk.bed.gz"
tabix -f -p bed "$OUT/hg38_rmsk.bed.gz"

[ -s "$WORK/mane.bb" ] || curl -fsSL -o "$WORK/mane.bb" "$UCSC/gbdb/hg38/mane/mane.bb"
"$BIGBEDTOBED" "$WORK/mane.bb" "$WORK/mane.bed"
awk -F'\t' 'BEGIN{OFS="\t"}{print $1,$2,$3,$19,$5,$6,$7,$8,$9,$10,$11,$12,$4,$22,$25}' "$WORK/mane.bed" \
  | LC_ALL=C sort -k1,1 -k2,2n | bgzip -l 9 -c > "$OUT/hg38_mane.bed.gz"
tabix -f -p bed "$OUT/hg38_mane.bed.gz"

rm -f "$OUT/hg38_rmsk.bb" "$OUT/hg38_mane.bb"
ls -la "$OUT"
