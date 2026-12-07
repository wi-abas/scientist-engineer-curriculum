L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d8-16', 'Advanced', r'''
<p>RNA-seq tells you which genes a cell is transcribing, but RNA is only the message. The proteins are what do the work, and their levels follow mRNA only loosely: across genes, mRNA explains perhaps half of the variation in protein abundance, because proteins are made and destroyed at very different rates. Proteins are also switched on and off by chemical tags (phosphate groups, sugars), cut into active forms and moved around the cell, none of which RNA reveals. So we want to measure proteins directly. But there is no PCR for proteins, no way to copy them and no simple sequencer. The workhorse instead is a scale: a <b>mass spectrometer</b>, which weighs molecules with extraordinary precision. This lesson shows how weighing pieces of proteins, and then pieces of those pieces, identifies thousands of proteins in one run, and how the statistics keep false identifications in check.</p>

<h2>Core ideas</h2>

<h3>1. Why cut proteins into peptides</h3>
<p>Whole proteins are large, varied and awkward to handle. In <b>bottom-up proteomics</b> they are first digested by the enzyme <b>trypsin</b>, which cuts the chain after the amino acids lysine (K) and arginine (R), except when the next residue is proline (P), whose rigid ring blocks the enzyme. The result is a mixture of <b>peptides</b>, typically 7–25 amino acids long, each ending in K or R. These are a convenient size for the instrument, and the predictable cutting rule means each protein in a database can be digested <em>in silico</em> into a predictable list of peptides to look for. For example, AGKLLRPESK is cut after the first K (giving AGK) but not after the R, because a P follows it, so the second piece is LLRPESK.</p>
<p>The peptide mixture is separated by <b>liquid chromatography</b> (LC), passing through a thin column over an hour or two so that different peptides emerge at different times, and sprayed into the mass spectrometer by <b>electrospray ionisation</b>, which gives each peptide one or more extra protons and therefore a positive charge.</p>

<h3>2. Weighing a peptide</h3>
<p>A mass spectrometer measures the <b>mass-to-charge ratio</b> $m/z$, because electric and magnetic fields act on charge. Work out a peptide's mass by adding up its parts. Each amino acid in a chain contributes a fixed <b>residue mass</b> (the mass of the amino acid minus one water, lost when the peptide bond formed). Take the peptide GAVLK, with residue masses G 57.021, A 71.037, V 99.068, L 113.084, K 128.095 (in daltons, Da; one dalton is about the mass of a hydrogen atom). Sum: 468.306. Add one water for the free ends: $468.306+18.011=486.317$ Da. With one added proton (1.007 Da), $m/z=487.32$; with two, $m/z=(486.317+2\times1.007)/2=244.17$.</p>
<p>The first measurement, <b>MS1</b>, records the $m/z$ of every peptide ion eluting at each moment. Modern instruments measure to within a few parts per million, so 487.324 can be distinguished from 487.330. But mass alone is not enough: many different peptides have nearly the same total mass, and some exactly the same. GAVIK has the same mass as GAVLK, because leucine and isoleucine have identical formulas.</p>

<h3>3. Breaking a peptide to read its sequence</h3>
<p>So the instrument selects a peptide ion, smashes it by collision with gas molecules, and measures the fragments: <b>MS2</b>, or tandem mass spectrometry. Peptides tend to break at the peptide bonds. Breaking GAVLK between residues 2 and 3 gives a front piece GA (a <b>b-ion</b>) and a back piece VLK (a <b>y-ion</b>). Breaking at every bond, across many copies of the peptide, gives two ladders:</p>
<table><tr><th>b-ions</th><th>m/z</th><th>y-ions</th><th>m/z</th></tr>
<tr><td>b1 G</td><td>58.03</td><td>y1 K</td><td>147.11</td></tr>
<tr><td>b2 GA</td><td>129.07</td><td>y2 LK</td><td>260.20</td></tr>
<tr><td>b3 GAV</td><td>228.13</td><td>y3 VLK</td><td>359.27</td></tr>
<tr><td>b4 GAVL</td><td>341.22</td><td>y4 AVLK</td><td>430.30</td></tr></table>
<p>b-ions are the residue masses plus a proton; y-ions add a water too, since they carry the free C-terminal end. The key: the spacing between neighbouring rungs equals one residue mass. From b2 to b3 is $228.13-129.07=99.06$, the mass of valine; from y1 to y2 is 113.09, leucine or isoleucine. Reading the gaps spells the sequence.</p>

<h3>4. Matching spectra to a database</h3>
<p>Reading every spectrum from scratch is hard because real spectra are missing rungs and contain noise peaks. Instead, search engines (MaxQuant, FragPipe with MSFragger, DIA-NN) work backwards: digest every protein in the organism's database in silico, keep peptides whose mass matches the observed MS1 mass, predict each candidate's b and y ladder, and score how well the predicted peaks match the observed ones. The best match is a <b>peptide-spectrum match</b> (PSM).</p>
<p>Every spectrum gets a best match, even pure noise, so how many matches are wrong? The <b>target–decoy</b> strategy answers it by experiment. Add to the database an equal number of <b>decoy</b> sequences, usually each real protein reversed, which cannot be present in the sample but look like real proteins to the scoring. A spectrum that matches a decoy must be a false match, and false matches should land on targets and decoys about equally often. So if, above some score threshold, 10,000 spectra match targets and 100 match decoys, about 100 of the 10,000 target matches are also false: an estimated false discovery rate of $100/10{,}000=1\%$. The threshold is set where this estimate reaches 1%.</p>
<p>Then <b>protein inference</b>: many peptides are shared between related proteins (isoforms, family members), so the evidence for a particular protein must be assembled from its peptides, preferring explanations with the fewest proteins and reporting ambiguous cases as protein groups.</p>

<h3>5. Choosing what to fragment: DDA and DIA</h3>
<p>Thousands of peptides elute at once, and the instrument cannot fragment them all individually. <b>Data-dependent acquisition</b> (DDA) picks the most intense ions in each MS1 scan (the "top N") for MS2. That is simple, but which peptides happen to get picked varies from run to run, so low-abundance peptides are often missing in some samples. <b>Data-independent acquisition</b> (DIA) instead fragments everything in successive $m/z$ windows, so every peptide is fragmented in every run; the resulting mixed spectra are untangled computationally. DIA is more reproducible and is now standard for quantification. <b>Targeted</b> methods (SRM, PRM) monitor only chosen peptides, for maximum precision in clinical assays.</p>

<h3>6. Quantification</h3>
<p>How much of each protein? <b>Label-free</b> methods compare peptide signal intensities between runs (MaxLFQ normalises them). <b>Isotopic labelling</b> (SILAC) grows one cell population with amino acids containing heavy isotopes, so the same peptide from two samples appears as a pair of peaks a known mass apart, mixed and measured in one run. <b>Isobaric tags</b> (TMT) attach chemical labels that weigh the same in MS1 but release different small reporter ions on fragmentation, so up to about 18 samples are measured together; co-fragmenting neighbouring peptides compresses the ratios toward 1. Statistics resemble RNA-seq (limma, MSstats), with one twist: missing values are not random. A peptide is missing mostly because it was too faint, so missingness carries information about abundance, and simply ignoring or filling with zeros biases results.</p>

<h3>7. Modifications, interactions and beyond</h3>
<p>A phosphate adds 79.966 Da to a serine, threonine or tyrosine, so modifications show up as mass shifts on specific residues. Because modified peptides are scarce, they are enriched before measurement: <b>phosphoproteomics</b> maps which signalling switches are on. Similar enrichment works for ubiquitin remnants (marking proteins for destruction), sugars and acetylation. Other designs ask different questions: affinity purification with mass spectrometry or proximity labelling (BioID, TurboID) finds a protein's partners; thermal proteome profiling finds which proteins a drug binds, because binding usually makes a protein more resistant to heat-induced unfolding; crosslinking mass spectrometry reveals which residues are close in 3D. Affinity panels (Olink, SomaScan) measure thousands of blood proteins with antibodies or DNA-based binders rather than mass spectrometry.</p>
<p>The central challenge is <b>dynamic range</b>. In blood plasma, albumin is present at about 40 g/L while signalling proteins such as cytokines are at picograms per millilitre, a span of about ten orders of magnitude. With no amplification, the abundant proteins dominate the signal, so plasma proteomics depends on depletion, fractionation or affinity methods.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: tryptic digestion</b>
<p>Digest MKWVTFISLLRPEEK. Cut after K at position 2 (next residue W, not P): MK. The R at position 11 is followed by P, so no cut. The final K ends the protein. Peptides: MK and WVTFISLLRPEEK. MK is too short to be useful; the long one would be identified.</p></div>
<div class="ex"><b>Example 2: reading a gap</b>
<p>Two adjacent y-ions are at 359.27 and 430.30. The difference is 71.03 Da, alanine. Two adjacent b-ions differing by 128.06 could be glutamine (128.059) or lysine (128.095); a 0.036 Da difference is resolvable on high-resolution instruments, while on low-resolution ones it is ambiguous.</p></div>
<div class="ex"><b>Example 3: estimating FDR</b>
<p>At a score cut-off, 25,000 target and 500 decoy matches pass. Estimated false target matches about 500, FDR $\approx2\%$. To reach 1%, raise the cut-off until decoys fall to about 1% of targets.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Treating mRNA as a proxy for protein.</b> Correlation is moderate; translation and degradation rates differ greatly.</li>
<li><b>Filling missing values with zero.</b> Missing usually means "low", not "absent", and not at random.</li>
<li><b>Ignoring shared peptides.</b> A peptide found in several isoforms does not identify a specific one.</li>
<li><b>Reporting identifications without FDR control.</b> Every spectrum has a best match, true or not.</li>
<li><b>Taking TMT ratios at face value.</b> Co-isolation compresses them toward 1.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why is trypsin's cutting rule useful for database searching?</li>
<li>How does the spacing of b- or y-ions reveal the sequence?</li>
<li>Why can leucine and isoleucine not be told apart by mass?</li>
<li>Why do decoy matches estimate the number of false target matches?</li>
<li>Why is DIA more reproducible than DDA?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Where does trypsin cut the peptide AGKLLRPESK?</p><details><summary>Show solution</summary><p>After K and R, except before P: AGK | LLRPESK (the R–P bond is not cleaved).</p></details></div>
<div class="prob"><p>Why use a decoy database?</p><details><summary>Show solution</summary><p>Matches to decoys estimate how many target matches are false, giving an FDR threshold for identifications.</p></details></div>
<div class="prob"><p>Why are missing values in label-free proteomics not missing at random?</p><details><summary>Show solution</summary><p>Low-abundance peptides more often fall below detection, so missingness correlates with abundance.</p></details></div>
<div class="prob"><p>A peptide has neutral mass 1,000.00 Da. What $m/z$ values do you expect for charges 1, 2 and 3?</p><details><summary>Show solution</summary><p>$(1000+z\times1.007)/z$: 1,001.01, 501.01 and 334.34.</p></details></div>
<div class="prob"><p>Compute the neutral monoisotopic mass of the peptide GK (residues G 57.021, K 128.095, water 18.011).</p><details><summary>Show solution</summary><p>$57.021+128.095+18.011=203.127$ Da.</p></details></div>
<div class="prob"><p>A peptide's mass is 80 Da heavier than predicted, and MS2 shows the shift on the y-ions containing a particular serine. Interpretation?</p><details><summary>Show solution</summary><p>Phosphorylation of that serine (+79.966 Da), localised by which fragments carry the shift.</p></details></div>
<div class="prob"><p>At a threshold, 8,000 target and 160 decoy matches pass. Estimated FDR?</p><details><summary>Show solution</summary><p>$160/8{,}000=2\%$.</p></details></div>
<div class="prob"><p>You want to discover low-abundance signalling proteins in plasma. What is the main obstacle and one way around it?</p><details><summary>Show solution</summary><p>Dynamic range: abundant proteins such as albumin swamp the signal. Deplete the top abundant proteins, fractionate, enrich, or use affinity-based panels.</p></details></div>
</div>
''', ['d4-17', 'd3-17'])
