#!/usr/bin/env bash
# FastQC and MultiQC reports for the HG008 tumour and normal Illumina reads in the bundle.
#
#   bash src/bundle/build_qc.sh          # needs samtools, fastqc and multiqc on PATH
#
# The full HG008 FASTQs are hundreds of GB, so the reports are made from the read pairs the
# bundle holds (the ~200 kb teaching loci, see loci.tsv): real reads from the real runs,
# but a sample of them, and only reads that aligned. Writes reveal/reports/.
set -euo pipefail
cd "$(dirname "$0")/../.."
READS=$PWD/reveal/bundle/reads
OUT=$PWD/reveal/reports
mkdir -p "$OUT"
tmp=$(mktemp -d)
cd "$tmp"
for s in T N; do
  name=HG008-$s
  samtools merge -f -o "m.$s.bam" "$READS"/*.illumina."$s".bam
  samtools collate -O -u "m.$s.bam" | samtools fastq -n -1 "${name}_R1.fastq.gz" -2 "${name}_R2.fastq.gz" -0 /dev/null -s /dev/null -
done
mkdir fastqc
fastqc -q -t 4 --outdir fastqc ./*.fastq.gz
multiqc -q -f -o mq --filename multiqc_report.html --title "HG008 tumour and normal, Illumina (MET995 teaching subset)" fastqc
cp fastqc/*_fastqc.html "$OUT/"
sed "s#$tmp/##g" mq/multiqc_report.html > "$OUT/multiqc_report.html"   # no local paths in the published report
cd / && rm -rf "$tmp"
ls -la "$OUT"
