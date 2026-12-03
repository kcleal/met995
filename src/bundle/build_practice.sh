#!/usr/bin/env bash
# Small real files for the Day 4 file-format slides and the samtools sandbox.
#
#   bash src/bundle/build_practice.sh
#
# Cuts ~1 kb around KRAS G12V out of the bundle's HG008 reads (run build_reads.sh first),
# fetches the matching NIST benchmark VCF records and the KRAS gene model, and writes
#   reveal/bundle/practice/   files the sandbox (reveal/samtools.html) mounts
#   slides_md/examples/       text excerpts that build_reveal.py inlines into
#                             <pre class="filebox" data-file="..."> boxes
# Needs samtools, bcftools and curl; network for the VCF, GFF3 and FASTA.
set -euo pipefail
cd "$(dirname "$0")/../.."
READS=reveal/bundle/reads
OUT=reveal/bundle/practice
EX=slides_md/examples
mkdir -p "$OUT" "$EX"
REGION=chr12:25244850-25245850
SITE=chr12:25245300-25245400
WINDOW=chr12:25145350-25345350
NIST=https://ftp-trace.ncbi.nlm.nih.gov/ReferenceSamples/giab/data_somatic/HG008/Liss_lab/analysis/NIST_HG008-T_somatic-smvar_DraftBenchmark_V0.4-20261006/GRCh38

# ---------- reads ----------
samtools view --no-PG -b -o "$OUT/tumour.bam" "$READS/kras.illumina.T.bam" $REGION
samtools view --no-PG -b -o "$OUT/normal.bam" "$READS/kras.illumina.N.bam" $REGION
samtools view --no-PG -b -o "$OUT/hifi.bam" "$READS/kras.hifi.T.bam" $SITE
for f in tumour normal hifi; do samtools index "$OUT/$f.bam"; done
# The same tumour reads as they leave the aligner: grouped by read name, not by position
samtools collate --no-PG -o "$OUT/unsorted.bam" "$OUT/tumour.bam"
samtools fastq -n -1 "$OUT/sample_R1.fastq" -2 "$OUT/sample_R2.fastq" -0 /dev/null -s /dev/null "$OUT/unsorted.bam" 2>/dev/null

# ---------- variants (tumour + normal columns) ----------
tmp=$(mktemp -d)
(cd "$tmp" && bcftools view --no-version -r $WINDOW -o full.vcf "$NIST/HG008-T_somatic_smvar_benchmark_v0.4_GRCh38_full_tumornormal.vcf.gz" \
           && bcftools view --no-version -r $WINDOW -o somatic.vcf "$NIST/HG008-T_somatic_smvar_benchmark_v0.4_GRCh38_somatic_tumornormal.vcf.gz")
cp "$tmp/full.vcf" "$OUT/variants.vcf"
cp "$tmp/somatic.vcf" "$OUT/somatic.vcf"

# ---------- annotation: KRAS MANE Select (ENST00000311936) ----------
curl -sf "https://rest.ensembl.org/overlap/id/ENSG00000133703?feature=transcript;feature=exon;feature=cds;content-type=text/x-gff3" \
  | awk -F'\t' '/^#/ || /ENST00000311936/' | sed 's/^12\t/chr12\t/' > "$OUT/kras.gff3"
# exons as BED6 (0-based starts), from the GFF3 (1-based)
awk -F'\t' -v OFS='\t' '$3=="exon"{n++; print $1,$4-1,$5,"KRAS_exon"n,0,$7}' "$OUT/kras.gff3" | sort -k2,2n > "$OUT/kras_exons.bed"
# reference sequence of the practice region
curl -sf "https://api.genome.ucsc.edu/getData/sequence?genome=hg38;chrom=chr12;start=25245250;end=25245450" \
  | python3 -c 'import json,sys,textwrap; d=json.load(sys.stdin); print(">chr12:25245251-25245450 GRCh38 (KRAS exon 2 and flanks, + strand)"); print("\n".join(textwrap.wrap(d["dna"].upper(),60)))' > "$OUT/kras_exon2.fa"

# ---------- text excerpts for the slides ----------
# Header: keep the main chromosomes and a few extra contigs, say how many were left out
samtools view -H "$OUT/tumour.bam" | awk '
  /^@SQ/ { n++; if (n<=25 || n>216) print; else if (n==26) print "[ ... 191 more @SQ lines: unplaced contigs, decoys, EBV ... ]"; next } { print }' > "$EX/bam_header.txt"
samtools view "$OUT/tumour.bam" chr12:25245350-25245350 | head -12 > "$EX/sam_records.txt"
samtools view -H "$OUT/hifi.bam" | grep -v '^@SQ' > "$EX/hifi_header.txt"
samtools view "$OUT/hifi.bam" | awk -F'\t' -v OFS='\t' 'NR==1{ $6=substr($6,1,70)"...["length($6)" chars]"; $10=substr($10,1,60)"...["length($10)" bases]"; $11=substr($11,1,60)"...";
  for(i=12;i<=NF;i++) if(length($i)>90) $i=substr($i,1,90)"..."; print }' | tr '\t' '\n' > "$EX/hifi_record.txt"
head -16 "$OUT/sample_R1.fastq" > "$EX/fastq_r1.txt"
head -8 "$OUT/sample_R2.fastq" > "$EX/fastq_r2.txt"
awk '/^##contig/ { n++; if (n<=5) print; else if (n==6) print "[ ... more ##contig lines, one per sequence in the reference ... ]"; next } /^#/' "$OUT/variants.vcf" > "$EX/vcf_header.txt"
# records near KRAS; where the somatic file has the site, use its richer record (VAF, copy number)
{ grep '^#CHROM' "$OUT/somatic.vcf"
  { grep -v '^#' "$OUT/somatic.vcf"; grep -v '^#' "$OUT/variants.vcf"; } | awk '$2>25240000 && $2<25250000 && !seen[$2]++' | sort -k2,2n
} > "$EX/vcf_records.txt"
# the same records under a short version of their header (the lines that define what the body uses)
{ grep -E '^##(fileformat|FORMAT=<ID=(GT|TAC|TCN),)' "$OUT/somatic.vcf"; cat "$EX/vcf_records.txt"; } > "$EX/vcf_with_header.txt"
cp "$OUT/kras_exons.bed" "$EX/bed.txt"
grep -v '^##sequence-region' "$OUT/kras.gff3" | head -14 > "$EX/gff3.txt"
cp "$OUT/kras_exon2.fa" "$EX/fasta.txt"
samtools faidx "$OUT/kras_exon2.fa" && mv "$OUT/kras_exon2.fa.fai" "$EX/fai.txt"
samtools flagstat "$OUT/tumour.bam" > "$EX/flagstat.txt"
rm -rf "$tmp"
ls -la "$OUT" "$EX"
