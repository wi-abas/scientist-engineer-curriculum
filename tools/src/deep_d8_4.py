L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d8-4', 'Core', r'''
<p>You have just sequenced a gene from a newly discovered bacterium and want to know what it does. Somewhere in public databases, among hundreds of millions of known sequences, there may be a relative whose function was worked out decades ago. But the relative will not be identical: over millions of years letters have been substituted, and some inserted or deleted. How do you line up two sequences that differ in these ways, decide whether their similarity is real ancestry or coincidence, and do it against a billion letters in a few seconds? This lesson derives the answer: a scoring system, an exact algorithm that finds the best alignment by filling in a table, a fast shortcut (BLAST) and a statistic (the E-value) that says how surprised to be.</p>

<h2>Core ideas</h2>

<h3>1. What an alignment is and how to score it</h3>
<p>An <b>alignment</b> writes two sequences one above the other, inserting gap symbols (-) so that letters thought to descend from the same ancestral letter sit in the same column. Each column is a match, a mismatch (a substitution) or a gap (an insertion or deletion, together called an <b>indel</b>). Give each kind of column a score and add them up. With match $+1$, mismatch $-1$, gap $-2$, the alignment ACGT over AC-T scores $1+1-2+1=1$.</p>
<p>The scores are not arbitrary. An alignment score should measure how much more likely the pairing is under "these sequences are related" than under "these are two random strings". For each pair of letters $a,b$, let $q_{ab}$ be how often $a$ and $b$ are seen aligned in trusted alignments of true relatives, and $p_a p_b$ how often they would pair by chance. The score is the log-odds, $s(a,b)=\log\frac{q_{ab}}{p_ap_b}$. Because columns are treated as independent, probabilities multiply, so log-odds add: the alignment score is a sum of column scores. Protein matrices such as <b>BLOSUM62</b> were built exactly this way, from blocks of conserved protein segments. Similar amino acids (leucine and isoleucine, both oily) get positive scores; dissimilar ones (tryptophan and glycine) strongly negative ones.</p>
<p>For gaps, one long indel is a single mutational event, while ten separate one-letter gaps would need ten. So gaps use an <b>affine penalty</b>: a large cost to open a gap plus a small cost for each extra position, for example $-11$ to open and $-1$ per extension.</p>

<h3>2. Why you cannot try every alignment</h3>
<p>Two sequences of length 100 can be aligned in more than $10^{75}$ ways. Listing them is hopeless. The rescue is an observation about the <em>last column</em>. Any alignment of the first $i$ letters of $x$ with the first $j$ letters of $y$ ends in one of three ways: $x_i$ paired with $y_j$; $x_i$ paired with a gap; or a gap paired with $y_j$. Remove that last column and what is left is an alignment of shorter prefixes. If the whole alignment is optimal, the part that is left must be optimal too, or we could swap in a better one and improve the total. That is the principle of <b>dynamic programming</b>: solve small prefixes once, store the answers in a table, and build larger answers from them.</p>
<p>Let $F(i,j)$ be the best score for aligning $x_1\ldots x_i$ with $y_1\ldots y_j$. The three endings give</p>
$$F(i,j)=\max\begin{cases}F(i-1,j-1)+s(x_i,y_j)\\F(i-1,j)-d\\F(i,j-1)-d\end{cases}$$
<p>with gap penalty $d$. The edges are fixed: aligning $i$ letters against nothing costs $F(i,0)=-id$.</p>

<h3>3. Filling the table by hand (Needleman–Wunsch)</h3>
<p>Align $x=$ GAATC with $y=$ GATC, using match $+1$, mismatch $-1$, gap $d=2$. Rows are letters of $x$, columns letters of $y$; the first row and column hold the gap costs $0,-2,-4,\ldots$</p>
<table><tr><th></th><th>-</th><th>G</th><th>A</th><th>T</th><th>C</th></tr>
<tr><th>-</th><td>0</td><td>−2</td><td>−4</td><td>−6</td><td>−8</td></tr>
<tr><th>G</th><td>−2</td><td>1</td><td>−1</td><td>−3</td><td>−5</td></tr>
<tr><th>A</th><td>−4</td><td>−1</td><td>2</td><td>0</td><td>−2</td></tr>
<tr><th>A</th><td>−6</td><td>−3</td><td>0</td><td>1</td><td>−1</td></tr>
<tr><th>T</th><td>−8</td><td>−5</td><td>−2</td><td>1</td><td>0</td></tr>
<tr><th>C</th><td>−10</td><td>−7</td><td>−4</td><td>−1</td><td>2</td></tr></table>
<p>Check a few cells. $F(1,1)$: G with G is a match, $0+1=1$, better than coming from either gap edge ($-2-2=-4$). $F(2,2)$: A with A, diagonal $1+1=2$. $F(3,2)$, the second A of $x$ against the A of $y$: diagonal gives $F(2,1)+1=-1+1=0$; from above, $F(2,2)-2=0$; from the left, $F(3,1)-2=-5$. Best is 0. $F(4,3)$, T with T: diagonal $F(3,2)+1=1$; from above $F(3,3)-2=-1$; so 1. Continue to the bottom-right corner: $F(5,4)=2$, the best global score.</p>
<p>To recover the alignment, <b>trace back</b> from the corner, at each cell asking which of the three options produced its value. From $(5,4)$ (C, C) go diagonally to $(4,3)$ (T, T), diagonally to $(3,2)$. There the value 0 came from either the diagonal or from above; take "from above" (A of $x$ against a gap) to reach $(2,2)$, then diagonally twice. Reading the moves forward:</p>
<p>GAATC<br>GA-TC</p>
<p>Four matches and one gap: $4-2=2$, as the table said. Taking the diagonal at $(3,2)$ instead gives G-ATC, an equally good alignment: ties are common. The table has $(m+1)(n+1)$ cells, each needing three comparisons, so time grows as $mn$, written $O(mn)$. Two 1,000-letter genes need a million cells: instant.</p>
<!--fig-->

<h3>4. Local alignment (Smith–Waterman)</h3>
<p>Global alignment forces both sequences to align end to end. Often you want only the best-matching <em>region</em>: a shared domain inside two otherwise different proteins, or a gene inside a long chromosome. Two small changes do it. Add a fourth option, 0, to the maximum, meaning "start a fresh alignment here" rather than carrying a negative score forward. And instead of tracing back from the corner, trace back from the highest cell anywhere in the table, stopping when you reach a 0.</p>
<p>Example: TTGACGG against CGACGT with the same scores. Filling the table with the zero floor, the highest value is 4, reached where the C and G after GAC line up, and tracing back gives GACG over GACG, four matches. The flanking letters, which would only lower the score, are left out. That is precisely what you want when searching a database for a shared piece.</p>

<h3>5. BLAST: a fast shortcut through seeds</h3>
<p>Comparing one 300-residue protein with a database of $10^{11}$ residues would need $3\times10^{13}$ table cells per query: hours. BLAST (Basic Local Alignment Search Tool) avoids filling most of the table with a bet: a real, high-scoring alignment almost always contains at least one short, very good piece.</p>
<p>Why is that a safe bet? Suppose two DNA sequences align over 100 bases with at most 8 mismatches. The 8 mismatches cut the 100 positions into at most 9 runs of matches whose lengths add up to at least 92. Nine numbers summing to 92 cannot all be 10 or less (that would total at most 90), so some run is at least 11 long. An exact 11-letter word is therefore guaranteed to appear in both. BLAST's DNA search uses exactly such 11-letter words; for proteins it uses words of 3 letters and also accepts near-matches that score above a threshold under BLOSUM62.</p>
<p>The algorithm then has three steps. (1) <b>Seed:</b> index the query's words and look them up in the database, finding word hits quickly. (2) <b>Extend:</b> stretch each hit in both directions without gaps, adding column scores and stopping when the running score falls too far below the best seen. (3) <b>Gapped alignment:</b> for promising hits, run dynamic programming only in a narrow band around the hit. Most of the giant table is never touched. The price is that a very weak relationship with no good seed can be missed; BLAST trades a little sensitivity for enormous speed. Variants cover each combination: blastn (DNA to DNA), blastp (protein to protein), blastx (translated DNA to protein), tblastn (protein to translated DNA). Newer tools such as DIAMOND and MMseqs2 apply the same seed idea with smarter indexing and run hundreds of times faster.</p>

<h3>6. The E-value: how surprised should you be?</h3>
<p>Every search returns a best hit, even for a random query, so a score is meaningless without knowing what chance produces. For local alignments of random sequences, theory (Karlin and Altschul) shows that the number of chance hits scoring at least $S$ is</p>
$$E=Kmn\,e^{-\lambda S},$$
<p>where $m$ is query length, $n$ total database length, and $K,\lambda$ depend on the scoring system. Read it piece by piece. $mn$ counts the possible starting places, so a bigger database means more chances. The exponential says high scores are exponentially rare: each extra point of score multiplies $E$ by $e^{-\lambda}$.</p>
<p>BLAST reports a normalised <b>bit score</b> $S'$ that absorbs $K$ and $\lambda$, so that $E=mn\,2^{-S'}$. Now the arithmetic is easy. A query of 300 residues against $5\times10^8$ residues has $mn=1.5\times10^{11}\approx2^{37}$. A bit score of 37 gives $E\approx1$: one such hit expected by luck, so meaningless. A bit score of 50 gives $E\approx1.5\times10^{11}/2^{50}\approx1.3\times10^{-4}$. Each extra bit halves $E$. A common rule: $E&lt;10^{-5}$ is convincing for proteins. Percent identity alone misleads, because a short alignment can be 50% identical by chance; as a rule of thumb, more than 30% identity over 100 or more residues usually means true <b>homology</b> (shared ancestry), while 20–25% is the "twilight zone" where alignment alone cannot decide.</p>
<!--fig-->

<h3>7. Aligning millions of reads, and many sequences at once</h3>
<p>Two other alignment problems use the same scoring ideas with different machinery. <b>Read mapping</b> places hundreds of millions of short sequencing reads onto a reference genome. Tools such as BWA and Bowtie2 pre-build a compressed index of the genome (the Burrows–Wheeler transform with an FM-index) that finds exact matches in time proportional to the read length, not the genome length; STAR and HISAT2 handle RNA reads that jump across introns; minimap2 handles long reads. <b>Multiple sequence alignment</b> (Clustal Omega, MAFFT, MUSCLE) lines up a whole family at once, usually by aligning the most similar pairs first and merging along a guide tree. The columns that never change reveal residues that matter, and such alignments feed phylogenetics and structure prediction.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: scoring two candidate alignments</b>
<p>With match $+1$, mismatch $-1$, gap $-2$, compare GATTACA over GAT-ACA with GATTACA over GA-TACA. Both have six matches and one gap: score $6-2=4$. Now compare GATTACA over GCTTACA (no gaps): six matches, one mismatch, $6-1=5$. With these scores a mismatch is cheaper than a gap, so ungapped alignments win when lengths are equal.</p></div>
<div class="ex"><b>Example 2: affine gaps change the answer</b>
<p>A 3-letter deletion with gap open $-11$ and extension $-1$ costs $-11-1-1=-13$ as one gap but $3\times(-11)=-33$ as three separate one-letter gaps. Affine scoring therefore prefers one contiguous gap, matching the biology of a single indel event.</p></div>
<div class="ex"><b>Example 3: E-values across databases</b>
<p>A hit has bit score 45 for a 250-residue query. Against a database of $10^8$ residues, $E=2.5\times10^{10}/2^{45}\approx7\times10^{-4}$. Against $10^{10}$ residues, 100 times larger, $E\approx0.07$. The same alignment becomes unconvincing in a larger database, because there are more chances for luck.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Trusting percent identity without length.</b> 60% identity over 20 residues is weak evidence; use the E-value.</li>
<li><b>Using global alignment to find a domain.</b> Forcing end-to-end alignment buries a shared region in penalties; use local alignment.</li>
<li><b>Forgetting the database size.</b> E-values depend on it; the same score is less significant against a larger database.</li>
<li><b>Treating "no BLAST hit" as "no relative".</b> Seeds can miss distant homologs; profile and structure methods find more.</li>
<li><b>Reading similarity as identical function.</b> Homologs can diverge in function, especially after gene duplication.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why must an optimal alignment's prefix also be optimal, and how does that make dynamic programming work?</li>
<li>What two changes turn global alignment into local alignment?</li>
<li>Why does BLAST almost never miss a strong alignment despite skipping most of the table?</li>
<li>How does the E-value change if the database doubles in size?</li>
<li>Why are substitution scores logarithms of ratios?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Score ACGT over AC-T with match $+1$, mismatch $-1$, gap $-2$.</p><details><summary>Show solution</summary><p>$1+1-2+1=1$.</p></details></div>
<div class="prob"><p>In the GAATC/GATC table, compute $F(1,2)$ (G against GA) from its neighbours.</p><details><summary>Show solution</summary><p>Diagonal $F(0,1)+s(G,A)=-2-1=-3$; from above $F(0,2)-2=-6$; from the left $F(1,1)-2=1-2=-1$. Maximum $-1$.</p></details></div>
<div class="prob"><p>Fill the global table for AC against AG (match $+1$, mismatch $-1$, gap $-2$). What is the score and alignment?</p><details><summary>Show solution</summary><p>$F(1,1)=1$ (A–A), $F(2,2)=\max(1-1,\ F(1,2)-2,\ F(2,1)-2)$ with $F(1,2)=-1$, $F(2,1)=-1$, giving $0$. Alignment AC over AG, one match and one mismatch.</p></details></div>
<div class="prob"><p>A BLAST hit has $E=0.5$. Is it significant?</p><details><summary>Show solution</summary><p>No: you would expect half a hit this good by chance.</p></details></div>
<div class="prob"><p>Why does searching a database twice as large roughly double the E-value of the same alignment?</p><details><summary>Show solution</summary><p>$E$ is proportional to $n$, the database length: twice as many places for chance matches.</p></details></div>
<div class="prob"><p>How many extra bits of score are needed to make $E$ 1,000 times smaller?</p><details><summary>Show solution</summary><p>Each bit halves $E$; $2^{10}=1024$, so about 10 bits.</p></details></div>
<div class="prob"><p>An alignment of 60 DNA bases has at most 4 mismatches. Show that it must contain an exact match of at least 12 bases.</p><details><summary>Show solution</summary><p>Four mismatches leave at most 5 runs of matches totalling at least 56. If every run were 11 or less the total would be at most 55, so some run is at least 12.</p></details></div>
<div class="prob"><p>You want to find whether a 200-residue protein domain occurs anywhere in a 2,000-residue protein. Global or local alignment, and why?</p><details><summary>Show solution</summary><p>Local (Smith–Waterman): it scores only the best-matching region and does not penalise the 1,800 unrelated residues, which global alignment would force into gaps.</p></details></div>
</div>
''', ['d8-3', 'd6-11'])
