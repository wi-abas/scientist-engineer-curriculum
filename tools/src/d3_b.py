L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

add('d3-14', 'Foundation', r'''
<p>A functional group is a specific arrangement of atoms that gives a molecule its characteristic reactions. Recognising them is like recognising words: once you know the groups, you can predict properties and read any molecule's name.</p>
<h2>Core ideas</h2>
<h3>The main groups</h3>
<table><tr><th>Group</th><th>Structure</th><th>Example</th><th>Notes</th></tr>
<tr><td>Alkyl halide</td><td>R–X</td><td>chloromethane</td><td>electrophilic C; substitution/elimination</td></tr>
<tr><td>Alcohol</td><td>R–OH</td><td>ethanol</td><td>H-bonding; oxidised to aldehydes/ketones/acids</td></tr>
<tr><td>Ether</td><td>R–O–R</td><td>diethyl ether</td><td>fairly unreactive solvents</td></tr>
<tr><td>Amine</td><td>R–NH₂, R₂NH, R₃N</td><td>methylamine</td><td>basic, nucleophilic; protonated at pH 7</td></tr>
<tr><td>Aldehyde</td><td>R–CHO</td><td>formaldehyde</td><td>reactive carbonyl</td></tr>
<tr><td>Ketone</td><td>R–CO–R</td><td>acetone</td><td>carbonyl</td></tr>
<tr><td>Carboxylic acid</td><td>R–COOH</td><td>acetic acid</td><td>acidic (pKa ~4–5)</td></tr>
<tr><td>Ester</td><td>R–COO–R</td><td>ethyl acetate</td><td>fruity smells; fats; polyesters</td></tr>
<tr><td>Amide</td><td>R–CONR₂</td><td>acetamide</td><td>very stable; the peptide bond</td></tr>
<tr><td>Thiol</td><td>R–SH</td><td>cysteine side chain</td><td>forms disulfide bridges</td></tr>
<tr><td>Phosphate ester</td><td>R–OPO₃²⁻</td><td>DNA backbone, ATP</td><td>energy currency, nucleic acids</td></tr>
<tr><td>Nitrile, nitro, aromatic ring, alkene, alkyne</td><td></td><td></td><td></td></tr></table>
<h3>IUPAC nomenclature (the system)</h3>
<ol><li>Find the longest carbon chain containing the main functional group: root name (meth-, eth-, prop-, but-, pent-, hex-, hept-, oct-, non-, dec-).</li>
<li>Suffix from the highest-priority group (acid &gt; ester &gt; amide &gt; nitrile &gt; aldehyde &gt; ketone &gt; alcohol &gt; amine): -oic acid, -oate, -amide, -nitrile, -al, -one, -ol, -amine. Alkenes -ene, alkynes -yne.</li>
<li>Number the chain to give the main group the lowest number.</li>
<li>Name substituents as prefixes (methyl-, chloro-, hydroxy-, amino-) alphabetically, with locants.</li></ol>
<p>Example: CH₃CH(OH)CH₂CH₃ is butan-2-ol. CH₃COCH₂CH₃ is butan-2-one. Many common names persist (acetone, acetic acid, toluene), and drugs have generic names (ibuprofen) and trade names.</p>
<h3>Groups decide properties</h3>
<p>Solubility (OH, NH, COOH make molecules water-friendly), acidity/basicity, reactivity, and how drugs interact with proteins (hydrogen-bond donors/acceptors, charged groups, hydrophobic rings).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Identify the functional groups in aspirin (acetylsalicylic acid).</p><details><summary>Show solution</summary><p>Carboxylic acid, ester, and an aromatic (benzene) ring.</p></details></div>
<div class="prob"><p>Name CH₃CH₂CH₂COOH and CH₃COOCH₂CH₃.</p><details><summary>Show solution</summary><p>Butanoic acid; ethyl ethanoate (ethyl acetate).</p></details></div>
<div class="prob"><p>Draw (describe) 3-methylpentan-2-one.</p><details><summary>Show solution</summary><p>A 5-carbon chain with C=O at carbon 2 and a methyl on carbon 3: CH₃–CO–CH(CH₃)–CH₂–CH₃.</p></details></div>
<div class="prob"><p>Which functional group links amino acids in proteins, and why is it so stable?</p><details><summary>Show solution</summary><p>The amide (peptide bond). Resonance gives the C–N partial double-bond character, making it planar and resistant to hydrolysis without enzymes.</p></details></div>
</div>
''', ['d3-13'])

