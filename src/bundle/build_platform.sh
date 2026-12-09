#!/usr/bin/env bash
# Day 3 practical "Which platform made these reads?": the same 40 kb around KRAS in the
# HG008 tumour from three sequencers, under neutral file names.
#
#   bash src/bundle/build_platform.sh
#
#   mystery.A.bam  Oxford Nanopore R10.4.1 (UCSC, dorado sup), ~30x, streamed from GIAB
#   mystery.B.bam  Illumina 2 x 150 bp, sliced from reveal/bundle/reads/kras.illumina.T.bam
#   mystery.C.bam  PacBio Revio HiFi,   sliced from reveal/bundle/reads/kras.hifi.T.bam
#
# The lecture views ("Three platforms, one locus") use the same three files with their real
# names as track labels. SRC_ONT can point at a local Nanopore BAM instead of the GIAB URL.
set -euo pipefail
cd "$(dirname "$0")/../.."
OUT=reveal/bundle/reads
REGION=chr12:25235000-25275000
GIAB=https://ftp-trace.ncbi.nlm.nih.gov/ReferenceSamples/giab/data_somatic/HG008/Liss_lab
SRC_ONT=${SRC_ONT:-$GIAB/UCSC_ONT_20231003/HG008-T_GRCh38_GIABv3_ONT-R10.4.1-doradov0.3.4-5mCG-5hmC_63x_UCSC_20230905.bam}
FRAC_ONT=${FRAC_ONT:-0.476}     # 63x -> ~30x; use 1 for a source that is already downsampled
INDEX_CACHE=${INDEX_CACHE:-${TMPDIR:-/tmp}/giab_index_cache}
mkdir -p "$INDEX_CACHE"
case "$SRC_ONT" in http*) src="$SRC_ONT" ;; *) src="$(cd "$(dirname "$SRC_ONT")" && pwd)/$(basename "$SRC_ONT")" ;; esac
sflag=(); [ "$FRAC_ONT" = 1 ] || sflag=(-s "$(awk -v f="$FRAC_ONT" 'BEGIN{printf "%.3f", 42+f}')")
for attempt in 1 2 3 4 5; do
  if (cd "$INDEX_CACHE" && samtools view -b -F 0x104 "${sflag[@]}" "$src" "$REGION") > "$OUT/mystery.A.tmp"; then break; fi
  [ "$attempt" = 5 ] && { echo "Nanopore slice failed after 5 attempts" >&2; exit 1; }
  echo "   retrying in $((attempt * 20)) s" >&2; sleep $((attempt * 20))
done
samtools sort -o "$OUT/mystery.A.bam" "$OUT/mystery.A.tmp" && rm "$OUT/mystery.A.tmp"
samtools view -b -o "$OUT/mystery.B.bam" "$OUT/kras.illumina.T.bam" "$REGION"
samtools view -b -o "$OUT/mystery.C.bam" "$OUT/kras.hifi.T.bam" "$REGION"
for x in A B C; do
  samtools index "$OUT/mystery.$x.bam"
  echo "mystery.$x.bam: $(samtools view -c "$OUT/mystery.$x.bam") reads, $(du -h "$OUT/mystery.$x.bam" | cut -f1)"
done
