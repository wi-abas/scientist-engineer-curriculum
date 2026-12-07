L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-13', 'Foundation', r'''
<p>Chemists have catalogued well over a hundred million compounds, and the great majority contain carbon. Silicon sits directly below carbon in the periodic table and also forms four bonds, yet there is no silicon-based chemistry remotely as rich, and no silicon-based life. Why is carbon so special? And with so many compounds, how can anyone learn organic chemistry without memorising them all? The answers go together. Carbon's bonds are strong, it bonds well to itself and to a handful of other elements, and the resulting molecules react in predictable ways set by small groups of atoms. Learn why carbon builds the way it does, how to read the shorthand chemists draw, and where electrons are rich or poor in a molecule, and the hundred million compounds become variations on a few themes.</p>

<h2>Core ideas</h2>

<h3>1. Why carbon</h3>
<p>Carbon has four valence electrons (2s² 2p²): too many to lose easily and too few to gain easily, so it shares, forming four covalent bonds. Several properties combine to make it unique.</p>
<ul>
<li><b>Strong bonds to itself.</b> A C–C bond is about 348 kJ/mol, comparable to C–H (413) and C–O (358). So carbon can form long chains and rings that are as stable as its bonds to other atoms. Si–Si is only about 226 kJ/mol, much weaker than Si–O (452), so silicon chains readily turn into silicon–oxygen networks (sand and rock).</li>
<li><b>Small size.</b> Carbon atoms are small enough for their p orbitals to overlap side by side, so carbon forms stable double and triple bonds, adding shapes and reactivity.</li>
<li><b>Bonds that are strong but not too reactive.</b> C–C and C–H bonds are nearly non-polar, so most of a carbon skeleton is chemically quiet. Reactivity is concentrated in a few spots where other atoms (O, N, halogens) are attached.</li>
</ul>
<p>Four bonds per atom, chains, branches, rings and multiple bonds give an essentially unlimited number of skeletons, as the figure summarises.</p>

<h3>2. Reading skeletal structures</h3>
<p>Drawing every C and H of a large molecule would be unreadable, so chemists use <b>skeletal</b> (line-angle) structures:</p>
<ul>
<li>Each line is a bond; each corner and each line end is a carbon atom.</li>
<li>Hydrogens on carbon are not drawn. Every carbon has as many as it needs to make four bonds: a line end has 3, a corner between two lines 2, a junction of three lines 1.</li>
<li>All other atoms (O, N, S, halogens) are written, with any hydrogens attached to them.</li>
<li>Double and triple bonds are drawn as two or three lines.</li>
</ul>
<p>So a zig-zag of five lines is hexane, C₆H₁₄; a hexagon is cyclohexane, C₆H₁₂; a zig-zag of two lines ending in OH is propan-1-ol. Zig-zags are not decoration: they reflect the real tetrahedral angles of sp³ carbons. Computers use text strings called <b>SMILES</b>: ethanol is <code>CCO</code>, acetic acid <code>CC(=O)O</code>, benzene <code>c1ccccc1</code> (lower-case letters mark aromatic atoms).</p>

<h3>3. The hydrocarbon families</h3>
<p>Compounds of only carbon and hydrogen fall into families according to their carbon–carbon bonds, with the geometry from the bonding lesson:</p>
<ul>
<li><b>Alkanes</b> have only single bonds; every carbon is sp³ and tetrahedral. Methane, ethane, propane, butane... General formula $\text{C}_n\text{H}_{2n+2}$. With only strong, non-polar bonds, they do little except burn, which is why they are fuels and waxes. Rotation about C–C single bonds is free, so chains wriggle between shapes called <b>conformations</b>.</li>
<li><b>Alkenes</b> contain a C=C double bond. The two carbons are sp², the six atoms around the double bond lie in a plane, and the π bond's electrons sit above and below that plane, exposed and loosely held. That makes alkenes reactive: other molecules add across the double bond. Since π bonds prevent rotation, alkenes can have cis and trans isomers.</li>
<li><b>Alkynes</b> contain C≡C: sp, linear, with two π bonds.</li>
<li><b>Aromatic compounds</b>, the benzene family. Benzene, C₆H₆, is a flat ring of six sp² carbons, each with one p orbital sticking up. The six p orbitals overlap all the way around the ring, and the six π electrons spread over all six carbons. This delocalisation makes benzene far more stable than three ordinary double bonds would be (by about 150 kJ/mol). The pattern generalises as <b>Hückel's rule</b>: flat rings with a continuous loop of p orbitals and $4n+2$ π electrons (2, 6, 10...) are aromatic. Because adding across a bond would destroy that stability, aromatic rings prefer to swap a hydrogen for something else (substitution) rather than add.</li>
</ul>

<h3>4. Functional groups: where the chemistry happens</h3>
<p>Swap a hydrogen on a hydrocarbon for an oxygen- or nitrogen-containing group and you create a <b>functional group</b>: alcohols (–OH), ethers (C–O–C), aldehydes and ketones (C=O), carboxylic acids (–COOH), esters, amines (–NH₂), amides, and more. Each behaves in much the same way whatever skeleton it is attached to, because its reactivity comes from the polarity and lone pairs of the heteroatoms, not from the C–H backbone. This is what makes organic chemistry learnable: learn what a group does, and you know what millions of molecules containing it do. The next lesson surveys them.</p>

<h3>5. Isomers: same atoms, different molecules</h3>
<p>Molecules with the same molecular formula but different structures are <b>isomers</b>, and they are genuinely different compounds with different properties.</p>
<ul>
<li><b>Constitutional isomers</b> differ in which atoms are bonded to which. C₄H₁₀ is either butane (a straight chain) or 2-methylpropane (a branched one). C₂H₆O is either ethanol (a liquid that hydrogen-bonds, boiling at 78 °C) or dimethyl ether (a gas, boiling at −24 °C). The number of possibilities grows explosively: C₁₀H₂₂ has 75 isomers, C₂₀H₄₂ over 366,000.</li>
<li><b>Stereoisomers</b> have the same connections but differ in 3D arrangement: cis/trans alkenes and mirror-image molecules. A later lesson covers them.</li>
</ul>

<h3>6. Where electrons are rich and poor: nucleophiles and electrophiles</h3>
<p>Almost all organic reactions follow one pattern: electrons flow from a place where they are plentiful to a place where they are lacking. Electronegative atoms create such places. In a C=O bond, oxygen pulls electron density toward itself, leaving the carbon δ+. In C–Cl, the carbon is again δ+.</p>
<ul>
<li>A <b>nucleophile</b> ("nucleus-loving") is electron-rich: it has a lone pair, a π bond or a negative charge it can use to form a new bond. Examples: OH⁻, water, ammonia, amines, alkenes.</li>
<li>An <b>electrophile</b> ("electron-loving") is electron-poor: a δ+ carbon, a positive ion such as H⁺ or a carbocation.</li>
</ul>
<p>Chemists track the flow with <b>curved arrows</b>, from the electrons (a lone pair or bond) to where they go. Once you can label nucleophilic and electrophilic sites, you can usually predict where two molecules will react: the nucleophile's electrons attack the electrophile's δ+ atom.</p>

<h3>7. Acidity: a tool for judging stability</h3>
<p>How readily a molecule gives up H⁺ depends on how stable the negative ion left behind is. A more stable conjugate base means a stronger acid (lower pKa). Three effects stabilise a negative charge:</p>
<ul>
<li><b>Electronegativity</b> of the atom holding it: O⁻ is more stable than N⁻, which is more stable than C⁻. So alcohols (pKa about 16) are far more acidic than amines (about 35) and alkanes (about 50).</li>
<li><b>Resonance:</b> spreading the charge over several atoms. In acetate, the charge is shared by two oxygens; in ethoxide it sits on one. So acetic acid (pKa 4.76) is about $10^{11}$ times more acidic than ethanol (about 16). Phenol (pKa 10) is in between: its charge spreads into the benzene ring.</li>
<li><b>Induction:</b> nearby electronegative atoms pull electron density through the bonds, spreading the charge. Trifluoroacetic acid (pKa 0.2) is far stronger than acetic acid.</li>
</ul>
<p>These same three effects decide the stability of every charged intermediate in reaction mechanisms, so they are worth learning well.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: from skeletal structure to formula</b><p>A skeletal structure shows a hexagon with one corner bearing a line to OH. What is the formula?</p>
<p>Six ring carbons. The carbon carrying OH has two ring bonds and one bond to O, so it needs 1 H. The other five carbons each have two ring bonds and need 2 H: 10 H. Plus the H on oxygen: total C₆H₁₂O, cyclohexanol.</p></div>

<div class="ex"><b>Example 2: counting isomers</b><p>Find all constitutional isomers of C₅H₁₂.</p>
<p>Five-carbon chain: pentane. Four-carbon chain with one methyl branch: it must go on carbon 2 (on carbon 1 it just extends the chain): 2-methylbutane. Three-carbon chain with two methyls, both on the middle carbon: 2,2-dimethylpropane (neopentane). Three in all.</p></div>

<div class="ex"><b>Example 3: labelling reactive sites</b><p>In acetone, (CH₃)₂C=O, where would a nucleophile like hydroxide attack, and why?</p>
<p>Oxygen is more electronegative than carbon, so the C=O carbon is δ+ (and the π bond can accept electrons by moving them onto oxygen). OH⁻ attacks the carbonyl carbon, and the π electrons move onto the oxygen. The methyl hydrogens and the C–C bonds are non-polar bystanders.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Forgetting implicit hydrogens.</b> Every carbon in a skeletal structure has four bonds; count the hidden H's.</p>
<p><b>Counting the same molecule twice as different isomers.</b> A chain drawn bent or flipped is the same compound; check the longest chain and branch positions.</p>
<p><b>Drawing a carbon with five bonds.</b> Carbon has at most four.</p>
<p><b>Thinking benzene has alternating single and double bonds.</b> All six C–C bonds are equal; the π electrons are delocalised.</p>
<p><b>Arrows from atoms instead of electrons.</b> Curved arrows start at a lone pair or a bond.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why can carbon form long stable chains when silicon generally cannot?</li>
<li>Why are alkanes unreactive while alkenes react readily?</li>
<li>What makes benzene unusually stable, and how does that affect its reactions?</li>
<li>Why does a C=O carbon attract nucleophiles?</li>
<li>Explain why acetic acid is much more acidic than ethanol.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How many hydrogens are implied in the skeletal structure of cyclohexane? What is its formula?</p><details><summary>Show solution</summary><p>Each carbon has 2: C₆H₁₂.</p></details></div>
<div class="prob"><p>Describe the constitutional isomers of C₅H₁₂.</p><details><summary>Show solution</summary><p>Pentane (straight), 2-methylbutane, 2,2-dimethylpropane (neopentane).</p></details></div>
<div class="prob"><p>Why is acetic acid (pKa 4.76) far more acidic than ethanol (pKa about 16)?</p><details><summary>Show solution</summary><p>Acetate's negative charge is delocalised by resonance over two oxygens; ethoxide's is localised on one.</p></details></div>
<div class="prob"><p>Is water a nucleophile or an electrophile when it attacks a carbonyl carbon?</p><details><summary>Show solution</summary><p>A nucleophile: its oxygen lone pairs attack the partially positive carbonyl carbon.</p></details></div>
<div class="prob"><p>Write the SMILES string for propane and for propan-2-ol.</p><details><summary>Show solution</summary><p>Propane: <code>CCC</code>. Propan-2-ol: <code>CC(O)C</code> (the branch in parentheses hangs from the middle carbon).</p></details></div>
<div class="prob"><p>Draw (describe) two constitutional isomers with formula C₂H₆O and predict which has the higher boiling point.</p><details><summary>Show solution</summary><p>Ethanol, CH₃CH₂OH, and dimethyl ether, CH₃OCH₃. Ethanol: it has O–H and hydrogen-bonds with itself (78 °C versus −24 °C).</p></details></div>
<div class="prob"><p>Which is more acidic, CH₃COOH or CF₃COOH? Explain.</p><details><summary>Show solution</summary><p>CF₃COOH (pKa about 0.2). The three fluorines pull electron density away through the bonds (induction), spreading and stabilising the negative charge of the conjugate base.</p></details></div>
<div class="prob"><p>Is cyclooctatetraene (an eight-membered ring with four C=C, 8 π electrons) aromatic by Hückel's rule?</p><details><summary>Show solution</summary><p>No: 8 is not of the form $4n+2$. In fact the molecule avoids being flat (it is tub-shaped) and reacts like an ordinary alkene.</p></details></div>
</div>
''', ['d3-3'])
