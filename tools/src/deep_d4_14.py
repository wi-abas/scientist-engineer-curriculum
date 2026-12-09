L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-14', 'Core', r'''
<p>You were born with about 60–70 changes to your DNA that neither of your parents had. Almost certainly, none of them matters. Yet in the β-globin gene, a single changed letter, an A becoming a T, turns one amino acid into another and causes sickle-cell disease. And in some cells of your skin, sunlight is creating new changes as you read this; a few of those, in the wrong genes, could one day start a cancer. Changes in DNA are called <b>mutations</b>. They are the raw material of evolution, the cause of inherited diseases and cancer, and the main thing genomic medicine tries to interpret. This lesson asks: what kinds of change happen, why some letters change more often than others, how cells repair the damage, and how to judge whether a given change is likely to matter.</p>

<h2>Core ideas</h2>

<h3>1. Mutations by size</h3>
<p>Mutations range from one letter to whole chromosomes.</p>
<ul>
<li><b>Single-nucleotide variants (SNVs)</b>, or point mutations: one base swapped for another.</li>
<li><b>Small insertions and deletions</b> ("indels"): a few bases added or lost.</li>
<li><b>Structural variants</b>: large segments deleted, duplicated, flipped (inversions) or moved between chromosomes (translocations). In chronic myeloid leukaemia, a swap between chromosomes 9 and 22 fuses two genes, BCR and ABL, into a hybrid gene that drives the cancer. Segments present in different numbers of copies in different people are <b>copy-number variants</b>.</li>
<li><b>Aneuploidy</b>: a whole chromosome gained or lost, as in Down syndrome (three copies of chromosome 21).</li>
<li><b>Repeat expansions</b>: a short repeated sequence grows longer. In Huntington's disease, the triplet CAG repeats within a gene; above about 36 repeats, the disease appears, and longer repeats cause earlier onset.</li>
</ul>

<h3>2. Not all point changes are equally likely</h3>
<p>A point mutation can be a <b>transition</b> (purine to purine, A↔G, or pyrimidine to pyrimidine, C↔T) or a <b>transversion</b> (purine to pyrimidine or the reverse). From any base there is 1 possible transition and 2 possible transversions, so if all changes were equally likely, transversions would be twice as common. In human genomes, transitions are about twice as common as transversions. Why? Because the main chemical accidents favour them. Bases of the same shape are easier to mistake for each other during copying, and the commonest spontaneous damage, loss of an amino group from cytosine, turns C into a base that pairs like T.</p>
<p>That last reaction has a striking consequence. Cytosine that loses its amino group becomes uracil, which does not belong in DNA, so repair enzymes spot it and fix it. But in human DNA, many cytosines carry a methyl group (5-methylcytosine), mostly where C is followed by G (a <b>CpG</b> site). Methylated C that loses its amino group becomes <em>thymine</em>, a normal DNA base. Repair has a harder time telling which strand is wrong. As a result, C→T changes at CpG sites happen roughly ten times more often than other point mutations, and CpG sites have become rare in the genome over evolutionary time.</p>
<!--fig-->

<h3>3. What a point change does to a protein</h3>
<table><tr><th>Type</th><th>What changes</th><th>Typical effect</th></tr>
<tr><td>Synonymous (silent)</td><td>codon changes, amino acid does not</td><td>usually none (occasionally affects splicing)</td></tr>
<tr><td>Missense</td><td>a different amino acid</td><td>from harmless to severe, depending on where and what</td></tr>
<tr><td>Nonsense</td><td>a stop codon appears early</td><td>usually loss of the protein</td></tr>
<tr><td>Frameshift</td><td>insertion or deletion not divisible by 3</td><td>scrambles everything after; usually loss</td></tr>
<tr><td>Splice-site</td><td>signals at exon–intron borders disrupted</td><td>exon skipped or intron kept</td></tr></table>
<p>How often is each type expected? Each of the 61 amino-acid codons has 9 possible single-letter changes (3 positions, 3 alternatives each): 549 in total. Counting through the code, about a quarter are synonymous (mostly third-position changes, thanks to redundancy), about 70% are missense, and about 4% create a stop codon. So a random point change in a gene usually alters the protein, but only occasionally truncates it.</p>
<!--fig-->
<p>Mutations outside genes can matter too. Changes in promoters, enhancers or untranslated regions can alter how much protein is made, or where. Most DNA variants linked to common diseases lie in such non-coding regions.</p>

<h3>4. Judging a missense change</h3>
<p>Whether a missense change is harmful depends on two things. <b>Chemistry</b>: swapping one oily amino acid for a similar one (leucine for isoleucine) is mild; putting a charged one into an oily core, or a rigid proline into a helix, is drastic. <b>Position</b>: a change in a protein's active site or folded core matters far more than one on a floppy surface loop. A powerful clue is <b>conservation</b>: if a position has the same amino acid in humans, fish, flies and yeast, changes there were almost always eliminated by selection, so they are probably harmful. Computer tools that predict a missense variant's effect rely heavily on conservation and, increasingly, on predicted protein structures.</p>

<h3>5. Where the damage comes from</h3>
<ul>
<li><b>Copying errors</b> that slip past proofreading and repair (about 1 in $10^9$–$10^{10}$ per base per division).</li>
<li><b>Spontaneous chemistry</b>: each human cell loses thousands of bases a day by simple reactions with water, and cytosines lose amino groups, as above.</li>
<li><b>Reactive oxygen species</b>, by-products of respiration, which damage bases.</li>
<li><b>Ultraviolet light</b>, which fuses neighbouring pyrimidines (often two Ts) into a kinked unit called a dimer that blocks copying.</li>
<li><b>Ionising radiation</b>, which breaks both strands at once.</li>
<li><b>Chemical mutagens</b>, such as compounds in tobacco smoke, which bind to bases.</li>
</ul>
<p>Each source leaves a characteristic pattern of changes. Sun-damaged skin cancers carry many C→T changes at pairs of pyrimidines; lung cancers in smokers carry many C→A changes. These <b>mutational signatures</b> let researchers read a tumour's history from its DNA.</p>

<h3>6. Repair: using the other strand</h3>
<p>The double helix holds two copies of the information, so damage to one strand can be repaired using the other as a template. Cells have several repair systems, each for a type of damage. <b>Base excision repair</b> removes a single damaged base (such as uracil) and replaces it. <b>Nucleotide excision repair</b> cuts out a stretch around bulky damage such as UV dimers; people who lack it (xeroderma pigmentosum) get skin cancers at a young age. <b>Mismatch repair</b> fixes copying errors just after replication.</p>
<p>Breaks in <em>both</em> strands are the most dangerous, because no intact template strand remains at that spot. Two solutions exist. <b>Homologous recombination</b> uses the identical sister copy made during DNA replication as a template, so it is accurate; it depends on the proteins BRCA1 and BRCA2, and inherited faults in them raise the risk of breast and ovarian cancer. <b>Non-homologous end joining</b> simply sticks the broken ends back together, often losing or adding a few bases. CRISPR gene editing exploits this: it cuts a gene, and the sloppy repair frequently disrupts it.</p>
<p>One clever cancer treatment uses repair pathways against tumours. Cells lacking BRCA can survive because other repair routes cover for it. Drugs called PARP inhibitors block one of those backups. Normal cells, with working BRCA, cope; tumour cells, lacking both, accumulate fatal damage. Killing a cell by removing two pathways, either of which alone is survivable, is called <b>synthetic lethality</b>.</p>

<h3>7. Germline and somatic mutations</h3>
<p><b>Germline</b> mutations are in eggs or sperm and are passed to children, appearing in every cell of the child. <b>Somatic</b> mutations arise in body cells during life; they are not inherited, but they drive cancer and make each of us a slight mosaic of genetically different cells. Most new germline mutations come from the father, and their number rises with his age, by about one or two per year. The reason is that sperm-making cells divide continually throughout adult life, and each division adds copying errors, while a woman's eggs are formed before her birth.</p>

<h3>8. Is this variant the cause? Using frequency</h3>
<p>Sequencing a patient's genome reveals millions of differences from the reference. Which might cause their disease? One simple and powerful filter is frequency. Suppose a severe dominant disease affects 1 in 100 000 people. A causal allele can then be carried by at most about 1 in 100 000 people. Any variant found in, say, 1% of healthy people in large population databases is far too common to be the cause. Clinical guidelines combine this kind of evidence with conservation, predicted effects, laboratory tests and family data to place each variant on a scale from benign to pathogenic.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: an early frameshift</b><p>A 4-base-pair deletion falls in exon 2 of a 10-exon gene. What is the likely consequence?</p>
<p>4 is not divisible by 3, so the reading frame shifts and every codon after the deletion is wrong. A premature stop codon usually appears within a few dozen codons. Because it lies well before the last exon, the cell typically recognises the faulty mRNA and destroys it (nonsense-mediated decay). The result is loss of function: effectively no protein from that copy. Whether that causes disease depends on whether one working copy is enough.</p></div>

<div class="ex"><b>Example 2: how many new mutations?</b><p>The germline mutation rate is about $1.2\times10^{-8}$ per base per generation, and a child inherits about $6.2\times10^9$ bases. How many new mutations does a child carry? About 1.5% of the genome codes for protein: how many of those mutations are expected there?</p>
<p>$1.2\times10^{-8}\times6.2\times10^9\approx74$ new mutations. In coding sequence: $74\times0.015\approx1$. So each child carries roughly one new change to a protein-coding sequence. Most are harmless, but this steady supply is why some severe genetic diseases appear in children of unaffected parents.</p></div>

<div class="ex"><b>Example 3: too common to be causal</b><p>A child has a rare, severe recessive disorder affecting 1 in 40 000 births. A candidate variant is carried (in one copy) by 3% of healthy adults. Could it be the cause?</p>
<p>For a recessive disease at $q^2=\frac1{40\,000}$, the allele frequency is $q=0.005$, so carriers should be about $2q=1\%$ of people at most. A variant carried by 3% would, if causal, produce affected births at about $(0.015)^2\approx1$ in 4400, about nine times too common. It is almost certainly not the cause.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking all mutations are harmful.</b> Most are neutral; a few are beneficial. Harmful ones are the minority, concentrated in important parts of important genes.</p>
<p><b>Thinking synonymous changes are always silent.</b> They can alter splicing signals or mRNA stability, though such effects are uncommon.</p>
<p><b>Assuming an inherited mutation must have a carrier parent.</b> New (de novo) mutations arise in the parents' egg or sperm and appear in the child for the first time.</p>
<p><b>Thinking somatic mutations are passed to children.</b> Only mutations in the germline are inherited.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why are transitions more common than transversions, even though there are fewer possible transitions?</li>
<li>Why do CpG sites mutate so often?</li>
<li>Why are double-strand breaks harder to repair accurately than single-base damage?</li>
<li>Why does the number of new mutations in a child rise with the father's age more than the mother's?</li>
<li>How does population frequency help rule out candidate disease variants?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A 4-bp deletion lies in exon 2 of a 10-exon gene. What is the likely consequence?</p><details><summary>Show solution</summary><p>A frameshift, probably producing a premature stop and nonsense-mediated decay: loss of function.</p></details></div>
<div class="prob"><p>Why is a Gly→Pro missense change in a collagen helix likely damaging, while Leu→Ile on a protein surface may not be?</p><details><summary>Show solution</summary><p>Collagen's triple helix needs glycine at every third position, and proline is rigid and bulky. Leu→Ile is a similar oily swap at a tolerant position.</p></details></div>
<div class="prob"><p>Why are C→T changes at CpG sites so common?</p><details><summary>Show solution</summary><p>Methylated cytosine spontaneously loses its amino group and becomes thymine, a normal DNA base, which repair systems recognise less efficiently than uracil.</p></details></div>
<div class="prob"><p>A 6-bp deletion removes two codons in the middle of a gene. Frameshift or not?</p><details><summary>Show solution</summary><p>Not a frameshift: 6 is divisible by 3. The protein loses two amino acids (an in-frame deletion); the effect depends on where.</p></details></div>
<div class="prob"><p>A tumour's mutations are mostly C→T at neighbouring pyrimidines. What environmental cause does this suggest?</p><details><summary>Show solution</summary><p>Ultraviolet light, which creates pyrimidine dimers. This is the typical signature of skin cancers such as melanoma.</p></details></div>
<div class="prob"><p>Why might a tumour lacking BRCA1 respond to a PARP inhibitor while normal cells survive?</p><details><summary>Show solution</summary><p>Synthetic lethality: the tumour lacks accurate double-strand break repair and depends on PARP-related backup repair. Blocking both kills tumour cells; normal cells still have BRCA1.</p></details></div>
<div class="prob"><p>A dominant disease affects 1 in 50 000 people. A candidate variant is found in 0.5% of healthy individuals in a population database. Is it a plausible cause?</p><details><summary>Show solution</summary><p>No. Carriers of a causal dominant allele would be affected, so the allele should be no more common than the disease (about 0.002%). A frequency of 0.5% is 250 times too high.</p></details></div>
<div class="prob"><p>Roughly what fraction of random single-letter changes in coding sequence create a premature stop codon?</p><details><summary>Show solution</summary><p>About 4%. Most changes are missense (about 70%) or synonymous (about 25%).</p></details></div>
</div>
''', ['d4-10', 'd4-12'])
