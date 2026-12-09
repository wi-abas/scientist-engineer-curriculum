L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-10', 'Foundation', r'''
<p>DNA and RNA are written with four letters. Proteins are written with twenty. How does a four-letter alphabet spell out a twenty-letter one? If each RNA letter stood for one amino acid, there would only be 4 possibilities. Pairs of letters give $4^2=16$: still not enough. Triplets give $4^3=64$: more than enough. In the early 1960s, experiments confirmed that this is exactly how life does it: the message is read three letters at a time, with no gaps, and each three-letter word, a <b>codon</b>, stands for one amino acid or "stop". This lesson explains how the cell translates that code into protein, who actually holds the dictionary, how fast and how accurately it works, and why many antibiotics and mRNA vaccines work.</p>

<h2>Core ideas</h2>

<h3>1. The genetic code</h3>
<p>Each codon of three nucleotides in an mRNA specifies one amino acid or a stop signal. Of the 64 codons, 61 code for amino acids and 3 (UAA, UAG, UGA) mean "stop". AUG, which codes for methionine, also serves as the usual <b>start</b> signal.</p>
<p>With 61 codons and only 20 amino acids, most amino acids have several codons: the code is <b>redundant</b> (or "degenerate"). The synonyms usually differ only in the third letter: alanine is GCU, GCC, GCA or GCG. So many changes to the third letter are <b>silent</b>, leaving the protein unchanged. The code is also arranged so that common errors are often mild: codons for oily amino acids tend to have U in the middle position, so a mistake in the first or third letter usually swaps one oily amino acid for another. The code is almost universal, from bacteria to humans, with small variations, for example in mitochondria.</p>
<p>Because the code has no punctuation between codons, where reading starts sets the <b>reading frame</b>. The sequence AUGGCAUUU read from the first letter gives AUG GCA UUU; read from the second it gives UGG CAU UU..., a completely different message. Inserting or deleting a number of nucleotides not divisible by 3 shifts the frame (a <b>frameshift</b>), garbling every codon downstream, usually until a stop codon appears by chance.</p>

<h3>2. Who really translates: the tRNA and its charger</h3>
<p>Nothing in the shape of a codon resembles the amino acid it stands for. The link is made by adaptor molecules, <b>transfer RNAs (tRNAs)</b>. Each tRNA is a small RNA, about 76 nucleotides, folded into an L shape. At one end it has three bases, the <b>anticodon</b>, which pair with a codon on the mRNA. At the other end it carries an amino acid.</p>
<p>So the real dictionary lies in the enzymes that load the right amino acid onto each tRNA: the <b>aminoacyl-tRNA synthetases</b>, one for each amino acid. Each recognises its own tRNAs and its own amino acid, and joins them using energy from ATP. If a synthetase loaded the wrong amino acid, the ribosome would never know: it checks only codon–anticodon pairing. So synthetases proofread. Isoleucine and valine, for example, differ by a single CH₂ group. The isoleucine synthetase's active site rejects anything bigger than isoleucine, and a second "editing" site, too small for isoleucine, catches and removes valine that slipped through. This "double sieve" brings mistakes down to about 1 in 50 000.</p>
<p>A tRNA can often read more than one codon, because the third base of the codon pairs loosely with the first base of the anticodon (<b>wobble</b>). That is why cells need only about 40 kinds of tRNA, not 61.</p>
<!--fig-->

<h3>3. The ribosome: a machine built of RNA</h3>
<p>The <b>ribosome</b> has two subunits, made of rRNA and many proteins. The small subunit holds the mRNA and checks codon–anticodon pairing; the large subunit joins amino acids. There are three tRNA sites: the <b>A site</b> (where a new aminoacyl-tRNA arrives), the <b>P site</b> (holding the tRNA attached to the growing chain) and the <b>E site</b> (exit). When the first atomic structures of the ribosome appeared in 2000, they showed that the active site where peptide bonds form contains only RNA, no protein. The ribosome is a ribozyme, a surviving piece of the RNA world.</p>

<h3>4. Three stages of translation</h3>
<ol>
<li><b>Initiation.</b> In eukaryotes, the small subunit binds the 5′ cap and scans along the mRNA to the first AUG in a good surrounding sequence. In bacteria, it binds a short sequence (the Shine–Dalgarno sequence) just before the start codon. A special initiator tRNA carrying methionine pairs with AUG, and the large subunit joins.</li>
<li><b>Elongation.</b> A tRNA carrying its amino acid enters the A site, if its anticodon matches. The ribosome transfers the whole growing chain from the tRNA in the P site onto the new amino acid, forming a peptide bond. Then the ribosome shifts one codon along (<b>translocation</b>), moving the tRNAs from A to P and P to E, and the empty tRNA leaves. The cycle repeats at about 5–20 amino acids per second.</li>
<li><b>Termination.</b> When a stop codon reaches the A site, no tRNA matches it. Instead, a <b>release factor</b> protein binds and cuts the finished chain free, and the subunits separate.</li>
</ol>
<p>Many ribosomes translate the same mRNA at once, spaced along it like beads (a <b>polysome</b>), multiplying output.</p>

<h3>5. The cost and the accuracy</h3>
<p>Protein synthesis is expensive. Each amino acid costs the equivalent of 4 high-energy phosphate bonds: 2 to charge the tRNA (ATP is split to AMP, releasing two phosphates) and 2 GTP for delivering the tRNA and moving the ribosome. A 300-amino-acid protein costs about 1200, and a growing bacterium spends most of its energy budget on making protein.</p>
<p>Some of that energy buys accuracy. When a tRNA arrives, the ribosome does not accept it at once: a pause lets poorly matched tRNAs fall off before the GTP is spent, and a second check follows. The overall error rate is about 1 in $10^4$ amino acids. Is that good enough? The chance that a protein of $n$ amino acids is made with no errors at all is $(1-10^{-4})^n\approx e^{-n/10^4}$. For 300 amino acids, about 97% of molecules are perfect. For a 3000-amino-acid protein, only 74%. Accuracy limits how long proteins can usefully be, and a cell that made errors ten times more often would struggle to make large proteins at all.</p>
<!--fig-->

<h3>6. After the ribosome</h3>
<p>A new chain must fold, often with help from <b>chaperone</b> proteins that prevent it from clumping before it reaches its shape. Signal sequences send it to the right place (the ER, mitochondria, nucleus). Many proteins are then modified: phosphate groups added to switch them on or off, sugar chains added in the ER and Golgi, a small protein tag called ubiquitin attached to mark them for destruction, disulfide bonds formed, or pieces cut off. Insulin, for example, is made as a longer precursor, proinsulin, and becomes active only after a middle segment is removed. More than 400 kinds of such modification are known.</p>

<h3>7. Antibiotics and mRNA medicines</h3>
<p>Bacterial ribosomes (70S) differ enough from ours (80S) to be selective targets. Tetracyclines block the A site so tRNAs cannot enter; aminoglycosides such as streptomycin distort the decoding site so the ribosome misreads codons; macrolides such as erythromycin block the tunnel through which the new chain leaves; chloramphenicol blocks peptide bond formation. Some side effects arise because our mitochondrial ribosomes resemble bacterial ones.</p>
<p><b>mRNA vaccines</b> deliver an engineered mRNA, wrapped in tiny fat particles, that cells translate into a viral protein, training the immune system. A key advance, recognised by the 2023 Nobel Prize, was replacing uridine with a modified form, which stops cells from treating the mRNA as an invading virus and lets it be translated much more.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: translating a message</b><p>Translate 5′-GCAUGGCUUGGAAAUAGCC-3′, given GCU = Ala, UGG = Trp, AAA = Lys.</p>
<p>First find the start codon: AUG begins at the third letter. Reading from it in triplets: AUG GCU UGG AAA UAG. That gives Met–Ala–Trp–Lys, then UAG = stop. The letters before AUG and after the stop are not translated (they are the untranslated regions, which help control translation).</p></div>

<div class="ex"><b>Example 2: three kinds of point mutation</b><p>In the message AUG GCU UGG AAA UAG, what happens if (a) GCU becomes GCC, (b) UGG becomes UGA, (c) an extra G is inserted after AUG?</p>
<p>(a) GCC is also alanine: a <b>silent</b> mutation, same protein. (b) UGA is a stop codon: a <b>nonsense</b> mutation, giving a two-amino-acid stub. In human cells, mRNAs with such premature stops are usually detected and destroyed (nonsense-mediated decay). (c) The frame shifts: AUG GGC UUG GAA AUA G..., giving Met–Gly–Leu–Glu–Ile and onward to whatever stop appears by chance: a <b>frameshift</b>, which usually destroys the protein entirely.</p></div>
<!--fig-->

<div class="ex"><b>Example 3: how long does it take?</b><p>A ribosome translates at 10 amino acids per second. How long to make a 500-amino-acid protein? If ribosomes start on the mRNA every 3 seconds, how many proteins per minute does one mRNA produce?</p>
<p>500 / 10 = 50 s per protein. But many ribosomes travel along together; once the line is full, a finished protein comes off every 3 seconds: 20 per minute from one mRNA. The polysome works like an assembly line: the time per item is set by spacing, not by the length of the line.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking the ribosome knows which amino acid goes with which codon.</b> It only checks codon–anticodon pairing. The synthetases, which load the tRNAs, implement the code.</p>
<p><b>Starting to translate at the first letter of the mRNA.</b> Translation starts at the start codon (usually the first AUG in a good context); the letters before it are not translated.</p>
<p><b>Thinking every single-letter change alters the protein.</b> Many third-position changes are silent, thanks to redundancy.</p>
<p><b>Counting the stop codon as an amino acid.</b> A 300-amino-acid protein needs 900 coding nucleotides plus 3 for the stop codon.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why would a two-letter code be impossible with four nucleotides and 20 amino acids?</li>
<li>Why is the aminoacyl-tRNA synthetase's accuracy so critical?</li>
<li>Why is a single-nucleotide insertion usually worse than a single-nucleotide substitution?</li>
<li>What evidence shows the ribosome is a ribozyme?</li>
<li>How does error rate limit the length of proteins a cell can usefully make?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Translate 5′-AUG GCU UGG AAA UAG-3′ (Ala = GCU, Trp = UGG, Lys = AAA).</p><details><summary>Show solution</summary><p>Met–Ala–Trp–Lys–stop.</p></details></div>
<div class="prob"><p>A mutation changes UGG to UGA. What type of mutation is it, and what is its likely effect?</p><details><summary>Show solution</summary><p>A nonsense mutation: a premature stop codon, giving a truncated protein (and the mRNA is often destroyed by nonsense-mediated decay).</p></details></div>
<div class="prob"><p>How many nucleotides of coding sequence encode a 300-amino-acid protein?</p><details><summary>Show solution</summary><p>$300\times3=900$, plus 3 for the stop codon: 903.</p></details></div>
<div class="prob"><p>A deletion removes three consecutive nucleotides from the middle of a coding sequence. What happens to the protein?</p><details><summary>Show solution</summary><p>The frame is preserved: the protein loses one amino acid (or two neighbouring codons are merged into one), but everything downstream is read correctly. This is the most common cystic fibrosis mutation (ΔF508).</p></details></div>
<div class="prob"><p>How many high-energy phosphate bonds does it cost to make a 100-amino-acid protein?</p><details><summary>Show solution</summary><p>About 4 per amino acid: 400 (a few more for initiation and termination).</p></details></div>
<div class="prob"><p>With an error rate of $10^{-4}$ per amino acid, what fraction of 1000-amino-acid proteins are made without any error?</p><details><summary>Show solution</summary><p>$e^{-1000/10^4}=e^{-0.1}\approx0.90$, so about 90%.</p></details></div>
<div class="prob"><p>Why does tetracycline harm bacteria much more than human cells?</p><details><summary>Show solution</summary><p>It binds the A site of bacterial 70S ribosomes much more strongly than human 80S cytoplasmic ribosomes (and bacteria actively take it up).</p></details></div>
<div class="prob"><p>Why are about 40 kinds of tRNA enough to read 61 codons?</p><details><summary>Show solution</summary><p>Wobble pairing at the codon's third position lets one tRNA anticodon pair with several synonymous codons.</p></details></div>
</div>
''', ['d4-9'])
