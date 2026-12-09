import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

CODE = html.escape('''from Bio.Seq import Seq
s = Seq("ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG")
print(s.reverse_complement())     # CTATCGGGCACCCTTTCAGCGGCCCATTACAATGGCCAT
print(s.translate(to_stop=True))  # MAIVMGR
gc = (s.count("G") + s.count("C")) / len(s)   # 22/39 = 0.564''')

add('d8-3', 'Foundation', r'''
<p>Someone hands you a 39-letter string: ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG. It came from a bacterium. Does it contain instructions for a protein? Which protein? Is there a spot where a regulatory protein might grab it? You cannot ask the cell; all you have is the letters. Yet with a handful of simple string operations, plus some counting and probability, you can answer each question, and the same operations scale to a 3-billion-letter human genome. This lesson builds them one at a time: why DNA must be read on two strands and in three frames, how a gene is spotted, how a fuzzy pattern like a binding site is scored, and how to tell whether a pattern is meaningful or just the chance you would expect from random letters.</p>

<h2>Core ideas</h2>

<h3>1. Two strands, read in opposite directions</h3>
<p>DNA is a double helix: two strands held together by base pairs, A always with T and G always with C. Each strand has a direction, written 5′ to 3′ (from the chemical ends of the sugar backbone), and the two strands run in opposite directions. Enzymes that copy or read DNA always move 5′ to 3′ along the new strand. So the "other strand" of a sequence is not just its complement but its complement read backwards: the <b>reverse complement</b>.</p>
<p>Take ATGCGT. Complement each base (A↔T, G↔C): TACGCA. Now reverse it, because the partner strand runs the other way: ACGCAT. That is the sequence a cell would read on the opposite strand. Since a gene or a binding site can sit on either strand, every search in bioinformatics is done twice: on the sequence and on its reverse complement.</p>
<p>Some sequences equal their own reverse complement. GAATTC complements to CTTAAG, which reversed is GAATTC again. Such <b>palindromic</b> sites are favourites of proteins that bind as symmetric pairs, such as the restriction enzyme EcoRI, which cuts exactly at GAATTC.</p>

<h3>2. Composition: GC content and k-mers</h3>
<p>The simplest summary of a sequence is how often each letter appears. <b>GC content</b> is the fraction of G plus C. Our 39-letter string has 22 G or C, so GC content is $22/39=56\%$. It matters because G–C pairs are held by three hydrogen bonds against two for A–T, so GC-rich DNA melts at higher temperature, and because sequencing machines and PCR amplify very GC-rich or very GC-poor stretches less evenly. GC content also varies between species and along a genome, so a stretch with odd composition can betray foreign DNA picked up from another organism.</p>
<p>A step up is to count every substring of length $k$, called a <b>k-mer</b>. ATGGC contains the 3-mers ATG, TGG, GGC. A sequence of length $n$ has $n-k+1$ k-mers. k-mer counts are a fingerprint: they estimate genome size from raw reads, build genome assemblies, detect contamination and compare samples without any alignment.</p>

<h3>3. Reading frames and open reading frames</h3>
<p>The ribosome reads messenger RNA three bases at a time; each triplet, a <b>codon</b>, specifies one amino acid through the genetic code. ATG codes for methionine and also marks the usual start; TAA, TAG and TGA are <b>stop codons</b> that end the protein. But where does counting start? The string could be cut into triplets starting at position 1, 2 or 3. These are the three <b>reading frames</b>, and the reverse complement has three more, so there are six frames in all.</p>
<p>Translate our sequence in frame 1: ATG GCC ATT GTA ATG GGC CGC TGA gives M A I V M G R and then a stop. That stretch from a start codon to the next in-frame stop is an <b>open reading frame</b> (ORF): a candidate protein-coding region. Frame 2 begins TGG CCA TTG TAA..., which hits a stop after only three codons.</p>
<p>Why are long ORFs evidence of a real gene? Count. In random sequence, each codon is a stop with probability $3/64$ (3 of the 64 possible triplets). The chance that 100 codons in a row contain no stop is</p>
$$\left(\tfrac{61}{64}\right)^{100}\approx0.008.$$
<p>So a random frame rarely runs 300 bases without a stop; stops appear on average every $64/3\approx21$ codons. An ORF of 300 codons is overwhelmingly unlikely by chance, which is why bacterial gene finders (such as Prodigal) begin by looking for long ORFs, then refine with start-site signals like the ribosome binding site. In eukaryotes, genes are split by <b>introns</b> (stretches removed from the RNA before translation), so the coding sequence is broken into pieces in the genome and gene finding needs statistical models of exon and intron structure, plus evidence from RNA and protein data.</p>
<!--fig-->

<h3>4. Motifs and why a single string is not enough</h3>
<p>A <b>motif</b> is a short pattern with a function: a site where a transcription factor (a protein that switches genes on or off) binds, a splice site, a protein domain. Real binding sites are fuzzy. Here are four sites for one hypothetical factor:</p>
<p>TATAAT, TATGAT, TACAAT, GATAAT.</p>
<p>No single string matches all four. A <b>consensus</b> takes the commonest letter at each position, TATAAT, but loses the information that position 4 tolerates G while position 2 never varies. Ambiguity codes (IUPAC letters such as R for A or G, Y for C or T, N for any) or regular expressions capture which letters are allowed, but not how strongly each is preferred.</p>
<p>The fix is to count. For each position, tally each letter:</p>
<table><tr><th>pos</th><th>A</th><th>C</th><th>G</th><th>T</th></tr>
<tr><td>1</td><td>0</td><td>0</td><td>1</td><td>3</td></tr>
<tr><td>2</td><td>4</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>3</td><td>0</td><td>1</td><td>0</td><td>3</td></tr>
<tr><td>4</td><td>3</td><td>0</td><td>1</td><td>0</td></tr>
<tr><td>5</td><td>4</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>6</td><td>0</td><td>0</td><td>0</td><td>4</td></tr></table>

<h3>5. The position weight matrix, built step by step</h3>
<p>Turn counts into a scoring rule. Step one: convert to probabilities. With only four examples, a letter never seen would get probability zero and veto every site containing it, which is too harsh. So add a <b>pseudocount</b> of 1 to every cell: the probability of letter $b$ at position $i$ becomes $(n_{ib}+1)/(4+4)$. At position 1, T gets $4/8=0.5$ and A gets $1/8$.</p>
<p>Step two: compare with the background. In random DNA each letter has probability $0.25$. The question "is this a binding site?" compares two explanations, motif or background, so the natural score is the log of their ratio, the <b>log-odds</b>:</p>
$$w_{ib}=\log_2\frac{p_{ib}}{0.25}.$$
<p>A count of 0 gives $\log_2(0.125/0.25)=-1$; 1 gives 0; 3 gives $+1$; 4 gives $\log_2 2.5=1.32$. The result is the <b>position weight matrix</b> (PWM). Step three: because positions are treated as independent, the probability of a whole site is the product of per-position probabilities, and the log of a product is a sum. So a candidate's score is just the sum of its letters' weights.</p>
<p>Score TATAAT: $1+1.32+1+1+1.32+1.32=6.97$. Score TAGAAT: position 3 has G (weight $-1$ instead of $+1$), so $4.97$. Score GCGCGC: G at position 1 is 0, and C, G, C, G, C at positions 2 to 6 each score $-1$, total $-5$. A positive score means the motif explains the string better than background; scanning a genome means sliding this window along both strands and reporting high scorers. Sequence <b>logos</b> draw the same matrix as stacked letters whose heights show how informative each position is. Discovery tools such as MEME find PWMs from sets of sequences; scanners such as FIMO apply them; databases such as JASPAR store them for hundreds of transcription factors.</p>
<!--fig-->

<h3>6. Is a pattern significant? Expected counts</h3>
<p>Every search must ask: how often would this turn up by chance? For a specific 6-letter word in random DNA with equal base frequencies, each position matches with probability $1/4$, so a given window matches with probability $4^{-6}=1/4096$. The human genome has about $3.1\times10^9$ positions per strand, so a fixed 6-mer appears roughly $3.1\times10^9/4096\approx760{,}000$ times on one strand. Finding your motif near a gene therefore proves nothing by itself.</p>
<p>Real DNA is not uniformly random: it has GC biases and over-represented repeats. Better background models shuffle the sequence while keeping its composition (or its dinucleotide counts), or use a <b>Markov model</b> in which each base's probability depends on the previous few bases. The test is always the same idea: compare what you see with what the background would produce.</p>

<h3>7. Proteins have their own sequence analysis</h3>
<p>Once translated, a protein sequence (20 amino-acid letters) can be analysed too. Summing residue masses gives molecular weight; charges give the isoelectric point (the pH where net charge is zero). A sliding-window average of hydrophobicity finds stretches of about 20 oily residues, the signature of a helix crossing a membrane. Short N-terminal signal peptides mark proteins for secretion. Domain databases (Pfam, InterPro) use profile models, the protein cousin of PWMs, to recognise families. Protein language models now predict many such properties directly from sequence.</p>
<pre><code>''' + CODE + r'''</code></pre>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: six frames of a short sequence</b>
<p>For ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG, frame 1 gives MAIVMGR*KGAR* (an asterisk is a stop). The longest stretch starting with M and ending in a stop is MAIVMGR, 7 codons. Frames 2 and 3 contain no in-frame ATG at all. On the reverse complement CTATCGGGCACCCTTTCAGCGGCCCATTACAATGGCCAT, frame 1 reads LSGTLSAAHYNGH with no stop at all, but it is only 13 codons, which random sequence produces easily. Conclusion: with 39 letters, nothing here is long enough to be convincing on its own.</p></div>
<div class="ex"><b>Example 2: scoring candidates with the PWM</b>
<p>Using the matrix from section 5, which of CATAAT and TATGAT is the better site? CATAAT: C at position 1 scores $-1$, the rest $1.32+1+1+1.32+1.32$, total $4.97$. TATGAT: G at position 4 scores 0, total $1+1.32+1+0+1.32+1.32=5.97$. TATGAT wins, because G at position 4 was seen once in the training sites, while C at position 1 never was.</p></div>
<div class="ex"><b>Example 3: is the motif enriched?</b>
<p>An 8-mer occurs 90 times in a 1 Mb region (both strands counted). Expected under uniform random letters: $2\times10^6/4^8=2\times10^6/65{,}536\approx30.5$. Seeing 90, about three times the expectation, hints at enrichment, but first check that the region's GC content matches the 8-mer's composition; a GC-rich word in a GC-rich region would be expected more often.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Complementing without reversing.</b> The partner strand of ATGCGT is ACGCAT, not TACGCA.</li>
<li><b>Searching one strand or one frame.</b> Genes and motifs can lie on either strand and in any of three frames: six frames in all.</li>
<li><b>Treating a consensus as the motif.</b> A consensus string hides which positions are flexible; use a PWM.</li>
<li><b>Using zero probabilities.</b> Without pseudocounts a single unseen letter gives a log-odds of minus infinity.</li>
<li><b>Calling a hit meaningful without a background.</b> Short patterns occur by chance hundreds of thousands of times in a genome.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why is the second strand read as the reverse complement, not just the complement?</li>
<li>Why does a long open reading frame suggest a real gene?</li>
<li>What does a pseudocount protect against?</li>
<li>Why can PWM scores be added across positions?</li>
<li>How would GC-rich DNA change the expected count of the word GGCC?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Write the reverse complement of AACGTTGC.</p><details><summary>Show solution</summary><p>Complement: TTGCAACG. Reverse: GCAACGTT.</p></details></div>
<div class="prob"><p>Expected occurrences of a specific 8-mer in a random 1 Mb sequence, counting both strands?</p><details><summary>Show solution</summary><p>$2\times10^6/4^8\approx30$.</p></details></div>
<div class="prob"><p>Which reading frames must you search to find every possible ORF in a DNA sequence?</p><details><summary>Show solution</summary><p>Six: three on the given strand and three on its reverse complement.</p></details></div>
<div class="prob"><p>Explain why GAATTC matches on both strands at once.</p><details><summary>Show solution</summary><p>Its complement is CTTAAG, which reversed is GAATTC: it is its own reverse complement (a palindrome), so the same site reads identically on both strands.</p></details></div>
<div class="prob"><p>What is the probability that 50 random codons contain no stop codon?</p><details><summary>Show solution</summary><p>$(61/64)^{50}\approx0.091$, about 9%. Short ORFs arise by chance often; long ones rarely.</p></details></div>
<div class="prob"><p>Translate ATGAAATTTGGGTAA.</p><details><summary>Show solution</summary><p>ATG AAA TTT GGG TAA: M K F G, then stop.</p></details></div>
<div class="prob"><p>With the PWM of section 5, score TATAAA.</p><details><summary>Show solution</summary><p>Positions 1–5 give $1+1.32+1+1+1.32=5.64$; A at position 6 scores $-1$; total $4.64$.</p></details></div>
<div class="prob"><p>A sequence is 70% GC. Under an independent-letters model with those frequencies (G and C 0.35 each, A and T 0.15 each), how much more often than in uniform DNA would you expect GGCC?</p><details><summary>Show solution</summary><p>$0.35^4=0.0150$ versus $0.25^4=0.0039$: about 3.8 times more often. Background composition matters.</p></details></div>
</div>
''', ['d8-2', 'd4-10'])
