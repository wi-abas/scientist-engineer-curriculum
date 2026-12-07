L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-3', 'Foundation', r'''
<p>Carbon dioxide and water are both small molecules made of three atoms, with a central atom bonded to two others. Yet CO₂ is a gas that barely dissolves in water, while water itself boils only at 100 °C and dissolves salt, sugar and most of the molecules of life. The difference comes down to shape: CO₂ is a straight line and water is bent. Why would two simple molecules adopt different shapes, and why should a bend matter so much? This lesson builds the answer from one idea: atoms bond because sharing or transferring electrons lowers their energy, and electron pairs around an atom push each other as far apart as they can.</p>

<h2>Core ideas</h2>

<h3>1. Why atoms bond at all</h3>
<p>Two hydrogen atoms far apart do not interact. Bring them closer and each electron starts to feel both nuclei, and both nuclei feel the electron density gathered between them. This shared electron density acts like glue: it attracts both positive nuclei, so the energy falls. Push the atoms too close and the two nuclei repel strongly, so the energy rises again. The bond length is the distance at the bottom of this energy well (74 pm for H₂), and the depth of the well is the bond energy (436 kJ/mol). A bond forms whenever the combined arrangement has lower energy than the separate atoms, and that energy is released as heat.</p>

<h3>2. Three ways to bond</h3>
<p>The type of bond depends on how strongly each atom pulls on electrons (its electronegativity, from the previous lesson).</p>
<ul>
<li><b>Ionic bonding:</b> when a metal with a loosely held electron meets a strongly electronegative non-metal, an electron effectively transfers. Na⁺ and Cl⁻ then attract each other electrostatically. There is no single NaCl molecule: each ion is surrounded by six of the opposite charge in a crystal lattice. Breaking that lattice means breaking many strong attractions at once, so ionic solids have high melting points (NaCl melts at 801 °C). They conduct electricity only when molten or dissolved, when the ions can move.</li>
<li><b>Covalent bonding:</b> between non-metals, neither atom can take the electrons outright, so they share pairs. One shared pair is a single bond, two a double bond, three a triple bond. More shared pairs pull the atoms closer and hold them more strongly: C–C is 154 pm and 348 kJ/mol, C=C 134 pm and 614, C≡C 120 pm and 839. When the atoms differ in electronegativity, the pair is shared unequally and the bond is <b>polar</b>.</li>
<li><b>Metallic bonding:</b> metal atoms release their valence electrons into a shared "sea" that moves freely through a lattice of positive ions. The mobile electrons carry current and heat, and because the bonding is not tied to particular neighbours, layers of atoms can slide, which is why metals bend instead of shattering.</li>
</ul>

<h3>3. Lewis structures: bookkeeping for valence electrons</h3>
<p>A <b>Lewis structure</b> shows how valence electrons are arranged: shared pairs as lines and unshared pairs (<b>lone pairs</b>) as dots. Most second-row atoms end up with eight electrons around them (an octet, the noble-gas arrangement); hydrogen ends with two. The recipe:</p>
<ol><li>Count all valence electrons (add one for each negative charge, subtract one for each positive charge).</li>
<li>Choose a skeleton: the least electronegative atom usually goes in the centre; hydrogen is always on the outside.</li>
<li>Connect atoms with single bonds (two electrons each).</li>
<li>Give the outer atoms lone pairs until they have octets; put any electrons left over on the central atom.</li>
<li>If the central atom still lacks an octet, turn lone pairs on neighbours into double or triple bonds.</li></ol>
<p>To choose between possible structures, compute each atom's <b>formal charge</b>: valence electrons − lone-pair electrons − ½ (bonding electrons). The best structure keeps formal charges as close to zero as possible, with any negative charge on the more electronegative atom.</p>
<p><b>Resonance.</b> Sometimes two or more equally good structures exist. In the carbonate ion, CO₃²⁻, the double bond could be drawn to any of the three oxygens. The real ion is not flipping between them: it is a single blend, a <b>resonance hybrid</b>, in which the extra electron pair is spread over all three C–O bonds. Experiment confirms it: all three bonds have the same length, between a single and a double bond. Spreading electrons over more atoms lowers their energy, so resonance adds stability. Benzene and the carboxylate groups of amino acids are other examples.</p>

<h3>4. VSEPR: why molecules have the shapes they do</h3>
<p>Electron pairs are clouds of negative charge, and they repel each other. Around a central atom, the groups of electrons (single bonds, double or triple bonds, and lone pairs, each counting as one <b>electron domain</b>) arrange themselves to be as far apart as possible. This is Valence Shell Electron Pair Repulsion, and the geometry follows from pure geometry:</p>
<ul>
<li>2 domains: opposite sides, 180°, <b>linear</b>.</li>
<li>3 domains: corners of a triangle, 120°, <b>trigonal planar</b>.</li>
<li>4 domains: corners of a tetrahedron, 109.5°. (Try it with four balloons tied together: they adopt this shape by themselves.)</li>
<li>5 domains: <b>trigonal bipyramid</b> (90° and 120°); 6 domains: <b>octahedron</b> (90°).</li>
</ul>
<p>The <b>molecular shape</b> names only where the atoms are, but lone pairs still occupy space. Ammonia, NH₃, has four domains (three bonds, one lone pair), so the electron pairs are tetrahedral but the atoms form a <b>trigonal pyramid</b>. Water has four domains with two lone pairs: a <b>bent</b> molecule.</p>
<p><b>Why lone pairs squeeze the angles.</b> A lone pair is held by one nucleus only, so it spreads out closer to that atom and takes up more room than a bonding pair, which is stretched between two nuclei. Lone pairs push the bonds together: CH₄ is 109.5°, NH₃ 107°, H₂O 104.5°. Each added lone pair closes the angle further.</p>
<p><b>Answer to the opening puzzle.</b> In CO₂, carbon has two double bonds and no lone pairs: two domains, so it is linear. In H₂O, oxygen has two bonds and two lone pairs: four domains, so it is bent.</p>

<h3>5. Polarity: when bond dipoles add up</h3>
<p>A polar bond has a <b>dipole</b>: a separation of partial charges, which can be drawn as an arrow toward the more electronegative atom. A molecule is polar if its bond dipoles do not cancel when added as vectors. In CO₂, both C=O bonds are polar, but they point in exactly opposite directions and cancel: CO₂ is non-polar. In H₂O, the two O–H dipoles point partly in the same direction because of the bend, so they add to a net dipole: water is polar, with a δ− oxygen end and a δ+ hydrogen end.</p>
<p>Polar molecules attract each other and attract ions, which is why water dissolves salts and sugars and why it has an unusually high boiling point. Non-polar CO₂ interacts weakly with water. "Like dissolves like" is a summary of this: polar with polar, non-polar with non-polar.</p>

<h3>6. Hybridisation and σ and π bonds</h3>
<p>A carbon atom's valence orbitals are one 2s and three 2p, which point at 90° to each other. Yet methane's four C–H bonds are identical and point at 109.5°. The explanation: when carbon bonds, its orbitals mix (<b>hybridise</b>) into four equivalent <b>sp³</b> orbitals pointing to the corners of a tetrahedron. Hybridisation is the orbital description of what VSEPR predicts:</p>
<ul>
<li>4 domains: sp³ (tetrahedral).</li>
<li>3 domains: sp² (trigonal planar), leaving one unmixed p orbital.</li>
<li>2 domains: sp (linear), leaving two unmixed p orbitals.</li>
</ul>
<p>Head-on overlap of orbitals along the line between nuclei makes a <b>σ (sigma) bond</b>; every single bond is σ. The leftover p orbitals can overlap side by side above and below that line, making a <b>π (pi) bond</b>. A double bond is one σ plus one π; a triple bond is one σ plus two π. A σ bond looks the same from every angle, so atoms can rotate around it. A π bond would break if one end twisted, so double bonds are rigid. That rigidity is why <b>cis</b> and <b>trans</b> isomers of alkenes exist as distinct compounds.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: Lewis structure and shape of CO₂</b><p>Count: carbon 4 + two oxygens 6 + 6 = 16 valence electrons. Skeleton O–C–O uses 4. Give each O three lone pairs: 12 more, total 16, but carbon has only 4 electrons around it. Convert one lone pair on each O into a second bond: O=C=O, each oxygen with two lone pairs. Formal charges: all zero. Carbon has two domains and no lone pairs: linear, 180°, sp hybridised, with two π bonds. Polar bonds, non-polar molecule.</p></div>

<div class="ex"><b>Example 2: the shape of ammonia and its polarity</b><p>N has 5 valence electrons, each H 1: total 8. Three N–H bonds use 6; the remaining 2 are a lone pair on nitrogen. Four domains (3 bonds + 1 lone pair): tetrahedral electron arrangement, trigonal pyramidal molecule, angle about 107°. The N–H dipoles all point toward the nitrogen side and do not cancel, so NH₃ is polar, and its lone pair can accept a proton, which makes it a base.</p></div>

<div class="ex"><b>Example 3: formal charge in the nitrate ion</b><p>NO₃⁻ has 5 + 3(6) + 1 = 24 valence electrons. The best structure has one N=O and two N–O single bonds. Formal charge on N: $5-0-\frac12(8)=+1$. Double-bonded O: $6-4-\frac12(4)=0$. Each single-bonded O: $6-6-\frac12(2)=-1$. Sum: $+1+0-1-1=-1$, matching the ion's charge. The double bond can be drawn to any of the three oxygens, so nitrate is a resonance hybrid with three equal bonds, like carbonate, and is trigonal planar.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Ignoring lone pairs when predicting shape.</b> Lone pairs count as domains and set the geometry, even though the shape is named from the atoms only.</p>
<p><b>Assuming polar bonds mean a polar molecule.</b> Symmetric molecules (CO₂, BF₃, CCl₄) have bond dipoles that cancel.</p>
<p><b>Counting a double bond as two domains.</b> A double or triple bond points in one direction and is a single domain.</p>
<p><b>Thinking resonance structures interconvert.</b> The real molecule is one hybrid; the drawings are limitations of the notation.</p>
<p><b>Drawing NaCl as a molecule.</b> Ionic compounds are lattices; the formula gives the ratio of ions.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does bringing two hydrogen atoms together lower the energy, and what stops them getting closer than 74 pm?</li>
<li>Explain why lone pairs reduce bond angles.</li>
<li>Why is CO₂ non-polar even though its bonds are polar?</li>
<li>What is the difference between a σ and a π bond, and why does a double bond prevent rotation?</li>
<li>Why are all three C–O bonds in carbonate the same length?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Draw the Lewis structure of CO₂ and give its shape.</p><details><summary>Show solution</summary><p>16 valence electrons: O=C=O with two lone pairs on each O. Linear, 180°.</p></details></div>
<div class="prob"><p>Give the shape and polarity of NH₃ and BF₃.</p><details><summary>Show solution</summary><p>NH₃: trigonal pyramidal (one lone pair), polar. BF₃: three domains, no lone pairs on boron, trigonal planar; the three B–F dipoles cancel, so non-polar.</p></details></div>
<div class="prob"><p>Give the hybridisation of each carbon in ethene (C₂H₄) and ethyne (C₂H₂).</p><details><summary>Show solution</summary><p>Ethene: sp² (one σ and one π between the carbons). Ethyne: sp (one σ and two π).</p></details></div>
<div class="prob"><p>Why is the C–O bond length in the carbonate ion the same for all three oxygens?</p><details><summary>Show solution</summary><p>Resonance: the double bond is delocalised over the three positions; each C–O has bond order 4/3.</p></details></div>
<div class="prob"><p>Predict the shape and approximate bond angle of H₂S.</p><details><summary>Show solution</summary><p>Like water: two bonds and two lone pairs on sulfur, four domains, bent. The real angle is about 92°, smaller than water's, because sulfur's larger valence orbitals hybridise less.</p></details></div>
<div class="prob"><p>Is CCl₄ polar? Is CH₂Cl₂?</p><details><summary>Show solution</summary><p>CCl₄: tetrahedral with four identical C–Cl dipoles that cancel: non-polar. CH₂Cl₂: the C–Cl and C–H dipoles differ and do not cancel: polar.</p></details></div>
<div class="prob"><p>What is the shape of SF₆, and why can sulfur have more than eight electrons around it?</p><details><summary>Show solution</summary><p>Six domains, octahedral, 90°. Sulfur is in period 3 and is large enough to fit six neighbours around it; the octet rule is strict only for period 2 atoms.</p></details></div>
<div class="prob"><p>Calculate the formal charges in the cyanide ion, [C≡N]⁻, with one lone pair on each atom.</p><details><summary>Show solution</summary><p>C: $4-2-\frac12(6)=-1$. N: $5-2-\frac12(6)=0$. The negative charge sits on carbon, which is why cyanide binds metals (such as the iron in cytochrome oxidase) through its carbon.</p></details></div>
</div>
''', ['d3-2'])
