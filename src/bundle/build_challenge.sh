#!/usr/bin/env bash
# The Day 4 "true or false?" challenge: a small VCF of real bcftools calls around KRAS in
# the HG008 normal and tumour, some of them wrong, for students to check against the reads.
#
#   REF=/path/to/hg38.fa bash src/bundle/build_challenge.sh
#
# Calls variants in the bundle's Illumina reads (run build_reads.sh first) with deliberately
# permissive settings, marks QUAL < 30 as LowQual, and keeps the sites listed in SITES.
# Writes reveal/bundle/practice/challenge.vcf and slides_md/examples/challenge_vcf.txt, then the
# structural-variant part, challenge_sv.vcf (hand-curated records; see the end of this script).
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

# ---- Structural variants: challenge_sv.vcf ----
# Six somatic SV calls on HG008, every one PASS in at least one short-read caller (Manta, Delly, dysgu).
# The reads are the `svchal` locus in loci.tsv (build_reads.sh svchal). PE and SR were counted in those
# downsampled slices: pairs whose mate maps at the partner breakpoint, and reads split to it.
# real (called on Illumina, PacBio and ONT by every caller): sv4 deletion, sv5 translocation t(18;X),
#   sv6 (a real breakpoint cluster, but not a simple inversion: one junction only, plus a join to chr2 500 bp on)
# false (one short-read caller, no long-read support): sv1 (two duplicate reads of one chimeric fragment),
#   sv2 (THE1D repeats at both ends, segmental duplication, also in the normal), sv3 (alpha satellite both sides)
cat > "$OUT/challenge_sv.vcf" <<'VCF'
##fileformat=VCFv4.2
##reference=GRCh38 (hg38.fa)
##source=Somatic SV calls from short-read callers (Manta, Delly, dysgu), tumour against normal; every record passed its caller's filters
##ALT=<ID=DEL,Description="Deletion">
##ALT=<ID=DUP,Description="Tandem duplication">
##ALT=<ID=INV,Description="Inversion">
##INFO=<ID=SVTYPE,Number=1,Type=String,Description="Type of structural variant (BND = breakend: a join to another place, written in ALT)">
##INFO=<ID=END,Number=1,Type=Integer,Description="End position of the variant, or position of the partner breakend">
##INFO=<ID=CHR2,Number=1,Type=String,Description="Chromosome of the partner breakend">
##INFO=<ID=SVLEN,Number=1,Type=Integer,Description="Length of the variant">
##FORMAT=<ID=GT,Number=1,Type=String,Description="Genotype">
##FORMAT=<ID=PE,Number=1,Type=Integer,Description="Read pairs supporting the variant (discordant pairs)">
##FORMAT=<ID=SR,Number=1,Type=Integer,Description="Split reads supporting the variant">
#CHROM	POS	ID	REF	ALT	QUAL	FILTER	INFO	FORMAT	HG008-N-D	HG008-T
chr1	8558461	sv1	A	]chr6:70714529]A	.	PASS	SVTYPE=BND;CHR2=chr6;END=70714529	GT:PE:SR	0/0:0:0	0/1:2:2
chr8	12147973	sv2	T	<DUP>	.	PASS	SVTYPE=DUP;END=12390379;SVLEN=242406	GT:PE:SR	0/0:1:0	0/1:7:0
chr10	39487042	sv3	T	[chr19:27382632[T	.	PASS	SVTYPE=BND;CHR2=chr19;END=27382632	GT:PE:SR	0/0:3:0	0/1:14:0
chr10	122835344	sv4	T	<DEL>	.	PASS	SVTYPE=DEL;END=122837142;SVLEN=-1798	GT:PE:SR	0/0:0:0	0/1:21:9
chr18	28481423	sv5	C	C[chrX:95812869[	.	PASS	SVTYPE=BND;CHR2=chrX;END=95812869	GT:PE:SR	0/0:0:0	0/1:13:7
chr20	38428246	sv6	C	<INV>	.	PASS	SVTYPE=INV;END=38429602;SVLEN=1356	GT:PE:SR	0/0:0:0	0/1:27:20
VCF
cp "$OUT/challenge_sv.vcf" "$EX/challenge_sv_vcf.txt"
cat "$OUT/challenge_sv.vcf"
