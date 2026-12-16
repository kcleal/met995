# Image credits

All illustrations in `bioart/` are from **NIAID NIH BioArt Source** (https://bioart.niaid.nih.gov),
which are public domain / free to use with attribution ("NIAID BioArt").

| File | BioArt ID |
|---|---|
| dna_a.jpeg | 126 |
| dna_b.jpeg | 124 |
| chromatin.jpeg | 77 |
| cell_nucleus.jpeg | 72 |
| diploid_chromosome.jpeg | 118 |
| diploid_genes.jpeg | 119 |
| haploid_chromosome.jpeg | 194 |
| het_alleles.jpeg | 204 |
| xy_chromosomes.jpeg | 551 |
| barr_body.jpeg | 120 |
| rna_polymerase.jpeg | 729 |
| translation.jpeg | 523 |
| ribosome.jpeg | 449 |
| genes.jpeg | 714 |
| rare_gene.jpeg | 756 |
| gene_mutation.jpeg | 170 |
| ngs_sequencer.jpeg | 386 |
| rna_seq.jpeg | 764 |
| scrna_seq.jpeg | 767 |
| group_people.jpeg | 185 |
| doctor_patient.jpeg | 130 |
| laptop.jpeg | 734 |
| scientists_collab.jpeg | 486 |

Diagrams (gene structure, coordinates, variant scale, funnel, pipeline, LD) are inline SVG drawn for these decks.
Charts are drawn live with Chart.js from values in `assets/deck.js`.
Sequencing reads are streamed from the 1000 Genomes Project high-coverage CRAMs (public, AWS Open Data).
| sperm.jpeg | 242 |
| egg.jpeg | 213 |
| fertilisation.jpeg | 151 |
| blastocyst.jpeg | 209 |
| human_anatomy.jpeg | 852 |
| blood_smear.jpeg | 676 |
| neutrophil.jpeg | 383 |
| mitochondrion.jpeg | 101 |
| bacterium.jpeg | 179 |
| rod_cell.jpeg | 42 (a generic rod-shaped cell; used to stand for an archaeon) |
| golgi.jpeg | 627 |
| vesicle_budding.jpeg | 820 |
| lysosome.jpeg | 306 |
| virus_in_vesicle.jpeg | 647 |
| ftu_renal_corpuscle.jpeg | 562 (Human Reference Atlas illustration) |
| ftu_colon_crypt.jpeg | 564 (Human Reference Atlas illustration) |
| ftu_intestinal_villus.jpeg | 573 (Human Reference Atlas illustration) |
| ftu_liver_lobule.jpeg | 565 (Human Reference Atlas illustration) |

The four `ftu_*` images are functional-tissue-unit illustrations from the HuBMAP **Human Reference Atlas**, distributed through NIH BioArt Source (credit "Human Reference Atlas, via NIH BioArt"; check the item page for its licence before publishing outside teaching).

## Sequencing figures (`seq/`)

From Kez Cleal's ME3036 *PCR and sequencing* lecture (2023). The library-prep, cluster-amplification, sequencing-by-synthesis, paired-end and flow-cell figures (`library_prep`, `cluster_amplification`, `sbs_cycles`, `paired_end_alignment`, `flowcell_clusters`) follow Illumina's *An introduction to next-generation sequencing technology* (© Illumina); `nanopore_pore` is from Schneider & Dekker, *Nat Biotechnol* 30, 326–328 (2012). The genome-browser screenshots (`reads_in_browser`, `browser_*`, `discordant_deletion`) are the lecturer's own.

## 3D structures (`structures/`)

Rendered for this course with open-source PyMOL (`src/figures/structures.py`).

| File | Source |
|---|---|
| af_tp53.png, af_sox2.png, af_ctcf.png, af_brca1.png | AlphaFold Protein Structure Database (https://alphafold.ebi.ac.uk), models AF-P04637-F1, AF-P48431-F1, AF-P49711-F1, AF-P38398-F1. CC BY 4.0. Jumper et al. 2021; Varadi et al. 2024 |
| nucleosome_1kx5.png | PDB 1KX5, Davey et al. 2002 |
| pioneer_6t90.png | PDB 6T90, Michael et al. 2020 |
| pic_mediator_7enc.png | PDB 7ENC, Chen et al. 2021 |
| spliceosome_5xjc.png | PDB 5XJC, Zhang et al. 2017 |
| cohesin_6wg3.png | PDB 6WG3, Shi et al. 2020 (not on a slide yet) |
| ku_1jey.png | PDB 1JEY, Walker et al. 2001 |
| muts_2o8b.png | PDB 2O8B, Warren et al. 2007 |

PDB entries are in the public domain (CC0), from RCSB PDB (https://www.rcsb.org).

## Micrographs and photographs (`photo/`), added 2026-12-03

All from Wikimedia Commons; cropped and resized.

| File | Source (Commons file) | Author / credit | Licence |
|---|---|---|---|
| mitochondria_tem.jpg | Mitochondria, mammalian lung - TEM.jpg | Louisa Howard, Dartmouth EM Facility | Public domain |
| blood_sem.jpg | SEM blood cells.jpg | Bruce Wetzel and Harry Schaefer, National Cancer Institute | Public domain |
| karyotype.png | NHGRI human male karyotype.png | National Human Genome Research Institute | Public domain |
| ecoli_sem.jpg | EscherichiaColi NIAID.jpg | NIAID | Public domain |
| cells_fluorescent.jpg | FluorescentCells.jpg (bovine pulmonary artery endothelial cells; ImageJ sample image) | NIH / ImageJ | Public domain |
| blastocyst_photo.jpg | Blastocyst, day 5.JPG | Ekem; courtesy RWJMS IVF Program | Public domain |
| sarscov2_tem.jpg | Novel Coronavirus SARS-CoV-2.jpg | NIAID Rocky Mountain Laboratories | CC BY 2.0 |
| archaea_halobacterium.jpg | Rod and sphere forms of Halobacterium salinarum NRC-1 right.png (lower panel) | Helga Stan-Lotter and Sergiu Fendrihan, *Life* 2015 | CC BY 4.0 |

The two CC BY images are on "Domains of life and genomics" without a caption on the slide; this file is their attribution.

## More 3D structures (`structures/`), added 2026-12-03

Rendered with `src/figures/structures.py` (PyMOL). PDB entries are CC0.

| File | Source |
|---|---|
| dna_bform_grooves.png, dna_bform_sticks.png | Ideal 24 bp B-form DNA built by PyMOL (`fnab`); groove labels added with Pillow. `dna_bform_sticks.png` is not on a slide yet |
| chromatin_fibre_6hkt.png | PDB 6HKT, six-nucleosome array with linker histone H1 (Garcia-Saez et al. 2018, Mol Cell) |
| pol2_5flm.png | PDB 5FLM, transcribing mammalian RNA polymerase II (Bernecky et al. 2016, Nature) |
| ribosome_4ug0.png | PDB 4UG0, human 80S ribosome (Khatter et al. 2015, Nature) |

## Second batch replacing the remaining clip-art, added 2026-12-04

Photographs (`photo/`), all from Wikimedia Commons; cropped and resized.

| File | Source (Commons file) | Author / credit | Licence |
|---|---|---|---|
| oocyte_icsi.jpg | Oocyte with Zona pellucida (27771482282).jpg | ZEISS Microscopy | CC BY-SA 2.0 |
| zygote_pronuclei.jpg | Zygote1.jpg | Niña Sesina | CC BY-SA 4.0 |
| barr_body.jpg | Sd4hi-unten-crop.jpg | Steffen Dietzel | CC BY-SA 3.0 |
| sickle_blood_film.jpg | Sickle cells.jpg | Graham Beards | CC BY-SA 3.0 |
| novaseq_flowcell.jpg | Illumina NovaSeq 6000 flow cell.jpg | Ciro Santilli | CC BY-SA 4.0 |
| colon_histology.jpg | Colon, intermed. mag.jpg | CoRus13 | CC BY-SA 4.0 |
| vitruvian_man.jpg | Da Vinci Vitruve Luc Viatour.jpg | Leonardo da Vinci; photograph Luc Viatour | Public domain |

The CC BY-SA pictures carry their author and licence in the slide caption, except `colon_histology.jpg` (Day 1 "Zoom out", no caption); this file is its attribution.

Renders (`structures/`, PyMOL `fnab` ideal B-DNA, `src/figures/structures.py`): `dna_bform.png` (Day 1 "Zoom out"), `dna_bform_sticks.png` (Day 1 title), `dna_variant.png` (Day 2 title, one base pair highlighted).

Added 2026-12-09: `photo/visium_mouse_brain.png` (Day 3 "Spatial transcriptomics: what the data look like", Day 4 "Day 3 in pictures") is drawn by `src/figures/spatial_visium.py` from the 10x Genomics Visium demonstration dataset "Mouse Brain Section (Coronal)" (Space Ranger 1.1.0, V1_Adult_Mouse_Brain), which 10x Genomics releases under CC BY 4.0. The tissue image in its first panel is from the same dataset.

Added 2026-12-16 (Day 3, sequencer photographs, all from Wikimedia Commons, resized):

| File | Source (Commons file) | Author / credit | Licence |
|---|---|---|---|
| sequencer_novaseq.jpg | NovaSeq 6000.jpg | Magnus Manske | CC BY-SA 4.0 |
| sequencer_pacbio_sequel.jpg | SequelSequencer.jpg | Owlmonkey | CC BY-SA 4.0 |
| sequencer_minion.jpg | MinION portable sequencer.png | Mongan A.E. | CC BY 4.0 |
