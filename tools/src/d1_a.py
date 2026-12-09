L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-1', 'Foundation', r'''
<p>Everything else in this curriculum is built from five operations on numbers. You already know how to do them; this lesson is about doing them <em>fluently</em> and seeing the structure behind them, because that structure comes back in algebra, chemistry, finance and machine learning.</p>

<h2>Core ideas</h2>
<h3>Fractions are division you haven't finished yet</h3>
<p>$\frac{a}{b}$ means "$a$ divided by $b$". The rules all follow from that:</p>
<ul>
<li><b>Multiply:</b> tops times tops, bottoms times bottoms. $\frac{2}{3}\cdot\frac{5}{7}=\frac{10}{21}$.</li>
<li><b>Divide:</b> multiply by the reciprocal. $\frac{2}{3}\div\frac{5}{7}=\frac{2}{3}\cdot\frac{7}{5}=\frac{14}{15}$.</li>
<li><b>Add:</b> you can only add pieces of the same size, so get a common denominator first. $\frac{1}{4}+\frac{1}{6}=\frac{3}{12}+\frac{2}{12}=\frac{5}{12}$.</li>
<li><b>Simplify</b> by dividing top and bottom by their greatest common factor: $\frac{18}{24}=\frac{3}{4}$.</li>
</ul>

<h3>Ratios and proportions</h3>
<p>A ratio $a:b$ compares two quantities. A proportion says two ratios are equal, $\frac{a}{b}=\frac{c}{d}$, which you solve by cross-multiplying: $ad=bc$. This is the single most used tool in chemistry (stoichiometry), recipe scaling, map scales and unit conversion.</p>

<h3>Percentages are multipliers</h3>
<p>"Percent" means "per hundred", so $p\%=\frac{p}{100}$. The habit that separates fluent people from everyone else: <b>treat a percent change as a multiplication</b>.</p>
$$\text{increase by }p\% \;\Rightarrow\; \times\left(1+\tfrac{p}{100}\right)\qquad \text{decrease by }p\% \;\Rightarrow\; \times\left(1-\tfrac{p}{100}\right)$$
<p>So a 25% rise then a 20% fall is $1.25\times0.80=1.00$: you're back where you started. Successive changes multiply; they do not add.</p>
<div class="viz" data-viz="percent"></div>

<h3>Exponents</h3>
<p>$a^n$ means $a$ multiplied by itself $n$ times. Every exponent rule comes from counting factors:</p>
$$a^m a^n=a^{m+n}\qquad \frac{a^m}{a^n}=a^{m-n}\qquad (a^m)^n=a^{mn}\qquad (ab)^n=a^nb^n$$
<p>Then the definitions that keep those rules consistent: $a^0=1$ (because $a^n/a^n=a^{0}$ must equal 1), $a^{-n}=\frac{1}{a^n}$, and $a^{1/n}=\sqrt[n]{a}$, so $a^{m/n}=\left(\sqrt[n]{a}\right)^m$.</p>
<h3>Scientific notation and orders of magnitude</h3>
<p>Science handles huge and tiny numbers as $m\times10^k$ with $1\le m&lt;10$. Avogadro's number is $6.022\times10^{23}$; an electron's mass is $9.11\times10^{-31}$ kg. Multiply by multiplying the $m$'s and adding the $k$'s. Thinking in powers of ten ("is this $10^3$ or $10^6$?") is how scientists sanity-check every answer.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b>
<p>A solution is 12% salt by mass. How many grams of salt are in 350 g of solution, and how much water must you add to dilute it to 8%?</p>
<p>Salt $=0.12\times350=42$ g. After dilution the salt is unchanged, but it must be 8% of the new total: $42=0.08\,T$, so $T=525$ g. Add $525-350=175$ g of water.</p></div>
<!--fig-->

<h2>Where it's used</h2>
<p>Unit conversions and dilutions in the lab, drug dosing in mg/kg, compound interest, growth rates of cell cultures, learning rates and percentages in ML papers, and every "back-of-the-envelope" estimate in engineering.</p>

<h2>Common mistakes</h2>
<div class="callout warn"><p>Adding percentages that should be multiplied. Writing $\frac{a+b}{c+d}$ for $\frac{a}{c}+\frac{b}{d}$. Thinking $(a+b)^2=a^2+b^2$ (it's $a^2+2ab+b^2$). Forgetting that $-3^2=-9$ but $(-3)^2=9$.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Compute $\frac{3}{8}+\frac{5}{12}$ and $\frac{3}{8}\div\frac{5}{12}$.</p><details><summary>Show solution</summary><p>LCD is 24: $\frac{9}{24}+\frac{10}{24}=\frac{19}{24}$. Division: $\frac{3}{8}\cdot\frac{12}{5}=\frac{36}{40}=\frac{9}{10}$.</p></details></div>
<div class="prob"><p>A price rises 10% then 10% again. What is the total percent increase?</p><details><summary>Show solution</summary><p>$1.1\times1.1=1.21$, so 21%, not 20%.</p></details></div>
<div class="prob"><p>Simplify $\dfrac{(2x^3)^2\,x^{-1}}{4x^{2}}$.</p><details><summary>Show solution</summary><p>$(2x^3)^2=4x^6$. Then $\frac{4x^6\cdot x^{-1}}{4x^2}=x^{6-1-2}=x^3$.</p></details></div>
<div class="prob"><p>Evaluate $27^{2/3}$ and $16^{-3/4}$ without a calculator.</p><details><summary>Show solution</summary><p>$27^{2/3}=(\sqrt[3]{27})^2=3^2=9$. $16^{-3/4}=1/(\sqrt[4]{16})^3=1/2^3=1/8$.</p></details></div>
<div class="prob"><p>A bacterial colony grows 8% per hour. Roughly how long does it take to double? (Hint: try multiplying $1.08$ by itself.)</p><details><summary>Show solution</summary><p>$1.08^9\approx1.999$, so about 9 hours. The "rule of 72" gives $72/8=9$ as a shortcut; you'll see why it works in the logarithms lesson.</p></details></div>
<div class="prob"><p>$(3.0\times10^{8})\times(2.5\times10^{-6})=?$</p><details><summary>Show solution</summary><p>$7.5\times10^{2}=750$.</p></details></div>
</div>
''')

