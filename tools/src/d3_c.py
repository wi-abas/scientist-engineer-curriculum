L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

add('d3-24', 'Advanced', r'''
<p>Medicinal chemistry designs and optimises molecules that become drugs: potent at their target, selective, able to reach it in the body, safe, and manufacturable. It sits where organic chemistry, biology, pharmacology and computation meet.</p>
<h2>Core ideas</h2>
<h3>The drug discovery pipeline</h3>
<p>Target identification and validation → hit finding (high-throughput screening of ~10⁶ compounds, fragment screening, DNA-encoded libraries, virtual screening) → hit-to-lead → lead optimisation → preclinical candidate → clinical trials (phases I–III) → approval. Typically 10–15 years and over a billion US dollars per approved drug, with ~90% of clinical candidates failing.</p>
<h3>Binding</h3>
<p>Drugs bind targets through hydrogen bonds, ionic interactions, hydrophobic contacts, π-stacking and shape complementarity. Potency is measured as IC₅₀, $K_i$ or $K_d$ (lower is better; good drugs are often nM). $\Delta G=RT\ln K_d$: every ~1.4 kcal/mol (5.7 kJ/mol) of extra binding energy is a 10× potency gain. <b>Ligand efficiency</b> (binding energy per heavy atom) keeps molecules from bloating.</p>
<h3>Structure–activity relationships (SAR)</h3>
<p>Systematically change parts of a molecule and measure effects: which groups are essential (the <b>pharmacophore</b>), which tolerate change. Tools: bioisosteres (swap groups with similar shape/electronics but better properties: e.g. a tetrazole for a carboxylic acid), conformational restriction, adding or removing hydrogen-bond donors. Structure-based design uses X-ray or cryo-EM structures of the target with the ligand bound.</p>
<h3>Drug-likeness and ADMET</h3>
<p>A potent molecule is useless if it can't reach its target. <b>ADMET</b>: Absorption, Distribution, Metabolism, Excretion, Toxicity. Lipinski's rule of five for oral drugs (guidelines, not laws): MW ≤ 500, logP ≤ 5, ≤ 5 H-bond donors, ≤ 10 acceptors. Lipophilicity (logP/logD) trades off permeability against solubility, metabolism and off-target toxicity. Liver enzymes (cytochrome P450s) oxidise drugs; blocking metabolic soft spots (e.g. adding fluorine) extends half-life. Safety screens include hERG channel binding (heart rhythm risk).</p>
<h3>Modalities beyond small molecules</h3>
<p>Antibodies and antibody–drug conjugates, peptides (e.g. GLP-1 agonists), PROTACs and molecular glues (recruit the cell's own protein-disposal machinery to degrade a target), covalent inhibitors, oligonucleotides (siRNA, antisense), mRNA, gene and cell therapies.</p>
<h3>Computation and AI</h3>
<p>Docking, free-energy perturbation, QSAR models, ML property predictors, generative models proposing new structures, and protein structure prediction (AlphaFold) for targets without crystal structures.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A compound has MW 620, logP 6.2, 2 donors, 8 acceptors. How many rule-of-five violations?</p><details><summary>Show solution</summary><p>Two (MW and logP). Oral bioavailability may be challenging.</p></details></div>
<div class="prob"><p>Optimisation improved $K_d$ from 1 µM to 10 nM. How much binding free energy was gained at 298 K?</p><details><summary>Show solution</summary><p>$RT\ln100=2.48\times4.61=11.4$ kJ/mol (≈2.7 kcal/mol).</p></details></div>
<div class="prob"><p>A lead is potent but cleared in minutes by liver metabolism at a benzylic CH₂. Suggest a fix.</p><details><summary>Show solution</summary><p>Block the soft spot: replace H with F, add a methyl to make it quaternary, or incorporate it into a ring; also consider lowering overall lipophilicity.</p></details></div>
</div>
''', ['d3-15', 'd3-23', 'd3-16'])

