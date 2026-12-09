L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-5', 'Foundation', r'''
<p>Cut any triangle out of paper, tear off its three corners, and line them up edge to edge. They always make a straight line, whatever triangle you started with. Why? Not because you tried a few and it worked, but because it <em>has</em> to. Euclidean geometry is the art of showing why: you start from a few obvious facts and build everything else by pure logic, so that each result is certain rather than merely observed. That makes it your first real training in <b>proof</b>. It also gives results used everywhere in science: angles, similar triangles, areas, and the surprising way size changes shape in nature.</p>

<h2>Core ideas</h2>

<h3>1. Angles, and why a triangle's angles make a straight line</h3>
<p>Start with what is obvious: angles on a straight line add to $180^\circ$, angles around a point add to $360^\circ$, and <b>vertically opposite</b> angles (across an intersection) are equal. The key extra fact is about parallel lines. When a line crosses two parallel lines, the angles in matching positions (corresponding angles) are equal, and so are the "Z-shaped" alternate angles. Now take any triangle $ABC$ and draw a line through $A$ parallel to the opposite side $BC$. The two new angles beside $A$ are alternate to the angles at $B$ and $C$, so they equal them. Together with the angle at $A$ they make a straight line: $A+B+C=180^\circ$. That is the torn-corners result, now proved.</p>
<p>It extends. Cut an $n$-sided polygon into triangles from one corner: you get $n-2$ triangles, so the angles add up to $(n-2)\cdot180^\circ$. A hexagon: $4\times180^\circ=720^\circ$, so each corner of a regular hexagon is $120^\circ$.</p>

<h3>2. Congruent and similar triangles</h3>
<p>Two triangles are <b>congruent</b> if one is a copy of the other (same shape and size). You do not need to check all six measurements; each of these is enough, because it leaves no freedom:</p>
<ul><li>SSS: three sides equal.</li><li>SAS: two sides and the angle <em>between</em> them.</li><li>ASA: two angles and a side.</li><li>RHS: for right triangles, the hypotenuse and one other side.</li></ul>
<p>(Two sides and an angle <em>not</em> between them is not enough: it can fit two different triangles.) Congruence is the standard way to prove two lengths or angles are equal.</p>
<p>Triangles are <b>similar</b> if they have the same angles: same shape, possibly different size. Then every side is scaled by the same factor $k$, so corresponding sides are in the same ratio. Similarity lets you measure what you cannot reach.</p>
<p><b>How lengths, areas and volumes scale.</b> If every length is multiplied by $k$, then an area (length $\times$ length) is multiplied by $k^2$, and a volume (length$^3$) by $k^3$. A cube of side 1 has surface 6 and volume 1. A cube of side 2 has surface 24 (4 times) and volume 8 (8 times). So a big object has <em>less surface per unit of volume</em>. This <b>square-cube law</b> explains a lot: why an ant can carry many times its own weight (strength grows with cross-section, $k^2$, but weight with volume, $k^3$), why elephants need thick legs, why small animals lose heat fast and eat so much for their size, and why crushing a pill into powder makes it dissolve faster.</p>

<h3>3. Pythagoras, two ways</h3>
<p>In a right triangle with legs $a$, $b$ and hypotenuse $c$: $a^2+b^2=c^2$.</p>
<p><b>Proof by area.</b> Put four copies of the triangle inside a big square of side $a+b$, arranged so that the hypotenuses form a tilted square in the middle with side $c$. The big square's area is $(a+b)^2$. It also equals the four triangles ($4\cdot\frac12ab=2ab$) plus the tilted square ($c^2$). So $a^2+2ab+b^2=2ab+c^2$, which gives $a^2+b^2=c^2$.</p>
<!--fig-->
<p><b>Proof by similarity.</b> Drop a perpendicular from the right angle to the hypotenuse; it splits the triangle into two smaller ones, each similar to the whole. The hypotenuse is cut into pieces $p$ and $q$ with $p+q=c$. Similarity gives $\frac ac=\frac pa$ and $\frac bc=\frac qb$, i.e. $a^2=cp$ and $b^2=cq$. Add them: $a^2+b^2=c(p+q)=c^2$.</p>

<h3>4. Circles, radians and the inscribed angle theorem</h3>
<p>Circumference is $2\pi r$ (that is what $\pi$ is: the circumference divided by the diameter) and area is $\pi r^2$. For an angle $\theta$ at the centre, measured in radians (arc length divided by radius), the arc is the fraction $\frac\theta{2\pi}$ of the circle, so</p>
$$\text{arc length}=\frac\theta{2\pi}\cdot2\pi r=r\theta,\qquad\text{sector area}=\frac\theta{2\pi}\cdot\pi r^2=\tfrac12r^2\theta.$$
<p>Key theorems, with the reason for the first:</p>
<ul>
<li><b>Angle at the centre is twice the angle at the circumference</b>, on the same arc. <em>Why:</em> draw a radius from the centre $O$ to the point $P$ on the circumference. Triangles formed by two radii are isosceles, so their base angles are equal. The angle at $O$ is an exterior angle of such a triangle, hence equals the sum of the two base angles, which is twice one of them. Add the two halves together.</li>
<li><b>An angle in a semicircle is a right angle.</b> (The centre-angle is the straight $180^\circ$, so the circumference angle is half: $90^\circ$.)</li>
<li><b>A tangent is perpendicular to the radius</b> at the point of contact.</li>
</ul>
<!--fig-->

<h3>5. Areas and volumes, from a few ideas</h3>
<p>A rectangle is base $\times$ height. A parallelogram has the same area (slice off a triangle from one end and move it to the other). A triangle is half a parallelogram, so $\frac12bh$. A trapezium is $\frac12(a+b)h$ (average of the parallel sides times the height). A solid with a constant cross-section, like a cylinder or prism, is (base area) $\times$ height: $V=\pi r^2h$ for a cylinder. Cones and pyramids hold exactly a third of the matching prism: $V=\frac13(\text{base})h$. A sphere has $V=\frac43\pi r^3$ and surface area $4\pi r^2$ (four times the area of its great circle).</p>

<h3>6. What a proof is</h3>
<p>A proof is a chain of statements, each justified by a definition, an axiom or an earlier result. In school it is written in two columns, "statement" and "reason". The skill carries over: in mathematics (the whole of it), in computing (proving an algorithm correct), and in science (arguing from data to a conclusion without gaps).</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the shadow trick</b><p>A 1.8 m person casts a 2.4 m shadow while a tree casts a 16 m shadow at the same time. How tall is the tree?</p>
<p>Sunlight arrives as parallel rays, so each person-plus-shadow triangle makes the same angle with the ground. Both are right triangles with the same angles, so they are similar: $\frac{h}{16}=\frac{1.8}{2.4}$, giving $h=16\times0.75=12$ m.</p></div>
<!--fig-->

<div class="ex"><b>Example 2: a proof with congruent triangles</b><p>Prove that the base angles of an isosceles triangle are equal.</p>
<p>Let $AB=AC$ and let $M$ be the midpoint of $BC$. Triangles $ABM$ and $ACM$ have $AB=AC$ (given), $BM=CM$ (definition of midpoint), and $AM$ in common. So they are congruent by SSS, and corresponding angles are equal: $\angle B=\angle C$. $\blacksquare$</p></div>

<div class="ex"><b>Example 3: scaling a model</b><p>An architect's model is at 1:50 scale. The real building has floor area 2000 m² and volume 30000 m³. What are the model's values?</p>
<p>Lengths shrink by $k=\frac1{50}$. Area: $2000\times\frac1{2500}=0.8$ m². Volume: $30000\times\frac1{125000}=0.24$ m³.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Scaling area like length.</b> A model at half the length has a quarter of the area and an eighth of the volume.</p>
<p><b>Assuming a diagram is accurate.</b> Proofs must hold for all triangles, not just the one you drew. Do not use what a picture "looks like" as a reason.</p>
<p><b>Using SSA</b> as a congruence test. It is not one.</p>
<p><b>Mixing degrees and radians</b> in $r\theta$: the formula needs radians.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Explain the angle sum of a triangle using a line through one vertex parallel to the opposite side.</li>
<li>Why is the SSA condition not enough to prove two triangles congruent?</li>
<li>If you double the radius of a sphere, what happens to its surface area and to its volume?</li>
<li>Why is an angle drawn on a diameter's endpoints always a right angle?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>What is each interior angle of a regular hexagon? Of a regular octagon?</p><details><summary>Show solution</summary><p>Hexagon: $\frac{(6-2)180}6=120^\circ$. Octagon: $\frac{(8-2)180}8=135^\circ$.</p></details></div>
<div class="prob"><p>A TV screen has a 16:9 aspect ratio and a 55-inch diagonal. Find its width and height.</p><details><summary>Show solution</summary><p>Sides $16k$ and $9k$: $(16k)^2+(9k)^2=55^2$, so $337k^2=3025$ and $k\approx2.996$. Width $\approx47.9$ in, height $\approx27.0$ in.</p></details></div>
<div class="prob"><p>A model is built at 1:50 scale. The model's volume is 0.24 m³. What is the real volume?</p><details><summary>Show solution</summary><p>Volume scales by $50^3=125{,}000$: $0.24\times125{,}000=30{,}000$ m³.</p></details></div>
<div class="prob"><p>A sector has radius 6 cm and angle $\frac\pi3$. Find the arc length and area.</p><details><summary>Show solution</summary><p>Arc $=6\cdot\frac\pi3=2\pi\approx6.28$ cm. Area $=\frac12\cdot36\cdot\frac\pi3=6\pi\approx18.85$ cm².</p></details></div>
<div class="prob"><p>Prove that the angle in a semicircle is a right angle, using isosceles triangles.</p><details><summary>Show solution</summary><p>Let $AB$ be a diameter, $O$ its midpoint, and $P$ a point on the circle. $OA=OP=OB$ (radii), so triangles $OAP$ and $OBP$ are isosceles: $\angle OAP=\angle OPA=x$ and $\angle OBP=\angle OPB=y$. The angles of triangle $ABP$ add to $180^\circ$: $x+y+(x+y)=180^\circ$, so $x+y=90^\circ$. But $\angle APB=x+y$. $\blacksquare$</p></details></div>
<div class="prob"><p>A cone and a cylinder have the same base and height. The cylinder holds 300 mL. How much does the cone hold?</p><details><summary>Show solution</summary><p>A cone is one third of the cylinder: 100 mL.</p></details></div>
<div class="prob"><p>A cell of radius $r$ is a sphere. Compare the surface-to-volume ratio of a cell with radius $r=5\ \mu$m and one with $r=50\ \mu$m. Which exchanges nutrients more easily per unit of volume?</p><details><summary>Show solution</summary><p>$\frac{\text{surface}}{\text{volume}}=\frac{4\pi r^2}{\frac43\pi r^3}=\frac3r$. For $5\ \mu$m: $0.6\ \mu\text{m}^{-1}$; for $50\ \mu$m: $0.06\ \mu\text{m}^{-1}$. The small cell has ten times more surface per unit volume, which is one reason cells stay small.</p></details></div>
</div>
''', ['d1-1'])
