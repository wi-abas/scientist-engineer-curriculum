L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-12', 'Foundation', r'''
<p>Two healthy parents have a child with cystic fibrosis, a disease neither of them has, and that no one in either family remembers. How? And why do some conditions, like Huntington's disease, appear in every generation, while others, like the bleeding disorder haemophilia, strike mostly boys, passed down through mothers who are themselves healthy? These patterns puzzled people for centuries. The answer begins with Gregor Mendel's pea experiments in the 1860s and with a simple fact discovered later: you carry two copies of most genes, one from each parent, and you pass on one of them, chosen at random. With that, family patterns become probability problems you can solve.</p>

<h2>Core ideas</h2>

<h3>1. Genes, alleles, genotype and phenotype</h3>
<p>A <b>gene</b> is a stretch of DNA that does a job, usually by coding for a protein. Genes come in versions called <b>alleles</b>, which differ slightly in sequence. Humans are <b>diploid</b>: for each of the 22 non-sex chromosomes (the <b>autosomes</b>) we carry two copies, one from the mother and one from the father, so we have two alleles of each autosomal gene. If the two are the same, you are <b>homozygous</b>; if different, <b>heterozygous</b>. Your <b>genotype</b> is the pair of alleles you carry; your <b>phenotype</b> is the trait you show, which depends on genotype and often on environment too.</p>

<h3>2. Meiosis: where the randomness comes from</h3>
<p>Eggs and sperm (<b>gametes</b>) are made by a special cell division, <b>meiosis</b>, which halves the chromosome number. The DNA is copied once, then the cell divides twice, giving four cells each with one copy of each chromosome. In the first division, the maternal and paternal versions of each chromosome pair up and are pulled to opposite sides. Which side each one goes to is random and independent for each chromosome pair, so each gamete gets a random mix of maternal and paternal chromosomes.</p>
<p>On top of that, paired chromosomes swap segments (<b>crossing over</b>), so each chromosome passed on is itself a patchwork. With 23 pairs, independent sorting alone gives $2^{23}\approx8$ million combinations per parent; crossing over makes the true number vastly larger. Every gamete is unique, which is why siblings differ. When chromosomes fail to separate properly (<b>non-disjunction</b>), a gamete gets an extra or missing chromosome; an extra chromosome 21 causes Down syndrome.</p>

<h3>3. Mendel's rule as probability</h3>
<p>The upshot is <b>segregation</b>: each parent passes on one of its two alleles, each with probability $\frac12$, independently of the other parent. So for two parents who are both heterozygous (Aa), the child's genotype follows from multiplying probabilities. AA: $\frac12\times\frac12=\frac14$. aa: $\frac14$. Aa: $\frac14+\frac14=\frac12$ (A from the mother and a from the father, or the other way round). That is the familiar 1 : 2 : 1 ratio, laid out in a grid called a <b>Punnett square</b>.</p>

<h3>4. Why some alleles are dominant</h3>
<p>If AA and Aa look the same, A is <b>dominant</b> and a is <b>recessive</b>, and the Aa × Aa cross gives 3 : 1 in appearance. Dominance is not a mysterious property of the allele; it comes from what the protein does.</p>
<ul>
<li>Most recessive alleles are <b>loss-of-function</b>: they make a broken protein or none. For many enzymes, one working copy makes enough protein (50% is plenty), so the heterozygote is healthy. Only with two broken copies does the problem show. This is why most inherited metabolic diseases, and cystic fibrosis, are recessive.</li>
<li>An allele can be dominant if half the normal amount is not enough (<b>haploinsufficiency</b>), if the faulty protein actively interferes with the normal one (a <b>dominant negative</b>, common for proteins that work in groups), or if it gives the protein a new, harmful activity (as in Huntington's disease, where an expanded protein forms toxic clumps).</li>
</ul>
<p>Other patterns exist. In <b>incomplete dominance</b>, the heterozygote is intermediate (red × white snapdragons give pink, because one copy makes half the pigment). In <b>codominance</b>, both alleles show: a person with alleles A and B for the ABO blood-group gene makes both sugar tags on their red cells, giving type AB. The ABO gene also shows <b>multiple alleles</b>: three common versions (A, B, O) in the population, though each person carries only two.</p>
<p>Genes also interact and vary in effect. <b>Pleiotropy</b> is one gene affecting several traits. <b>Epistasis</b> is one gene masking another, for example a gene needed to make any pigment overriding the gene for pigment colour. <b>Penetrance</b> is the fraction of people with a genotype who show the trait at all, and <b>expressivity</b> is how strongly they show it.</p>

<h3>5. Reading inheritance patterns</h3>
<ul>
<li><b>Autosomal dominant</b> (Huntington's disease): affected people usually have an affected parent; each child of an affected heterozygote has a $\frac12$ chance; males and females equally affected.</li>
<li><b>Autosomal recessive</b> (cystic fibrosis, sickle-cell disease): affected children usually have unaffected <b>carrier</b> parents, so the condition seems to skip generations; more common when parents are related, since they are more likely to carry the same rare allele.</li>
<li><b>X-linked recessive</b> (haemophilia, Duchenne muscular dystrophy): females have two X chromosomes, males one X and one Y. A male with one faulty X allele has no backup copy, so he is affected. Females usually need two faulty copies, so they are mostly carriers. Affected males inherit the allele from their mothers, and never pass it to their sons (who get their Y).</li>
<li><b>Mitochondrial</b>: passed only from mothers to all their children, because sperm do not pass on their mitochondria.</li>
</ul>

<h3>6. Linkage: genes that travel together</h3>
<p>Mendel's second rule, <b>independent assortment</b>, says alleles of different genes are inherited independently. That is true for genes on different chromosomes. But genes close together on the same chromosome tend to be inherited together, because they are separated only if a crossover happens between them. The farther apart they are, the more likely a crossover in between.</p>
<p>So the fraction of offspring in which two genes have been separated, the <b>recombination frequency</b>, measures their distance. One percent recombination is defined as 1 <b>centimorgan</b> (cM); in humans, 1 cM is roughly a million base pairs. Before DNA sequencing, this was how genes were mapped, and the same principle underlies genome-wide association studies today: a measured marker stands in for nearby variants inherited along with it.</p>

<h3>7. Complex traits</h3>
<p>Most traits, such as height or risk of type 2 diabetes, are not controlled by one gene. They are <b>polygenic</b>: thousands of variants each nudge the trait a tiny amount, and environment adds more. Adding many small independent effects produces a bell-shaped (normal) distribution, which is why height follows a bell curve rather than falling into a few classes. <b>Heritability</b> is the fraction of the variation in a trait, within a particular population and environment, that comes from genetic differences. It is easily misunderstood: height is about 80% heritable, yet average height rose by over 10 cm in many countries in the twentieth century as nutrition improved. High heritability does not mean a trait cannot change. <b>Polygenic scores</b> add up the effects of many variants to estimate an individual's risk.</p>
<!--fig-->

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: two carrier parents</b><p>Two healthy parents both carry one cystic fibrosis allele. What are the chances for their child? If their first child is healthy, what is the chance that child is a carrier?</p>
<p>Each parent passes the faulty allele with probability $\frac12$. Affected (two faulty copies): $\frac14$. Carrier: $\frac12$. Not a carrier: $\frac14$. Each child is independent: having one affected child does not change the odds for the next.</p>
<p>For a healthy child, the affected outcome is ruled out, leaving carrier ($\frac12$) and non-carrier ($\frac14$). The conditional chance of being a carrier is $\frac{1/2}{3/4}=\frac23$, not $\frac12$. This "two-thirds" answer often surprises people.</p></div>
<!--fig-->

<div class="ex"><b>Example 2: two genes at once</b><p>A parent is heterozygous for two genes on different chromosomes (AaBb). What fraction of their gametes carry ab? In a cross AaBb × AaBb, what fraction of children show both recessive traits?</p>
<p>The genes assort independently, so the probability of a gamete carrying a and b is $\frac12\times\frac12=\frac14$. A child is aabb with probability $\frac14\times\frac14=\frac1{16}$. Similarly, both dominant traits: $\frac34\times\frac34=\frac9{16}$; one of each: $\frac3{16}$ each way. That is Mendel's 9 : 3 : 3 : 1.</p></div>

<div class="ex"><b>Example 3: an X-linked carrier mother</b><p>A woman whose father had haemophilia has children with an unaffected man. What are the risks for her sons and daughters?</p>
<p>She inherited her father's only X, so she is a carrier. Each son gets one of her two X chromosomes: $\frac12$ chance of being affected. Each daughter gets her father's normal X plus one of hers: $\frac12$ chance of being a carrier, and essentially no chance of being affected.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking dominant means common.</b> Dominance describes how alleles act in a heterozygote, not how frequent they are. Huntington's allele is dominant and rare.</p>
<p><b>Treating probabilities as fixed outcomes.</b> A $\frac14$ risk applies to each child separately. Having one affected child does not make the next three safe.</p>
<p><b>Forgetting to condition on what you know.</b> A healthy child of two carriers is a carrier with probability $\frac23$, not $\frac12$.</p>
<p><b>Reading heritability as "how genetic a trait is for a person".</b> It describes variation in a population and environment, and says nothing about whether a trait can change.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why are loss-of-function alleles usually recessive?</li>
<li>Why can a father never pass an X-linked disease allele to his son?</li>
<li>Why do genes close together on a chromosome break Mendel's rule of independent assortment?</li>
<li>Why do many genes of small effect produce a bell-shaped distribution of a trait?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Two carriers of a recessive disease allele have a child. What is the probability the child is affected? A carrier?</p><details><summary>Show solution</summary><p>$\frac14$ affected; $\frac12$ carriers.</p></details></div>
<div class="prob"><p>A father with an X-linked recessive disorder and a non-carrier mother: what is the risk to their sons and daughters?</p><details><summary>Show solution</summary><p>Sons: none (they get his Y). Daughters: all carriers, unaffected.</p></details></div>
<div class="prob"><p>Blood types: A (genotype AO) × B (genotype BO). What are the possible children's types and their probabilities?</p><details><summary>Show solution</summary><p>AB, A (AO), B (BO) and O (OO), each $\frac14$.</p></details></div>
<div class="prob"><p>Two genes show 8% recombination. How far apart are they?</p><details><summary>Show solution</summary><p>About 8 cM, roughly 8 million base pairs in humans.</p></details></div>
<div class="prob"><p>A parent with Huntington's disease (heterozygous) has three children with an unaffected partner. What is the probability that none inherits the allele?</p><details><summary>Show solution</summary><p>$(\frac12)^3=\frac18$.</p></details></div>
<div class="prob"><p>In an AaBbCc × AaBbCc cross (genes on different chromosomes), what fraction of offspring are aabbcc?</p><details><summary>Show solution</summary><p>$(\frac14)^3=\frac1{64}$.</p></details></div>
<div class="prob"><p>A protein works as a group of four identical subunits. A mutant subunit joins groups normally but ruins any group it is in. In a heterozygote making equal amounts of both, what fraction of groups work?</p><details><summary>Show solution</summary><p>Each subunit is normal with probability $\frac12$, so a group works only if all four are normal: $(\frac12)^4=\frac1{16}\approx6\%$. This is why dominant negative alleles can be so damaging.</p></details></div>
<div class="prob"><p>How many different combinations of whole chromosomes (ignoring crossing over) can one human parent pass on?</p><details><summary>Show solution</summary><p>$2^{23}\approx8.4$ million.</p></details></div>
</div>
''', ['d4-8'])
