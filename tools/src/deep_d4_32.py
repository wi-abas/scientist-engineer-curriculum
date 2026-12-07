L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-32', 'Advanced', r'''
<p>A patient is treated with a strong antibiotic for pneumonia. The pneumonia clears, and two weeks later she has severe diarrhoea caused by <i>Clostridioides difficile</i>, a bacterium she may have carried harmlessly for years. Further antibiotics help, then the infection returns, again and again. What finally cures most such patients, around 80–90% of them, is not a drug but a transfer of gut bacteria from a healthy donor. The antibiotic had not just killed the pneumonia; it had wiped out a community that was keeping <i>C. difficile</i> in check. That community is the <b>microbiome</b>: the trillions of microbes living in and on us, mostly in the large intestine. This lesson looks at what it is, what it does and how it is studied, and at the hardest question in the field: when a microbe is associated with a disease, did it cause it?</p>

<h2>Core ideas</h2>

<h3>1. How many microbes, and where</h3>
<p>A once-popular claim said bacteria outnumber human cells ten to one. A careful recount (Sender, Fuchs and Milo, 2016) shows how to estimate it. Almost all our bacteria live in the colon, which holds about 0.4 litres of contents at about $10^{11}$ bacteria per millilitre: roughly $0.4\times10^3\times10^{11}\approx4\times10^{13}$, refined to about $3.8\times10^{13}$. The body has about $3\times10^{13}$ human cells, most of them red blood cells. So the ratio is roughly 1:1, though bacteria weigh only about 0.2 kg in total, because they are tiny.</p>
<p>The gut community is dominated by two bacterial groups (phyla), the Bacillota (formerly Firmicutes) and the Bacteroidota, plus archaea, fungi and a large population of bacterial viruses (phages). Each person's composition is fairly distinctive and stable for years, shaped by birth mode, early feeding, diet, antibiotics, geography and, to a smaller degree, genetics. Skin, mouth, airways and vagina each host their own, different communities.</p>

<h3>2. What the gut microbiome does</h3>
<ul><li><b>Fermenting fibre.</b> Human enzymes cannot digest many plant fibres. Gut bacteria ferment them into <b>short-chain fatty acids</b>: butyrate (the main fuel of colon lining cells, with anti-inflammatory effects), acetate and propionate (which reach the blood and affect metabolism).</li>
<li><b>Making and transforming molecules:</b> vitamin K and several B vitamins; conversion of bile acids into forms that affect digestion, metabolism and the growth of other microbes.</li>
<li><b>Colonisation resistance.</b> Established microbes occupy space, consume nutrients and produce inhibitory molecules (including secondary bile acids that block <i>C. difficile</i> spores from germinating), so newcomers struggle to establish. This is the mechanism the antibiotic in the opening story destroyed.</li>
<li><b>Training the immune system.</b> Mice raised completely germ-free have underdeveloped gut immune tissue and altered immune responses.</li>
<li><b>Drug metabolism.</b> Gut bacteria inactivate the heart drug digoxin in some patients, and can reactivate a chemotherapy drug (irinotecan) in the gut, causing toxicity. They also influence responses to cancer immunotherapy.</li></ul>

<h3>3. How it is studied</h3>
<p><b>16S rRNA amplicon sequencing</b> identifies which bacteria are present, usually to genus level, cheaply. <b>Shotgun metagenomics</b> sequences all DNA, resolving species and strains and showing which genes are present (see the metagenomics lesson). Metatranscriptomics and metabolomics show what the community is actually doing. Culturing ("culturomics") has recovered many species once thought unculturable, and <b>gnotobiotic</b> animals (germ-free animals colonised with defined microbes) let researchers test what specific microbes do.</p>
<p>Two statistical points run through the field. The data are <b>compositional</b>: sequencing gives proportions that sum to 1, so if one taxon blooms, all others appear to fall even if their numbers did not change. And diversity is measured within a sample (<b>alpha diversity</b>, such as the number of species and how evenly they are spread) and between samples (<b>beta diversity</b>, how different two communities are).</p>

<h3>4. Association is not causation, and how to get further</h3>
<p>Altered microbiomes ("dysbiosis") are associated with inflammatory bowel disease, obesity, type 2 diabetes, colorectal cancer, allergies and even neurological conditions through the gut–brain axis. But consider a typical finding: patients with inflammatory bowel disease have less <i>Faecalibacterium</i>, a butyrate producer. At least three stories fit. The missing microbe could promote inflammation (cause). Inflammation could change the gut environment (more oxygen, more immune attack) so the microbe declines (<b>reverse causation</b>). Or medications and diet changes made because of the disease could deplete it (<b>confounding</b>). Observational data alone cannot tell these apart.</p>
<p>Stronger designs build the causal case step by step. <b>Timing:</b> do microbiome changes precede disease in long-term studies? <b>Transfer:</b> do germ-free mice colonised with patients' microbes develop features of the disease, and mice colonised with healthy donors' microbes not? <b>Mechanism:</b> can a specific molecule produced by a specific microbe reproduce the effect? <b>Intervention:</b> does changing the microbiome in randomised human trials change the outcome? For recurrent <i>C. difficile</i> infection, all these lines align, and <b>faecal microbiota transplantation</b> cures about 80–90% of patients in trials; standardised products are now approved. For most other conditions, the evidence is still at the association or animal stage.</p>

<h3>5. Interventions</h3>
<p>Diet changes the microbiome within days; diverse fibre intake supports butyrate producers. <b>Probiotics</b> (live microbes taken as supplements) have mixed evidence, with effects specific to the strain and condition, and most do not persist in the gut after people stop taking them. <b>Prebiotics</b> are fibres that feed selected microbes. Defined bacterial consortia, phages that target specific bacteria, and engineered microbes that deliver therapeutic molecules are in development.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the relative-abundance trap</b>
<p>After a dietary change, <i>Bacteroides</i> falls from 40% to 20% of reads. Total bacterial load, measured by quantitative PCR, rose from 1 to 2.5 (relative units). Absolute <i>Bacteroides</i>: before $0.4$, after $0.2\times2.5=0.5$. It actually increased by a quarter. Only absolute measurements can say whether a taxon declined.</p></div>
<div class="ex"><b>Example 2: reading a mouse transfer study</b>
<p>Germ-free mice receiving microbes from obese donors gain more fat than mice receiving microbes from their lean twin, on the same diet. This shows the microbial community can contribute to the phenotype in mice. It does not yet show which microbes, by what mechanism, or that the same happens in people, which needs human intervention data.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Reading association as causation.</b> Disease and its treatment reshape the microbiome.</li>
<li><b>Treating relative changes as absolute.</b> Proportions are linked; one bloom makes everything else look lower.</li>
<li><b>Generalising from one probiotic strain</b> to all products or conditions.</li>
<li><b>Assuming a healthy microbiome has one composition.</b> Healthy people differ widely; function overlaps more than taxonomy.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>How is the number of gut bacteria estimated, and how does it compare with human cells?</li>
<li>What is colonisation resistance, and how do antibiotics break it?</li>
<li>Give three explanations for a microbe being less common in patients.</li>
<li>What kinds of evidence move a microbiome association toward causation?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A study finds lower <i>Faecalibacterium</i> in IBD patients. Give two explanations besides "low <i>Faecalibacterium</i> causes IBD".</p><details><summary>Show solution</summary><p>Inflammation itself depletes it (reverse causation); IBD medications or diet changes alter it (confounding).</p></details></div>
<div class="prob"><p>Why do broad-spectrum antibiotics predispose to <i>C. difficile</i> infection?</p><details><summary>Show solution</summary><p>They kill competing commensals and change bile acids, removing colonisation resistance so spores can germinate and grow.</p></details></div>
<div class="prob"><p>16S or shotgun metagenomics to ask which antibiotic-resistance genes are present?</p><details><summary>Show solution</summary><p>Shotgun: 16S identifies taxa, not their gene content.</p></details></div>
<div class="prob"><p>If the colon held 0.3 litres at $10^{11}$ bacteria per millilitre, how many bacteria would that be?</p><details><summary>Show solution</summary><p>$300\times10^{11}=3\times10^{13}$.</p></details></div>
<div class="prob"><p>A taxon rises from 5% to 10% of reads while total load halves. What happened to its absolute abundance?</p><details><summary>Show solution</summary><p>Before $0.05L$, after $0.10\times0.5L=0.05L$: unchanged.</p></details></div>
<div class="prob"><p>Design a study to test whether a specific bacterium protects against a disease in mice.</p><details><summary>Show solution</summary><p>Colonise germ-free mice with a defined community with or without the bacterium (randomised), induce or monitor the disease, and compare outcomes; then test whether a molecule it produces reproduces the protection.</p></details></div>
</div>
''', ['d4-25', 'd4-27'])
