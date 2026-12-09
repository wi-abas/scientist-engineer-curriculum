L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d10-13', 'Advanced', r'''
<p>We have been able to <em>read</em> DNA cheaply for two decades. Writing it is a different story, and one technical fact explains why: chemical synthesis adds one base per cycle with an efficiency near 99.5%, so the probability that a strand of length $n$ is perfect is $0.995^n$. For 200 bases that is 37%; for 1,000 bases it is 0.7%. Long DNA cannot simply be made, it has to be assembled from short verified pieces, and that single constraint shapes the whole of synthetic genomics: its methods, its timescales, and what its landmark experiments were actually able to show.</p>

<h2>Core ideas</h2>
<p>The subject is best followed by asking what limits each stage: writing the DNA, assembling it, making it work inside a cell, and governing the enterprise responsibly.</p>

<h3>1. Short pieces, and a statistical way around them</h3>
<p>Because yield collapses with length, synthesis products are <b>oligonucleotides</b> of roughly 150–300 bases. The escape is statistical: make oligos in parallel by the million on chips, join them into genes, then <em>verify by sequencing</em>. Even if few assembled molecules are perfect, sequencing finds a correct clone among them. Note the asymmetry with reading: sequencing parallelises almost perfectly and averages errors away by covering each base many times, whereas writing must deliver one specific molecule, so every error must be located and removed. That is why writing remains orders of magnitude more expensive, and why enzymatic synthesis, which uses a polymerase instead of organic chemistry and promises longer, cheaper, greener strands, is pursued so hard.</p>

<h3>2. Assembly as a hierarchy</h3>
<p><b>Gibson assembly</b> joins fragments sharing overlapping ends in one isothermal reaction: an exonuclease chews back one strand, the exposed complementary single strands anneal, and a polymerase and ligase seal the join. <b>Golden Gate</b> assembly uses type IIS restriction enzymes, which cut outside their recognition site and so leave custom four-base overhangs, letting many parts join in a defined order in one tube. For the largest constructs, <b>yeast homologous recombination</b> is unmatched: give yeast dozens of overlapping fragments and it assembles a chromosome-sized molecule. The work is organised as a hierarchy, from oligo pools to 1 kb blocks to 10 kb chunks to 100 kb segments, with verification at each level, because errors compound and because a misbehaving final construct can then be debugged by swapping one verified segment at a time.</p>

<h3>3. What has been built, and what it showed</h3>
<p>The milestones read best as experiments. Synthesising viral genomes in the early 2000s showed that a genome is information that can be written. <b>JCVI-syn1.0</b> (2010) was a chemically synthesised <i>Mycoplasma</i> genome transplanted into a recipient cell, which then took on the donor's phenotype: evidence that the genome really is the controlling program. <b>JCVI-syn3.0</b> (2016) stripped it to 473 genes, the smallest known for a self-replicating cell, and gave the field its most honest result: roughly a third of those essential genes had no known function. We cannot write a minimal organism from first principles because we do not know what a third of it does. <b>Sc2.0</b> redesigned all sixteen yeast chromosomes, removing introns and transposons and inserting recombination sites throughout; inducing recombination (<b>SCRaMbLE</b>) then shuffles the genome to generate huge libraries of rearranged variants for evolution experiments.</p>

<h3>4. Why recode a genome</h3>
<p>The genetic code is redundant: 61 sense codons encode 20 amino acids. Remove every occurrence of one codon from a genome and delete its transfer RNA, and that codon becomes meaningless in that organism, which is useful three times over. The freed codon can be reassigned, with an engineered tRNA and synthetase, to a <b>non-canonical amino acid</b>, giving proteins chemistries the standard twenty cannot provide. A bacteriophage injecting its genome into such a host finds its own messages cannot be translated properly, conferring broad <b>phage resistance</b>, which matters greatly in industrial fermentation. And an organism made dependent on a synthetic amino acid supplied in the medium cannot survive outside it, a form of <b>biocontainment</b> enforced by the code itself. The cost is scale: a codon appearing once every few hundred bases must be changed many thousands of times across the genome, in staged segment swaps with growth measured at each step, which is why such projects take years.</p>

<h3>5. Design and governance</h3>
<p>Design software handles codon usage, removal of repeats and unwanted restriction sites, and secondary structure checks. But the field's central weakness is that we cannot predict phenotype from sequence well enough to design confidently; projects are build-test-learn loops rather than engineering in the sense a bridge designer would recognise. On governance, the technical safeguards sit at the synthesis step, a natural chokepoint because most laboratories order DNA rather than make it: providers screen orders against lists of sequences of concern and verify customers, supported by institutional review and international norms. Since homology-based screening is weaker against deliberately divergent designs, attention has moved toward screening synthesis hardware and reagents as well as sequences. The benefits are real too: vaccines designed from a published sequence within days, new enzymes and materials, and a sharper account of what life minimally requires.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: how many oligos, and how many clones to screen?</b>
<p>A 1,500 bp gene is assembled from 200-base oligos with 40-base overlaps, so each contributes 160 new bases. Both strands are needed, giving roughly $2\times1500/160\approx19$ oligos. At a per-base error rate of 1 in 500, the expected number of errors in the 1,500 bp product is 3, so the fraction of perfect molecules is $e^{-3}=5\%$. Sequencing twenty clones therefore gives a very high chance of finding a correct one, which is exactly how the work is planned.</p></div>
<div class="ex"><b>Example 2: why hierarchy beats one big step</b>
<p>Assemble a 10 kb construct from ten verified 1 kb blocks with a 2% defect rate per junction: nine junctions give $0.98^9=83\%$ clean assemblies, so a dozen colonies suffice. Attempt the same construct in one step from 100-base pieces and there are 99 junctions, giving $0.98^{99}=13\%$, and debugging a failure means re-examining a hundred joins instead of nine.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Assuming synonymous changes are neutral.</b> Codon choice affects translation speed, messenger RNA folding and hidden regulatory signals, so a fraction of "silent" edits are not.</li>
<li><b>Confusing a minimal genome with an understood genome.</b> syn3.0 is minimal in that nothing more can be removed under those conditions, not in that we know what its genes do.</li>
<li><b>Expecting a designed genome to work first time.</b> The normal outcome is a sick or dead cell, followed by systematic segment swapping to localise the fault.</li>
<li><b>Treating synthesis cost as the bottleneck.</b> Verification, assembly and above all design knowledge usually dominate the schedule.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does 99.5% per-cycle efficiency limit useful oligos to a few hundred bases?</li>
<li>Why is assembly organised as a hierarchy with verification at each level?</li>
<li>What did syn3.0 reveal about the state of biological knowledge?</li>
<li>How does deleting a codon from a genome create room for a new amino acid?</li>
<li>Why does recoding confer resistance to bacteriophages?</li>
<li>Why is the DNA synthesis provider a natural point for biosecurity screening?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>At 99.3% per-cycle efficiency, what fraction of 150-mers and of 400-mers are full length?</p><details><summary>Show solution</summary><p>$0.993^{150}=e^{-1.053}=35\%$ and $0.993^{400}=e^{-2.81}=6\%$. Yield collapses with length even before base substitutions are counted.</p></details></div>
<div class="prob"><p>Why must a synthetic genome be transplanted into a recipient cell rather than simply assembled in a tube?</p><details><summary>Show solution</summary><p>A genome is not self-starting: it needs ribosomes, polymerases, a membrane and metabolites to be transcribed and translated. The recipient supplies that machinery, which the donor genome then progressively replaces as the cell divides. Building a cell entirely from molecules remains unsolved.</p></details></div>
<div class="prob"><p>Name a technical safeguard used by synthesis providers and one limitation of it.</p><details><summary>Show solution</summary><p>Screening ordered sequences against curated lists of sequences of concern, with customer verification. Its limitation is that homology-based matching is weakest against sequences designed to be divergent while retaining function, which is why controls on synthesis equipment and reagents, and international coordination so the chokepoint cannot be bypassed elsewhere, are being added.</p></details></div>
<div class="prob"><p>SCRaMbLE generates billions of rearranged genomes. What makes this powerful, and what makes it hard to interpret?</p><details><summary>Show solution</summary><p>Powerful because it explores architectures no rational design would propose, and selection can pick variants with a wanted property. Hard because each survivor carries many deletions, inversions and duplications at once, so attributing the phenotype needs many independent winners sequenced and recurring patterns identified.</p></details></div>
<div class="prob"><p>A team proposes replacing a gene's codons with the host's most frequent ones to boost expression. What could go wrong?</p><details><summary>Show solution</summary><p>Messenger RNA folding near the start codon may change and block ribosome loading; rare codons sometimes pace translation so the protein folds correctly; an internal regulatory signal may be destroyed; and demand for a few tRNA species may be overloaded. Test several designs rather than applying a rule.</p></details></div>
<div class="prob"><p>Why is biocontainment by dependence on a synthetic amino acid considered stronger than an engineered kill switch?</p><details><summary>Show solution</summary><p>A kill switch is a gene that can be lost by mutation, and selection favours any cell that loses it. Escaping dependence on a non-canonical amino acid instead requires the organism to acquire a whole synthetase and tRNA pair capable of making or charging it, which no single mutation provides, and the compound is absent from the environment. Escape rates must still be measured rather than assumed.</p></details></div>
</div>
''', ['d8-5', 'd4-10'])
