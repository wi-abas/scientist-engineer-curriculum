L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-2', 'Foundation', r'''
<p>In 1869 Dmitri Mendeleev arranged the 63 known elements by mass and noticed that similar behaviour came back at regular intervals. He trusted the pattern so much that he left gaps and predicted the properties of elements nobody had found: one below silicon should have an atomic mass near 72, a density near 5.5 g/cm³ and form an oxide with formula XO₂. Fifteen years later germanium turned up: mass 72.6, density 5.35, oxide GeO₂. How could a table predict an unknown element? Mendeleev did not know about electrons, but we do. The table repeats because electron shells repeat, and the trends across it come from one quantity: how strongly the nucleus pulls on the outermost electrons. Understand that pull and you can rank sizes, reactivities and bond types for elements you have never studied.</p>

<h2>Core ideas</h2>

<h3>1. How the table is built</h3>
<p>Elements are listed in order of atomic number $Z$. A new row (<b>period</b>) starts each time electrons begin a new shell, so period 3 runs from sodium ([Ne] 3s¹) to argon ([Ne] 3s² 3p⁶). Elements in the same column (<b>group</b>) have the same arrangement of valence electrons, just in a different shell, and so behave alike.</p>
<p>The table's blocks are the subshells being filled: the <b>s-block</b> (groups 1 and 2), the <b>p-block</b> (groups 13 to 18), the <b>d-block</b> (transition metals, groups 3 to 12) and the <b>f-block</b> (lanthanides and actinides, usually printed below). Some families have names: alkali metals (group 1), alkaline earth metals (2), halogens (17), noble gases (18). Metals occupy the left and centre, non-metals the upper right, and a staircase of <b>metalloids</b> (B, Si, Ge, As, Sb, Te) with in-between properties separates them.</p>

<h3>2. The master variable: effective nuclear charge</h3>
<p>An outer electron is attracted by the nucleus's $+Z$ charge but repelled by all the other electrons. Electrons in inner shells sit mostly between it and the nucleus, so they cancel, or <b>shield</b>, most of their own charge's worth of pull. Electrons in the same shell shield each other only a little, because they are as often outside as inside. A rough model:</p>
$$Z_{\text{eff}}\approx Z-(\text{number of inner-shell electrons}).$$
<p>Try it across period 2. Lithium: $Z=3$, two inner (1s) electrons, $Z_{\text{eff}}\approx1$. Carbon: $6-2=4$. Fluorine: $9-2=7$. Each step adds a proton and an electron in the same shell, and the new electron hardly shields the others, so the pull on the outer shell climbs steadily. (More careful calculations give smaller numbers, for example about 1.3 for lithium and 5.1 for fluorine, but the rising trend is the same.)</p>
<p>Now go down group 1. Lithium's valence electron is in shell 2, sodium's in shell 3, potassium's in shell 4. $Z_{\text{eff}}$ stays roughly constant (about 1 in the crude model: sodium is $11-10$), but each new shell is farther out, and Coulomb attraction weakens with distance.</p>
<p>So there are two levers: <b>across a period, $Z_{\text{eff}}$ rises at about the same distance; down a group, distance rises at about the same $Z_{\text{eff}}$.</b> Every trend below follows from these two sentences.</p>

<h3>3. Atomic radius</h3>
<p>Across a period, a stronger effective pull draws the outer shell in, so atoms shrink: lithium (152 pm) is more than twice the radius of fluorine (71 pm), even though fluorine has three times as many electrons. Down a group, each new shell adds a layer, so atoms grow: Li 152, Na 186, K 227, Rb 248 pm.</p>
<p><b>Ions.</b> A cation has lost its outer electrons, often an entire shell, and the remaining electrons are pulled in more tightly: Na⁺ (102 pm) is much smaller than Na. An anion has extra electrons that repel each other and are held by the same nuclear charge, so it swells: Cl⁻ (181 pm) is bigger than Cl (99 pm).</p>

<h3>4. Ionisation energy</h3>
<p>The <b>first ionisation energy</b> is the energy needed to remove the outermost electron from a gas-phase atom: $\text{X}(g)\to\text{X}^+(g)+e^-$. A stronger pull, or a closer electron, means more energy. So it rises across a period and falls down a group. The noble gases sit at the peaks (helium, 2372 kJ/mol, is the hardest of all), and the alkali metals sit at the troughs (caesium, 376 kJ/mol). The figure shows the saw-tooth for elements 1 to 20: a climb across each period, then a crash when a new shell begins.</p>
<p><b>Two small dips, both explained by subshells.</b> Boron (801) is lower than beryllium (900) because boron's outer electron is in 2p, which penetrates less than 2s and is higher in energy. Oxygen (1314) is lower than nitrogen (1402) because oxygen's fourth 2p electron must share an orbital with another electron; the extra repulsion makes it easier to remove.</p>
<p><b>Successive ionisation energies count the valence electrons.</b> Keep stripping electrons and the energy rises each time (each one leaves a more positive ion), but there is a huge jump when you break into a noble-gas core. Magnesium: 738, 1451, then 7733 kJ/mol. The jump after the second tells you it has two valence electrons.</p>

<h3>5. Electronegativity and what kind of bond forms</h3>
<p><b>Electronegativity</b> measures how strongly an atom pulls shared bonding electrons toward itself. It follows the same logic: high $Z_{\text{eff}}$ and a small radius mean a strong pull. So it increases across a period and decreases down a group. On the Pauling scale fluorine is the maximum (3.98), oxygen 3.44, nitrogen 3.04, carbon 2.55, hydrogen 2.20, sodium 0.93, caesium 0.79. Noble gases are usually left out because they rarely bond.</p>
<p>The <em>difference</em> in electronegativity between two bonded atoms predicts the bond type. If it is small (below about 0.4), electrons are shared about equally: a <b>non-polar covalent</b> bond (C–H, C–C). If it is moderate, electrons are shared unequally: a <b>polar covalent</b> bond with partial charges δ+ and δ− (O–H, C–O). If it is large (above roughly 1.7 to 2), one atom effectively takes the electrons: an <b>ionic</b> bond (Na–Cl, difference 2.23). These are points on a continuum, not separate boxes.</p>

<h3>6. Metallic character and ion charges</h3>
<p>Metals are elements that lose electrons easily (low ionisation energy). That is the bottom left of the table. Non-metals gain or share electrons (high electronegativity): the top right. So metallic character decreases across a period and increases down a group, which is why group 14 runs from carbon (non-metal) to silicon and germanium (metalloids) to tin and lead (metals).</p>
<p>Main-group elements form the ions that reach a noble-gas configuration: group 1 gives +1 (Na⁺), group 2 gives +2 (Mg²⁺), aluminium +3, group 16 gives −2 (O²⁻), group 17 gives −1 (Cl⁻). Knowing the charges lets you write formulas by balancing charge: aluminium oxide needs two Al³⁺ (+6) for three O²⁻ (−6): Al₂O₃.</p>
<p>Transition metals have 4s and 3d electrons of similar energy, so they can lose different numbers: Fe²⁺ and Fe³⁺, Cu⁺ and Cu²⁺. Switching easily between charges makes them excellent at passing electrons around, which is why they are the active sites of industrial catalysts and of many enzymes: iron in haemoglobin and cytochromes, copper in cytochrome oxidase, zinc in carbonic anhydrase.</p>

<h3>7. Reactivity down a group: two opposite stories</h3>
<p>The alkali metals get <em>more</em> reactive down the group: lithium fizzes in water, potassium ignites, caesium explodes. Their chemistry is losing an electron, and that gets easier as the electron moves farther out. The halogens get <em>less</em> reactive down the group: fluorine attacks almost anything, iodine is mild. Their chemistry is gaining an electron, and a farther, more shielded shell pulls an incoming electron less strongly. Same cause (distance from the nucleus), opposite effects, because one family gives and the other takes.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: ranking radii</b><p>Rank Na, Mg, K and Cl by atomic radius.</p>
<p>Na, Mg and Cl are in period 3; across a period radius shrinks as $Z_{\text{eff}}$ rises, so Na &gt; Mg &gt; Cl. K is below Na in group 1, with an extra shell, so it is larger than Na. Order: K &gt; Na &gt; Mg &gt; Cl. (Actual values: 227, 186, 160, 99 pm.)</p></div>

<div class="ex"><b>Example 2: identifying an element from ionisation energies</b><p>An element in period 3 has successive ionisation energies 578, 1817, 2745, 11,577 kJ/mol. Identify it.</p>
<p>The ratios between the first three are modest (about 3 and 1.5), but the fourth is more than four times the third. So the fourth electron comes from the inner core and the element has three valence electrons: group 13. In period 3 that is aluminium, which is why aluminium forms Al³⁺.</p></div>

<div class="ex"><b>Example 3: predicting bond type</b><p>Classify the bonds in HCl, MgO and CH₄ using electronegativities H 2.20, Cl 3.16, Mg 1.31, O 3.44, C 2.55.</p>
<p>HCl: difference 0.96, polar covalent with δ− on chlorine. MgO: 2.13, ionic (Mg²⁺ O²⁻), which is why it melts at 2852 °C and is used to line furnaces. CH₄: 0.35, essentially non-polar, which is why methane does not dissolve in water.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking more electrons always means a bigger atom.</b> Across a period electrons are added to the same shell while the nuclear pull increases, so atoms shrink.</p>
<p><b>Forgetting that trends have exceptions with reasons.</b> The Be→B and N→O dips in ionisation energy come from subshell energies and pairing, not noise.</p>
<p><b>Treating ionic and covalent as two separate kinds.</b> Bond polarity is a continuum set by the electronegativity difference.</p>
<p><b>Assuming all groups become more reactive downward.</b> Metals that lose electrons do; non-metals that gain electrons do the opposite.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why do electrons in the same shell shield each other poorly while inner electrons shield well?</li>
<li>Explain why atomic radius decreases across a period even though electrons are added.</li>
<li>What does a large jump in successive ionisation energies tell you, and why?</li>
<li>Why does reactivity increase down group 1 but decrease down group 17?</li>
<li>How would you predict whether a bond between two given elements is ionic or covalent?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Rank by radius: Na, Mg, K, Cl.</p><details><summary>Show solution</summary><p>K &gt; Na &gt; Mg &gt; Cl.</p></details></div>
<div class="prob"><p>Predict the formula of the compound of aluminium and oxygen.</p><details><summary>Show solution</summary><p>Al³⁺ and O²⁻; balance charge with 2 × (+3) = 3 × (−2): Al₂O₃.</p></details></div>
<div class="prob"><p>Element X has ionisation energies 738, 1451, 7733 kJ/mol. Which group?</p><details><summary>Show solution</summary><p>The jump after the second means two valence electrons: group 2 (it is magnesium).</p></details></div>
<div class="prob"><p>Is the bond in HCl ionic or covalent? (H 2.20, Cl 3.16)</p><details><summary>Show solution</summary><p>Difference 0.96: polar covalent, with a partial negative charge on Cl.</p></details></div>
<div class="prob"><p>Which is larger, and why: O²⁻ or F⁻? (Both have 10 electrons.)</p><details><summary>Show solution</summary><p>O²⁻. Both have the neon configuration, but oxygen's nucleus has 8 protons versus fluorine's 9, so it holds the same 10 electrons less tightly.</p></details></div>
<div class="prob"><p>Using the crude model, estimate $Z_{\text{eff}}$ for the valence electrons of sodium and chlorine. Which loses an electron more easily?</p><details><summary>Show solution</summary><p>Na: $11-10=1$. Cl: $17-10=7$. Same shell, much weaker pull on sodium's electron, so sodium loses it far more easily (ionisation energies 496 vs 1251 kJ/mol).</p></details></div>
<div class="prob"><p>Why is the first ionisation energy of oxygen lower than that of nitrogen, against the general trend?</p><details><summary>Show solution</summary><p>Nitrogen's three 2p electrons are each alone in an orbital. Oxygen's fourth 2p electron must pair up, and repulsion with its partner makes it easier to remove.</p></details></div>
<div class="prob"><p>Germanium is below silicon. Predict the formula of its chloride and whether it is a metal, non-metal or metalloid.</p><details><summary>Show solution</summary><p>Group 14, four valence electrons, like SiCl₄: GeCl₄. It sits on the staircase: a metalloid (and, like silicon, a semiconductor).</p></details></div>
</div>
''', ['d3-1'])
