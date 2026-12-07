L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-10', 'Core', r'''
<p>The same standard dose of the painkiller codeine gives one person no pain relief at all and makes another dangerously drowsy. Codeine itself does little; the liver enzyme CYP2D6 converts a small part of it into morphine, which does the work. Some people inherit inactive versions of that enzyme and make almost no morphine; others inherit extra copies and make it unusually fast. The drug and the dose are the same; what differs is what each body does with it. That is the subject of <b>pharmacokinetics</b> (PK): how the body absorbs, distributes, chemically changes and removes a drug, which determines how much reaches the target and for how long. Its partner, <b>pharmacodynamics</b> (PD), is what the drug does to the body once it gets there, the subject of the previous lesson. Together, and with a little calculus, they explain how doses and dosing intervals are chosen, why it takes days for some drugs to reach full effect, and why patients respond so differently.</p>

<h2>Core ideas</h2>

<h3>1. ADME: the journey of a drug</h3>
<p>Pharmacokinetics is summarised as <b>ADME</b>: absorption, distribution, metabolism and excretion.</p>
<p><b>Absorption.</b> A drug injected into a vein (intravenously, IV) is entirely in the blood at once. A drug swallowed must dissolve, cross the gut wall, and then pass through the liver, because blood from the gut goes to the liver before reaching the rest of the body. Enzymes in the gut wall and liver may destroy much of it on this first pass, called <b>first-pass metabolism</b>. The fraction of an oral dose that reaches the general circulation unchanged is the <b>bioavailability</b> $F$, between 0 and 1. If the liver removes 90% of the drug passing through it, $F$ can be at most 0.1.</p>
<p><b>Distribution.</b> From blood the drug spreads into tissues, depending on how fat-soluble it is, how strongly it binds blood proteins (only unbound drug can leave the blood and act), and barriers such as the <b>blood–brain barrier</b>, a tight lining of brain capillaries that keeps many drugs out of the brain.</p>
<p><b>Metabolism</b>, mostly in the liver, converts drugs into forms that are easier to excrete. <b>Phase I</b> reactions, largely by a family of enzymes called <b>cytochrome P450s</b> (CYPs; CYP3A4 alone handles about half of all drugs), add or expose reactive groups, often by oxidation. <b>Phase II</b> reactions attach a large water-soluble group, such as glucuronic acid, so the kidneys can excrete the product. Usually this inactivates a drug, but some drugs, called <b>prodrugs</b>, are inactive until metabolised, like codeine.</p>
<p><b>Excretion</b> is mostly by the kidneys into urine, sometimes by the liver into bile. Drugs cleared by the kidney accumulate when kidney function falls, which is why doses of such drugs are adjusted in kidney disease.</p>

<h3>2. One compartment and first-order elimination</h3>
<p>The simplest useful model treats the body as one well-mixed tank of apparent volume $V_d$. If $A$ is the amount of drug in the body and $C$ the plasma concentration, then $A=V_dC$. The <b>volume of distribution</b> $V_d$ is defined by this equation, so it is an <i>apparent</i> volume: a drug that stays in blood has $V_d$ near the plasma volume of about 3 L, while a drug that piles up in fat or binds tissue proteins leaves little in plasma and appears to need a huge volume. Some drugs have $V_d$ of thousands of litres, far more than the body's real volume, because the plasma level is so low relative to the amount in the body.</p>
<p>For most drugs, elimination is <b>first order</b>: the rate of removal is proportional to concentration, because the enzymes and kidney are far from saturated. Define <b>clearance</b> $CL$ as the volume of plasma completely cleared of drug per unit time (for example litres per hour). Then the elimination rate is $CL\times C$, and</p>
$$V_d\frac{dC}{dt}=-CL\cdot C\quad\Rightarrow\quad C(t)=C_0e^{-kt},\qquad k=\frac{CL}{V_d}.$$
<p>The concentration falls by the same fraction in each equal time. Setting $C=C_0/2$ gives the <b>half-life</b>:</p>
$$t_{1/2}=\frac{\ln2}{k}=\frac{0.693\,V_d}{CL}.$$
<p>This shows that half-life depends on two separate physiological quantities. A drug can have a long half-life because it is cleared slowly (small $CL$) <i>or</i> because most of it hides in tissues where the liver and kidney cannot reach it (large $V_d$). Kidney failure lowers $CL$ and lengthens the half-life of kidney-cleared drugs.</p>
<p>The total exposure to a dose is the area under the concentration–time curve, AUC. Integrating the elimination rate over all time must account for every molecule that entered: $CL\times\text{AUC}=F\times\text{Dose}$, so</p>
$$\text{AUC}=\frac{F\cdot\text{Dose}}{CL}.$$
<p>Comparing AUC after an oral dose with AUC after the same IV dose is how bioavailability is measured.</p>

<h3>3. Repeated dosing and steady state</h3>
<p>Most drugs are given repeatedly. Each dose adds to what is left of the earlier ones, so levels build up until, over each dosing interval, the amount eliminated equals the amount given. This is <b>steady state</b>. Setting average input equal to average output gives the most important dosing equation:</p>
$$F\times\text{dosing rate}=CL\times C_{ss},$$
<p>where $C_{ss}$ is the average steady-state concentration. The steady-state level is set by clearance alone; $V_d$ does not appear.</p>
<p>How fast is steady state reached? The approach is exponential with the elimination rate constant, so after one half-life the level is 50% of the way there, after two 75%, after three 87.5%, after four about 94% and after five about 97%. Steady state takes about 4 to 5 half-lives, whatever the dose. A drug with a 24-hour half-life takes four to five days to reach its full level. Doubling the dose doubles the eventual level but does not get there faster.</p>
<p>If that wait is too long, a <b>loading dose</b> fills the tank at once: to reach a target concentration immediately, give $V_d\times C_{target}$ (divided by $F$ for oral drugs), then continue with the maintenance rate. The loading dose depends on $V_d$; the maintenance rate depends on $CL$. Try the simulator below: change the half-life and interval and watch levels rise toward a steady saw-tooth.</p>
<div class="viz" data-viz="pk"></div>
<p>The saw-tooth matters too. With doses every $\tau$ hours, levels peak just after each dose and fall to a trough before the next. The ratio of peak to trough is $e^{k\tau}$: if the interval equals one half-life the level halves between doses; if it is three half-lives, it falls eightfold. Drugs with short half-lives need frequent dosing or slow-release formulations to keep troughs above the effective level and peaks below the toxic one.</p>

<h3>4. When elimination saturates</h3>
<p>Metabolising enzymes have a limited capacity. Their rate follows <b>Michaelis–Menten kinetics</b>, rate $=V_{max}C/(K_m+C)$. When $C$ is much lower than $K_m$, this is approximately $(V_{max}/K_m)C$, proportional to $C$: first order. When $C$ is much higher than $K_m$, the rate approaches $V_{max}$, a constant: <b>zero-order</b> elimination, a fixed amount per hour regardless of level. Alcohol behaves this way at ordinary drinking levels: the liver removes roughly a fixed amount per hour. The anti-seizure drug phenytoin saturates within its normal therapeutic range, so a small increase in dose can produce a disproportionately large rise in level, which is why it is monitored closely.</p>

<h3>5. Why patients differ</h3>
<p>Age (newborns and older people clear many drugs more slowly), body size, kidney and liver function, other drugs and genes all change $F$, $V_d$ and $CL$. Interactions often act through CYP enzymes. An <b>inhibitor</b> of an enzyme, such as the antibiotic clarithromycin, or grapefruit juice (which blocks CYP3A4 in the gut wall), lowers the clearance or first-pass loss of drugs that enzyme handles, so their levels rise. An <b>inducer</b>, such as the tuberculosis drug rifampicin or the herbal remedy St John's wort, makes cells produce more enzyme over days, raising clearance and lowering levels, which can make other medicines, including hormonal contraceptives, fail.</p>
<p><b>Pharmacogenomics</b> is the study of how inherited gene variants affect drug response. CYP2D6 explains the codeine puzzle from the start. Similarly, variants of CYP2C19 reduce activation of the antiplatelet prodrug clopidogrel, and variants of the enzyme TPMT make some patients extremely sensitive to thiopurine drugs, so they are tested before treatment.</p>

<h3>6. Pharmacodynamics: from concentration to effect</h3>
<p>The receptor binding curve from the previous lesson becomes the <b>E<sub>max</sub> model</b>:</p>
$$E=\frac{E_{max}\,C}{EC_{50}+C},$$
<p>where $EC_{50}$ is the concentration giving half the maximal effect. Combining it with a PK model predicts the effect over time. Effects can lag behind plasma levels, because the drug must reach its site of action (an "effect compartment") or because the effect works through slow processes, such as warfarin waiting for existing clotting factors to wear out. With repeated exposure the body can adapt, producing <b>tolerance</b> (a smaller effect from the same concentration, as with opioids) or, less commonly, sensitisation. PK/PD modelling is used to plan doses in clinical trials and for groups that are hard to study directly, such as children.</p>
<p>For drugs with a narrow therapeutic window and variable kinetics, doctors measure blood levels and adjust, called <b>therapeutic drug monitoring</b>: for example the antibiotics vancomycin and gentamicin, lithium, digoxin, some anti-seizure drugs and the transplant drug tacrolimus.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: from clearance and volume to half-life</b>
<p>A drug has $V_d=70$ L and $CL=7$ L/h. Find $k$ and the half-life. After an IV dose giving $C_0=8$ mg/L, what is the level after 14 hours?</p>
<p>$k=7/70=0.1$ per hour; $t_{1/2}=0.693/0.1\approx6.9$ h. After 14 h, about two half-lives: $8e^{-1.4}\approx8\times0.247\approx2$ mg/L.</p></div>
<div class="ex"><b>Example 2: designing a regimen for a hypothetical drug</b>
<p>A drug has $CL=5$ L/h and $V_d=40$ L, oral $F=0.5$. The target average level is 4 mg/L. Find the maintenance rate and a loading amount.</p>
<p>Maintenance: absorbed drug must enter at $CL\times C_{ss}=5\times4=20$ mg/h, or 480 mg/day; dividing by $F$ gives 960 mg/day by mouth. Loading: $V_d\times C=40\times4=160$ mg absorbed, so 320 mg by mouth. Half-life is $0.693\times40/5\approx5.5$ h, so without loading, steady state would take about a day.</p></div>
<div class="ex"><b>Example 3: an interaction</b>
<p>A patient is at steady state on a drug cleared entirely by CYP3A4. A strong inhibitor is added that halves the drug's clearance. What happens to the steady-state level and half-life, and when?</p>
<p>$C_{ss}=F\cdot\text{rate}/CL$, so halving $CL$ doubles the steady-state level. The half-life doubles too ($t_{1/2}\propto V_d/CL$), so the new steady state is approached over 4 to 5 of the new, longer half-lives: the level creeps up over days, which is why such interactions can be noticed late.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Thinking a bigger dose reaches steady state faster.</b> Time to steady state depends only on half-life; dose sets the level.</li>
<li><b>Treating $V_d$ as a physical volume.</b> It is the volume that would be needed to hold the drug at plasma concentration; it can exceed body size.</li>
<li><b>Forgetting $F$</b> when converting between IV and oral amounts.</li>
<li><b>Assuming kinetics stay first order at all doses.</b> Saturable drugs can rise disproportionately with small dose changes.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Derive $t_{1/2}=0.693V_d/CL$ from the one-compartment model.</li>
<li>Why does the maintenance dosing rate depend on clearance but the loading dose on volume of distribution?</li>
<li>Why does it take about five half-lives to reach steady state?</li>
<li>What changes when elimination becomes zero order?</li>
<li>How can an enzyme inducer make a different drug fail?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>$V_d=40$ L, target 10 mg/L. What IV loading amount is needed?</p><details><summary>Show solution</summary><p>$40\times10=400$ mg.</p></details></div>
<div class="prob"><p>$CL=5$ L/h, target average steady-state concentration 4 mg/L, oral $F=0.5$. What daily amount is needed?</p><details><summary>Show solution</summary><p>Absorbed rate $5\times4=20$ mg/h $=480$ mg/day; divided by $F$: 960 mg/day.</p></details></div>
<div class="prob"><p>A drug with a 24-hour half-life is started without a loading dose. When is steady state roughly reached?</p><details><summary>Show solution</summary><p>After about 4 to 5 half-lives: 4 to 5 days.</p></details></div>
<div class="prob"><p>A drug's half-life is 4 hours. What fraction of a single IV dose remains after 12 hours?</p><details><summary>Show solution</summary><p>Three half-lives: $1/8=12.5\%$.</p></details></div>
<div class="prob"><p>An oral dose of 100 mg gives AUC 20 mg·h/L; an IV dose of 100 mg gives AUC 50 mg·h/L. What is $F$, and what is $CL$?</p><details><summary>Show solution</summary><p>$F=20/50=0.4$. From the IV dose, $CL=\text{Dose}/\text{AUC}=100/50=2$ L/h.</p></details></div>
<div class="prob"><p>A drug is given every 8 hours and has a half-life of 4 hours. What is the ratio of peak to trough at steady state (rapid absorption)?</p><details><summary>Show solution</summary><p>The interval is two half-lives, so the level falls to a quarter between doses: peak/trough $=4$.</p></details></div>
<div class="prob"><p>Why does kidney failure lengthen the half-life of gentamicin but not change its $V_d$ much?</p><details><summary>Show solution</summary><p>Gentamicin is cleared almost entirely by the kidneys, so $CL$ falls; $V_d$ reflects where the drug distributes, which is little changed. Since $t_{1/2}=0.693V_d/CL$, the half-life rises.</p></details></div>
<div class="prob"><p>The liver removes alcohol at a roughly constant 7 g per hour once levels are above a low threshold. How long does it take to clear 28 g, and why is this not exponential decay?</p><details><summary>Show solution</summary><p>About 4 hours. The enzymes are saturated, so the rate is fixed (zero order) rather than proportional to concentration.</p></details></div>
</div>
''', ['d5-9', 'd1-7', 'd1-32'])
