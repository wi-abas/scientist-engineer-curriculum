L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-2', 'Foundation', r'''
<p>In 1940 penicillin killed almost every <i>Staphylococcus</i> infection it touched. By the late 1950s, most hospital strains shrugged it off. Nobody designed those resistant bacteria, and no bacterium "decided" to resist. Yet within a few years whole populations had changed. The same process, running for four billion years, produced eyes, wings, brains and you. It is evolution by natural selection, and it is the one idea that ties all of biology together. As the geneticist Theodosius Dobzhansky put it, nothing in biology makes sense except in its light. This lesson sets out how life is organised, from molecules to the whole planet, and why selection is not a vague story but an almost mechanical consequence of four simple facts.</p>

<h2>Core ideas</h2>

<h3>1. Levels of organisation and emergence</h3>
<p>Life is organised in nested levels, each built from the one below: atoms, molecules, large molecules (macromolecules such as proteins and DNA), organelles, cells, tissues, organs, organ systems, organisms, populations (one species in one place), communities (all the species in a place), ecosystems (communities plus their physical surroundings) and the biosphere (all life on Earth).</p>
<p>Each level has <b>emergent properties</b>: behaviours that come from how the parts interact, not from any single part. One heart muscle cell twitches; a heart, with millions of cells wired so that their twitches spread in a wave, pumps. A single neuron does not think. A single water molecule is not wet. This is why biology needs study at every level: knowing every molecule in a cell does not, by itself, tell you what the cell will do, and knowing the cell does not tell you how a forest will respond to drought.</p>

<h3>2. What counts as alive</h3>
<p>No single test defines life, but living things share a set of properties: they are made of cells; they use energy and matter (metabolism); they keep their inner conditions stable (homeostasis, such as your body holding 37 °C); they grow and develop; they reproduce; they pass on instructions in DNA (heredity); they respond to their surroundings; and, as populations, they evolve. Viruses sit on the boundary: they carry genes and evolve fast, but have no cells or metabolism of their own and can reproduce only inside a host cell.</p>

<h3>3. One tree of life</h3>
<p>Living things fall into three great groups, called <b>domains</b>. <b>Bacteria</b> and <b>Archaea</b> are <b>prokaryotes</b>: small cells with no nucleus. <b>Eukarya</b> have a nucleus and internal compartments; they include protists, fungi, plants and animals.</p>
<p>Why think they all share one ancestor? Because they share things that did not have to be shared. All life uses DNA, reads it with the same genetic code (the same three-letter "words" stand for the same amino acids in bacteria and in humans), builds proteins from the same 20 amino acids, and uses ATP as energy currency. If life had started separately several times, there is no reason the arbitrary details of the code would match. So all known life descends from a last universal common ancestor, often called LUCA, roughly 4 billion years ago. Two of the eukaryotic organelles, mitochondria and chloroplasts, still carry their own small DNA and bacteria-like ribosomes, because they descend from bacteria that were engulfed by an ancestral cell and kept as partners (<b>endosymbiosis</b>).</p>

<h3>4. Natural selection follows from four facts</h3>
<p>Darwin's argument is a piece of logic, not a guess. Start from four observations.</p>
<ol>
<li>Individuals in a population differ (variation).</li>
<li>Some of those differences are inherited by offspring (heredity).</li>
<li>More offspring are born than can survive and breed (competition): a single cod lays millions of eggs, yet cod numbers stay roughly steady.</li>
<li>Survival and reproduction are not random: some inherited variants do better in a given environment than others.</li>
</ol>
<p>If all four hold, the conclusion is forced: variants that help survival and reproduction leave more copies of themselves, so they become more common in each generation. That is <b>natural selection</b>. Nothing needs to want or plan anything. The environment acts like a filter on variation that arose for other reasons, chiefly random copying errors in DNA (<b>mutation</b>).</p>
<p><b>Small advantages add up fast.</b> Suppose a variant leaves 1% more offspring per generation than the usual type. After $n$ generations, the ratio of variant to usual type has grown by $1.01^n$. To grow 100-fold needs $1.01^n=100$, so $n=\frac{\ln100}{\ln1.01}\approx463$ generations. For bacteria dividing every 20 minutes, that is under a week. For humans, at 25 years a generation, about 12 000 years. Selection is slow for us and very fast for microbes, which is why antibiotic resistance and viral variants appear within our lifetimes.</p>
<!--fig-->
<p>Selection is not the only force. <b>Genetic drift</b> is random change in variant frequencies, strongest in small populations, where chance alone can lose or fix a variant. <b>Migration</b> (gene flow) moves variants between populations, and <b>sexual selection</b> favours traits that win mates, like a peacock's tail. Two points are often misunderstood: evolution acts on <em>populations</em> (an individual does not evolve during its life), and it has no foresight (it cannot prepare a species for a future problem).</p>

<h3>5. The evidence</h3>
<p>Evolution is supported by independent lines of evidence that agree. Fossils show transitional forms in the order predicted, such as fish with limb-like fins and early whales with legs. <b>Homologous structures</b>, such as the same set of arm bones in a human arm, a bat wing and a whale flipper, make sense only as inherited from a shared ancestor and modified. DNA comparisons give the same family tree as anatomy, and differences between species grow with time since they split. Geography matters: island species resemble those of the nearest mainland. And evolution has been watched directly: in Richard Lenski's experiment, <i>E. coli</i> populations have now been followed for more than 75 000 generations, and one evolved the ability to feed on citrate, a new trait.</p>

<h3>6. Why it matters for science and medicine</h3>
<p>Evolution explains drug and antibiotic resistance, the arrival of new viral variants, and cancer, where cells within one tumour compete and the fastest-growing, drug-resistant ones take over. It tells us why results in mice sometimes fail in humans (our lineages split about 80 million years ago) and lets us guess what an unknown human gene does by finding its relatives in yeast or flies: parts of a gene that have stayed unchanged across species for hundreds of millions of years are usually essential, because mutations there were removed by selection.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: how fast resistance takes over</b><p>An infection holds $10^{10}$ bacteria; 1 in $10^8$ carries a resistance mutation. An antibiotic kills every susceptible cell but not the resistant ones, which divide every 30 minutes. How long until the infection is back to $10^{10}$ cells, all resistant?</p>
<p>Survivors: $10^{10}\times10^{-8}=100$ cells. To reach $10^{10}$ they must multiply by $10^8$, which takes $\log_2(10^8)\approx26.6$ doublings, or about 13 hours. Four of Darwin's facts in one day: variation (the rare mutants), heredity (their offspring are resistant), competition (the drug), unequal survival. This is why doctors combine drugs: the chance of one cell already carrying resistance to two drugs at once is about $10^{-8}\times10^{-8}=10^{-16}$, and no infection has that many cells.</p></div>
<!--fig-->

<div class="ex"><b>Example 2: a molecular clock</b><p>Human and chimpanzee DNA differ at about 1.2% of positions, and fossils suggest the lineages split about 6.5 million years ago. Estimate the mutation-fixation rate per position per year.</p>
<p>Changes accumulated along both lineages since the split, so the total time is $2\times6.5\times10^6=1.3\times10^7$ years. Rate $\approx\frac{0.012}{1.3\times10^7}\approx9\times10^{-10}$ per position per year. With this rate, a sequence difference between two other species can be turned into an estimate of when they split. Real clocks are calibrated more carefully, because rates differ between genes and lineages.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>"The bacteria became resistant to survive."</b> Mutations arise at random, before the drug arrives. The drug does not cause resistance; it selects the cells that already had it.</p>
<p><b>Thinking individuals evolve.</b> A person can adapt (get fitter, tan), but those changes are not inherited. Evolution is a change in the makeup of a population across generations.</p>
<p><b>"Survival of the fittest" means strongest.</b> Fitness means leaving more offspring in a given environment. A small, slow, well-camouflaged moth can be the fittest.</p>
<p><b>Thinking humans descended from chimpanzees.</b> Humans and chimpanzees share a common ancestor; both lineages have evolved since.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Give an emergent property of a tissue or organ that none of its cells has.</li>
<li>Why is a shared genetic code strong evidence for a single origin of life?</li>
<li>Which of Darwin's four facts would fail if offspring did not resemble their parents, and what would happen to selection?</li>
<li>Why does drift matter more on a small island than on a continent?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Is a virus alive? Argue both sides using the properties of life.</p><details><summary>Show solution</summary><p>For: it has genetic material, evolves, and reproduces (inside cells). Against: no cells, no metabolism of its own, cannot reproduce independently. It is a boundary case.</p></details></div>
<div class="prob"><p>Explain antibiotic resistance using Darwin's four facts.</p><details><summary>Show solution</summary><p>Bacteria vary (some carry resistance mutations or genes); the trait is inherited; the antibiotic kills most of them; the resistant ones survive and multiply, so the population becomes resistant.</p></details></div>
<div class="prob"><p>Why do human and chimpanzee DNA share about 98.8% identity?</p><details><summary>Show solution</summary><p>They share a recent common ancestor (about 6–7 million years ago), and there has been too little time for many differences to accumulate.</p></details></div>
<div class="prob"><p>A variant gives a 2% reproductive advantage. About how many generations until it is 10 times more common relative to the usual type?</p><details><summary>Show solution</summary><p>$1.02^n=10\Rightarrow n=\frac{\ln10}{\ln1.02}\approx116$ generations.</p></details></div>
<div class="prob"><p>Bacteria double every 20 minutes. Starting from 1 resistant cell, how long until there are a billion?</p><details><summary>Show solution</summary><p>$\log_2(10^9)\approx30$ doublings, so about 10 hours.</p></details></div>
<div class="prob"><p>Why do mitochondria have their own DNA and ribosomes resembling those of bacteria?</p><details><summary>Show solution</summary><p>They descend from bacteria engulfed by an ancestral eukaryotic cell (endosymbiosis), and kept some of their original genes and machinery.</p></details></div>
<div class="prob"><p>A protein region is identical in humans, flies and yeast. What does that suggest about its function?</p><details><summary>Show solution</summary><p>It is probably essential: over hundreds of millions of years, mutations in it were harmful and removed by selection, so it stayed unchanged.</p></details></div>
<div class="prob"><p>Cancer patients often relapse with tumours resistant to the drug they first received. Explain in evolutionary terms.</p><details><summary>Show solution</summary><p>Tumour cells vary genetically. The drug kills the sensitive cells; any resistant ones survive and multiply. The relapsed tumour is the selected, resistant population.</p></details></div>
</div>
''', [])
