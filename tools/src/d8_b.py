import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d8-15', 'Core', r'''
<p>Variant calling identifies where a sequenced genome differs from the reference; interpretation decides which differences matter. This pipeline underlies clinical genome sequencing, cancer genomics and population studies.</p>
<h2>Core ideas</h2>
<h3>The germline pipeline</h3>
<ol><li>Align reads to the reference (BWA-MEM, minimap2) → sorted BAM.</li>
<li>Mark PCR duplicates; optionally recalibrate base qualities.</li>
<li>Call variants: GATK HaplotypeCaller, DeepVariant (a CNN that reads pileup images; very accurate), FreeBayes. Local reassembly around candidate sites improves indels.</li>
<li>Joint genotyping across samples (gVCF workflow).</li>
<li>Filter (VQSR or hard filters: quality, depth, strand bias, mapping quality).</li>
<li>Annotate (VEP, SnpEff, ANNOVAR) with gene consequences, population frequencies, conservation and pathogenicity predictions.</li></ol>
<h3>Genotype likelihoods</h3>
<p>At each site, compute the probability of the reads given each possible genotype (0/0, 0/1, 1/1), using base qualities, and combine with a prior: Bayes' rule. A heterozygous site at 30× depth should show ~50% alternate reads; strong deviation suggests artefacts, mosaicism, or copy-number changes.</p>
<h3>VCF essentials</h3>
<p>Columns: CHROM, POS, ID, REF, ALT, QUAL, FILTER, INFO, FORMAT, then per-sample fields like GT (genotype), AD (allele depths), DP (depth), GQ (genotype quality). Normalise variants (left-align indels, split multi-allelic sites) before comparing call sets.</p>
<h3>Somatic (cancer) calling</h3>
<p>Compare tumour with matched normal (Mutect2, Strelka2) to find mutations present only in the tumour, often at low allele fractions because of normal contamination and subclones. Also copy-number alterations, structural variants and fusions; tumour mutational burden and signatures.</p>
<h3>Structural variants</h3>
<p>Deletions, duplications, inversions, translocations: detected from read depth, split reads and discordant pairs, far better with long reads.</p>
<h3>Interpretation</h3>
<p>Prioritise: rare in gnomAD, predicted damaging (loss of function, deleterious missense by REVEL, AlphaMissense, CADD), in genes matching the phenotype (HPO terms), segregating in the family or de novo. Classify with ACMG/AMP criteria; check ClinVar. Most variants in any genome are benign; the challenge is finding the one that matters.</p>
''' + C('''
bwa mem -t 16 -R '@RG\tID:S1\tSM:S1' ref.fa S1_R1.fq.gz S1_R2.fq.gz | samtools sort -o S1.bam
samtools index S1.bam
gatk HaplotypeCaller -R ref.fa -I S1.bam -O S1.g.vcf.gz -ERC GVCF
''') + r'''
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>At a site, 28 reads show the reference and 2 the alternate allele. Heterozygous germline variant?</p><details><summary>Show solution</summary><p>Unlikely (expected ~50%); probably a sequencing error, or a low-level mosaic or somatic variant.</p></details></div>
<div class="prob"><p>A tumour is 40% pure. Expected allele fraction of a clonal heterozygous somatic mutation (diploid region)?</p><details><summary>Show solution</summary><p>$0.4\times0.5=20\%$.</p></details></div>
<div class="prob"><p>Why left-align and normalise indels before comparing two VCFs?</p><details><summary>Show solution</summary><p>The same indel in a repeat can be written at different positions; normalisation gives one canonical representation.</p></details></div>
</div>
''', ['d8-4', 'd4-14', 'd1-24'])

add('d8-16', 'Advanced', r'''
<p>Proteomics measures proteins, the molecules that actually do most cellular work, at scale. Because mRNA levels predict protein levels only moderately, and because proteins are modified, cleaved and localised, measuring them directly adds essential information.</p>
<h2>Core ideas</h2>
<h3>Bottom-up mass spectrometry</h3>
<ol><li>Extract proteins, digest with trypsin (cuts after Lys and Arg) into peptides.</li>
<li>Separate peptides by liquid chromatography (LC), ionise by electrospray.</li>
<li>MS1 measures peptide masses; selected peptides are fragmented (MS2) giving b- and y-ion ladders that reveal sequence.</li>
<li>Search spectra against a protein database (MaxQuant, FragPipe/MSFragger, DIA-NN), score matches, and control the false discovery rate with a <b>target–decoy</b> strategy (search reversed sequences; their hits estimate false positives).</li>
<li>Infer proteins from peptides (the protein inference problem: shared peptides).</li></ol>
<h3>Acquisition modes</h3>
<p><b>DDA</b> (data-dependent: picks the top-N intense peptides per cycle; stochastic missing values) vs <b>DIA</b> (data-independent: fragments everything in windows; more reproducible, now standard for quantification). Targeted (SRM/PRM) for precise measurement of chosen peptides, e.g. clinical assays.</p>
<h3>Quantification</h3>
<p>Label-free (intensity-based; MaxLFQ), isotopic labelling (SILAC in cell culture), isobaric tags (TMT: multiplex up to ~18 samples, ratio compression caveats). Statistical analysis must handle missing values (often missing not at random: low abundance) and normalisation, with tools like limma or MSstats.</p>
<h3>Post-translational modifications and more</h3>
<p>Enrich phosphopeptides (phosphoproteomics maps signalling), ubiquitin remnants, glycopeptides, acetylation. Interaction proteomics (affinity purification-MS, proximity labelling with BioID/TurboID), thermal proteome profiling (drug targets), crosslinking MS (structure), spatial proteomics.</p>
<h3>Other technologies</h3>
<p>Affinity-based panels measure thousands of plasma proteins (Olink, SomaScan); single-cell proteomics by MS is emerging; protein sequencing by nanopores is in development. Antibody-based imaging (imaging mass cytometry, CODEX) maps tens of proteins in tissue.</p>
<h3>Challenges</h3>
<p>Huge dynamic range (plasma proteins span ~10 orders of magnitude, with albumin dominating), no amplification like PCR, and incomplete coverage.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Where does trypsin cut the peptide AGKLLRPESK?</p><details><summary>Show solution</summary><p>After K and R, except before P: AGK | LLRPESK (the R–P bond isn't cleaved).</p></details></div>
<div class="prob"><p>Why use a decoy database?</p><details><summary>Show solution</summary><p>Matches to decoys estimate how many target matches are false, giving an FDR threshold for identifications.</p></details></div>
<div class="prob"><p>Why are missing values in label-free proteomics not missing at random?</p><details><summary>Show solution</summary><p>Low-abundance peptides more often fall below detection, so missingness correlates with abundance.</p></details></div>
</div>
''', ['d4-17', 'd3-17'])

add('d8-17', 'Advanced', r'''
<p>Predicting a protein's 3D structure from its amino-acid sequence was a 50-year grand challenge, largely solved for single chains by AlphaFold2 in 2020. Structure prediction now underpins how biologists study proteins, interpret mutations and design drugs and new proteins.</p>
<h2>Core ideas</h2>
<h3>Why it's possible</h3>
<p>Sequence determines structure (Anfinsen), and evolution leaves clues: residues in contact in the 3D structure tend to <b>co-evolve</b> (if one mutates, its partner compensates). A multiple sequence alignment (MSA) of homologs contains these correlated mutations. Earlier methods extracted contacts statistically (direct coupling analysis); deep learning learned to read them far better.</p>
<h3>AlphaFold2 in outline</h3>
<ul><li><b>Inputs:</b> the sequence, an MSA of homologs (from large sequence databases), and optional templates.</li>
<li><b>Evoformer:</b> a transformer that jointly refines an MSA representation and a pair representation (relationships between every residue pair), with triangle updates enforcing geometric consistency.</li>
<li><b>Structure module:</b> builds 3D coordinates as rotations and translations of each residue frame, using invariant point attention.</li>
<li><b>Recycling</b> and an end-to-end loss on atomic positions.</li>
<li><b>Confidence:</b> pLDDT per residue (above 90 very high; below 50 often disordered) and PAE (expected error between residue pairs, showing domain arrangement reliability).</li></ul>
<p>The AlphaFold Database has predicted structures for over 200 million proteins.</p>
<h3>Beyond single chains</h3>
<p>AlphaFold-Multimer and AlphaFold3 (2024) predict complexes with other proteins, DNA/RNA, ligands and ions, using a diffusion-based structure module. RoseTTAFold, OpenFold, Boltz and Chai are open alternatives. <b>Protein language models</b> (ESM-2, ESMFold) predict structure from a single sequence without MSAs, faster but often less accurate for proteins with few homologs.</p>
<h3>Limitations</h3>
<ul><li>Predicts a single static structure, not the ensemble of conformations or dynamics; can't reliably capture conformational changes or effects of single mutations on stability.</li>
<li>Disordered regions, novel folds without homologs, and antibody–antigen interfaces remain hard.</li>
<li>Ligand poses and binding affinities are less reliable than backbones.</li>
<li>High confidence isn't proof; validate key conclusions experimentally.</li></ul>
<h3>Uses</h3>
<p>Molecular replacement for crystallography, fitting cryo-EM maps, interpreting disease variants (AlphaMissense), finding binding sites, guiding mutagenesis, protein design (inverse folding and generative design), and proteome-wide structural biology.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A predicted structure has two confident domains but high PAE between them. Interpretation?</p><details><summary>Show solution</summary><p>Each domain's fold is reliable, but their relative orientation is not.</p></details></div>
<div class="prob"><p>Why does a deep MSA usually improve AlphaFold2 predictions?</p><details><summary>Show solution</summary><p>More diverse homologs give stronger co-evolution signals about which residues contact each other.</p></details></div>
<div class="prob"><p>Can AlphaFold2 tell you whether a point mutation destabilises a protein?</p><details><summary>Show solution</summary><p>Not reliably: predictions often barely change for single mutations. Use stability predictors and experiments.</p></details></div>
</div>
''', ['d4-36', 'd7-16', 'd8-4'])

add('d8-18', 'Advanced', r'''
<p>Proteins fold into structures and interact with other molecules to do their jobs. Computational and experimental approaches to folding and binding explain mechanisms, predict drug interactions and guide protein engineering.</p>
<h2>Core ideas</h2>
<h3>The folding landscape</h3>
<p>Folding is driven mainly by burying hydrophobic residues (hydrophobic effect), plus hydrogen bonds, electrostatics and van der Waals packing, opposed by the loss of chain entropy. The net stability ($\Delta G_{unfold}$) is small, typically 5–15 kcal/mol. Energy landscapes are funnel-shaped: many routes lead downhill to the native state; rugged landscapes cause kinetic traps and misfolding. Small proteins fold in microseconds to seconds.</p>
<h3>Measuring stability and folding</h3>
<p>Thermal and chemical denaturation (circular dichroism, fluorescence, differential scanning calorimetry), hydrogen–deuterium exchange, single-molecule force spectroscopy. Mutational effects on stability ($\Delta\Delta G$) are predicted by tools like FoldX, Rosetta and ML models; deep mutational scanning measures them experimentally for thousands of variants at once.</p>
<h3>Molecular interactions</h3>
<p>Binding affinity $K_d$ relates to free energy: $\Delta G=RT\ln K_d$ (≈ −12.3 kcal/mol for 1 nM at 25 °C). Interfaces involve shape complementarity, hot-spot residues contributing most of the energy, and water and entropy effects. Kinetics ($k_{on}$, $k_{off}$) matter too: residence time can predict drug efficacy better than affinity. Measured by surface plasmon resonance, isothermal titration calorimetry, biolayer interferometry, microscale thermophoresis.</p>
<h3>Computational methods</h3>
<ul><li><b>Docking:</b> sample poses of a ligand or protein partner and score them; fast, good at poses, poor at affinities.</li>
<li><b>Molecular dynamics:</b> simulate atomic motion with force fields (fs time steps; reaching µs–ms with enhanced sampling or specialised hardware) to study flexibility, allostery and binding pathways.</li>
<li><b>Free energy methods:</b> FEP and thermodynamic integration for relative binding affinities (~1 kcal/mol accuracy); MM/PBSA as a cheaper approximation.</li>
<li><b>Co-folding models</b> (AlphaFold3 and successors) predict complexes directly.</li></ul>
<h3>Misfolding and disease</h3>
<p>Aggregation into amyloid fibrils (Alzheimer's Aβ and tau, Parkinson's α-synuclein, transthyretin amyloidosis), prion propagation, loss of function from destabilising mutations (many cystic fibrosis mutations). Therapies: kinetic stabilisers (tafamidis for transthyretin), pharmacological chaperones, correctors (CFTR modulators).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A mutation has $\Delta\Delta G=+3$ kcal/mol destabilisation on a protein with $\Delta G_{unfold}=5$ kcal/mol. Fraction unfolded at 25 °C before and after?</p><details><summary>Show solution</summary><p>Before: $K=e^{-5/0.593}\approx2\times10^{-4}$ (0.02%). After: $e^{-2/0.593}\approx0.034$, about 3.3% unfolded, a 160-fold increase that can promote aggregation.</p></details></div>
<div class="prob"><p>Two drugs have equal $K_d$ but drug A has 10× slower $k_{off}$. Why might A work better?</p><details><summary>Show solution</summary><p>Longer residence time on the target keeps it inhibited even after plasma levels fall.</p></details></div>
<div class="prob"><p>Why is docking good at predicting poses but poor at ranking affinities?</p><details><summary>Show solution</summary><p>Scoring functions are crude and ignore much of entropy, solvation and protein flexibility.</p></details></div>
</div>
''', ['d8-17', 'd4-37'])

add('d8-19', 'Advanced', r'''
<p>Structural bioinformatics analyses, compares and models 3D structures of biomolecules computationally. It connects sequence to structure to function, at the scale of whole proteomes.</p>
<h2>Core ideas</h2>
<h3>Working with structure files</h3>
<p>PDB and mmCIF files list atoms with coordinates, plus metadata (method, resolution, chains, ligands). Tools: Biopython's PDB module, Gemmi, MDAnalysis, ProDy for analysis; PyMOL, ChimeraX, Mol* for visualisation. Check quality: resolution, R-free, B-factors, missing residues, alternative conformations, and whether a ligand is real or a crystallisation additive.</p>
<h3>Structure comparison</h3>
<p>Superpose structures to minimise <b>RMSD</b> (root-mean-square deviation of matched atoms; Kabsch algorithm via SVD). RMSD is dominated by outliers and depends on length; <b>TM-score</b> (0–1; &gt;0.5 means the same fold) is more robust. Structural alignment (TM-align, Dali) finds similarities invisible to sequence comparison. <b>Foldseek</b> encodes structures as sequences of a 3D-interaction alphabet, allowing BLAST-speed search over hundreds of millions of predicted structures.</p>
<h3>Classification</h3>
<p>CATH and SCOP organise domains hierarchically (class → architecture/fold → superfamily → family). Structure is more conserved than sequence: proteins with no detectable sequence similarity can share folds and distant ancestry.</p>
<h3>Analysing structures</h3>
<ul><li>Secondary structure assignment (DSSP), solvent accessibility, surface electrostatics (APBS).</li>
<li>Pocket detection (fpocket, P2Rank) for druggability.</li>
<li>Interface analysis (buried surface area, hot spots).</li>
<li>Mapping variants onto structures to judge whether they hit the core, active site or an interface.</li>
<li>Normal mode analysis and elastic network models for large-scale motions.</li></ul>
<h3>Machine learning on structures</h3>
<p>Geometric deep learning uses graphs of residues or atoms with equivariant networks (respecting rotations): predicting binding sites, function (DeepFRI), protein–protein interactions, and inverse folding (ProteinMPNN designs sequences for a given backbone).</p>
''' + C('''
from Bio.PDB import PDBParser, Superimposer
s1 = PDBParser(QUIET=True).get_structure("a", "a.pdb")
s2 = PDBParser(QUIET=True).get_structure("b", "b.pdb")
ca1 = [r["CA"] for r in s1[0]["A"] if "CA" in r]
ca2 = [r["CA"] for r in s2[0]["A"] if "CA" in r]
n = min(len(ca1), len(ca2))
sup = Superimposer(); sup.set_atoms(ca1[:n], ca2[:n])
print("CA RMSD:", round(sup.rms, 2))   # assumes residues correspond; align sequences first in practice
''') + r'''
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Two 300-residue proteins have 12% sequence identity but TM-score 0.75. Interpretation?</p><details><summary>Show solution</summary><p>Same fold, likely distant homologs; structure is conserved beyond detectable sequence similarity.</p></details></div>
<div class="prob"><p>A pathogenic missense variant maps to a buried hydrophobic core residue changed to Asp. Likely mechanism?</p><details><summary>Show solution</summary><p>Destabilisation: burying a charge in the hydrophobic core disrupts folding.</p></details></div>
<div class="prob"><p>Why can a high RMSD mislead when comparing a two-domain protein in different conformations?</p><details><summary>Show solution</summary><p>A hinge motion moves one whole domain, giving a large RMSD although each domain is unchanged; compare domains separately.</p></details></div>
</div>
''', ['d8-17', 'd1-22'])

add('d8-20', 'Core', r'''
<p>Phylogenetics reconstructs evolutionary relationships as trees from sequence data. It's used to trace pathogen outbreaks, date evolutionary events, infer gene function across species and understand the history of life.</p>
<h2>Core ideas</h2>
<h3>Trees</h3>
<p>Leaves are sequences or taxa; internal nodes are inferred ancestors; branch lengths represent change (substitutions per site) or time. <b>Rooted</b> trees show direction of time (root with an outgroup or a molecular clock); unrooted trees show only relationships. A <b>clade</b> is an ancestor plus all its descendants. Number of possible unrooted trees for $n$ taxa: $(2n-5)!!$, astronomically large (over $10^{20}$ for 20 taxa), so search is heuristic.</p>
<h3>From alignment to model</h3>
<p>Start from a good multiple sequence alignment (trimmed of unreliable columns). Substitution models describe how sequences change: Jukes–Cantor (all changes equal), K80 (transitions vs transversions), GTR (general), plus rate variation across sites (+Γ) and invariant sites. Choose with model selection (ModelFinder). Observed differences underestimate true distances because of multiple hits at one site; models correct for it. JC distance: $d=-\frac34\ln\left(1-\frac43p\right)$.</p>
<h3>Methods</h3>
<ul><li><b>Distance-based:</b> neighbour joining; fast, good for large quick trees.</li>
<li><b>Maximum parsimony:</b> fewest changes; can be misled by long branches.</li>
<li><b>Maximum likelihood:</b> the tree and parameters making the data most probable (IQ-TREE, RAxML-NG). The standard.</li>
<li><b>Bayesian:</b> posterior distribution over trees via MCMC (MrBayes, BEAST for time-calibrated trees).</li></ul>
<h3>Support and pitfalls</h3>
<p>Bootstrap values (resample alignment columns) or posterior probabilities measure confidence in clades. Pitfalls: long-branch attraction, poor alignment, recombination (different genome parts have different trees), horizontal gene transfer, incomplete lineage sorting (gene trees ≠ species trees), and paralogs mistaken for orthologs.</p>
<h3>Phylodynamics</h3>
<p>Combining trees with sampling dates estimates when outbreaks began, growth rates and geographic spread. Nextstrain tracked SARS-CoV-2 variants globally in near real time.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Two sequences differ at 30% of sites. JC-corrected distance?</p><details><summary>Show solution</summary><p>$-\frac34\ln(1-0.4)=0.383$ substitutions per site (more than the observed 0.30).</p></details></div>
<div class="prob"><p>A clade has 45% bootstrap support. How much should you trust it?</p><details><summary>Show solution</summary><p>Weakly: the data don't consistently support that grouping.</p></details></div>
<div class="prob"><p>How many unrooted trees for 6 taxa?</p><details><summary>Show solution</summary><p>$7!!=7\times5\times3\times1=105$.</p></details></div>
</div>
''', ['d8-4', 'd4-24'])
