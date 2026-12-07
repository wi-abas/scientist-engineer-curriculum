L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-15', 'Core', r'''
<p>Treat 1-bromobutane with hydroxide and you get butan-1-ol, the bromine swapped for OH. Treat tert-butyl bromide, an isomer with the bromine on a carbon crowded by three methyl groups, with the same reagent and the result can be quite different: the reaction is fast, the rate does not care how much hydroxide is present, and with a strong base you get mostly an alkene instead. Same atoms, same reagent, different outcome. To predict such outcomes you need to see, step by step, which bonds break and form and in what order: the <b>reaction mechanism</b>. The good news is that a handful of mechanisms, driven by the same few principles of electron flow and stability, explain the vast majority of organic reactions.</p>

<h2>Core ideas</h2>

<h3>1. Curved arrows: the grammar of mechanisms</h3>
<p>A mechanism is drawn with <b>curved arrows</b> showing where electrons move. An arrow starts at a pair of electrons (a lone pair or a bond) and ends where that pair goes: at an atom, to form a new bond, or onto an atom, as a new lone pair. A full arrowhead moves two electrons; a half arrowhead ("fishhook") moves one, as in radical reactions. Every step must conserve charge, and no carbon may end up with more than four bonds, so when a nucleophile forms a new bond to carbon, some other bond to that carbon must break.</p>
<p>Nearly every polar mechanism is a combination of four elementary moves: a nucleophile attacks an electrophile; a leaving group departs, taking its bonding electrons; a proton is transferred; or electrons rearrange within a molecule. The figure compares the two classic substitution routes.</p>

<h3>2. Nucleophilic substitution: S<sub>N</sub>2</h3>
<p>In R–X (X a halogen), carbon is δ+, and X⁻ is a stable ion, a good <b>leaving group</b>. A nucleophile can replace it: Nu⁻ + R–X → R–Nu + X⁻. The first way is a single concerted step called <b>S<sub>N</sub>2</b> (substitution, nucleophilic, bimolecular).</p>
<p>The nucleophile approaches the carbon from the side opposite the leaving group, the only direction where the C–X bond's empty antibonding orbital is accessible. As the new bond forms, the old one breaks. At the halfway point (the transition state) carbon is partly bonded to both, and its three other groups lie flat in a plane. Then they flip through, like an umbrella turning inside out in the wind. Three consequences follow directly from this picture:</p>
<ul>
<li><b>Rate = $k$[R–X][Nu⁻].</b> Both species are in the single step, so the rate depends on both concentrations.</li>
<li><b>Inversion of configuration.</b> If the carbon is a stereocentre, the product has the opposite 3D arrangement.</li>
<li><b>Sensitive to crowding.</b> The nucleophile must reach the back of the carbon. Methyl and primary carbons react fast; secondary slowly; tertiary, with three bulky groups blocking the back side, essentially not at all.</li>
</ul>

<h3>3. Nucleophilic substitution: S<sub>N</sub>1</h3>
<p>The second route has two steps. First the leaving group departs on its own, leaving a <b>carbocation</b>: a carbon with only three bonds and a positive charge, flat (sp²) with an empty p orbital. Then the nucleophile attacks the cation. The first step is slow (breaking a bond with no help), the second very fast, so the rate depends only on the first: <b>rate = $k$[R–X]</b>, unimolecular, S<sub>N</sub>1.</p>
<p>This route is only possible if the carbocation is reasonably stable. Alkyl groups stabilise a positive charge: their C–H and C–C bonds can donate a little electron density into the empty p orbital (hyperconjugation). So carbocation stability is tertiary &gt; secondary &gt; primary &gt; methyl, and resonance (an adjacent double bond or benzene ring) helps even more. Polar protic solvents like water, which surround and stabilise both the cation and the departing anion, help the first step.</p>
<p>Since the carbocation is flat, the nucleophile can attack from either face, so a stereocentre becomes a mixture of both configurations (often close to racemic).</p>
<p>This resolves the opening puzzle. 1-Bromobutane is primary: open at the back, poor carbocation, so S<sub>N</sub>2. tert-Butyl bromide is tertiary: blocked at the back, stable cation, so S<sub>N</sub>1, with a rate independent of hydroxide.</p>

<h3>4. Elimination: E1 and E2</h3>
<p>A nucleophile is a species with a lone pair; so is a base. Instead of attacking carbon, it can remove a proton from the carbon next to the one bearing the leaving group. The electrons of that C–H bond swing in to form a C=C double bond as the leaving group departs. This is <b>elimination</b>, and it makes alkenes.</p>
<ul>
<li><b>E2</b> is one concerted step, like S<sub>N</sub>2, with rate = $k$[R–X][base]. The H and the leaving group must be on opposite sides (anti) so their orbitals line up.</li>
<li><b>E1</b> goes through the same carbocation as S<sub>N</sub>1, which then loses a neighbouring proton.</li>
</ul>
<p>Substitution and elimination compete. Strong, bulky bases (which have trouble reaching carbon but can easily grab an exposed hydrogen), tertiary substrates and high temperature favour elimination. When several alkenes can form, the more substituted one (more alkyl groups on the double bond, hence more stable) usually dominates: <b>Zaitsev's rule</b>.</p>

<h3>5. Addition to alkenes</h3>
<p>An alkene's π electrons are exposed and loosely held, so the alkene acts as a nucleophile. With HBr: the π bond attacks H⁺, forming a C–H bond on one carbon and leaving a carbocation on the other; then Br⁻ attacks the cation. Which carbon gets the H? The one that leaves the <em>more stable</em> carbocation on its neighbour. With propene, adding H to the end carbon gives a secondary cation, adding it to the middle gives a primary one, so the secondary forms and the product is 2-bromopropane. This is <b>Markovnikov's rule</b> ("H goes to the carbon that already has more H's"), and the mechanism explains why it holds.</p>

<h3>6. Aromatic substitution</h3>
<p>Benzene's π electrons are a nucleophile too, but a reluctant one, because reacting temporarily breaks the aromatic ring. It needs a strong electrophile, made with a catalyst: NO₂⁺ for nitration, Br⁺-like species for bromination, carbocations or acylium ions for Friedel–Crafts reactions. The ring attacks the electrophile, forming a cation spread over the ring; then it loses H⁺ and regains its aromatic stability. Net result: an H is replaced, and the ring survives. Groups already on the ring steer the next one. Electron-donating groups (–OH, –CH₃) activate the ring and direct to the positions next to or opposite them (ortho and para), where the intermediate cation is best stabilised. Electron-withdrawing groups (–NO₂, –COOH) deactivate and direct to the meta position.</p>

<h3>7. Reactions of the carbonyl group</h3>
<p>The C=O group is everywhere in biology and synthesis. Its carbon is δ+ and its π bond can accept electrons by pushing them onto oxygen, so nucleophiles attack it.</p>
<ul>
<li><b>Aldehydes and ketones: addition.</b> The nucleophile adds to carbon, the oxygen becomes O⁻ and is then protonated. Hydride (from NaBH₄) gives alcohols; carbon nucleophiles such as Grignard reagents build new C–C bonds; amines add and then lose water to form imines.</li>
<li><b>Carboxylic acid derivatives: addition then elimination.</b> When the carbonyl carbon also carries a leaving group (Cl, OCOR, OR, NR₂), the tetrahedral intermediate collapses back to C=O and expels that group. Net result: one group swapped for another, called <b>acyl substitution</b>. Esters hydrolyse to acids, acids and amines join into amides. Reactivity follows how good a leaving group is and how much the group's lone pair calms the carbonyl: acid chloride &gt; anhydride &gt; ester &gt; amide.</li>
</ul>
<p>Amides are the least reactive because nitrogen donates its lone pair strongly into the carbonyl (resonance), making the carbon less δ+, and because NR₂⁻ is a very poor leaving group. That stability is exactly why proteins, held together by amide (peptide) bonds, last for years in water.</p>

<h3>8. What controls the outcome</h3>
<p>Every mechanism above comes down to a few questions:</p>
<ul>
<li><b>How stable are the intermediates?</b> More stable carbocations, carbanions and radicals form faster (their transition states are lower in energy).</li>
<li><b>How good is the leaving group?</b> Good leaving groups are weak bases, stable on their own: I⁻ &gt; Br⁻ &gt; Cl⁻ ≫ F⁻, OH⁻. Alcohols react only after OH is converted to something better, such as water (by protonation) or a tosylate.</li>
<li><b>How strong and how bulky is the nucleophile or base?</b></li>
<li><b>What solvent and temperature?</b> Polar protic solvents favour ionisation (S<sub>N</sub>1/E1); heat favours elimination.</li>
<li><b>Kinetic or thermodynamic control?</b> At low temperature the product formed fastest dominates; at high temperature, with reversible steps, the most stable product wins.</li>
</ul>
<p>Enzymes use the same mechanisms. A serine protease cuts proteins by acyl substitution, with a serine OH as the nucleophile, made more reactive by a neighbouring histidine that takes its proton. Kinases transfer phosphate by nucleophilic attack on phosphorus. Synthetic chemists plan routes by <b>retrosynthesis</b>: working backwards from the target, cutting bonds that a known mechanism could form.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: stereochemistry from mechanism</b><p>(R)-2-bromobutane reacts with OH⁻ in acetone. Predict the product.</p>
<p>Secondary carbon, strong nucleophile, polar aprotic solvent (which does not stabilise ions): S<sub>N</sub>2. Back-side attack inverts the stereocentre: (S)-butan-2-ol. (The R/S label flips here because OH takes the same priority rank as Br did.)</p></div>

<div class="ex"><b>Example 2: choosing between pathways</b><p>tert-Butyl bromide is treated (a) with water at room temperature, (b) with potassium tert-butoxide, a strong bulky base, with heating. Predict the main product in each case.</p>
<p>(a) Tertiary, weak nucleophile, polar protic solvent: S<sub>N</sub>1. The carbocation is captured by water and loses H⁺: tert-butanol. (b) Strong bulky base, heat: E2. A proton is removed from a methyl group: 2-methylpropene.</p></div>

<div class="ex"><b>Example 3: Markovnikov addition</b><p>Predict the product of HCl adding to 2-methylpropene, (CH₃)₂C=CH₂.</p>
<p>Protonating the CH₂ end gives a tertiary cation, (CH₃)₃C⁺; protonating the other end gives a primary one. The tertiary forms; Cl⁻ attacks it: 2-chloro-2-methylpropane, (CH₃)₃CCl.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Arrows pointing the wrong way.</b> Arrows go from electrons to where they end up, from nucleophile to electrophile, never from the H⁺ to the base.</p>
<p><b>Proposing S<sub>N</sub>2 at a tertiary carbon,</b> or S<sub>N</sub>1 at a primary one. Check crowding and cation stability.</p>
<p><b>Making a carbon with five bonds.</b> When a bond forms to a saturated carbon, another must break in the same step.</p>
<p><b>Forgetting that every base is a nucleophile and vice versa.</b> Substitution and elimination always compete.</p>
<p><b>Using OH⁻ as a leaving group.</b> It is a strong base and leaves poorly; protonate it or convert it first.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does S<sub>N</sub>2 cause inversion of configuration while S<sub>N</sub>1 causes racemisation?</li>
<li>Why is the S<sub>N</sub>1 rate independent of the nucleophile's concentration?</li>
<li>Explain Markovnikov's rule in terms of carbocation stability.</li>
<li>Why does benzene undergo substitution rather than addition?</li>
<li>Why are amides much more stable to hydrolysis than esters?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>(R)-2-bromobutane reacts with OH⁻ by S<sub>N</sub>2. What is the configuration of the product?</p><details><summary>Show solution</summary><p>(S)-butan-2-ol: back-side attack inverts the stereocentre.</p></details></div>
<div class="prob"><p>Why does tert-butyl bromide react by S<sub>N</sub>1 rather than S<sub>N</sub>2?</p><details><summary>Show solution</summary><p>Three methyl groups block back-side attack, while the tertiary carbocation is stabilised.</p></details></div>
<div class="prob"><p>Predict the major product of HBr adding to propene.</p><details><summary>Show solution</summary><p>2-Bromopropane, via the more stable secondary carbocation (Markovnikov).</p></details></div>
<div class="prob"><p>Why are amides much less reactive than esters toward hydrolysis?</p><details><summary>Show solution</summary><p>Nitrogen donates its lone pair into the carbonyl more strongly, reducing the carbon's electrophilicity, and NR₂⁻ is a very poor leaving group.</p></details></div>
<div class="prob"><p>For an S<sub>N</sub>2 reaction, what happens to the rate if [R–X] is doubled and [Nu⁻] is halved? For S<sub>N</sub>1?</p><details><summary>Show solution</summary><p>S<sub>N</sub>2: $2\times\frac12=1$, unchanged. S<sub>N</sub>1: rate depends only on [R–X], so it doubles.</p></details></div>
<div class="prob"><p>Rank as leaving groups: Cl⁻, I⁻, F⁻, OH⁻. Why does an alcohol react with HBr only after its OH is protonated?</p><details><summary>Show solution</summary><p>I⁻ &gt; Cl⁻ &gt; F⁻ &gt; OH⁻, in order of decreasing stability (increasing basicity) of the departing ion. Protonation turns –OH into –OH₂⁺, whose leaving group is a neutral water molecule, a very weak base that departs easily.</p></details></div>
<div class="prob"><p>2-Bromo-2-methylbutane undergoes E2 with ethoxide. Which alkene is the major product?</p><details><summary>Show solution</summary><p>Zaitsev: the more substituted alkene, 2-methylbut-2-ene, (CH₃)₂C=CHCH₃, over 2-methylbut-1-ene. (With a very bulky base, the less substituted alkene can win.)</p></details></div>
<div class="prob"><p>Methoxybenzene (anisole) and nitrobenzene each undergo bromination. Which reacts faster, and where does the bromine go?</p><details><summary>Show solution</summary><p>Anisole: –OCH₃ donates electrons by resonance, activating the ring and directing ortho/para; it reacts much faster. Nitrobenzene: –NO₂ withdraws electrons, deactivating the ring and directing meta.</p></details></div>
</div>
''', ['d3-14', 'd3-9'])
