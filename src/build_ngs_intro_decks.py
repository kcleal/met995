from __future__ import annotations

import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"
SCRATCH = ROOT / "scratch"


def s(title: str, *bullets: str) -> tuple[str, list[str]]:
    return title, list(bullets)


def render_markdown(slides: list[tuple[str, list[str]]]) -> str:
    rendered: list[str] = []
    for title, bullets in slides:
        lines = [f"# {title}", ""]
        lines.extend(f"- {bullet}" for bullet in bullets)
        rendered.append("\n".join(lines))
    return "\n\n---\n\n".join(rendered) + "\n"


def build_deck(filename: str, slides: list[tuple[str, list[str]]]) -> Path:
    OUT.mkdir(exist_ok=True)
    SCRATCH.mkdir(exist_ok=True)
    md_path = SCRATCH / f"{filename}.md"
    pptx_path = OUT / f"{filename}.pptx"
    md_path.write_text(render_markdown(slides), encoding="utf-8")
    subprocess.run(["pandoc", str(md_path), "-o", str(pptx_path)], check=True)
    return pptx_path


day1 = [
    s("Overview of Genomics I", "Genomes, genes, transcripts, and biological context.", "Aim: build shared vocabulary for mixed backgrounds.", "Format: lecture, practical, lecture, practical."),
    s("Today's structure", "Lecture 1: genome fundamentals.", "Practical 1: genome browser orientation.", "Lecture 2: genes, transcripts, function, and disease context.", "Practical 2: sequence similarity and functional context."),
    s("Why this matters for NGS", "NGS data only becomes meaningful after biological interpretation.", "Alignment, variant calling, and expression analysis all rely on genome coordinates.", "The first job is learning what the data points to."),
    s("A shared starting point", "Some students will know molecular biology well.", "Some students will be more comfortable with computation.", "The goal is a common language for later analysis lectures."),
    s("Lecture 1: genome fundamentals", "One hour teaching block.", "Focus: DNA as information, genomes as coordinate systems.", "Keep asking: where is the sequence, and what does it do?"),
    s("What is genomics?", "The study of genomes at scale.", "Uses sequence, annotation, variation, and function.", "Asks how biological information is stored, changed, and used."),
    s("The genome as a coordinate system", "Reference genomes let everyone point to the same location.", "Coordinates connect raw reads to genes, transcripts, and variants.", "This is the map used throughout NGS analysis."),
    s("Genome scale", "The human haploid genome is about 3 billion bases.", "Most cells contain two copies of the autosomes.", "Only a small fraction directly codes for proteins."),
    s("Chromosomes and ploidy", "Humans have 22 autosome pairs plus sex chromosomes.", "Most somatic cells are diploid.", "Eggs and sperm are haploid."),
    s("Homologous chromosomes", "Maternal and paternal copies carry the same genes in the same order.", "They may carry different alleles.", "This is the basis for genotype and zygosity."),
    s("DNA basics", "DNA is a polymer of nucleotides.", "A pairs with T; C pairs with G.", "Sequences are written 5' to 3'."),
    s("Why strand matters", "Genes can sit on either DNA strand.", "The reference strand is not always the coding strand.", "Orientation matters for transcription, primers, and variant notation."),
    s("DNA versus RNA", "DNA is usually stable long-term information storage.", "RNA is often a working copy or functional molecule.", "RNA uses uracil instead of thymine."),
    s("Central dogma", "DNA is transcribed into RNA.", "Some RNA is translated into protein.", "This is a map, not a complete rulebook."),
    s("Beyond the simple dogma", "Non-coding RNAs can have direct function.", "Reverse transcription occurs in retroelements and some viruses.", "Regulation can be as important as protein sequence."),
    s("Genes are not just coding sequence", "Genes include exons, introns, UTRs, and regulatory context.", "A gene can produce multiple transcripts.", "A gene may code for protein or functional RNA."),
    s("Coding and non-coding genome", "Protein-coding exons are a small fraction of the genome.", "Regulatory regions control when and where genes are active.", "Non-coding variants can still be biologically important."),
    s("Reference assemblies", "Common examples include GRCh37 and GRCh38.", "Coordinates depend on the assembly version.", "Always check which assembly a dataset uses."),
    s("Genome annotation", "Annotation connects coordinates to biological features.", "Gene models are evidence-based and can change.", "Different databases may show slightly different transcripts."),
    s("Genome browsers", "Browsers combine sequence, genes, variants, and evidence tracks.", "They are useful for orientation and interpretation.", "They do not replace critical judgement."),
    s("Mini-checkpoint", "Can you explain genome, chromosome, gene, transcript, and variant?", "Can you describe why assembly version matters?", "Can you predict where NGS reads will eventually be placed?"),
    s("Practical 1: genome browser orientation", "Thirty minute laptop activity.", "Suggested tools: Ensembl or UCSC Genome Browser.", "Goal: move from gene name to genomic context."),
    s("Practical 1 setup", "Choose one gene: HBB, CFTR, MECP2, APOE, or TP53.", "Open the gene in a genome browser.", "Record the genome assembly shown by the browser."),
    s("Practical 1 task A", "Find the chromosome and genomic coordinates.", "Identify the strand.", "Check how many transcript models are shown."),
    s("Practical 1 task B", "Locate exons, introns, and UTRs.", "Find the coding sequence if present.", "Compare the longest transcript with another transcript."),
    s("Practical 1 task C", "Turn on or inspect tracks for variants and conservation.", "Look for regulatory or expression-related tracks if available.", "Note which tracks are evidence and which are annotation."),
    s("Practical 1 discussion", "What was easy to find?", "What was ambiguous or confusing?", "What information would be needed before interpreting a variant?"),
    s("Lecture 2: genes to function", "One hour teaching block.", "Focus: transcripts, proteins, function, and disease.", "This block links genomics to transcriptomics and phenotype."),
    s("Transcription", "RNA polymerase produces RNA from a DNA template.", "Transcription starts near promoters.", "The amount of RNA produced can vary by tissue and condition."),
    s("RNA processing", "Pre-mRNA is capped, spliced, and polyadenylated.", "Processing affects stability, export, and translation.", "Splicing errors can cause disease."),
    s("Alternative splicing", "Different exon combinations produce different isoforms.", "Isoforms can change protein domains or non-coding regulation.", "Transcript choice matters in RNA-seq and variant interpretation."),
    s("From genomics to transcriptomics", "Genomics asks what sequence is present.", "Transcriptomics asks what RNA is present and how much.", "Together they help connect genotype to cell state."),
    s("Tissue specificity", "A variant in a gene matters most in relevant tissues or cell types.", "A gene can be highly active in one tissue and silent in another.", "This is central for disease and aging biology."),
    s("Disease as altered sequence", "Some disease is caused by damaging coding variants.", "Some disease is caused by splicing or regulatory variants.", "Some disease reflects many small-effect variants."),
    s("Disease as altered expression", "Expression changes can be a mechanism, marker, or consequence.", "eQTLs link DNA variation to RNA abundance.", "sQTLs link DNA variation to splicing."),
    s("Aging as a genomics problem", "Aging involves inherited risk, acquired mutations, and changing cell states.", "DNA methylation and transcriptomic patterns can reflect biological age.", "Senescence and inflammation are measurable molecular programs."),
    s("Orthologs and paralogs", "Orthologs diverge by speciation.", "Paralogs diverge by gene duplication.", "Both help infer function, but neither is a guarantee."),
    s("Conservation", "Conserved sequence often suggests functional constraint.", "Conservation can highlight important residues or regulatory regions.", "Lack of conservation does not automatically mean lack of function."),
    s("Sequence conservation in practice", "Conservation is often visualised as multi-species alignments.", "Highly conserved coding bases may mark important amino acids.", "Highly conserved non-coding regions may mark regulatory elements."),
    s("Phylogenetics: the basic idea", "Phylogenetics reconstructs relationships between sequences or organisms.", "Trees can show shared ancestry, divergence, and evolutionary distance.", "The same logic supports orthology, pathogen tracking, and comparative genomics."),
    s("Reading a simple phylogenetic tree", "Tips or leaves represent sampled sequences or species.", "Internal nodes represent inferred common ancestors.", "Branch length may represent amount of change or time, depending on the tree."),
    s("Proteins and domains", "Protein sequence folds into functional structures.", "Domains often carry recognisable functions.", "Missense variants are easier to interpret when domain context is known."),
    s("Pathways and networks", "Genes rarely act alone.", "Pathways organise genes into biological processes.", "Network tools help generate hypotheses, not final answers."),
    s("How this prepares NGS analysis", "Reads need coordinates.", "Variants need biological consequence.", "Expression changes need tissue and pathway context."),
    s("Practical 2: sequence similarity and function", "Thirty minute laptop activity.", "Suggested tools: NCBI BLAST, Ensembl, STRING.", "Goal: connect sequence to likely function."),
    s("Practical 2 task A", "Retrieve a protein or nucleotide sequence for your chosen gene.", "Confirm the identifier and species.", "Save the accession or stable ID in your notes."),
    s("Practical 2 task B", "Run a BLAST search or inspect orthologs in Ensembl.", "Look at identity, coverage, conservation, and top species hits.", "Ask whether the result supports conserved function."),
    s("Practical 2 task C", "Open the gene or protein in STRING.", "Inspect the strongest interaction partners.", "Look for pathway or functional enrichment terms."),
    s("Practical 2 task D", "If a tree or ortholog table is available, identify the closest and most distant species.", "Write one sentence describing likely function.", "Write one sentence describing uncertainty."),
    s("Day 1 recap", "The genome is both biological material and a coordinate system.", "Genes connect DNA sequence to transcripts, proteins, and function.", "Genomics interpretation depends on context, not just sequence."),
]


day2 = [
    s("Overview of Genomics II", "Variation, disease, aging, and interpretation.", "Aim: connect DNA changes to biological consequence.", "Format: lecture, practical, lecture, practical."),
    s("Today's structure", "Lecture 1: variants and interpretation resources.", "Practical 1: ClinVar and gnomAD.", "Lecture 2: disease, aging, and personalised medicine.", "Practical 2: variant-to-mechanism case study."),
    s("Bridge from Day 1", "Day 1 asked where genes and transcripts are.", "Day 2 asks what happens when the sequence changes.", "This is the conceptual base for variant calling later."),
    s("Lecture 1: sequence variation", "One hour teaching block.", "Focus: mutation, variant classes, and evidence resources.", "Keep asking: what changed, and why might it matter?"),
    s("Replication and mutation", "DNA replication copies the genome before division.", "Polymerases are accurate but not perfect.", "Errors that persist become variants."),
    s("DNA repair", "Repair pathways reduce mutation burden.", "Different repair failures leave different molecular signatures.", "Genome integrity is central to cancer and aging."),
    s("Germline versus somatic variation", "Germline variants are inherited or arise early in development.", "Somatic variants arise in cells during life.", "The interpretation depends on sample type and question."),
    s("Variant classes", "Single nucleotide variants alter one base.", "Indels add or remove bases.", "Copy number and structural variants alter larger regions."),
    s("Coding consequence", "Synonymous variants do not change amino acid sequence.", "Missense variants change one amino acid.", "Nonsense and frameshift variants often have larger effects."),
    s("Non-coding consequence", "Promoter and enhancer variants can change expression.", "Splice-region variants can change transcript structure.", "UTR variants can affect RNA stability or translation."),
    s("Splicing consequence", "Canonical splice-site changes are often disruptive.", "Deep intronic variants can create cryptic splice sites.", "RNA evidence is often needed to prove the effect."),
    s("Alleles and genotype", "Reference and alternate alleles describe observed sequence states.", "Genotype describes which alleles a sample carries.", "Zygosity matters for recessive and dominant disease."),
    s("Penetrance and expressivity", "Penetrance asks whether a genotype causes a phenotype.", "Expressivity asks how strongly the phenotype appears.", "Neither is always simple or complete."),
    s("Rare and common variation", "Rare variants can have large effects.", "Common variants usually have smaller individual effects.", "Both matter in human disease."),
    s("Population frequency", "A highly penetrant severe variant should usually be rare.", "Population frequency depends on ancestry and sampling.", "Frequency is evidence, not a diagnosis."),
    s("ClinVar", "ClinVar aggregates clinical variant interpretations.", "Classifications include pathogenic, likely pathogenic, VUS, likely benign, and benign.", "Conflicting interpretations are common and informative."),
    s("gnomAD", "gnomAD summarises population allele frequencies.", "It helps judge whether a variant is too common for a proposed disease role.", "Absence from gnomAD does not prove pathogenicity."),
    s("ACMG-style thinking", "Variant interpretation combines several evidence types.", "Evidence can support pathogenicity or benign impact.", "The final classification is a structured judgement."),
    s("Interpretation pitfalls", "Do not confuse rare with pathogenic.", "Do not ignore transcript choice.", "Do not interpret variants without phenotype and inheritance context."),
    s("Practical 1: ClinVar and gnomAD", "Thirty minute laptop activity.", "Suggested genes: CFTR, HBB, BRCA1, LDLR, APOE.", "Goal: compare clinical and population evidence."),
    s("Practical 1 task A", "Choose one known variant or search within one gene.", "Open the variant in ClinVar.", "Record the clinical significance and review status."),
    s("Practical 1 task B", "Open the same variant or gene in gnomAD.", "Record allele frequency and population distribution.", "Ask whether the frequency fits the claimed disease effect."),
    s("Practical 1 task C", "Check the affected transcript and consequence.", "Note whether the variant is coding, splice, or regulatory.", "Identify what evidence is missing."),
    s("Practical 1 debrief", "Would you call this variant clinically important?", "What evidence made you more confident?", "What evidence made you less confident?"),
    s("Lecture 2: disease and aging", "One hour teaching block.", "Focus: mechanisms, aging biology, and future healthcare.", "This block connects variant evidence to real biological outcomes."),
    s("Monogenic disease", "Often driven by rare, larger-effect variants.", "Inheritance patterns can be dominant, recessive, or X-linked.", "Examples are useful because mechanisms can be clearer."),
    s("Complex disease", "Often involves many variants and environmental factors.", "Individual genetic effects can be small.", "GWAS identifies loci, not always causal genes."),
    s("Cancer genomics", "Cancer is usually driven by somatic evolution.", "Tumour suppressors and oncogenes are common themes.", "Sequencing can guide diagnosis, prognosis, and treatment."),
    s("Aging and mutation burden", "Somatic mutations accumulate with age.", "Some tissues show clonal expansion of mutated cells.", "Mutation burden is one layer of biological aging."),
    s("Clonal hematopoiesis", "Blood stem cell clones can expand with age.", "Some clones carry variants in cancer-associated genes.", "This links aging, inflammation, and disease risk."),
    s("Telomeres and mitochondrial DNA", "Telomere attrition is associated with cellular aging.", "Mitochondrial DNA variation can affect energy metabolism.", "These are specialised but important genome contexts."),
    s("Epigenetic aging", "DNA methylation patterns change with age.", "Methylation clocks estimate biological age from molecular data.", "They measure state, not destiny."),
    s("Transcriptomic aging", "Gene expression shifts with age and cell state.", "Senescence, inflammation, and stress responses often appear.", "Bulk tissue expression can reflect changing cell composition."),
    s("Single-cell view of aging", "Single-cell sequencing can separate cell types.", "It can reveal rare or expanded cell states.", "This helps distinguish cell-intrinsic change from tissue composition."),
    s("Spatial view of aging", "Spatial transcriptomics keeps location information.", "It can show where inflammatory or senescent programs occur.", "This matters when tissue architecture changes with age."),
    s("Polygenic risk", "Polygenic scores combine many common variants.", "They can stratify risk for some conditions.", "Clinical use depends on calibration, ancestry, and context."),
    s("Pharmacogenomics", "Variants can influence drug metabolism and response.", "Some tests already guide medication choices.", "This is one practical route into personalised medicine."),
    s("Personalised medicine", "The promise is prevention, diagnosis, and treatment tailored to molecular data.", "The reality requires evidence, infrastructure, and ethics.", "Genomics is one part of healthcare, not the whole answer."),
    s("Ethical and practical issues", "Privacy and consent matter because genomes are identifying.", "Ancestry representation affects fairness.", "Incidental findings need careful handling."),
    s("Practical 2: variant-to-mechanism case study", "Thirty minute laptop activity.", "Use one gene or variant from Practical 1.", "Goal: propose a cautious mechanism."),
    s("Practical 2 task A", "Place the variant in a genome browser.", "Check gene structure and transcript context.", "Record whether it affects coding sequence, splicing, or regulation."),
    s("Practical 2 task B", "Use ClinVar, gnomAD, and browser evidence together.", "Ask whether the affected tissue or disease context fits.", "Check whether expression data would help."),
    s("Practical 2 task C", "Sketch a chain: variant to molecular effect to phenotype.", "Add one confidence statement.", "Add one missing experiment or dataset."),
    s("Practical 2 debrief", "What made the case persuasive?", "Where did the evidence stop?", "How would NGS data strengthen or weaken the interpretation?"),
    s("Day 2 recap", "Variant interpretation is evidence integration.", "Disease mechanisms include coding, splicing, regulation, and somatic change.", "Aging adds time, cell state, and tissue context to genomics."),
]


day3 = [
    s("Overview of Genomics III", "Transcriptomics, regulation, and functional genomics.", "Aim: understand how genome sequence becomes cell state.", "Format: lecture, practical, lecture, practical."),
    s("Today's structure", "Lecture 1: transcriptomics and expression assays.", "Practical 1: expression resources.", "Lecture 2: regulatory genomics and pathways.", "Practical 2: pathway and network interpretation."),
    s("Bridge from Day 2", "Day 2 focused on variants and disease evidence.", "Day 3 asks how variants alter gene activity.", "This prepares students for RNA-seq, single-cell, and spatial data."),
    s("Lecture 1: transcriptomics", "One hour teaching block.", "Focus: RNA-seq, single-cell sequencing, spatial transcriptomics, and long reads.", "Keep asking: which cells express which genes, where, and when?"),
    s("Why transcriptomics?", "The genome is mostly constant across cells.", "The transcriptome changes with tissue, cell type, disease, and age.", "RNA data gives a dynamic view of biology."),
    s("Bulk RNA-seq", "Measures average RNA abundance across a sample.", "Useful for differential expression and pathway analysis.", "Can hide cell-type composition changes."),
    s("RNA-seq workflow at a glance", "RNA extraction and library preparation.", "Sequencing reads from transcripts.", "Quantification at gene or transcript level."),
    s("Library choices", "PolyA selection enriches many mRNAs.", "Ribosomal depletion can capture broader RNA classes.", "Stranded libraries preserve transcript direction."),
    s("Read counting", "Reads are assigned to genes or transcripts.", "Counts reflect abundance plus technical factors.", "Normalisation is needed before comparison."),
    s("Differential expression", "Compares expression between groups or conditions.", "Results are genes with estimated changes and uncertainty.", "Biological interpretation needs design awareness."),
    s("Isoform analysis", "Transcript-level analysis can reveal splicing changes.", "Isoform switches may alter protein domains or UTRs.", "Short reads can make isoform reconstruction difficult."),
    s("Single-cell sequencing", "Profiles RNA from individual cells.", "Reveals cell types, states, and rare populations.", "Often uses many cells with shallow coverage per cell."),
    s("Single-cell outputs", "Cell clusters suggest shared expression states.", "Marker genes help label cell types.", "Trajectories can suggest differentiation or activation paths."),
    s("Single-cell caveats", "Dropout and sparsity are common.", "Batch effects can dominate patterns.", "Cell labels are interpretations, not ground truth."),
    s("Spatial transcriptomics", "Measures gene expression while preserving tissue location.", "Useful for tissue architecture, niches, and microenvironments.", "Resolution varies by platform."),
    s("Spatial outputs", "Expression can be mapped to spots, cells, or regions.", "Spatial patterns can reveal gradients and neighbourhoods.", "Interpretation depends on histology and sampling."),
    s("Long-read transcriptomics", "Long reads can capture full-length isoforms.", "Useful for complex splicing and fusion transcripts.", "Complements short-read RNA-seq rather than replacing it."),
    s("Transcriptomics and aging", "Aging changes cell proportions and cell states.", "Senescence and inflammatory programs can be detected in RNA data.", "Single-cell and spatial methods help localise these changes."),
    s("What RNA data cannot prove alone", "Expression change is not always causal.", "RNA abundance is not the same as protein abundance.", "Good interpretation needs genomics, function, and context."),
    s("Practical 1: expression resources", "Thirty minute laptop activity.", "Suggested tools: GTEx, Human Protein Atlas, cellxgene, or a genome browser.", "Goal: compare expression across tissues or cell types."),
    s("Practical 1 task A", "Choose a gene from previous sessions.", "Open it in an expression resource.", "Record which tissues show high expression."),
    s("Practical 1 task B", "Look for cell-type specific expression if available.", "Ask whether the pattern fits a disease or aging question.", "Note whether the evidence is bulk or single-cell."),
    s("Practical 1 task C", "Compare expression evidence with the genome browser view.", "Ask whether transcript isoforms differ by tissue.", "Record one uncertainty about the data."),
    s("Practical 1 debrief", "How did expression change your view of the gene?", "Would this gene be plausible in the tissue of interest?", "What extra data would you want?"),
    s("Lecture 2: regulation and function", "One hour teaching block.", "Focus: regulatory genomics, pathway context, and multi-omics.", "This block links expression patterns to mechanism."),
    s("Promoters and enhancers", "Promoters help initiate transcription.", "Enhancers can act at distance.", "Both are common sites for non-coding variant effects."),
    s("Transcription factors", "Transcription factors bind DNA motifs.", "Binding depends on sequence and chromatin accessibility.", "A motif match is not the same as active regulation."),
    s("Chromatin accessibility", "Open chromatin is more accessible to regulatory proteins.", "ATAC-seq and DNase-seq profile accessible regions.", "Accessibility is cell-type specific."),
    s("ChIP-seq", "ChIP-seq profiles protein-DNA binding or histone marks.", "It can identify candidate regulatory regions.", "Binding does not always mean functional effect."),
    s("DNA methylation", "Methylation is an epigenetic mark on DNA.", "It is often linked to gene regulation and genome stability.", "Methylation patterns change with development, disease, and aging."),
    s("Functional genomics resources", "ENCODE and similar projects map regulatory elements.", "GTEx links variants to expression and splicing.", "Public data gives context for new NGS findings."),
    s("eQTLs and sQTLs", "eQTLs connect genotype to expression level.", "sQTLs connect genotype to splicing.", "They help prioritise non-coding variants."),
    s("From variant to function", "Start with genomic location.", "Ask what molecular process could be altered.", "Use expression, chromatin, conservation, and disease evidence together."),
    s("Pathway analysis", "Pathway tools summarise gene sets into biological processes.", "KEGG, Reactome, and GO are common resources.", "Pathway terms can be broad and overlapping."),
    s("Networks", "Network tools show interactions or functional associations.", "STRING combines multiple evidence types.", "Networks are good for hypothesis generation."),
    s("Multi-omics", "Genomics, transcriptomics, epigenomics, and proteomics answer different questions.", "Combining layers can strengthen mechanism.", "Integration also increases complexity and bias risk."),
    s("Disease mechanisms in functional genomics", "A disease locus may act by changing gene expression.", "A risk gene may act only in one cell type.", "Spatial context can explain why location matters."),
    s("Aging mechanisms in functional genomics", "Aging can shift immune, stromal, and stem-cell states.", "Senescence programs can appear in specific tissue niches.", "Multi-omic data can separate cause, consequence, and marker."),
    s("Common interpretation traps", "Do not treat enrichment as proof of causality.", "Do not ignore cell-type composition.", "Do not assume the nearest gene is causal."),
    s("Practical 2: pathway and network interpretation", "Thirty minute laptop activity.", "Suggested tools: STRING, KEGG, Reactome, or Enrichr.", "Goal: move from gene list to biological hypothesis."),
    s("Practical 2 task A", "Choose a small gene list from a pathway, disease, or aging example.", "Enter the genes into STRING or another pathway tool.", "Check whether the gene identifiers were recognised."),
    s("Practical 2 task B", "Identify the strongest pathway or network themes.", "Look at the evidence type behind key links.", "Separate direct evidence from predicted association."),
    s("Practical 2 task C", "Write one cautious biological interpretation.", "Write one alternative explanation.", "List one experiment or dataset that would test the idea."),
    s("Practical 2 debrief", "Which resource was most useful?", "Which result looked over-interpreted?", "How would NGS data support the pathway claim?"),
    s("Day 3 recap", "Transcriptomics measures dynamic biology.", "Single-cell and spatial methods add cell-type and location context.", "Functional genomics helps turn variants and expression changes into mechanisms."),
]


day4 = [
    s("Overview of NGS and NGS Workflow", "Sequencing technologies, costs, workflows, and future healthcare.", "Aim: prepare students for alignment, exome, variant calling, and Nextflow.", "Format: lecture, practical, lecture, practical."),
    s("Today's structure", "Lecture 1: sequencing technologies and assay choices.", "Practical 1: design a sequencing strategy.", "Lecture 2: workflow from FASTQ to interpretation.", "Practical 2: file formats and IGV-style inspection."),
    s("Bridge from genomics to NGS", "The first three lectures described what biology we want to measure.", "NGS provides the data used to measure it.", "Workflow choices shape the biological conclusions."),
    s("Lecture 1: sequencing technologies", "One hour teaching block.", "Focus: platforms, assay types, trade-offs, and costs.", "Keep asking: what technology fits the question?"),
    s("What NGS changed", "Many fragments can be sequenced in parallel.", "Genome-scale questions became routine.", "Data analysis became part of the experiment."),
    s("Sanger sequencing", "Useful for small targeted regions.", "Longer individual reads than many short-read assays.", "Not suitable for genome-scale discovery at high throughput."),
    s("Short-read sequencing", "Produces large numbers of short, accurate reads.", "Common for whole genomes, exomes, panels, and RNA-seq.", "Excellent for many SNVs and small indels."),
    s("Sequencing by synthesis", "Illumina-style platforms detect bases as DNA is copied.", "High throughput and mature analysis ecosystem.", "Read length is limited compared with long-read methods."),
    s("Other short-read platforms", "Different platforms vary in chemistry, throughput, and cost model.", "The analysis concepts are broadly similar.", "Local availability often determines practical choices."),
    s("Long-read sequencing", "Oxford Nanopore and PacBio can sequence long molecules.", "Useful for structural variants, repeats, haplotypes, and isoforms.", "Accuracy, throughput, and cost depend on platform and protocol."),
    s("PacBio HiFi concept", "Consensus sequencing can produce long reads with high accuracy.", "Useful for genome assembly and complex variant detection.", "Often chosen when accuracy and read length both matter."),
    s("Oxford Nanopore concept", "Measures signal as DNA or RNA passes through pores.", "Can produce very long reads and portable sequencing.", "Useful for rapid sequencing, methylation signal, and structural analysis."),
    s("Targeted panels", "Sequence selected genes or regions.", "Lower data volume and easier interpretation.", "Limited to known targets."),
    s("Whole-exome sequencing", "Targets protein-coding exons.", "Efficient for many Mendelian disease questions.", "Misses many regulatory, structural, and non-coding variants."),
    s("Whole-genome sequencing", "Captures coding and non-coding DNA.", "Better for structural and regulatory variation.", "More data, more storage, and more interpretation burden."),
    s("RNA sequencing", "Measures transcripts rather than DNA.", "Useful for expression, splicing, fusion genes, and functional follow-up.", "Depends strongly on tissue, timing, and RNA quality."),
    s("Single-cell sequencing technologies", "Partition cells before library preparation.", "Measure cell-to-cell heterogeneity.", "Costs scale with cells, depth, and sample complexity."),
    s("Spatial sequencing technologies", "Preserve tissue location while measuring molecular signals.", "Useful for tumours, development, tissue niches, and aging.", "Costs include tissue preparation, imaging, and specialised analysis."),
    s("Metagenomics", "Metagenomics sequences mixed microbial communities directly from a sample.", "It can identify organisms and functional genes without culturing them.", "Common applications include gut microbiome, infection, environment, and antimicrobial resistance."),
    s("Amplicon versus shotgun metagenomics", "16S or marker-gene amplicon sequencing is cheaper and taxonomic-focused.", "Shotgun metagenomics sequences all DNA in the sample.", "Shotgun data can support species-level, strain-level, and functional analysis, but costs more."),
    s("Sequencing cost drivers", "Major drivers include sample number, depth, read length, platform, and analysis.", "Exact prices change quickly and vary by facility.", "Use current local quotes for real project planning."),
    s("Choosing depth", "Higher depth improves sensitivity up to a point.", "Exomes and panels often need deeper coverage than genomes.", "RNA-seq depth depends on the question and expected complexity."),
    s("Technology trade-offs", "Short reads: scalable and accurate for many routine tasks.", "Long reads: better for complex regions and structural questions.", "Single-cell, spatial, and metagenomic methods add context but increase complexity."),
    s("Practical 1: design a sequencing strategy", "Thirty minute laptop activity.", "Goal: choose an assay for a biological question.", "Work in pairs or small groups if helpful."),
    s("Practical 1 scenario A", "A child has a suspected rare Mendelian disorder.", "What would exome sequencing capture?", "When might genome sequencing be better?"),
    s("Practical 1 scenario B", "A tumour sample needs clinically relevant variants identified.", "Would you choose a panel, exome, genome, or RNA-seq?", "What trade-offs matter for turnaround and interpretation?"),
    s("Practical 1 scenario C", "Aging tissue shows inflammatory changes.", "Would bulk RNA-seq, single-cell RNA-seq, or spatial transcriptomics help most?", "What would each assay miss?"),
    s("Practical 1 scenario D", "A stool sample is collected to study microbiome differences in disease.", "Would you choose 16S amplicon sequencing or shotgun metagenomics?", "What would each method miss?"),
    s("Practical 1 cost checklist", "Estimate relative cost: low, medium, high, or very high.", "Include sequencing, sample prep, storage, and analysis.", "Record the main reason for your chosen assay."),
    s("Practical 1 debrief", "Which assay was easiest to justify?", "Where did cost or sample quality change the decision?", "What would you ask the sequencing facility before starting?"),
    s("Lecture 2: NGS workflow", "One hour teaching block.", "Focus: files, QC, alignment, calling, and reproducibility.", "This is the bridge to the rest of the module."),
    s("Workflow overview", "Sample to library.", "Library to sequencer.", "Sequencer to FASTQ.", "FASTQ to biological interpretation."),
    s("FASTQ files", "Store read sequences and base quality scores.", "Each read record has a simple four-line structure.", "FASTQ is the starting point for many workflows."),
    s("Read quality", "Quality scores estimate base-call confidence.", "Quality often varies across the read.", "Poor quality can affect alignment and variant calling."),
    s("Quality control", "QC checks whether data are usable before deeper analysis.", "Common checks include quality, adapters, duplication, GC bias, and read length.", "QC failures should trigger explanation or reprocessing."),
    s("Trimming and filtering", "Adapters and poor-quality bases may be removed.", "Filtering can improve downstream results.", "Over-filtering can remove real signal."),
    s("Alignment", "Reads are mapped to a reference genome or transcriptome.", "The output records likely genomic positions.", "Repetitive regions and paralogs can cause ambiguity."),
    s("SAM, BAM, and CRAM", "SAM is text alignment format.", "BAM and CRAM are compressed alignment formats.", "Indexes allow fast access to genomic regions."),
    s("CIGAR strings and flags", "CIGAR strings summarise how reads align.", "Flags record pairing, orientation, and alignment status.", "You do not need to memorise every code to understand the concept."),
    s("Coverage", "Coverage describes how much evidence supports a region.", "Depth affects confidence in variant calls.", "Uneven coverage can create false negatives."),
    s("Variant calling", "Callers compare aligned reads with the reference.", "Evidence includes depth, base quality, mapping quality, and allele balance.", "The output is a candidate set, not final truth."),
    s("VCF files", "VCF stores variant positions, alleles, quality, filters, and genotypes.", "Annotations can be added later.", "VCF is the bridge from calling to interpretation."),
    s("RNA-seq workflow differences", "Reads may span exon-exon junctions.", "Quantification may target genes or transcripts.", "Expression analysis needs experimental design and normalisation."),
    s("Long-read workflow differences", "Long reads can support assembly, phasing, isoforms, and structural variants.", "Error models and tools can differ from short-read workflows.", "Visualization is especially useful for complex calls."),
    s("Metagenomics workflow differences", "Reads may come from many organisms rather than one reference genome.", "Analysis may include host read removal, taxonomic classification, assembly, and functional profiling.", "Contamination and database bias are major interpretation issues."),
    s("Reproducible pipelines", "Workflows need documented tools, versions, and parameters.", "Nextflow supports portable and reproducible pipelines.", "This prepares for the later Nextflow lectures."),
    s("Data governance", "Genomic data are identifiable and sensitive.", "Storage, sharing, and consent need planning.", "Clinical workflows require stronger audit trails."),
    s("Future of personalised healthcare", "More routine genome sequencing.", "Better integration of genomics, transcriptomics, imaging, and records.", "Greater need for careful interpretation and equitable access."),
    s("Practical 2: from files to interpretation", "Thirty minute laptop activity.", "Suggested tools: IGV, example FASTQ/VCF snippets, or prepared screenshots.", "Goal: understand what each file contributes."),
    s("Practical 2 task A", "Inspect a simple FASTQ record.", "Identify the read sequence and quality line.", "Ask what QC would check."),
    s("Practical 2 task B", "Inspect a simple VCF line.", "Find chromosome, position, reference allele, alternate allele, and genotype.", "Ask what evidence would support the call."),
    s("Practical 2 task C", "Open or discuss an IGV-style read pileup.", "Look for coverage, mismatches, and strand balance.", "Decide whether the visual evidence supports the variant."),
    s("Practical 2 task D", "Draw the workflow from sample to interpretation.", "Label FASTQ, BAM/CRAM, VCF, and report stages.", "Add one QC checkpoint at each major step."),
    s("Practical 2 debrief", "Which file type felt most intuitive?", "Where could errors enter the workflow?", "Which later module topic now has more context?"),
    s("Day 4 recap", "Technology choice determines what biology can be seen.", "Costs depend on depth, platform, samples, and analysis.", "NGS workflows turn raw reads into evidence for interpretation."),
]


DECKS = {
    "day1_overview_of_genomics_i": day1,
    "day2_overview_of_genomics_ii": day2,
    "day3_overview_of_genomics_iii": day3,
    "day4_overview_of_ngs_and_ngs_workflow": day4,
}


def main() -> None:
    for filename, slides in DECKS.items():
        path = build_deck(filename, slides)
        print(f"wrote {path} ({len(slides)} slides)")


if __name__ == "__main__":
    main()
