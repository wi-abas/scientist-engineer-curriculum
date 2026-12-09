L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-13', 'Core', r'''
<p>Cystic fibrosis affects about 1 child in 2500 in Northern Europe. That sounds rare, but it means about 1 person in 25 carries the allele. Why so many carriers of a disease allele? Why is a particular inherited disease common in Finland but almost unknown elsewhere? And how can a gene variant spread through a whole species? These are questions about whole populations rather than single families. Population genetics answers them by treating a population as a pool of alleles and asking how the proportions change from one generation to the next. Its starting point is a surprising result: with nothing acting on it, inheritance itself changes nothing. Every change in a population's genes has a cause, and the causes can be measured.</p>

<h2>Core ideas</h2>

<h3>1. Mendel's laws, briefly</h3>
<p>Mendel found two rules by crossing peas. <b>Segregation</b>: each parent passes on one of its two alleles, chosen at random. <b>Independent assortment</b>: alleles of genes on different chromosomes are passed on independently. A cross Aa × Aa gives genotypes 1 AA : 2 Aa : 1 aa, or 3 : 1 in appearance when A is dominant; a cross between parents heterozygous for two genes gives 9 : 3 : 3 : 1. Real counts never match these ratios exactly, so a <b>chi-squared test</b> asks whether the difference is larger than chance would produce.</p>

<h3>2. Hardy–Weinberg: why nothing changes by itself</h3>
<p>Think of a population's alleles at one gene as a big pool. Let the fraction of A alleles be $p$, and of a alleles $q=1-p$. If people mate at random with respect to this gene, making a child is like drawing two alleles from the pool independently. The chance of AA is $p\times p$; of aa, $q^2$; and of Aa, $2pq$ (A from the mother and a from the father, or the reverse). So the genotype frequencies are</p>
$$p^2\;(\text{AA}),\qquad2pq\;(\text{Aa}),\qquad q^2\;(\text{aa}),$$
<p>which add to $(p+q)^2=1$. Now compute the allele frequency in the children: the fraction of A alleles is $p^2+\frac12(2pq)=p(p+q)=p$. Unchanged. Random mating reshuffles alleles into genotypes but does not alter their proportions. This is the <b>Hardy–Weinberg equilibrium</b>, and it holds provided there is no selection, mutation, migration or drift (that is, the population is very large), and mating is random.</p>
<p>Why is this useful? Because it is a baseline. If observed genotype counts depart from $p^2:2pq:q^2$, one of those conditions is being broken, and that is interesting. In genetic studies, a strong departure is also a standard warning sign of a genotyping error.</p>
<p>It also answers the opening puzzle. If $q^2=\frac1{2500}$, then $q=0.02$, and carriers make up $2pq\approx2\times0.98\times0.02\approx0.039$, about 1 in 25. When an allele is rare, nearly all copies of it sit in healthy carriers, hidden from selection. That is why recessive disease alleles persist.</p>

<h3>3. Selection: how fast an advantage spreads</h3>
<p>Suppose individuals carrying allele A have relative fitness $1+s$ compared with others (they leave a fraction $s$ more offspring). To keep the maths simple, take a haploid organism such as a bacterium, with one copy of each gene. If A has frequency $p$, then after selection its share becomes</p>
$$p'=\frac{p(1+s)}{p(1+s)+(1-p)}.$$
<p>For small $s$, the change per generation is approximately $\Delta p\approx sp(1-p)$. Notice the factor $p(1-p)$: change is slowest when A is very rare (few copies for selection to act on) or nearly fixed (few alternatives left), and fastest in between. That gives the S-shaped (logistic) rise seen when a favoured variant spreads. Roughly, a new advantageous allele takes on the order of $\frac{2}{s}\ln(2N)$ generations to sweep through a population of size $N$, so for $s=0.01$ and $N=10^6$ about 2900 generations.</p>
<!--fig-->
<p>In diploids, the details depend on dominance. Selection against a rare recessive allele is very weak, because almost all its copies are in carriers who are not affected. This is why, after a recessive disease allele becomes rare, selection struggles to remove it.</p>

<h3>4. Drift: chance in finite populations</h3>
<p>A real population is finite. Each generation's alleles are a random sample of the previous generation's, and samples fluctuate. If a population has $N$ diploid individuals ($2N$ gene copies) and allele frequency $p$, the number of A copies in the next generation behaves roughly like a binomial draw of $2N$ with probability $p$. So the frequency changes by a random amount with variance</p>
$$\text{Var}(\Delta p)=\frac{p(1-p)}{2N}.$$
<p>In a population of 50, with $p=0.5$, the standard deviation of the change is $\sqrt{0.25/100}=0.05$ per generation; in a population of a million, about 0.0004. This random wandering is <b>genetic drift</b>. It is strong in small populations and weak in large ones. Eventually, an allele hits 0 (lost) or 1 (fixed), and stays there.</p>
<p>Which way does it go? For a neutral allele, drift has no preferred direction, so the probability that it eventually fixes equals its current frequency. A brand-new mutation starts as one copy among $2N$, so its chance of fixing is $\frac1{2N}$. In a population of 50, that is 1%. When fixation happens, it takes about $4N$ generations on average.</p>
<div class="viz" data-viz="drift"></div>
<p>A remarkable consequence: the rate at which neutral mutations become fixed in a species equals the mutation rate. New neutral mutations arise at $2N\mu$ per generation (with $\mu$ the rate per gene copy), and each fixes with probability $\frac1{2N}$; multiply and $N$ cancels, leaving $\mu$. That is why DNA differences between species accumulate at a fairly steady rate, the basis of the <b>molecular clock</b>.</p>

<h3>5. Mutation, migration and non-random mating</h3>
<p><b>Mutation</b> is the source of all new alleles, but it is slow: about $10^{-8}$ per base pair per generation in humans, so each child carries roughly 60 new mutations. <b>Gene flow</b> (migration) moves alleles between populations and makes them more alike. <b>Non-random mating</b>, such as inbreeding, changes genotype frequencies without changing allele frequencies: relatives share alleles, so their children are more often homozygous, exposing rare recessive alleles. That is why recessive diseases are more common among children of related parents.</p>

<h3>6. Bottlenecks and founder effects</h3>
<p>When a population passes through a small size, drift acts strongly for a while. A <b>founder effect</b> happens when a new population starts from a few individuals: whatever alleles they happened to carry are now common, and alleles they lacked are gone. Over 30 inherited diseases are unusually common in Finland, which was settled by small groups and expanded rapidly, while some diseases common elsewhere are rare there. Similar founder effects are seen in Ashkenazi Jewish and Amish communities. Cheetahs passed through a severe bottleneck thousands of years ago and are so genetically similar that skin grafts between unrelated individuals are accepted.</p>

<h3>7. Linkage disequilibrium and population structure</h3>
<p>When a new mutation arises, it sits on a particular chromosome with particular neighbouring alleles. Recombination gradually shuffles it onto other backgrounds, but for nearby positions this takes many generations. Meanwhile, alleles at nearby sites stay correlated: this is <b>linkage disequilibrium</b> (LD). It decays faster for sites farther apart. Genome-wide association studies rely on it: measuring a few hundred thousand markers is enough, because each marker "tags" nearby variants that travel with it.</p>
<p>Allele frequencies also differ between populations with different ancestries. If a study mixes populations, and both the disease rate and some allele frequency differ between them, the allele will appear linked to the disease even if it has nothing to do with it. Studies guard against this by estimating each person's ancestry from their genotypes (often with principal component analysis) and including it in the analysis.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: testing Hardy–Weinberg</b><p>In a sample of 100 people, 50 are AA, 20 are Aa and 30 are aa. Is this consistent with Hardy–Weinberg?</p>
<p>Allele count: A = $2\times50+20=120$ of 200, so $p=0.6$, $q=0.4$. Expected: AA $0.36\times100=36$, Aa $0.48\times100=48$, aa $0.16\times100=16$. Chi-squared: $\frac{(50-36)^2}{36}+\frac{(20-48)^2}{48}+\frac{(30-16)^2}{16}=5.4+16.3+12.3=34$. With one degree of freedom, anything above 3.84 is significant at 5%, so this is far from equilibrium. There are too few heterozygotes, which suggests inbreeding, a mix of two populations, or genotyping errors.</p></div>
<!--fig-->

<div class="ex"><b>Example 2: one generation of selection</b><p>A bacterial variant with a 10% advantage ($s=0.1$) is at frequency $p=0.01$. What is its frequency after one generation, and roughly how many generations to reach 50%?</p>
<p>$p'=\frac{0.01\times1.1}{0.01\times1.1+0.99}=\frac{0.011}{1.001}\approx0.011$. While rare, the ratio of variant to others grows by 1.1 each generation; going from odds of $\frac{1}{99}$ to $\frac11$ needs $1.1^n=99$, so $n=\frac{\ln99}{\ln1.1}\approx48$ generations.</p></div>

<div class="ex"><b>Example 3: a disease allele's carriers</b><p>A recessive disorder affects 1 in 10 000 births. What fraction of people are carriers, and what fraction of the disease alleles are in carriers rather than affected people?</p>
<p>$q^2=10^{-4}$ gives $q=0.01$; carriers $2pq\approx0.0198$, about 1 in 50. Per 10 000 people: 198 carriers hold 198 copies; 1 affected person holds 2. So about 99% of the alleles are in healthy carriers, out of selection's reach.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking dominant alleles become more common over time.</b> Under Hardy–Weinberg, allele frequencies stay fixed regardless of dominance. Only selection, drift, mutation or migration change them.</p>
<p><b>Thinking drift needs a reason.</b> Drift is pure chance from finite sampling; it acts even on alleles with no effect at all.</p>
<p><b>Assuming selection always wins.</b> In small populations, drift can overwhelm weak selection: an advantageous allele may be lost, and a mildly harmful one may fix.</p>
<p><b>Confusing linkage disequilibrium with physical linkage.</b> LD is a statistical association in a population; it is caused largely by physical linkage, but also by structure, drift and selection.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does random mating not change allele frequencies?</li>
<li>Why is selection slow when an allele is very rare, and again when it is almost fixed?</li>
<li>Why is drift stronger in small populations?</li>
<li>Why does the substitution rate of neutral mutations not depend on population size?</li>
<li>How can population structure create a false link between a gene and a disease?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Cystic fibrosis affects 1 in 2500 births in a population. What is the carrier frequency?</p><details><summary>Show solution</summary><p>$q^2=\frac1{2500}\Rightarrow q=0.02$, $p=0.98$; carriers $2pq\approx0.039$, about 1 in 25.</p></details></div>
<div class="prob"><p>Observed: 50 AA, 20 Aa, 30 aa. Is this in Hardy–Weinberg equilibrium?</p><details><summary>Show solution</summary><p>$p=\frac{100+20}{200}=0.6$. Expected 36, 48, 16. $\chi^2\approx5.4+16.3+12.3=34$: strongly out of equilibrium (inbreeding, population structure or genotyping error).</p></details></div>
<div class="prob"><p>In a population of 50, what is the chance that a new neutral mutation eventually fixes?</p><details><summary>Show solution</summary><p>$\frac1{2\times50}=1\%$.</p></details></div>
<div class="prob"><p>An allele has frequency 0.3. What are the expected genotype frequencies under Hardy–Weinberg?</p><details><summary>Show solution</summary><p>With $p=0.7$, $q=0.3$: AA 0.49, Aa 0.42, aa 0.09.</p></details></div>
<div class="prob"><p>What is the standard deviation of the change in allele frequency per generation for $p=0.2$ in a population of 200 diploid individuals?</p><details><summary>Show solution</summary><p>$\sqrt{\frac{0.2\times0.8}{400}}=\sqrt{0.0004}=0.02$.</p></details></div>
<div class="prob"><p>A neutral allele currently has frequency 0.15. What is the probability it eventually fixes?</p><details><summary>Show solution</summary><p>0.15: for a neutral allele, fixation probability equals current frequency.</p></details></div>
<div class="prob"><p>The neutral mutation rate is $10^{-9}$ per site per year. Two species split 5 million years ago. What fraction of neutral sites should differ between them?</p><details><summary>Show solution</summary><p>Both lineages accumulate substitutions: $2\times10^{-9}\times5\times10^6=0.01$, so about 1%.</p></details></div>
<div class="prob"><p>Why are recessive diseases more common among children of first cousins?</p><details><summary>Show solution</summary><p>Cousins share some alleles inherited from common grandparents, so their child is more likely to receive two copies of the same rare allele (to be homozygous), exposing recessive conditions.</p></details></div>
</div>
''', ['d4-12', 'd1-25'])
