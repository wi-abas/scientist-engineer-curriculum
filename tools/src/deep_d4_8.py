L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-8', 'Foundation', r'''
<p>Each of your cells holds about two metres of DNA, packed into a nucleus a few micrometres across: like fitting 40 km of fishing line into a tennis ball. Before a cell divides, it copies all of it, 6 billion letters, in a few hours, making roughly one mistake per billion letters. No human copying process comes close. How is this possible? The answer begins with the shape of the molecule. When Watson and Crick saw the double helix in 1953, they noted, with famous understatement, that the pairing they proposed "immediately suggests a possible copying mechanism". This lesson shows why the structure makes copying almost automatic, and how the cell's machinery handles the difficulties that remain.</p>

<h2>Core ideas</h2>

<h3>1. The building block: the nucleotide</h3>
<p>DNA (deoxyribonucleic acid) is a long chain of units called <b>nucleotides</b>. Each nucleotide has three parts: a sugar (deoxyribose), a phosphate group, and one of four <b>bases</b>: adenine (A), guanine (G), cytosine (C) and thymine (T). A and G are larger, two-ring bases called <b>purines</b>; C and T are smaller, one-ring <b>pyrimidines</b>.</p>
<p>Nucleotides join through their sugars and phosphates: the phosphate links the carbon numbered 3′ ("three prime") on one sugar to the 5′ carbon on the next. This gives the chain a sugar–phosphate backbone with bases sticking out, and a direction: one end has a free 5′ phosphate, the other a free 3′ –OH group. Sequences are written from the 5′ end to the 3′ end, like reading left to right. The order of bases along the chain is the genetic information.</p>

<h3>2. The double helix and why the bases pair</h3>
<p>Two strands wind around each other in a right-handed double helix, with backbones on the outside and bases stacked in the middle, about 0.34 nm apart and 10.5 base pairs per turn. Each base pairs with one on the opposite strand: A always with T, G always with C. Why these pairs? Two reasons fit together. First, size: a purine always pairs with a pyrimidine, so every pair is the same width, and the helix is uniform along its length. Second, hydrogen bonds: A and T have donor and acceptor atoms placed to form two hydrogen bonds; G and C form three. A–C or G–T would put atoms in the wrong places. G–C pairs, with three bonds, hold slightly more tightly, so GC-rich DNA needs more heat to separate.</p>
<p>The two strands run in opposite directions (<b>antiparallel</b>): one 5′→3′, the other 3′→5′. And they are <b>complementary</b>: the sequence of one determines the other. That is the key. Each strand carries all the information needed to rebuild its partner. It also explains <b>Chargaff's rule</b>, observed before the structure was known: in any double-stranded DNA, the amount of A equals T and G equals C.</p>
<p>The bases are not hidden completely. The helix has two grooves, a wide major groove and a narrow minor groove, where the edges of the base pairs are exposed. Proteins that control genes read the sequence through these grooves without unwinding the DNA.</p>

<h3>3. Packing two metres into a nucleus</h3>
<p>The human genome has about 3.1 billion base pairs per set of chromosomes. At 0.34 nm per pair, that is about 1 m; with two sets per cell (one from each parent), about 2 m. The DNA is wrapped around protein spools called <b>histones</b>: about 147 base pairs per spool, forming units called <b>nucleosomes</b>, which coil and loop further into <b>chromatin</b>. The packing is not just storage: tightly packed regions are hard for the cell's machinery to reach, so packing also helps decide which genes are used.</p>

<h3>4. Copying: semi-conservative replication</h3>
<p>If each strand can rebuild its partner, then copying can work by separating the two strands and building a new partner for each. Each new double helix would then have one old strand and one new one: <b>semi-conservative</b> replication.</p>
<p>In 1958, Matthew Meselson and Franklin Stahl tested this. They grew bacteria for many generations with heavy nitrogen (¹⁵N), which ends up in DNA, then switched them to normal light nitrogen (¹⁴N). DNA from each generation was spun in a centrifuge in a dense salt solution, where molecules settle according to their density. After one generation, all the DNA had intermediate density: a single band halfway between heavy and light. After two generations, there were two bands of equal size: intermediate and light. That is exactly what semi-conservative copying predicts (each heavy strand stays paired with one new light strand) and rules out the alternatives, such as the old double helix staying intact, which would have given separate heavy and light bands after one generation.</p>
<!--fig-->

<h3>5. The machinery and its one-way rule</h3>
<p>Replication starts at sites called <b>origins</b>. An enzyme called <b>helicase</b> unzips the two strands, making a Y-shaped <b>replication fork</b>. Proteins coat the single strands to keep them apart, and <b>topoisomerases</b> cut and rejoin DNA ahead of the fork to relieve the twisting that unwinding causes (several antibiotics and anticancer drugs block these enzymes).</p>
<p><b>DNA polymerase</b> builds the new strand by reading the template and adding the matching nucleotide. It has two strict limits. It can only add to an existing 3′ end, so new DNA always grows 5′→3′. And it cannot start a chain from nothing, so an enzyme called <b>primase</b> first lays down a short RNA <b>primer</b>.</p>
<p>Why the one-way rule? The energy to form each new link comes from the incoming nucleotide, which arrives as a triphosphate and releases two phosphates as it joins. If chains could grow the other way, the energy-carrying triphosphate would sit on the growing end instead. When proofreading removed a wrong last nucleotide, it would remove the energy source too and stall the chain. Growing 5′→3′ means each new nucleotide brings its own energy, and errors can be cut out freely.</p>
<p>The consequence is an awkward asymmetry. The two template strands run in opposite directions, but the fork moves one way. On one strand, the <b>leading strand</b>, polymerase simply follows the fork, making DNA continuously. On the other, the <b>lagging strand</b>, it must work backwards, away from the fork, in short pieces (<b>Okazaki fragments</b>, 100–200 nucleotides in humans), each with its own primer, starting again each time the fork opens up more template. Later, the RNA primers are removed and replaced with DNA, and <b>DNA ligase</b> seals the gaps.</p>
<!--fig-->

<h3>6. Speed: why many origins are needed</h3>
<p>In the bacterium <i>E. coli</i>, the circular genome of 4.6 million base pairs has one origin, and two forks move in opposite directions at about 1000 nucleotides per second each. Time: $\frac{4.6\times10^6}{2\times1000}\approx2300$ s, about 40 minutes. Human forks are slower, about 50 nucleotides per second, because they must move through chromatin. A single origin on a 3.1 billion base pair genome would take $\frac{3.1\times10^9}{2\times50}\approx3\times10^7$ s, about a year. Instead, human cells start replication at tens of thousands of origins, finishing in about 8 hours.</p>

<h3>7. Accuracy: three layers of checking</h3>
<p>Base pairing alone would allow about 1 error in $10^5$ nucleotides. Accuracy comes from three independent checks, and their error rates multiply.</p>
<ul>
<li><b>Selection:</b> the polymerase's active site fits a correct base pair snugly; a mismatched pair has the wrong shape and is usually rejected. About 1 in $10^5$ errors slip through.</li>
<li><b>Proofreading:</b> if a wrong nucleotide is added, the mismatched end does not sit properly, and the polymerase's own "backspace" activity (a 3′→5′ exonuclease) removes it. This catches about 99%, bringing errors to about 1 in $10^7$.</li>
<li><b>Mismatch repair:</b> after the fork passes, other proteins scan for mismatches, work out which strand is new, and fix it. This catches another 99–99.9%, reaching about 1 in $10^9$ to $10^{10}$.</li>
</ul>
<p>Inherited defects in mismatch repair raise the mutation rate and cause Lynch syndrome, a predisposition to colon and other cancers.</p>
<!--fig-->

<h3>8. The end problem and telomeres</h3>
<p>On the lagging strand, the last primer at the very end of a linear chromosome leaves a gap that cannot be filled, because there is no DNA beyond it to start from. So linear chromosomes get a little shorter with each division. Chromosome ends are capped with <b>telomeres</b>: thousands of repeats of the short sequence TTAGGG, which carry no genes and can be lost safely for a while. The enzyme <b>telomerase</b>, which carries its own RNA template, extends telomeres in stem cells and germ cells. Most body cells have little telomerase, so after many divisions their telomeres run short and they stop dividing. Most cancers switch telomerase back on, which is part of how they divide indefinitely.</p>

<h3>9. PCR: replication in a test tube</h3>
<p>The polymerase chain reaction (PCR) uses the same rules to copy a chosen stretch of DNA billions of times. Heating to about 95 °C separates the strands. Cooling lets two short synthetic primers bind on either side of the target, one on each strand. A heat-stable DNA polymerase, from bacteria that live in hot springs, then extends each primer. Each cycle doubles the target, so 30 cycles give $2^{30}\approx10^9$ copies. In quantitative PCR, the more target there was to begin with, the fewer cycles it takes to reach a detectable amount: each cycle earlier means twice as much starting material.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the complementary strand</b><p>Write the strand complementary to 5′-GATTACA-3′, in the standard 5′→3′ direction.</p>
<p>Pair each base: G→C, A→T, T→A, T→A, A→T, C→G, A→T, giving 3′-CTAATGT-5′ (written below the original, it runs backwards). Reversed to read 5′→3′: 5′-TGTAATC-3′. This "reverse complement" is how the other strand is always written in sequence databases.</p></div>

<div class="ex"><b>Example 2: Meselson–Stahl after three generations</b><p>Starting with all-heavy (¹⁵N) DNA, what fraction of DNA molecules is intermediate and what fraction light after three generations in ¹⁴N?</p>
<p>The two original heavy strands never break up; each always sits in a different molecule, paired with a light strand. After 3 generations there are $2^3=8$ molecules per original molecule, of which 2 are intermediate (each containing one original strand) and 6 are light. So 25% intermediate, 75% light, and no fully heavy DNA ever.</p></div>

<div class="ex"><b>Example 3: errors per division</b><p>A human cell copies about $6.2\times10^9$ base pairs per division with an error rate of $10^{-9.5}$ (about $3\times10^{-10}$) per base. How many new mutations does each division add?</p>
<p>$6.2\times10^9\times3\times10^{-10}\approx2$. A couple of new mutations per division. Over the roughly $10^{16}$ cell divisions in a lifetime, that adds up, which is part of why cancer risk rises with age.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Forgetting that strands are antiparallel.</b> The complement of a strand must be read in reverse to be written 5′→3′.</p>
<p><b>Thinking the lagging strand is made 3′→5′.</b> Both strands are made 5′→3′. The lagging strand is made in pieces because of that rule.</p>
<p><b>Thinking proofreading alone gives the final accuracy.</b> Three layers multiply: selection, proofreading and mismatch repair.</p>
<p><b>Expecting Chargaff's rule to say A = G.</b> It says A = T and G = C. The amount of A and G can differ widely between species.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a purine–pyrimidine pairing rule make the helix a uniform width?</li>
<li>What did Meselson and Stahl's result after one generation rule out?</li>
<li>Why does DNA polymerase need a primer, and why is the primer RNA?</li>
<li>Why would one origin per chromosome be too slow for human cells?</li>
<li>Why do most cancers reactivate telomerase?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Write the complementary strand of 5′-ATGCCGTA-3′, in the 5′→3′ direction.</p><details><summary>Show solution</summary><p>Pairing gives 3′-TACGGCAT-5′; reversed, 5′-TACGGCAT-3′ (this sequence happens to read the same both ways). This is the reverse complement.</p></details></div>
<div class="prob"><p>DNA is 30% A. What are the percentages of T, G and C?</p><details><summary>Show solution</summary><p>T 30% (Chargaff's rule), leaving 40% for G and C: 20% each.</p></details></div>
<div class="prob"><p>In qPCR, sample A crosses the detection threshold at cycle 20 and sample B at cycle 23. How much more target did A start with?</p><details><summary>Show solution</summary><p>$2^3=8$ times more (assuming each cycle doubles the target).</p></details></div>
<div class="prob"><p>AZT, an HIV drug, is a nucleotide analogue that lacks a 3′-OH group. How does it work?</p><details><summary>Show solution</summary><p>Once the viral polymerase (reverse transcriptase) adds it, no further nucleotide can be attached, because there is no 3′-OH to link to: chain termination.</p></details></div>
<div class="prob"><p>How long is the DNA of one human chromosome of 150 million base pairs, stretched out?</p><details><summary>Show solution</summary><p>$1.5\times10^8\times0.34$ nm $=5.1\times10^7$ nm $\approx5$ cm.</p></details></div>
<div class="prob"><p>A double-stranded DNA sample has 40% GC. Another has 60% GC. Which separates (melts) at the higher temperature, and why?</p><details><summary>Show solution</summary><p>The 60% GC sample: G–C pairs have three hydrogen bonds and stack more strongly, so more heat is needed to separate the strands.</p></details></div>
<div class="prob"><p>A bacterium has a 6 million base pair circular genome with one origin, and forks move at 800 nucleotides per second. How long does replication take?</p><details><summary>Show solution</summary><p>Two forks: $\frac{6\times10^6}{2\times800}=3750$ s, about an hour.</p></details></div>
<div class="prob"><p>A polymerase lacking proofreading makes errors at 1 in $10^5$. With mismatch repair catching 99.9% of what remains, what is the final error rate?</p><details><summary>Show solution</summary><p>$10^{-5}\times10^{-3}=10^{-8}$ per base: 100 times worse than a cell with proofreading too.</p></details></div>
</div>
''', ['d3-23'])
