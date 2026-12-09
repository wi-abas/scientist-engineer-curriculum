L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

def P(*items):
    out = '<h2>Practice</h2><div class="probs">'
    for q, a in items:
        out += f'<div class="prob"><p>{q}</p><details><summary>Show solution</summary><p>{a}</p></details></div>'
    return out + '</div>'

add('d10-11', 'Advanced', r'''
<p>Protein engineering creates proteins with new or improved properties: enzymes that work at high temperature, antibodies that bind a chosen target, biosensors, and entirely new proteins that don't exist in nature. It combines structural biology, evolution and, increasingly, deep learning.</p>
<h2>Core ideas</h2>
<h3>Directed evolution</h3>
<p>Mimic natural selection in the lab: (1) create a library of variants (error-prone PCR, DNA shuffling, site-saturation mutagenesis at chosen positions); (2) screen or select for the desired property; (3) use the best variants as parents for the next round. Selection (survival linked to function) handles far larger libraries than screening (measure each variant). Display technologies link genotype to phenotype: phage display, yeast and mRNA display, with FACS sorting. Nobel Prize 2018 (Arnold, Smith, Winter).</p>
<h3>Rational and semi-rational design</h3>
<p>Use structure and mechanism to choose mutations: stabilise with disulfides or proline substitutions, redesign active-site residues, graft loops, fuse domains. <b>Consensus design</b> (take the most common amino acid at each position across homologs) often raises thermostability. Computational tools: Rosetta, FoldX for stability predictions.</p>
<h3>Machine learning and generative design</h3>
<p>Protein language models score variants zero-shot; supervised models trained on deep mutational scanning data guide "ML-assisted directed evolution", cutting the number of experiments. Generative design: RFdiffusion creates new backbones for a desired function (binders, scaffolds for active sites), and ProteinMPNN designs sequences that fold into them; successes include de novo binders validated experimentally. Nobel Prize 2024 (Baker, Hassabis, Jumper).</p>
<h3>Applications</h3>
<p>Industrial enzymes (detergents, biofuels, food), green chemistry catalysts for drug synthesis, therapeutic antibodies and engineered enzymes, improved CRISPR and base editors, biosensors (fluorescent indicators like GCaMP), vaccine antigens (stabilised prefusion spike proteins used in COVID-19 vaccines), plastic-degrading enzymes.</p>
<h3>Practical loop</h3>
<p>Design → synthesise genes → express (usually in <i>E. coli</i> or yeast) → purify → assay function and stability → sequence the winners → feed data back into models.</p>
''' + P(('Why does selection allow larger libraries than screening?', 'Selection couples function to survival or capture, so billions of variants are filtered in parallel; screening measures variants one at a time.'),
('What is consensus design and why does it often stabilise proteins?', 'Choosing the most frequent residue at each aligned position across homologs; frequent residues are usually favourable, so the consensus is near a stability optimum.'),
('How might a protein language model pick mutations without any experimental data?', 'Score mutant sequences by likelihood relative to wild type; higher-likelihood substitutions are more compatible with evolutionary constraints.')), ['d4-17', 'd8-17', 'd4-24'])

add('d10-12', 'Advanced', r'''
<p>Metabolic engineering rewires the metabolism of cells (bacteria, yeast, algae, plants, mammalian cells) to produce useful chemicals: medicines, fuels, materials, food ingredients. It's how insulin, artemisinin precursors and many industrial chemicals are made.</p>
<h2>Core ideas</h2>
<h3>The design cycle</h3>
<p>Choose a product and host → design a pathway (often assembled from enzymes across species) → build it with DNA assembly → test production (titre, rate, yield) → learn and iterate. Yield is often expressed as grams of product per gram of substrate, against a theoretical maximum from stoichiometry.</p>
<h3>Computational tools</h3>
<ul><li><b>Genome-scale metabolic models</b> and <b>flux balance analysis</b>: predict growth and production for gene knockouts or overexpression; strain-design algorithms (OptKnock) find interventions that couple product formation to growth.</li>
<li><b>13C metabolic flux analysis:</b> feed labelled substrate and measure label patterns to infer actual fluxes.</li>
<li>Retrobiosynthesis tools propose enzyme routes to a target molecule.</li></ul>
<h3>Engineering strategies</h3>
<ul><li>Increase flux into the pathway (overexpress limiting enzymes, improve precursor supply, balance cofactors NADH/NADPH and ATP).</li>
<li>Delete competing pathways and feedback inhibition.</li>
<li>Balance expression to avoid accumulating toxic intermediates and wasting resources (promoter and ribosome binding site libraries, dynamic control with biosensors).</li>
<li>Improve enzymes by protein engineering; use compartments and scaffolds.</li>
<li>Tolerance engineering: products like ethanol and terpenes are toxic to the host.</li></ul>
<h3>Scale-up</h3>
<p>Bioreactors (stirred tank, fed-batch, continuous): control oxygen transfer, mixing, pH, temperature and feeding; genetic stability over many generations; downstream processing (separation, purification) often dominates cost. Economics drives everything: feedstock cost, titre–rate–yield, and competing petrochemical routes.</p>
<h3>Examples</h3>
<p>Insulin and other biologics in <i>E. coli</i> and CHO cells, semi-synthetic artemisinin in yeast, 1,3-propanediol, farnesene, heme protein for plant-based meat, cultured dairy proteins, engineered plants with improved nutrition.</p>
''' + P(('Why balance expression levels rather than maximising every enzyme?', 'Overexpression wastes resources and can accumulate toxic intermediates; the pathway runs best when steps are matched.'),
('What does flux balance analysis need, and what does it not need?', 'It needs the stoichiometric network, flux bounds and an objective; it doesn\'t need kinetic parameters.'),
('Why is downstream processing often the biggest cost?', 'Products are dilute in complex broth; separation and purification at scale are energy- and equipment-intensive.')), ['d4-35', 'd4-5', 'd10-11'])

