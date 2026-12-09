#!/usr/bin/env bash
# Slice GIAB HG008 tumour/normal reads (GRCh38) at the teaching loci into reveal/bundle/reads/.
#
#   bash src/bundle/build_reads.sh            # all loci in loci.tsv
#   bash src/bundle/build_reads.sh kras del   # just these
#   DATASET=ont.T bash src/bundle/build_reads.sh kras   # just one dataset of a locus
#
# Reads stream from the GIAB FTP site over HTTPS (samtools reads only the indexed regions)
# and are downsampled to classroom depth: ~40x Illumina, ~30x PacBio HiFi, ~30x Nanopore. Windows are
# ~±100 kb so students can pan away from each site. Downsampling
# hashes read names, so pairs stay together. Needs samtools >= 1.15.
set -euo pipefail
cd "$(dirname "$0")/../.."
OUT=reveal/bundle/reads
mkdir -p "$OUT"
GIAB=https://ftp-trace.ncbi.nlm.nih.gov/ReferenceSamples/giab/data_somatic/HG008/Liss_lab
# name  url  downsample-fraction
DATASETS=(
  "illumina.T $GIAB/BCM_Illumina-WGS_20240313/HG008-T_Illumina_195x_GRCh38-GIABv3.bam 0.205"
  "illumina.N $GIAB/BCM_Illumina-WGS_20240313/HG008-N-D_Illumina_169x_GRCh38-GIABv3.bam 0.237"
  "hifi.T $GIAB/BCM_Revio_20240313/HG008-T_PacBio-HiFi-Revio_20240313_106x_GRCh38-GIABv3.bam 0.283"
  "hifi.N $GIAB/BCM_Revio_20240313/HG008-N-D_PacBio-HiFi-Revio_20240313_68x_GRCh38-GIABv3.bam 0.441"
  "ont.T $GIAB/UCSC_ONT_20231003/HG008-T_GRCh38_GIABv3_ONT-R10.4.1-doradov0.3.4-5mCG-5hmC_63x_UCSC_20230905.bam 0.476"
)
# loci with an empty 5th column get these; Nanopore (ont.T) only where a locus lists it
DEFAULT=illumina.T,illumina.N,hifi.T,hifi.N
# htslib caches remote .bai files in the working directory; keep them out of the repo
INDEX_CACHE=${INDEX_CACHE:-${TMPDIR:-/tmp}/giab_index_cache}
mkdir -p "$INDEX_CACHE"

want=("$@")
grep -v '^#' src/bundle/loci.tsv | while IFS=$'\t' read -r id regions what source only; do
  if [ ${#want[@]} -gt 0 ] && [[ ! " ${want[*]} " == *" $id "* ]]; then continue; fi
  IFS=',' read -r -a regs <<< "$regions"
  for d in "${DATASETS[@]}"; do
    read -r name url frac <<< "$d"
    # optional 5th column: only these datasets (e.g. germline-only loci need just the normal)
    if [[ ! ",${only:-$DEFAULT}," == *",$name,"* ]]; then continue; fi
    if [ -n "${DATASET:-}" ] && [ "$DATASET" != "$name" ]; then continue; fi
    out="$OUT/$id.$name.bam"
    echo "== $id $name (${regions}) -> $out"
    # -s SEED.FRACTION; drop unmapped and secondary reads; keep SA/MM/ML/HP tags
    # The GIAB server sometimes refuses connections ("Resource busy"): retry with a pause
    for attempt in 1 2 3 4 5; do
      if (cd "$INDEX_CACHE" && samtools view -b -F 0x104 -s "$(awk -v f="$frac" 'BEGIN{printf "%.3f", 42+f}')" \
          -X "$url" "$url.bai" "${regs[@]}") > "$out.tmp"; then break; fi
      [ "$attempt" = 5 ] && { echo "   failed after 5 attempts" >&2; exit 1; }
      echo "   retrying in $((attempt * 20)) s" >&2; sleep $((attempt * 20))
    done
    samtools sort -o "$out" "$out.tmp" && rm "$out.tmp"
    samtools index "$out"
    echo "   $(samtools view -c "$out") reads, $(du -h "$out" | cut -f1)"
  done
done
