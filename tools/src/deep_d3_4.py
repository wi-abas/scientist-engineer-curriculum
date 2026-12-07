L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-4', 'Foundation', r'''
<p>Methane (CH₄, molar mass 16 g/mol) and water (H₂O, 18 g/mol) are almost the same weight. Methane boils at −162 °C; water at +100 °C. To boil a liquid you do not break any of the bonds inside its molecules: steam is still H₂O. You only pull the molecules away from each other. So the 260-degree difference must come from how strongly the molecules stick to <em>one another</em>. These attractions between molecules, <b>intermolecular forces</b>, are far weaker than covalent bonds, yet they decide whether a substance is a gas, liquid or solid, what dissolves in what, how proteins fold and how DNA's two strands hold together.</p>

<h2>Core ideas</h2>

<h3>1. All intermolecular forces are electrical</h3>
<p>Every intermolecular force is an attraction between a region of partial negative charge on one molecule and partial positive charge on another. What differs is where the charges come from and how large and permanent they are. Compare the energies: a covalent bond is 150 to 500 kJ/mol, a hydrogen bond 5 to 30, dispersion between small molecules 1 to 10. The thermal energy available to jostle molecules apart at room temperature is about $RT\approx2.5$ kJ/mol. Forces near or below $RT$ are constantly broken and remade; that is why they can hold a liquid together while still letting it flow.</p>

<h3>2. London dispersion forces: present in everything</h3>
<p>Even a non-polar atom such as argon has an electron cloud that is symmetric only on average. At any instant the electrons may be slightly more on one side, creating a fleeting dipole. That dipole pushes the electrons of a neighbouring atom away, inducing an opposite dipole in it, and the two attract. A moment later the pattern has changed, but the attraction always follows, so on average it never cancels.</p>
<p>How strong dispersion is depends on how easily the electron cloud can be distorted (its <b>polarisability</b>). Big atoms and molecules, with many electrons held far from the nucleus, are more polarisable. That is why the halogens go from gas (F₂, Cl₂) to liquid (Br₂) to solid (I₂) down the group, and why boiling points of alkanes rise steadily with chain length. Shape matters too: long thin molecules touch over more surface than compact balls. n-Pentane boils at 36 °C; its compact isomer neopentane, with the same formula, at 9.5 °C. Geckos cling to glass using dispersion forces from millions of tiny hairs that bring huge contact area close to the surface.</p>

<h3>3. Dipole–dipole forces</h3>
<p>Polar molecules have permanent partial charges. In a liquid they tend to line up so that the δ+ end of one faces the δ− end of the next, which adds an attraction on top of dispersion. Compare propane (non-polar, boils at −42 °C) with acetaldehyde (polar C=O, similar size, boils at 20 °C).</p>

<h3>4. Hydrogen bonds: why water is special</h3>
<p>When hydrogen is bonded to nitrogen, oxygen or fluorine, three things combine. These atoms are very electronegative, so they pull the bonding electrons almost entirely away from the hydrogen. Hydrogen has no inner electrons, so the result is a nearly bare proton, a concentrated δ+ charge. And because it is so small, a lone pair on another N, O or F can approach very closely. The result is an unusually strong, directional attraction: a <b>hydrogen bond</b>, written O–H···O. The H-bearing molecule is the <b>donor</b>, the lone-pair molecule the <b>acceptor</b>.</p>
<p>Each water molecule has two hydrogens to donate and two lone pairs to accept, so in liquid water every molecule can take part in up to four hydrogen bonds, forming a constantly rearranging network. That network is why water boils so much higher than methane, why it has an exceptionally high heat capacity (useful for keeping body temperature steady) and high surface tension. In ice, the hydrogen bonds lock into an open hexagonal lattice with more empty space than the liquid, so <b>ice is less dense than water and floats</b>. Lakes freeze from the top, insulating the life below.</p>

<h3>5. Ion–dipole forces and dissolving</h3>
<p>When salt dissolves, the lattice of Na⁺ and Cl⁻ comes apart. Each ion is surrounded by water molecules, oriented with their δ− oxygens toward Na⁺ and their δ+ hydrogens toward Cl⁻. These ion–dipole attractions are strong enough to repay most of the cost of breaking the lattice.</p>
<p>A substance dissolves well when the attractions it forms with the solvent are comparable to those it gives up. Ethanol mixes with water because its O–H group forms hydrogen bonds with water about as good as the ones it breaks. Hexane cannot hydrogen-bond, so dissolving it would break water's hydrogen bonds with nothing to replace them; it stays separate. This is the reasoning behind "like dissolves like".</p>

<h3>6. The hydrophobic effect</h3>
<p>Oil and water separate, but not mainly because oil molecules attract each other strongly. A non-polar molecule in water forces the water molecules around it into a more ordered cage, to keep their hydrogen bonds intact. Ordering reduces entropy, which is unfavourable. When non-polar molecules cluster together, fewer water molecules are caged, and entropy rises. So non-polar parts are pushed together by water itself. This <b>hydrophobic effect</b> drives proteins to fold with their non-polar side chains buried inside, makes soap form micelles that trap grease, and assembles cell membranes from lipids with water-loving heads and water-fearing tails.</p>

<h3>7. In biology: strong because they are many and weak because they must let go</h3>
<p>DNA's two strands are held together by hydrogen bonds between bases: A–T pairs form 2, G–C pairs form 3, so DNA rich in G–C needs a higher temperature to separate. Protein α-helices and β-sheets are held by hydrogen bonds along the backbone. A drug binds its target through a combination of hydrogen bonds, hydrophobic contacts, ionic attractions and close shape fit. Each interaction is weak, so cells can zip and unzip DNA, fold and refold proteins, and let molecules bind and release, using only small amounts of energy.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: ranking boiling points</b><p>Rank CH₄, H₂S and H₂O by boiling point and explain.</p>
<p>CH₄ is non-polar and small: only weak dispersion (−162 °C). H₂S is bent and polar, with a larger, more polarisable sulfur atom: dipole–dipole plus more dispersion (−60 °C). H₂O forms hydrogen bonds (100 °C). Order: CH₄ &lt; H₂S &lt; H₂O. Note that H₂S is heavier than water but boils 160 degrees lower: hydrogen bonding beats size here.</p></div>

<div class="ex"><b>Example 2: two alcohols in water</b><p>Methanol (CH₃OH) mixes with water in any proportion, but 1-octanol (CH₃(CH₂)₇OH) barely dissolves. Why?</p>
<p>Both have one O–H group that hydrogen-bonds with water. In methanol it is most of the molecule. In octanol it is attached to an eight-carbon non-polar tail that would force water into ordered cages, and the hydrophobic effect wins. Pharmacologists use the octanol–water split of a drug (its "log P") as a stand-in for how readily it will cross fatty cell membranes.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking boiling breaks covalent bonds.</b> Boiling separates whole molecules; only the forces between them are overcome.</p>
<p><b>Calling any H in a molecule a hydrogen-bond donor.</b> Only H attached to N, O or F counts; the C–H hydrogens of methane do not hydrogen-bond.</p>
<p><b>Ignoring dispersion.</b> It exists in every molecule, and in large molecules it can outweigh dipole forces.</p>
<p><b>Explaining the hydrophobic effect as oil attracting oil.</b> It is mainly driven by water's entropy.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a symmetric atom like argon experience any attraction to its neighbours?</li>
<li>What three features make hydrogen bonds stronger than ordinary dipole–dipole forces?</li>
<li>Why is ice less dense than liquid water?</li>
<li>Why does octanol dissolve poorly in water even though it has an O–H group?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Rank by boiling point: CH₄, H₂O, H₂S, and explain.</p><details><summary>Show solution</summary><p>CH₄ &lt; H₂S &lt; H₂O. H₂S is polar with more dispersion than CH₄; H₂O has hydrogen bonds.</p></details></div>
<div class="prob"><p>Why does ethanol mix with water but hexane does not?</p><details><summary>Show solution</summary><p>Ethanol's O–H hydrogen-bonds with water. Hexane is non-polar and cannot, so mixing would disrupt water's hydrogen-bond network with nothing in return.</p></details></div>
<div class="prob"><p>Which has the higher boiling point, n-pentane or neopentane (same formula)? Why?</p><details><summary>Show solution</summary><p>n-Pentane (36 °C vs 9.5 °C): its long chain has more surface contact, so stronger dispersion forces.</p></details></div>
<div class="prob"><p>Which can hydrogen-bond with itself: CH₃OCH₃ (dimethyl ether), CH₃CH₂OH (ethanol), CH₃F?</p><details><summary>Show solution</summary><p>Only ethanol: it has H on O. Dimethyl ether and CH₃F have O or F acceptors but no H on N, O or F to donate (though they can accept hydrogen bonds from water).</p></details></div>
<div class="prob"><p>A DNA fragment A is 30% G–C and fragment B, the same length, is 60% G–C. Which separates into single strands at the lower temperature?</p><details><summary>Show solution</summary><p>A. G–C pairs have three hydrogen bonds (and stronger stacking) versus two for A–T, so B needs more heat to melt.</p></details></div>
<div class="prob"><p>Iodine (I₂) is non-polar, yet it is a solid at room temperature while water is a liquid. How?</p><details><summary>Show solution</summary><p>I₂ has 106 electrons in a large, very polarisable cloud, so its dispersion forces are strong enough to beat water's hydrogen bonding in total attraction.</p></details></div>
<div class="prob"><p>Estimate the ratio of a 20 kJ/mol hydrogen bond to the thermal energy $RT$ at 37 °C.</p><details><summary>Show solution</summary><p>$RT=8.314\times310=2.58$ kJ/mol; ratio about 8. Strong enough to hold structure, weak enough that groups of them can be broken by small inputs of energy.</p></details></div>
<div class="prob"><p>Soap molecules have a charged head and a long hydrocarbon tail. Describe how they lift grease from a plate.</p><details><summary>Show solution</summary><p>Tails bury themselves in the grease (non-polar with non-polar, driven by the hydrophobic effect) while heads face the water. The grease ends up inside micelles with a water-friendly surface, which rinse away.</p></details></div>
</div>
''', ['d3-3'])
