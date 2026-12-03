#!/usr/bin/env bash
# The Day 4 "true or false?" challenge: a small VCF of real bcftools calls around KRAS in
# the HG008 normal and tumour, some of them wrong, for students to check against the reads.
#
#   REF=/path/to/hg38.fa bash src/bundle/build_challenge.sh
#
# Calls variants in the bundle's Illumina reads (run build_reads.sh first) with deliberately
# permissive settings, marks QUAL < 30 as LowQual, and keeps the sites listed in SITES.
# Writes reveal/bundle/practice/challenge.vcf and slides_md/examples/challenge_vcf.txt.
# Needs bcftools and a local GRCh38 FASTA with UCSC names (chr12).
set -euo pipefail
cd "$(dirname "$0")/../.."
REF=${REF:-$HOME/Documents/data/db/hg38/hg38.fa}
READS=reveal/bundle/reads
OUT=reveal/bundle/practice
EX=slides_md/examples
# true: 25202389 (3 bp deletion, hom), 25244129 (het), 25245350 (KRAS G12V, somatic), 25246540 (het, 2:1 in the tumour)
# false: 25204642 (2 reads, beside a deletion; passes the filter), 25221028 and 25231092 (homopolymers; LowQual)
# real but miscalled: 25249591 (13 bp insertion in a poly-A run; the benchmark says homozygous)
SITES="25202389 25204642 25221028 25231092 25244129 25245350 25246540 25249591"
tmp=$(mktemp -d)
cp "$READS/kras.illumina.N.bam" "$tmp/normal.bam"; cp "$READS/kras.illumina.N.bam.bai" "$tmp/normal.bam.bai"
cp "$READS/kras.illumina.T.bam" "$tmp/tumour.bam"; cp "$READS/kras.illumina.T.bam.bai" "$tmp/tumour.bam.bai"
printf '%s\n' "$tmp/normal.bam HG008-N" "$tmp/tumour.bam HG008-T" > "$tmp/names.txt"
for p in $SITES; do printf 'chr12\t%s\n' "$p"; done > "$tmp/sites.txt"
bcftools mpileup --no-version -f "$REF" -r chr12:25200000-25250000 -a AD,DP -q 0 -Q 13 -d 500 "$tmp/normal.bam" "$tmp/tumour.bam" 2>/dev/null \
  | bcftools call --no-version -mv -P 0.01 2>/dev/null \
  | bcftools reheader -s "$tmp/names.txt" \
  | bcftools filter --no-version -s LowQual -e 'QUAL<30' \
  | bcftools view --no-version -T "$tmp/sites.txt" \
  | bcftools annotate --no-version -x '^INFO/DP,INFO/MQ,^FORMAT/GT,FORMAT/AD,FORMAT/DP' \
  | awk '/^##contig/ && !/ID=chr12,/ {next} /^##(bcftools|FILTER=<ID=PASS|ALT=)/ {next} /^##reference/ {print "##reference=GRCh38 (hg38.fa)"; next}
         /^#CHROM/ {print "##source=bcftools mpileup -a AD,DP -q 0 -Q 13 normal.bam tumour.bam | bcftools call -mv -P 0.01 | bcftools filter -s LowQual -e QUAL<30"}
         /^#/ {print; next} {$4 = toupper($4); $5 = toupper($5); $6 = sprintf("%.0f", $6); print}' OFS='\t' > "$OUT/challenge.vcf"
cp "$OUT/challenge.vcf" "$EX/challenge_vcf.txt"
rm -rf "$tmp"
cat "$OUT/challenge.vcf"
