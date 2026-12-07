L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-21', 'Core', r'''
<p>An anti-doping lab receives a urine sample and must decide whether it contains a banned steroid at a few nanograms per millilitre, roughly one gram dissolved in a small lake. The sample also contains thousands of other compounds, many with similar structures, at far higher concentrations. The answer will decide an athlete's career, so the lab must report not just "yes" but a number with a stated uncertainty that would survive a legal challenge. How is that possible? Two ideas make it work. First, <b>separate</b> the mixture so that each compound reaches the detector alone, at its own time. Second, <b>calibrate</b> carefully so that a detector signal turns into a concentration you can defend. <b>Analytical chemistry</b> answers "what is in this sample, and how much?" with known accuracy, and <b>chromatography</b> is its main separation tool. These methods test drugs, food, water, blood and every sample in omics research. This lesson derives how chromatography separates molecules and how calibration turns signals into trustworthy numbers.</p>

<h2>Core ideas</h2>

<h3>1. The analytical process</h3>
<p>Every measurement follows the same chain: define the question (which compound, what concentration range, what accuracy is needed) → take a <b>representative sample</b> → prepare it (extract, clean up, concentrate, sometimes derivatise) → measure → calibrate → report the result with its uncertainty. The weakest link is usually not the instrument. A soil sample scooped from one corner of a contaminated field, or a drug that sticks to the walls of a plastic tube, can produce an error far larger than any instrument noise. Good analysts spend most of their effort on sampling and preparation.</p>

<h3>2. Figures of merit: what "good" means</h3>
<ul><li><b>Accuracy</b>: closeness to the true value. Checked with certified reference materials, or by spiking a known amount into a real sample and measuring how much is recovered.</li>
<li><b>Precision</b>: closeness of repeated results to each other, reported as relative standard deviation (RSD). A method can be precise but inaccurate (consistently wrong), like a scale that always reads 2 g heavy.</li>
<li><b>Sensitivity</b>: the slope of the calibration line, signal per unit concentration.</li>
<li><b>Selectivity</b>: responding to the analyte and not to similar interfering compounds.</li>
<li><b>Limits of detection and quantification</b> (defined below) and the <b>linear dynamic range</b>, the span over which signal is proportional to concentration.</li></ul>

<h3>3. Calibration: turning signal into concentration</h3>
<p>Measure standards of known concentration and fit a straight line. Suppose standards at 0, 2, 4, 6 and 8 µM give absorbances 0.003, 0.107, 0.211, 0.315 and 0.419. Each 2 µM adds 0.104, so the slope (sensitivity) is 0.052 per µM and the intercept 0.003: $A=0.052c+0.003$. A sample reading 0.419 contains $\frac{0.419-0.003}{0.052}=8.0$ µM.</p>
<p>How small a concentration can you trust? Measure the blank (no analyte) many times; its standard deviation $\sigma_b$ is the noise. A signal three noise units above the blank is unlikely to be noise alone, so the <b>limit of detection</b> is $\text{LOD}=\frac{3\sigma_b}{\text{slope}}$. Quantifying (not just detecting) needs a more reliable signal, conventionally ten noise units: $\text{LOQ}=\frac{10\sigma_b}{\text{slope}}$. With $\sigma_b=0.002$: LOD $=\frac{0.006}{0.052}=0.12$ µM and LOQ $=0.38$ µM. Below 0.38 µM you can say "present" but not report a confident number.</p>

<h3>4. Internal standards and standard addition: cancelling what you cannot control</h3>
<p>Real samples cause trouble that clean standards do not: some analyte is lost during extraction, injection volumes vary slightly, and in mass spectrometry other compounds in the sample (the <b>matrix</b>) can suppress ionisation. Two tricks cancel these effects.</p>
<p><b>Internal standard.</b> Add the same known amount of a similar compound to every sample and standard, and calibrate on the <em>ratio</em> of analyte signal to internal-standard signal. Losses and suppression affect both nearly equally, so the ratio is stable. The gold standard in mass spectrometry is the analyte itself labelled with ¹³C or deuterium: it behaves identically in extraction, separation and ionisation, but the mass spectrometer tells them apart by mass.</p>
<p><b>Standard addition.</b> Spike known amounts of analyte into portions of the sample itself, so calibration happens in the real matrix. If the signal is proportional to concentration, $S=k(c_0+c_{added})$. Suppose the unspiked sample gives 0.20 and a 5 µM spike raises it to 0.30. Then $k=\frac{0.10}{5}=0.020$ per µM, and $c_0=\frac{0.20}{0.020}=10$ µM. Graphically, extrapolating the line back to zero signal crosses the axis at $-c_0$.</p>

<h3>5. Chromatography: how a column separates molecules</h3>
<p>A <b>mobile phase</b> (a gas or liquid) flows through a column packed with or coated by a <b>stationary phase</b>. Each molecule constantly hops between the two. While in the mobile phase it moves at the flow speed $u$; while in the stationary phase it does not move at all. The ratio of time spent stationary to time spent mobile is the <b>retention factor</b> $k$, set by how strongly the molecule prefers the stationary phase. The fraction of time it is moving is $\frac{1}{1+k}$, so its average speed is $\frac{u}{1+k}$, and it leaves the column at</p>
$$t_R=t_0(1+k),$$
<p>where $t_0$ is the time for an unretained molecule. With $t_0=1$ min, a compound with $k=4$ elutes at 5 min, one with $k=4.5$ at 5.5 min. Molecules differing slightly in how they stick are pulled apart, as a slow walker and a fast walker separate over a long route. Their ratio $\alpha=\frac{k_2}{k_1}$ is the <b>selectivity</b>; chemists tune it by choosing the stationary phase, solvent and temperature.</p>

<h3>6. Peak width, plates and resolution</h3>
<p>Separation is a race between two effects. Peaks move apart in proportion to the distance travelled $L$. But each band also spreads, because molecules take slightly different paths and diffuse; random spreading grows like $\sqrt L$ (a random walk). Since $L$ grows faster than $\sqrt L$, a longer column always separates better, but only as the square root: doubling the length doubles the gap and widens peaks by $\sqrt2$, improving separation by $\sqrt2$ at the cost of twice the time.</p>
<p>Column efficiency is measured by the <b>plate number</b> $N=16\left(\frac{t_R}{w}\right)^2$, where $w$ is the peak width at the base. A peak at 5.0 min with width 0.20 min gives $N=16\times25^2=10{,}000$. Whether two peaks are separated is measured by the <b>resolution</b></p>
$$R_s=\frac{2(t_2-t_1)}{w_1+w_2},$$
<p>the gap between peak centres in units of average peak width. $R_s=1.5$ means baseline separation (overlap under 0.3%). Combining the pieces gives the "master equation" $R_s=\frac{\sqrt N}{4}\cdot\frac{\alpha-1}{\alpha}\cdot\frac{k}{1+k}$, which shows the three levers: efficiency, selectivity and retention. With $N=10{,}000$, $\alpha=1.05$ and $k=5$: $R_s=25\times0.048\times0.83=0.99$, not enough. To reach 1.5 through efficiency alone you would need $(1.5/0.99)^2=2.3$ times as many plates; raising $\alpha$ to 1.08 gets there with no extra length. Selectivity is usually the most powerful lever.</p>

<h3>7. The main techniques</h3>
<table><tr><th>Technique</th><th>Mobile / stationary</th><th>Separates by</th><th>Used for</th></tr>
<tr><td>Gas chromatography (GC)</td><td>gas / liquid film in a capillary</td><td>volatility, polarity</td><td>volatile compounds, drugs of abuse, environmental</td></tr>
<tr><td>HPLC, reversed phase</td><td>water/organic solvent / C18 hydrophobic beads</td><td>hydrophobicity</td><td>drugs, peptides, metabolites</td></tr>
<tr><td>Ion exchange</td><td>buffer / charged resin</td><td>charge</td><td>proteins, nucleotides</td></tr>
<tr><td>Size exclusion</td><td>buffer / porous beads</td><td>size</td><td>proteins, polymers</td></tr>
<tr><td>Affinity</td><td>buffer / immobilised binder</td><td>specific binding</td><td>His-tagged protein purification, antibodies</td></tr>
<tr><td>TLC</td><td>solvent / silica plate</td><td>polarity</td><td>quick checks of reactions</td></tr></table>
<p>In <b>reversed-phase HPLC</b>, the most used method, the stationary phase is oily (C18 chains) and the mobile phase watery, so polar molecules spend more time moving and elute first, while non-polar ones stick and elute later. Gradually increasing the organic solvent fraction during the run (a gradient) pushes the stickiest compounds off in reasonable time. In size exclusion the logic inverts: small molecules wander into the pores of the beads and take longer, so large ones elute first. <b>Electrophoresis</b> separates by charge and size in an electric field rather than by partitioning: agarose gels for DNA, SDS-PAGE for proteins, capillary electrophoresis for DNA sequencing.</p>

<h3>8. Detectors and hyphenated methods</h3>
<p>After separation, a detector measures each compound as it emerges: UV absorbance, fluorescence (very sensitive for fluorescent molecules), refractive index (universal but weak), and above all <b>mass spectrometry</b>. Coupling the two (LC-MS, GC-MS) gives two independent identifiers for each peak, retention time and mass, and tandem MS adds a third, the fragment pattern. LC-MS/MS is the workhorse for measuring drugs in plasma, for proteomics and metabolomics, and for doping control. Metals are measured by atomic absorption or ICP-MS (which ionises the sample in a plasma and detects elements at parts per trillion). Glucose meters are electrochemical sensors; ELISA immunoassays use antibodies for selectivity.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: is it resolved?</b><p>Two peaks elute at 5.0 and 5.6 min, each 0.4 min wide at the base. Find the resolution and say whether it is adequate.</p>
<p>$R_s=\frac{2(5.6-5.0)}{0.4+0.4}=\frac{1.2}{0.8}=1.5$: just baseline-resolved. On a column twice as long, retention times double (10.0 and 11.2 min, a gap of 1.2 min), but widths grow only by $\sqrt2$ to 0.57 min, so $R_s=\frac{2\times1.2}{1.13}=2.1$, which is $1.5\sqrt2$.</p></div>

<div class="ex"><b>Example 2: detection limit</b><p>A fluorescence assay has slope 1500 counts per nM and blank standard deviation 45 counts. Find the LOD and LOQ.</p>
<p>LOD $=\frac{3\times45}{1500}=0.09$ nM; LOQ $=\frac{10\times45}{1500}=0.30$ nM. A result of 0.2 nM would be reported as "detected, below the limit of quantification".</p></div>

<div class="ex"><b>Example 3: predicting retention</b><p>On an HPLC column, an unretained marker elutes at 1.2 min. Caffeine has $k=2.5$ and a related impurity $k=3.0$. When do they elute, and what is the selectivity?</p>
<p>$t_R=1.2(1+k)$: caffeine at 4.2 min, impurity at 4.8 min. $\alpha=\frac{3.0}{2.5}=1.2$, a comfortable selectivity; with a few thousand plates they will be baseline-separated.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Extrapolating beyond the calibration range.</b> Linearity is only established between the lowest and highest standards; dilute samples that read above it.</p>
<p><b>Confusing precision with accuracy.</b> Tight replicates can all be wrong if there is a systematic error; check against a reference material.</p>
<p><b>Thinking a longer column solves everything.</b> Resolution grows only as $\sqrt L$ while time grows as $L$; improving selectivity is usually better.</p>
<p><b>Reporting numbers below the LOQ as if precise.</b> They are detections, not reliable quantities.</p>
<p><b>Getting reversed-phase order backwards.</b> Polar compounds elute first; non-polar ones are retained.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Derive $t_R=t_0(1+k)$ from the fraction of time a molecule spends in the mobile phase.</li>
<li>Why does resolution increase only as the square root of column length?</li>
<li>Why are LOD and LOQ defined in terms of the blank's noise?</li>
<li>How does an isotope-labelled internal standard correct for ion suppression in LC-MS?</li>
<li>Which of the three levers in the resolution equation is usually most effective, and why?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A calibration line is $A=0.052c+0.003$ ($c$ in µM). A sample reads 0.419. What is the concentration?</p><details><summary>Show solution</summary><p>$(0.419-0.003)/0.052=8.0$ µM.</p></details></div>
<div class="prob"><p>In reversed-phase HPLC, which elutes first: a polar or a non-polar compound?</p><details><summary>Show solution</summary><p>Polar (it interacts less with the hydrophobic C18 phase).</p></details></div>
<div class="prob"><p>Peaks at 5.0 and 5.6 min, each 0.4 min wide at base. What is the resolution? Is it adequate?</p><details><summary>Show solution</summary><p>$2(0.6)/0.8=1.5$: just baseline-resolved.</p></details></div>
<div class="prob"><p>Why add a ¹³C-labelled version of a drug as internal standard in LC-MS?</p><details><summary>Show solution</summary><p>It behaves identically in extraction, chromatography and ionisation but is distinguished by mass, so the signal ratio corrects for losses and ion suppression.</p></details></div>
<div class="prob"><p>A peak at 8.0 min has base width 0.25 min. Find the plate number.</p><details><summary>Show solution</summary><p>$N=16\times(8.0/0.25)^2=16\times1024=16{,}400$.</p></details></div>
<div class="prob"><p>Standard addition: the unspiked sample gives signal 0.15; adding 2 µM raises it to 0.27. What was the original concentration?</p><details><summary>Show solution</summary><p>Slope $\frac{0.12}{2}=0.06$ per µM; $c_0=\frac{0.15}{0.06}=2.5$ µM.</p></details></div>
<div class="prob"><p>An unretained compound elutes at 1.0 min. A compound elutes at 7.0 min. What fraction of its time is spent in the stationary phase?</p><details><summary>Show solution</summary><p>$k=\frac{7.0-1.0}{1.0}=6$. Fraction stationary $=\frac{k}{1+k}=\frac67=86\%$.</p></details></div>
<div class="prob"><p>Resolution is 1.0 on a 15 cm column. What column length gives 1.5, all else equal?</p><details><summary>Show solution</summary><p>$R_s\propto\sqrt L$: $L=15\times1.5^2=34$ cm, with run time also 2.25 times longer.</p></details></div>
</div>
''', ['d3-17', 'd2-29'])
