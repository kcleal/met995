#!/usr/bin/env bash
# Day 2 data: the hg38 assembly-gap track, and reads from a 1000 Genomes family
# (CEU trio: daughter NA12878, father NA12891, mother NA12892; 30x Illumina, GRCh38).
#
#   REF=/path/to/hg38.fa bash src/bundle/build_day2.sh
#
# Needs samtools, bgzip/tabix, zip, curl and a local GRCh38 FASTA with chr names (to decode the CRAMs).
# Writes:
#   reveal/bundle/annotations/hg38_gaps.bed.gz(.tbi)   UCSC "gap" table, primary chromosomes, name = gap type
#   reveal/bundle/trio/*.bam(.bai)                     the lecture views in GW (HBB region, HLA-DRB1)
#   reveal/downloads/met995_day2_practical.zip         BED files and BAMs for the IGV Desktop practicals
# Then rerun: python3 src/bundle/make_manifest.py
set -euo pipefail
cd "$(dirname "$0")/../.."
: "${REF:?set REF to a GRCh38 FASTA}"
ANN=reveal/bundle/annotations; TRIO=reveal/bundle/trio; OUT=$PWD/reveal/downloads
mkdir -p "$ANN" "$TRIO" "$OUT"
tmp=$(mktemp -d)

# 1. assembly gaps
curl -fsSL -A curl -o "$tmp/gap.txt.gz" https://hgdownload.soe.ucsc.edu/goldenPath/hg38/database/gap.txt.gz
gzip -dc "$tmp/gap.txt.gz" \
  | awk -F'\t' 'BEGIN{OFS="\t"} $2 ~ /^chr([0-9]+|X|Y)$/ {print $2,$3,$4,$8,0,"."}' \
  | LC_ALL=C sort -k1,1 -k2,2n > "$tmp/hg38_gaps.bed"
bgzip -l 9 -c "$tmp/hg38_gaps.bed" > "$ANN/hg38_gaps.bed.gz"
tabix -f -p bed "$ANN/hg38_gaps.bed.gz"

# 2. reads
S3=https://1000genomes.s3.amazonaws.com/1000G_2504_high_coverage
cram() { case $1 in
  NA12878) echo "$S3/data/ERR3239334/NA12878.final.cram";;
  NA12891) echo "$S3/additional_698_related/data/ERR3989341/NA12891.final.cram";;
  NA12892) echo "$S3/additional_698_related/data/ERR3989342/NA12892.final.cram";; esac; }
slice() { # sample out.bam region...
  local s=$1 out=$2; shift 2
  (cd "$tmp" && samtools view --no-PG -b -T "$REF" "$(cram "$s")" "$@" | samtools sort --no-PG -o "$out" - && samtools index "$out")
}
# lecture views (GW): HBB region for all three, HLA-DRB1 for the daughter
for s in NA12878 NA12891 NA12892; do slice $s "$PWD/$TRIO/hbb.$s.bam" chr11:5210000-5230000; done
slice NA12878 "$PWD/$TRIO/hla.NA12878.bam" chr6:32570000-32598000

# practical (IGV Desktop): one BAM per person, a few kb round each place
d="$tmp/met995_day2_practical"; mkdir -p "$d"
REGIONS="chr1:109670000-109710000 chr6:32577000-32591000 chr9:133255500-133259500 chr11:2170000-2172200 chr11:66558600-66562600 chr15:28118500-28122500 chr15:43599000-43619000 chr16:48222300-48226300 chr17:21701000-21707000 chr19:48701400-48705400"
for pair in "NA12878 daughter" "NA12891 father" "NA12892 mother"; do set -- $pair
  slice $1 "$d/$2_$1.bam" $REGIONS; done
cp "$tmp/hg38_gaps.bed" "$d/hg38_gaps.bed"
printf 'chr7\t117559463\t117559655\texon11_A\nchr7\t117559464\t117559655\texon11_B\n' > "$d/cftr_exon11_two_ways.bed"
cat > "$d/README.txt" <<TXT
MET995 Day 2 practical data. Everything is GRCh38 / hg38 with chr names.

Open in IGV Desktop (https://igv.org/doc/desktop/#DownloadPage/): choose Human (GRCh38/hg38), then File > Load from File.
GW (https://kcleal.github.io/gw/install.html) and JBrowse 2 open the same files.

Session 1
  hg38_gaps.bed              where the hg38 reference is still unknown (runs of N); the name is the kind of gap
  cftr_exon11_two_ways.bed   CFTR exon 11 written twice; only one is a correct BED interval

Both sessions
  daughter_NA12878.bam, father_NA12891.bam, mother_NA12892.bam (keep each .bai next to its .bam)
  A family from the 1000 Genomes Project, 30x Illumina genomes aligned to GRCh38.
  The files hold reads only round the places below. Everywhere else they are empty.

  Session 1 (reads and repeats)
    an ordinary region   chr11:66,558,600-66,562,600
    STRC                 chr15:43,599,000-43,619,000
    KCNJ18               chr17:21,701,000-21,707,000
    TH01 microsatellite  chr11:2,170,000-2,172,200
    HLA-DRB1             chr6:32,577,000-32,591,000
  Session 2 (variants)
    ACTN3   chr11:66,560,624      FUT2   chr19:48,703,417      ABCC11  chr16:48,224,287
    ABO     chr9:133,257,521      HERC2  chr15:28,120,472      (about 4 kb round each)
    GSTM1   chr1:109,670,000-109,710,000
Source: 1000 Genomes Project high-coverage data (New York Genome Center), public and unrestricted.
TXT
rm -f "$OUT/met995_day2_practical.zip"
(cd "$tmp" && zip -q -0 -r "$OUT/met995_day2_practical.zip" met995_day2_practical)
rm -rf "$tmp"
ls -la "$ANN"/hg38_gaps* "$TRIO" "$OUT/met995_day2_practical.zip"
