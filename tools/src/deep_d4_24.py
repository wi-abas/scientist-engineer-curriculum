L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-24', 'Core', r'''
<p>In parts of West and Central Africa, about one person in five carries the sickle-cell allele, which causes a severe disease in those who inherit two copies. Why hasn't natural selection removed it? Because one copy protects against malaria. Selection is holding the allele at a balance between the harm it does in double doses and the protection it gives in single ones, and simple arithmetic predicts where that balance lies. Evolutionary biology turns the logic of selection, drift and mutation into explanations of why living things are the way they are: why the sickle-cell allele persists, why your eye has a blind spot, how one species splits into two, and how we can read the history of life from DNA. It is also a practical science, behind drug resistance, vaccine design and the engineering of new enzymes.</p>

<h2>Core ideas</h2>

<h3>1. The kinds of selection</h3>
<p>Natural selection acts on traits in several patterns, depending on which variants do best.</p>
<ul>
<li><b>Directional</b> selection favours one extreme, shifting the average, as when antibiotics favour more resistant bacteria.</li>
<li><b>Stabilising</b> selection favours the middle and removes extremes. Human birth weight was historically like this: very small and very large babies had lower survival.</li>
<li><b>Disruptive</b> selection favours both extremes over the middle, which can split a population.</li>
<li><b>Balancing</b> selection keeps several variants in a population, as with sickle cell (below), or when rare variants have an advantage simply because they are rare (<b>frequency-dependent</b> selection), as with immune genes that let hosts recognise parasites adapted to the commonest host type.</li>
<li><b>Sexual selection</b> favours traits that win mates, even at a cost to survival: the peacock's tail, a deer's antlers.</li>
</ul>

<h3>2. Balancing selection: the sickle-cell balance</h3>
<p>Let A be the normal allele and S the sickle-cell allele. Where malaria is common, AA people have some risk of dying from malaria, AS people are protected and healthy, and SS people have sickle-cell disease. Give their relative fitnesses as $1-s$ for AA, 1 for AS and $1-t$ for SS. If S has frequency $q$, then an S allele finds itself in an AS person with probability $1-q$ and in an SS person with probability $q$, so its average fitness is $(1-q)\cdot1+q(1-t)=1-qt$. An A allele is in an AA person with probability $1-q$ and in AS with probability $q$: average fitness $1-(1-q)s$. Selection stops changing $q$ when the two alleles do equally well:</p>
$$1-qt=1-(1-q)s\quad\Rightarrow\quad q^*=\frac{s}{s+t}.$$
<p>Historically, without treatment, SS was nearly always fatal in childhood, so $t\approx1$, and malaria reduced AA fitness by perhaps $s\approx0.1$–$0.2$. Then $q^*\approx0.09$–$0.17$, and carriers ($2pq$) make up roughly 16–28% of people, which matches what is seen in high-malaria regions. Where malaria is absent, $s=0$ and the allele slowly declines. This is <b>heterozygote advantage</b>, and the same logic explains why some other disease alleles are common in particular populations.</p>

<h3>3. Adaptation, and its limits</h3>
<p>Selection produces <b>adaptations</b>: traits that fit organisms to their environment, from the streamlined shape of a dolphin to the enzymes of bacteria in hot springs. But evolution can only modify what already exists, one small step at a time, with each step needing to work. It is a tinkerer, not an engineer. The vertebrate eye has its nerve fibres and blood vessels in front of the light-sensitive cells, so they must pass back through the retina, leaving a <b>blind spot</b>. The octopus eye, which evolved separately, is wired the other way round and has no blind spot. Adaptations are also limited by trade-offs (a bigger brain needs more energy and a bigger birth canal), by how development works, and by genes affecting several traits at once.</p>

<h3>4. How new species form</h3>
<p>A <b>species</b>, for sexually reproducing organisms, is usually defined as a group whose members can interbreed and produce fertile offspring. New species arise when populations become <b>reproductively isolated</b>, so their gene pools evolve separately. The commonest route is <b>allopatric</b> speciation: a population is split by a geographic barrier, such as a mountain range, river or sea, and the parts diverge by selection and drift until, even if they meet again, they can no longer interbreed successfully. Speciation without geographic separation (<b>sympatric</b>) is rarer, but common in plants through <b>polyploidy</b>: an error in cell division doubles the chromosome number, and the new plant cannot produce fertile offspring with its parents' species, becoming a new species in a single generation.</p>
<p>The barriers to interbreeding come in two kinds. <b>Before fertilisation</b>: breeding at different times, different courtship behaviour, incompatible body parts. <b>After fertilisation</b>: hybrids that die or are sterile. A mule, from a horse and a donkey, is healthy but sterile, because its parents' chromosomes (64 and 62) cannot pair properly in meiosis.</p>

<h3>5. Reading history from DNA: phylogenetics</h3>
<p>A <b>phylogenetic tree</b> shows how species are related by descent. The key idea is that a group is defined by <b>shared derived traits</b>: new features inherited from a common ancestor. Hair and milk define mammals; a trait inherited from a much older ancestor, like having a backbone, does not distinguish mammals from fish. A group containing an ancestor and all its descendants is a <b>clade</b>. Birds belong inside the reptile clade, as living dinosaurs.</p>
<p>DNA provides vast numbers of traits to compare. Methods range from <b>parsimony</b> (prefer the tree that needs the fewest changes) to statistical methods that find the tree that makes the observed sequences most probable under a model of how DNA changes (maximum likelihood and Bayesian methods). Because neutral differences accumulate at a roughly steady rate (the molecular clock), the branch lengths can be converted into approximate dates, once calibrated with fossils.</p>

<h3>6. Molecular evolution: detecting selection in genes</h3>
<p>Motoo Kimura's <b>neutral theory</b> argued that most changes that become fixed in DNA are neutral, carried by drift rather than selection, while most protein-changing mutations are harmful and removed. This gives a way to detect selection. Compare two species' versions of a gene and count changes that alter the protein (<b>non-synonymous</b>, rate dN) and changes that do not (<b>synonymous</b>, rate dS, per available site). Synonymous changes are mostly neutral, so dS is a baseline.</p>
<ul>
<li>$\frac{dN}{dS}&lt;1$: protein changes are being removed (<b>purifying selection</b>); the protein's function is important and constrained. Most genes are here.</li>
<li>$\frac{dN}{dS}\approx1$: changes are tolerated freely, as in a pseudogene that no longer works.</li>
<li>$\frac{dN}{dS}&gt;1$: protein changes are favoured (<b>positive selection</b>), common in immune genes and in viral proteins under attack from antibodies.</li>
</ul>
<p>New genes often arise by <b>gene duplication</b>: one copy keeps the old job, freeing the other to change. Bacteria also swap genes directly between species (<b>horizontal gene transfer</b>), which is how antibiotic resistance genes spread so fast.</p>

<h3>7. The big patterns</h3>
<p>Over long times, evolution produces recurring patterns. <b>Adaptive radiation</b>: one lineage rapidly diversifies to fill many roles, like Darwin's finches on the Galápagos, the hundreds of cichlid fish species in Africa's great lakes, or mammals after the dinosaurs died out. <b>Mass extinctions</b>: five major events wiped out large fractions of species; current losses are sometimes called a sixth. <b>Convergent evolution</b>: unrelated lineages independently arrive at similar solutions, such as wings in birds, bats and insects, or camera eyes in vertebrates and octopuses. <b>Co-evolution</b>: interacting species evolve in response to each other, as flowers and their pollinators, or hosts and parasites locked in an arms race.</p>

<h3>8. Evolution put to work</h3>
<p>In medicine, evolution explains resistance to antibiotics, antivirals and cancer drugs, guides the yearly choice of flu vaccine strains (by predicting which variants will spread), and suggests treatments that slow resistance, such as drug combinations. In engineering, <b>directed evolution</b> applies selection in the lab: make many random variants of an enzyme, keep the best, repeat. Frances Arnold used it to create enzymes for industrial chemistry, sharing the 2018 Nobel Prize in Chemistry. In conservation, keeping enough genetic diversity in small populations protects them from inbreeding and helps them adapt.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the sickle-cell balance</b><p>Suppose malaria reduces AA fitness by 15% ($s=0.15$) and SS fitness is reduced by 80% ($t=0.8$, with some medical care). What equilibrium allele frequency and carrier frequency are expected?</p>
<p>$q^*=\frac{0.15}{0.15+0.8}\approx0.16$. Carriers: $2pq=2\times0.84\times0.16\approx0.27$. About 27% of people would be carriers. If malaria were eliminated ($s=0$), the allele would no longer be favoured in carriers and would slowly decline.</p></div>

<div class="ex"><b>Example 2: reading dN/dS</b><p>Three genes compared between humans and mice give dN/dS of 0.05, 1.0 and 2.5. Interpret each.</p>
<p>0.05: strong purifying selection; almost all protein changes were harmful and removed (a core housekeeping protein). 1.0: no constraint; possibly a pseudogene. 2.5: positive selection; protein changes have been repeatedly favoured, typical of a gene in an arms race, such as an immune receptor that recognises pathogens.</p></div>

<div class="ex"><b>Example 3: why drug combinations work</b><p>A patient carries $10^{10}$ HIV particles, and each drug's resistance mutation arises at about $10^{-5}$ per virus. How many viruses resistant to one drug exist already? To three drugs at once?</p>
<p>One drug: $10^{10}\times10^{-5}=10^5$ resistant viruses already present, so a single drug fails quickly. Three drugs: $10^{-15}$ per virus, so $10^{10}\times10^{-15}=10^{-5}$: almost certainly none. Triple therapy turned HIV from a fatal disease into a manageable one, by making resistance arithmetically improbable.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking evolution produces perfect designs.</b> It tinkers with what exists, under trade-offs and historical constraints, producing designs that are good enough rather than optimal.</p>
<p><b>Thinking harmful alleles must disappear.</b> They can persist through heterozygote advantage, by hiding in carriers, or by being constantly re-created by mutation.</p>
<p><b>Reading phylogenetic trees as ladders.</b> Living species are cousins at the tips of branches; none is the ancestor of another living species.</p>
<p><b>Confusing homology and analogy.</b> Homologous traits share an ancestral origin; analogous traits look or work alike but evolved separately.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does heterozygote advantage maintain an allele at an intermediate frequency?</li>
<li>Why do vertebrates have a blind spot while octopuses do not?</li>
<li>Why is geographic separation the commonest route to new species?</li>
<li>Why are synonymous changes a useful baseline for detecting selection?</li>
<li>Why do bacteria evolve antibiotic resistance faster than mutation alone would suggest?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A gene has dN/dS = 0.1 across mammals. What does that suggest?</p><details><summary>Show solution</summary><p>Strong purifying selection: protein-changing mutations are usually removed, so the function is important and conserved.</p></details></div>
<div class="prob"><p>Why do combination therapies slow resistance in HIV and tuberculosis?</p><details><summary>Show solution</summary><p>A pathogen must carry several resistance mutations at once to survive, which is far less likely than carrying one.</p></details></div>
<div class="prob"><p>Are bat wings and bird wings homologous or analogous?</p><details><summary>Show solution</summary><p>As forelimbs, homologous (shared ancestry among four-limbed vertebrates); as wings, analogous (flight evolved independently).</p></details></div>
<div class="prob"><p>With $s=0.1$ and $t=0.9$, what is the equilibrium frequency of a heterozygote-advantage allele?</p><details><summary>Show solution</summary><p>$q^*=\frac{0.1}{0.1+0.9}=0.1$.</p></details></div>
<div class="prob"><p>A lizard population on a mainland and one on an island have been separated for a million years. They now produce hybrids that are healthy but sterile. Are they separate species, and what kind of barrier is this?</p><details><summary>Show solution</summary><p>Yes, by the biological species definition. Sterile hybrids are a barrier after fertilisation, arising during allopatric separation.</p></details></div>
<div class="prob"><p>Why is having a backbone not useful for deciding whether a whale is more closely related to a fish or to a cow?</p><details><summary>Show solution</summary><p>All three share it from an older common ancestor; it is not a shared derived trait of any subgroup. Traits such as hair (vestigial in whales), milk and lungs group whales with cows.</p></details></div>
<div class="prob"><p>A plant species with 14 chromosomes gives rise to a new plant with 28 chromosomes after a cell division error. Why might this be a new species immediately?</p><details><summary>Show solution</summary><p>Crosses with the parent species give offspring with an odd chromosome set (21), which cannot pair properly in meiosis and are sterile; the polyploid is reproductively isolated at once.</p></details></div>
<div class="prob"><p>Directed evolution of an enzyme runs 10 rounds, each improving activity by 40%. What is the total improvement?</p><details><summary>Show solution</summary><p>$1.4^{10}\approx29$-fold.</p></details></div>
</div>
''', ['d4-13', 'd4-2'])
