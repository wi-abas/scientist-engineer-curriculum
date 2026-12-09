L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-4', 'Foundation', r'''
<p>How does your phone know the nearest cafe is 400 m away? How does a robot arm know whether the path to the shelf is clear? Both questions are about shapes, but neither is answered by looking at a drawing. They are answered by <em>numbers</em>: every point gets coordinates, every shape becomes an equation, and geometry becomes algebra that a computer can do. This was Descartes' great idea. This lesson shows how each standard formula follows from one fact, Pythagoras' theorem, so that you can rebuild any of them rather than memorise it.</p>

<h2>Core ideas</h2>

<h3>1. Distance and midpoint</h3>
<p>Two points $(x_1,y_1)$ and $(x_2,y_2)$ are $\Delta x=x_2-x_1$ apart horizontally and $\Delta y=y_2-y_1$ vertically. Draw a right triangle with those as its two legs: the straight line between the points is the hypotenuse. Pythagoras gives</p>
$$d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}.$$
<p>Squaring makes signs irrelevant, so the order of the points does not matter. The midpoint is halfway in each direction, i.e. the average of the coordinates: $M=\left(\frac{x_1+x_2}2,\frac{y_1+y_2}2\right)$. In 3D add $(z_2-z_1)^2$ under the root; in $n$ dimensions, the same formula is the "Euclidean distance" used by clustering and nearest-neighbour algorithms in data science.</p>

<h3>2. Lines: slope, and why perpendicular slopes multiply to $-1$</h3>
<p>The <b>slope</b> is rise over run, $m=\frac{y_2-y_1}{x_2-x_1}$: how many units the line goes up per unit across. A straight line has the same slope everywhere, which is what makes it straight. Three useful ways to write the equation:</p>
<ul>
<li><b>Slope-intercept:</b> $y=mx+b$ ($b$ is where it crosses the $y$-axis).</li>
<li><b>Point-slope:</b> $y-y_1=m(x-x_1)$. This says "from the known point, the slope to any other point $(x,y)$ is $m$". It is the quickest when you know one point and a slope.</li>
<li><b>General:</b> $Ax+By=C$, which can also describe vertical lines (where the slope does not exist).</li>
</ul>
<p>Parallel lines have the same slope. For <b>perpendicular</b> lines, imagine a line with direction "run 1, rise $m$". Rotate that arrow by $90^\circ$ anticlockwise: "run $a$, rise $b$" becomes "run $-b$, rise $a$". So the direction $(1,m)$ becomes $(-m,1)$, whose slope is $\frac1{-m}=-\frac1m$. Hence $m_1m_2=-1$. Example: slopes 2 and $-\frac12$.</p>
<div class="viz" data-viz="line"></div>

<h3>3. Distance from a point to a line</h3>
<p>The shortest path from a point $P_0=(x_0,y_0)$ to a line is along the perpendicular. For the line $Ax+By=C$, the vector $(A,B)$ points at right angles to the line (it is the direction of steepest change of $Ax+By$). So walk from $P_0$ along $(A,B)$ by an amount $t$ until you hit the line: $A(x_0-tA)+B(y_0-tB)=C$, which gives $t=\frac{Ax_0+By_0-C}{A^2+B^2}$. The distance walked is $|t|\sqrt{A^2+B^2}$:</p>
$$d=\frac{|Ax_0+By_0-C|}{\sqrt{A^2+B^2}}.$$
<p>The numerator is how far the point is from satisfying the line equation; dividing by $\sqrt{A^2+B^2}$ converts that into an actual length. Support vector machines in machine learning choose the line that makes this distance, the "margin", as big as possible.</p>

<h3>4. Circles: distance in disguise</h3>
<p>A circle with centre $(h,k)$ and radius $r$ is <em>every point at distance $r$ from the centre</em>. Write that with the distance formula and square both sides:</p>
$$(x-h)^2+(y-k)^2=r^2.$$
<p>If you meet it expanded, like $x^2+y^2-6x+4y-12=0$, group and complete the square: $(x^2-6x+9)+(y^2+4y+4)=12+9+4$, so $(x-3)^2+(y+2)^2=25$: centre $(3,-2)$, radius 5.</p>

<h3>5. The other conics, defined by distance too</h3>
<p>Each conic section is a set of points defined by a distance condition, which leads directly to its equation.</p>
<ul>
<li><b>Parabola:</b> points equally far from a point (the focus) $(0,p)$ and a line (the directrix) $y=-p$. So $x^2+(y-p)^2=(y+p)^2$, which expands to $x^2=4py$. A dish with this shape sends all parallel incoming rays to the focus: satellite dishes and car headlights, and a projectile's path.</li>
<li><b>Ellipse:</b> points whose distances to two foci add to a constant. In standard position $\frac{x^2}{a^2}+\frac{y^2}{b^2}=1$. Planetary orbits are ellipses with the Sun at one focus.</li>
<li><b>Hyperbola:</b> points whose distances to two foci differ by a constant: $\frac{x^2}{a^2}-\frac{y^2}{b^2}=1$. Used in some navigation systems (a ship measures the difference in arrival time of two signals) and in the paths of unbound comets.</li>
</ul>
<!--fig-->

<h3>6. Intersections</h3>
<p>Where two curves meet, both equations hold at once, so solve them simultaneously. For a line and a circle, substitute the line into the circle: you get a quadratic, whose discriminant tells you how many points: two (a secant), one (a tangent) or none.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a tangent to a circle</b><p>Find the tangent to $x^2+y^2=25$ at $(3,4)$.</p>
<p>The radius to $(3,4)$ has slope $\frac43$. A tangent is perpendicular to the radius, so its slope is $-\frac34$. Point-slope: $y-4=-\frac34(x-3)$, i.e. $4y-16=-3x+9$, so $3x+4y=25$.</p>
<p>Check with the distance formula: the distance from the centre $(0,0)$ to this line is $\frac{|0-25|}{\sqrt{9+16}}=\frac{25}5=5$, equal to the radius. A line at distance exactly $r$ from the centre touches the circle at one point.</p></div>

<div class="ex"><b>Example 2: where a line meets a circle</b><p>Where does $y=x+1$ meet $x^2+y^2=13$?</p>
<p>Substitute: $x^2+(x+1)^2=13\Rightarrow2x^2+2x-12=0\Rightarrow x^2+x-6=0\Rightarrow(x+3)(x-2)=0$. So $x=2$ or $-3$. The points are $(2,3)$ and $(-3,-2)$. Check: $4+9=13$ ✓ and $9+4=13$ ✓.</p></div>
<!--fig-->

<div class="ex"><b>Example 3: a perpendicular and a distance</b><p>Find the line through $(2,-1)$ perpendicular to $y=4x+7$, and the distance from the origin to it.</p>
<p>Slope $-\frac14$. Point-slope: $y+1=-\frac14(x-2)$, so $4y+4=-x+2$, i.e. $x+4y=-2$. Distance from $(0,0)$: $\frac{|0+0-(-2)|}{\sqrt{1+16}}=\frac2{\sqrt{17}}\approx0.485$.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Subtracting coordinates in different orders.</b> In the slope formula, if you start with $y_2$ on top you must start with $x_2$ underneath.</p>
<p><b>Forgetting the square root</b> in the distance formula, or adding instead of squaring.</p>
<p><b>Sign errors completing the square.</b> $(x-3)^2$ has centre at $x=+3$. A $+6x$ term gives $(x+3)^2$ and a centre at $-3$.</p>
<p><b>Perpendicular slope.</b> You need the negative <em>reciprocal</em>: the slope $\frac23$ becomes $-\frac32$, not $-\frac23$ and not $\frac32$.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Sketch the right triangle behind the distance formula and say where Pythagoras enters.</li>
<li>Rotate the arrow "run 3, rise 1" by $90^\circ$. What is the new slope? Does it satisfy $m_1m_2=-1$?</li>
<li>Why does the circle equation have $r^2$ on the right and not $r$?</li>
<li>A line is at distance 3 from the centre of a circle with radius 5. How many intersection points are there?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find the line through $(2,-1)$ perpendicular to $y=4x+7$ in slope-intercept form.</p><details><summary>Show solution</summary><p>Slope $-\frac14$: $y+1=-\frac14(x-2)\Rightarrow y=-\frac14x-\frac12$.</p></details></div>
<div class="prob"><p>Centre and radius of $x^2+y^2+8x-2y+8=0$?</p><details><summary>Show solution</summary><p>$(x+4)^2+(y-1)^2=-8+16+1=9$. Centre $(-4,1)$, radius 3.</p></details></div>
<div class="prob"><p>Distance from $(1,2)$ to the line $3x-4y=10$.</p><details><summary>Show solution</summary><p>$\frac{|3-8-10|}{\sqrt{9+16}}=\frac{15}5=3$.</p></details></div>
<div class="prob"><p>Show that $A(0,0)$, $B(4,0)$, $C(2,2\sqrt3)$ form an equilateral triangle, and find its centre (the average of the three vertices).</p><details><summary>Show solution</summary><p>$AB=4$; $AC=\sqrt{4+12}=4$; $BC=\sqrt{4+12}=4$. All equal. Centre $=\left(\frac{0+4+2}3,\frac{0+0+2\sqrt3}3\right)=\left(2,\frac{2\sqrt3}3\right)$.</p></details></div>
<div class="prob"><p>For which $c$ is the line $y=x+c$ tangent to $x^2+y^2=8$?</p><details><summary>Show solution</summary><p>Rewrite the line as $x-y=-c$. Distance from the origin: $\frac{|c|}{\sqrt2}=\sqrt8$, so $|c|=4$ and $c=\pm4$.</p></details></div>
<div class="prob"><p>Find the point on the line $y=2x+1$ closest to the origin.</p><details><summary>Show solution</summary><p>The closest point lies on the perpendicular through the origin: $y=-\frac12x$. Set $-\frac12x=2x+1$, so $x=-\frac25$, $y=\frac15$. Distance: $\frac1{\sqrt5}\approx0.447$.</p></details></div>
<div class="prob"><p>A parabola has focus $(0,3)$ and directrix $y=-3$. Find its equation and check the point $(6,3)$.</p><details><summary>Show solution</summary><p>$p=3$, so $x^2=12y$. At $(6,3)$: $36=36$ ✓. Check distances: to the focus $=6$; to the directrix $=3-(-3)=6$ ✓.</p></details></div>
</div>
''', ['d1-2'])
