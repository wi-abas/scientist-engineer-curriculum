L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d8-28', 'Advanced', r'''
<p>A genetic study finds that a single-letter variant, sitting in no gene at all, raises the risk of a disease. A study of the same people's RNA finds that the same variant lowers the expression of a gene 50,000 letters away. A protein study shows that gene's protein is also lower in carriers, and a metabolite study finds a lipid that the protein normally breaks down is higher. Separately, each is a correlation. Lined up, they form a causal story: variant, to switched-off enhancer, to less RNA, to less enzyme, to lipid build-up, to disease. Each layer of measurement (the "omes": genome, epigenome, transcriptome, proteome, metabolome, microbiome) sees one link of the chain. <b>Multi-omics integration</b> is the set of methods for combining them. This lesson works through the practical strategies with small numbers, shows why naive combination fails, and ends with how genetics turns integration into causal inference.</p>

<h2>Core ideas</h2>

<h3>1. Why integrate, and what kind of data you have</h3>
<p>Each layer has blind spots. RNA misses protein modifications and degradation; proteomics misses low-abundance proteins; methylation shows regulatory potential but not its use. Combining layers finds programmes that span them, explains mechanisms, improves prediction (disease subtypes, drug response) and lets one layer compensate for noise in another.</p>
<p>The data come in two shapes. In <b>vertical</b> (matched) integration, several layers are measured on the same samples or even the same cells: tumours profiled for mutations, RNA and methylation (as in The Cancer Genome Atlas), or single-cell "multiome" assays measuring RNA and chromatin accessibility in each nucleus, or CITE-seq measuring RNA and surface proteins. In <b>horizontal</b> or <b>diagonal</b> integration, different samples or cells were measured for different layers, and they must be aligned through shared features or biology. In practice, some samples are missing some layers, and methods must cope.</p>

<h3>2. Early integration and the dominance problem</h3>
<p>The simplest strategy is <b>early integration</b>: concatenate all features into one long table and analyse it as usual. Try it with 20,000 RNA features and 200 protein features, each standardised to variance 1. The total variance is 20,200, of which proteins contribute 200, about 1%. PCA, clustering and distance calculations are driven by total variance, so the protein layer is effectively ignored, however informative it is.</p>
<p>The fix is to weight <b>blocks</b>, not features. Dividing every feature in a block by the square root of the block's number of features gives each block a total variance of 1: RNA features scaled by $1/\sqrt{20{,}000}$, protein features by $1/\sqrt{200}$. Alternatively, reduce each layer separately to, say, 20 principal components, scale them comparably, and then concatenate. Even weighted, early integration struggles with layers whose noise models differ (counts, proportions, intensities) and with the curse of dimensionality: far more features than samples.</p>

<h3>3. Intermediate integration: shared latent factors</h3>
<p>A more natural idea: assume a small number of hidden <b>factors</b> (biological programmes such as "inflammation" or "proliferation") drive variation, and each layer reflects them through its own loadings. For sample $i$, layer $m$:</p>
$$\mathbf x_i^{(m)}\approx W^{(m)}\mathbf z_i,$$
<p>where $\mathbf z_i$ holds the sample's factor values, shared across layers, and $W^{(m)}$ says how strongly each feature of layer $m$ responds to each factor. A tiny example: one factor $z$, an inflammation score. Gene expression of an inflammatory gene responds with loading 2, its protein with loading 1.5, and a methylation site near it with loading $-0.5$ (methylation falls as the gene opens). A sample with $z=1$ is expected to show RNA $+2$, protein $+1.5$, methylation $-0.5$ (in standardised units). Fitting such a model finds the factors that best explain all layers at once.</p>
<p><b>MOFA+</b> is a widely used version. It is a factor analysis with priors that switch a factor off in layers where it has no effect, so the output says, for each factor, how much variance it explains in each layer. A factor active in RNA and methylation but not protein points to an epigenetically regulated transcriptional programme, or to a technical factor shared by the two assays. Related approaches: <b>canonical correlation analysis</b> (find the combination of features in each layer that are most correlated with each other), iCluster and joint non-negative matrix factorisation, and for single cells, Seurat's weighted nearest neighbours (which learns for each cell how much to trust each modality) and multimodal variational autoencoders (totalVI for RNA plus protein, MultiVI for RNA plus chromatin).</p>

<h3>4. Late integration</h3>
<p><b>Late integration</b> models each layer separately and combines the results. For prediction, train one classifier per layer and average their predicted probabilities, or stack them under a meta-model. If an RNA model gives 0.7 probability of response, a methylation model 0.6 and a protein model 0.9, the average is 0.73. For clustering, <b>similarity network fusion</b> builds a patient-similarity network from each layer and iteratively merges them, keeping similarities supported by several layers. Late integration handles missing layers gracefully (just average what exists) and respects each layer's own noise model, but it can miss interactions that only appear when layers are viewed together.</p>

<h3>5. Practical difficulties</h3>
<ul><li><b>Normalisation per layer.</b> RNA counts, methylation proportions (between 0 and 1) and protein intensities each need their own transformation before any combination.</li>
<li><b>Stacked batch effects.</b> Each layer may have been measured in different batches, and those effects combine.</li>
<li><b>More features than samples.</b> With 100 patients and 50,000 features, almost anything can be fitted; regularisation and validation on independent samples are essential.</li>
<li><b>Linking features across layers.</b> Which chromatin peak regulates which gene, which protein corresponds to which transcript isoform, which enzyme produces which metabolite: each mapping is itself uncertain.</li>
<li><b>Interpretation.</b> A factor is just a pattern until its loadings are examined and tested for enrichment of known pathways.</li></ul>

<h3>6. Genetics as a causal anchor</h3>
<p>Correlations between layers cannot by themselves say which way causation runs. Genetic variants offer a way out. Alleles are assigned at conception, randomly with respect to most later influences (a kind of natural randomised experiment), and the arrow can only point away from DNA. So a variant associated with a molecular trait is evidence that the trait is influenced by the variant.</p>
<p><b>QTL mapping</b> (quantitative trait locus) regresses a molecular trait on genotype, coded as 0, 1 or 2 copies of the alternative allele. With six people of genotypes 0, 0, 1, 1, 2, 2 and expression 5, 6, 7, 7, 9, 8, the fitted slope is 1.5 units per allele: an <b>eQTL</b> (expression QTL). The same is done for proteins (pQTL), methylation (mQTL) and metabolites.</p>
<p><b>Colocalisation</b> asks whether a disease association signal from a genome-wide association study (GWAS) and an eQTL signal in the same region are driven by the <em>same</em> causal variant, or by two different variants that happen to be near each other (nearby variants are often inherited together, so their signals overlap). Methods such as coloc compare the patterns of association across all variants in the region and give a probability of a shared variant. Shared signals suggest the disease effect acts through that gene's expression.</p>
<p><b>Mendelian randomisation</b> (MR) goes one step further and estimates the causal effect of the molecular trait on disease. If a variant raises a protein's level by 0.5 standard deviations and raises disease log-odds by 0.1, and it affects disease only through that protein, the implied effect is $0.1/0.5=0.2$ log-odds per standard deviation of protein: the <b>Wald ratio</b>. The "only through" assumption (no <b>pleiotropy</b>, other paths from variant to disease) is the weak point, so MR uses many independent variants and methods robust to some violations.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: block weighting</b>
<p>A study combines 5,000 methylation sites, 15,000 genes and 50 metabolites, all standardised. Unweighted shares of total variance: 25%, 75% and 0.25%. After scaling each block by $1/\sqrt{\text{block size}}$, each block contributes a total variance of 1, so each has a third of the influence. Whether equal weight is right is itself a choice; it should be stated and its effect checked.</p></div>
<div class="ex"><b>Example 2: reading a MOFA result</b>
<p>Factor 1 explains 20% of RNA variance and 15% of protein variance and correlates with tumour grade; its top loadings are cell-cycle genes. Factor 2 explains 10% of methylation variance and nothing elsewhere, and correlates with processing date. Factor 1 is a proliferation programme seen in two layers; factor 2 is probably a batch effect in the methylation assay.</p></div>
<div class="ex"><b>Example 3: from eQTL to mechanism</b>
<p>A GWAS signal for a lipid disorder colocalises (probability 0.92) with an eQTL for gene G in liver, where the risk allele lowers G's expression. MR with several independent eQTL variants estimates that lower G expression raises disease risk. G becomes a candidate drug target, and the direction (raise G) is suggested by the genetics.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Concatenating without block weighting.</b> The largest layer silently dominates.</li>
<li><b>Using one normalisation for all layers.</b> Each data type has its own noise model.</li>
<li><b>Interpreting factors without checking covariates.</b> Batch and sample quality often appear as factors.</li>
<li><b>Treating a nearby eQTL as proof.</b> Check colocalisation; neighbouring signals can come from different variants.</li>
<li><b>Ignoring pleiotropy in Mendelian randomisation.</b></li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does the largest block dominate early integration, and how does block scaling fix it?</li>
<li>What does a factor model assume about how layers relate?</li>
<li>What are the advantages and costs of late integration?</li>
<li>Why can genetic variants support causal conclusions that correlations cannot?</li>
<li>What does the Wald ratio estimate, and what assumption does it need?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why can concatenating 20,000 RNA features and 200 protein features fail?</p><details><summary>Show solution</summary><p>RNA dominates variance and distances (about 99% of total variance after standardising), so the protein information is swamped unless blocks are weighted or reduced separately.</p></details></div>
<div class="prob"><p>A MOFA factor is active only in methylation and RNA. What could it represent?</p><details><summary>Show solution</summary><p>An epigenetically regulated transcriptional programme, or a technical factor shared by the two assays; check loadings and covariates.</p></details></div>
<div class="prob"><p>What does colocalisation of a GWAS hit and an eQTL suggest?</p><details><summary>Show solution</summary><p>The same causal variant probably affects both, suggesting the disease association acts through that gene's expression.</p></details></div>
<div class="prob"><p>Genotypes 0, 1, 2 have mean expression 4, 5, 6. What is the eQTL effect per allele?</p><details><summary>Show solution</summary><p>1 unit per copy of the alternative allele (an additive effect).</p></details></div>
<div class="prob"><p>A variant raises LDL cholesterol by 0.2 mmol/L and the log-odds of heart disease by 0.05. Assuming no pleiotropy, estimate the causal effect of LDL.</p><details><summary>Show solution</summary><p>Wald ratio $0.05/0.2=0.25$ log-odds per mmol/L.</p></details></div>
<div class="prob"><p>Three per-layer classifiers give response probabilities 0.2, 0.4 and 0.9. What does simple late integration predict, and what is a weakness here?</p><details><summary>Show solution</summary><p>Average 0.5. The layers disagree strongly, and averaging hides that; a stacked model trained on validation data could learn which layer to trust.</p></details></div>
<div class="prob"><p>With 80 patients and 40,000 features across layers, a model separates responders perfectly in training. What should you do before believing it?</p><details><summary>Show solution</summary><p>Estimate performance with proper cross-validation (with all feature selection inside the folds) and validate on an independent cohort; perfect training separation is expected by chance with this many features.</p></details></div>
<div class="prob"><p>Why must the direction of causation run from genotype to molecular trait, and not the reverse?</p><details><summary>Show solution</summary><p>Germline genotype is fixed at conception and is not changed by expression or disease, so an association between a variant and a trait reflects the variant's influence (or confounding by ancestry, which studies adjust for).</p></details></div>
</div>
''', ['d8-8', 'd7-4'])
