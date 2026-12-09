L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-7', 'Foundation', r'''
<p>A lily pad doubles in area every day. On day 30 it covers the whole pond. On which day was the pond half covered? Day 29, of course, and that is the surprising part: one day before the pond was completely full, it was still half empty. Exponential growth feels slow and then explodes. The same pattern drives epidemics, compound interest, and radioactive decay run in reverse. This lesson asks two questions about it. First, <em>what exactly makes a process exponential, and why does the number $e$ appear everywhere?</em> Second, <em>if I know the end result, how do I work backwards to "how long?"</em> That second question is what logarithms are for.</p>

<h2>Core ideas</h2>

<h3>1. Adding versus multiplying</h3>
<p>Two ways to grow, starting from 100. <b>Linear</b> growth adds the same amount each step: 100, 110, 120, 130, ... <b>Exponential</b> growth multiplies by the same factor each step: 100, 110, 121, 133.1, ... (that is 10% growth: each step multiplies by 1.1). The first adds 10 every time; the second adds 10%, a bit more every time, because it is 10% of a growing amount.</p>
<p>That is the whole definition. A quantity grows exponentially when <b>equal steps multiply it by the same factor</b>. We write it $y=a\cdot b^x$: start at $a$, and each step of 1 in $x$ multiplies by $b$. If $b&gt;1$ it grows; if $0&lt;b&lt;1$ it decays. A drug that halves every 6 hours has $b=\frac12$ per 6-hour step.</p>
<p>Over a long enough stretch an exponential beats every straight line and every polynomial. $2^x$ passes $x^{10}$ at around $x=59$ and never looks back.</p>

<h3>2. What do $b^0$, $b^{-1}$ and $b^{1/2}$ mean?</h3>
<p>For whole numbers, $b^n$ means multiply $n$ copies of $b$. That gives the rule $b^m\cdot b^n=b^{m+n}$ (add the counts). We want this rule to keep working for all exponents, so we <em>define</em> the other powers to be whatever keeps it true.</p>
<ul>
<li>$b^0$: the rule says $b^0\cdot b^n=b^{n}$, so $b^0$ must be 1.</li>
<li>$b^{-n}$: $b^n\cdot b^{-n}=b^0=1$, so $b^{-n}=\frac1{b^n}$. A negative exponent is "go backwards one step at a time".</li>
<li>$b^{1/2}$: $b^{1/2}\cdot b^{1/2}=b^1$, so $b^{1/2}$ is the number that multiplies by itself to give $b$: the square root. Likewise $b^{1/n}$ is the $n$th root.</li>
</ul>
<p>This is why $2^x$ makes sense as a smooth curve through all real $x$, not just whole numbers.</p>

<h3>3. Where $e$ comes from: compounding more often</h3>
<p>Suppose a bank pays 100% interest per year on 1 unit. Paid once at year end: you get $1\times2=2$. Paid twice (50% each half-year): $(1+\frac12)^2=2.25$. Paid every month: $(1+\frac1{12})^{12}=2.613$. Every day: $(1+\frac1{365})^{365}=2.7146$. Paid $n$ times:</p>
<table>
<tr><th>payments per year $n$</th><th>$(1+\frac1n)^n$</th></tr>
<tr><td>1</td><td>2</td></tr><tr><td>2</td><td>2.25</td></tr><tr><td>12</td><td>2.613</td></tr>
<tr><td>365</td><td>2.7146</td></tr><tr><td>1,000,000</td><td>2.718280</td></tr>
</table>
<p>More frequent payments help, but with diminishing returns. The values creep up to a limit, and that limit is called $e\approx2.71828$. It is the amount you end up with if interest is added <em>continuously</em>, every instant.</p>
<!--fig-->
<p>Now see why this is the natural way to describe growth. Say a quantity $N$ grows at a rate proportional to its own size: in a tiny time $\Delta t$ it increases by $kN\,\Delta t$. That is the same as multiplying by $(1+k\,\Delta t)$ each tiny step. Over time $t$ there are $n=\frac t{\Delta t}$ steps:</p>
$$N(t)=N_0\left(1+\frac{kt}{n}\right)^n\;\longrightarrow\;N_0\,e^{kt}\quad\text{as }n\to\infty.$$
<p>(Taking $\Delta t$ smaller and smaller is exactly the continuous compounding limit with total rate $kt$.) So $N(t)=N_0e^{kt}$ is <b>the</b> description of anything growing (or, with $k&lt;0$, decaying) at a rate proportional to its current size: bacteria, a drug in the blood, a capacitor discharging, uranium decaying. In the derivatives lesson you will see $e^x$ characterised as the function equal to its own rate of change.</p>
<p>Any exponential $a\,b^x$ can be written with base $e$: $b^x=e^{x\ln b}$, so the growth rate is $k=\ln b$. We will define $\ln$ next.</p>

<h3>4. Logarithms: the "how many steps?" question</h3>
<p>How many doublings take you from 1 to 1000? $2^{10}=1024$, so about 10. We need a name for the answer to "<b>what power of $b$ gives $y$?</b>" It is the <b>logarithm</b>:</p>
$$\log_b y=x\iff b^x=y.$$
<p>So $\log_{10}1000=3$, $\log_232=5$, $\log_b1=0$ (since $b^0=1$). A log is the inverse of an exponential, so its graph is the exponential's mirror image in $y=x$ (see the functions lesson). That also tells you its limits: $b^x$ is always positive, so $\log_b y$ only exists for $y&gt;0$. The natural logarithm $\ln$ is $\log_e$.</p>
<div class="viz" data-viz="exp"></div>

<h3>5. Why logs turn multiplication into addition</h3>
<p>The log rules are the exponent rules in disguise. Let $\log_bm=u$ and $\log_bn=v$, which means $m=b^u$ and $n=b^v$. Then $mn=b^u\cdot b^v=b^{u+v}$, so $\log_b(mn)=u+v$:</p>
$$\log_b(mn)=\log_bm+\log_bn,\qquad\log_b\frac mn=\log_bm-\log_bn,\qquad\log_b(m^p)=p\log_bm.$$
<p>(The last: $m^p=(b^u)^p=b^{up}$.) Multiplying numbers corresponds to adding their exponents. Before calculators, engineers used slide rules, which are two log scales that slide against each other so that <em>adding lengths multiplies numbers</em>. Today the same fact explains why:</p>
<ul>
<li><b>pH</b> is $-\log_{10}[\text{H}^+]$: one pH step is a factor of 10 in acidity.</li>
<li><b>Decibels</b> and the <b>Richter scale</b> are logarithmic, so that a huge range of sizes fits on a manageable scale.</li>
<li>Machine learning maximises the <b>log</b>-likelihood: a product of thousands of tiny probabilities would underflow to zero on a computer, but a <em>sum</em> of their logs is perfectly well behaved.</li>
</ul>
<p><b>Changing base.</b> If $x=\log_by$ then $b^x=y$; take $\ln$ of both sides: $x\ln b=\ln y$, so $\log_by=\frac{\ln y}{\ln b}$. All logs are rescaled copies of each other, which is why a calculator needs only one log button.</p>

<h3>6. Solving exponential equations; doubling time and half-life</h3>
<p>The unknown is in the exponent, so bring it down with a log: $3^{x}=20$ becomes $x\ln3=\ln20$, so $x=\frac{\ln20}{\ln3}\approx2.73$.</p>
<p><b>Doubling time.</b> When does $N_0e^{kt}$ reach $2N_0$? $e^{kt}=2$, so $t_2=\frac{\ln2}k\approx\frac{0.693}k$. For decay, the <b>half-life</b> is $t_{1/2}=\frac{\ln2}{|k|}$. Notice that these times do not depend on how much you start with: every doubling takes the same time, as the definition in section 1 demands.</p>
<p><b>The rule of 72.</b> At a growth of $r$ per period (like $r=0.08$), the doubling time is $t=\frac{\ln2}{\ln(1+r)}$. For small $r$, $\ln(1+r)\approx r$, so $t\approx\frac{0.69}{r}$, i.e. $\frac{69}{\text{percent}}$. People use 72 because it divides nicely and corrects for the approximation at typical rates around 8%: at 8%, the exact value is $\frac{0.693}{0.0770}=9.0$ years and $72/8=9$.</p>

<h3>7. Log scales: straightening curves</h3>
<p>If $y=a\,b^x$ then $\log y=\log a+x\log b$. That is a straight line in $x$, with slope $\log b$. So on a <b>semi-log plot</b> (log scale on the $y$-axis), exponential growth becomes a straight line, and the slope is the growth rate. If instead $y=a\,x^k$ (a <b>power law</b>), then $\log y=\log a+k\log x$: a straight line on a <b>log-log plot</b> with slope $k$. Scientists plot data both ways and see which gives a straight line; that tells them whether the relationship is exponential or a power law, and the slope gives the parameter.</p>
<!--fig-->

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: radiocarbon dating</b><p>Carbon-14 has a half-life of 5730 years. A bone retains 30% of its original carbon-14. How old is it?</p>
<p>First find the decay rate from the half-life: $\frac12=e^{-k(5730)}$, so $k=\frac{\ln2}{5730}\approx1.21\times10^{-4}$ per year.</p>
<p>Then solve $0.30=e^{-kt}$: $t=\frac{-\ln0.30}{k}=\frac{1.204}{1.21\times10^{-4}}\approx9950$ years.</p>
<p><b>Sanity check:</b> after one half-life 50% remains and after two, 25%. We have 30%, a little more than 25%, so the age should be a little under $2\times5730=11{,}460$. 9950 fits.</p></div>
<!--fig-->

<div class="ex"><b>Example 2: finding the growth law from two data points</b><p>A bacterial culture has 500 cells at $t=2$ h and 4000 cells at $t=5$ h. Find $N(t)=N_0e^{kt}$ and the doubling time.</p>
<p>Divide the two equations to eliminate $N_0$: $\frac{4000}{500}=\frac{N_0e^{5k}}{N_0e^{2k}}=e^{3k}$. So $8=e^{3k}$ and $k=\frac{\ln8}{3}=\frac{3\ln2}{3}=\ln2\approx0.693$ per hour.</p>
<p>Then $500=N_0e^{2(0.693)}=N_0\cdot4$, so $N_0=125$. Doubling time $=\frac{\ln2}k=1$ hour. (Indeed, 500 to 4000 is three doublings, over three hours.)</p></div>

<div class="ex"><b>Example 3: does compounding frequency matter?</b><p>You invest 1000 USD at 6% per year for 10 years. Compare annual compounding with continuous compounding.</p>
<p>Annual: $1000(1.06)^{10}=1000(1.7908)\approx1791$.</p>
<p>Continuous: $1000e^{0.06\times10}=1000e^{0.6}=1000(1.8221)\approx1822$.</p>
<p>Continuous compounding is slightly better, by 31 USD, and no frequency of payment can beat it: it is the limit from section 3. How long to double with annual compounding? $t=\frac{\ln2}{\ln1.06}=11.9$ years. The rule of 72 says $72/6=12$.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Splitting a log of a sum.</b> $\log(x+y)\ne\log x+\log y$. Logs convert <em>products</em> to sums, not sums to anything.</p>
<p><b>Impossible logs.</b> $\ln0$ and $\ln$ of a negative number are undefined, because $e^x$ is never zero or negative. This catches false answers when you solve log equations: check every solution.</p>
<p><b>Rate versus factor.</b> $N_0e^{kt}$ uses a continuous rate $k$. A growth of 5% per year means a factor of 1.05 per year, so $k=\ln1.05\approx0.0488$, not 0.05.</p>
<p><b>$\log(x^2)$ versus $(\log x)^2$.</b> They are different: the first is $2\log x$.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why is the pond half full on day 29? What does that say about "equal steps multiply by the same factor"?</li>
<li>Show from the exponent rule $b^m b^n=b^{m+n}$ why $\log(mn)=\log m+\log n$.</li>
<li>Why must the doubling time of $N_0e^{kt}$ be the same whatever $N_0$ is?</li>
<li>On a semi-log plot, what does a straight line mean? What about a curve that bends upward?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Solve $3^{2x-1}=20$.</p><details><summary>Show solution</summary><p>Take logs: $(2x-1)\ln3=\ln20$, so $2x-1=\frac{\ln20}{\ln3}=2.727$ and $x\approx1.863$.</p></details></div>
<div class="prob"><p>Simplify $\log_28+\log_24-\log_216$.</p><details><summary>Show solution</summary><p>$3+2-4=1$. Alternatively, $\log_2\frac{8\cdot4}{16}=\log_22=1$.</p></details></div>
<div class="prob"><p>pH $=-\log_{10}[\text{H}^+]$. How many times more acidic is pH 3 than pH 6?</p><details><summary>Show solution</summary><p>Concentrations are $10^{-3}$ and $10^{-6}$. The ratio is $10^{3}=1000$.</p></details></div>
<div class="prob"><p>A drug's concentration halves every 6 hours. Starting at 80 mg/L, when does it reach 5 mg/L? What is the decay constant $k$?</p><details><summary>Show solution</summary><p>$80\to40\to20\to10\to5$ is four halvings, so 24 hours. $k=\frac{\ln2}6\approx0.1155$ per hour. Check: $80e^{-0.1155(24)}=80e^{-2.77}=5$.</p></details></div>
<div class="prob"><p>Solve $\ln x+\ln(x-2)=\ln3$.</p><details><summary>Show solution</summary><p>$\ln[x(x-2)]=\ln3\Rightarrow x^2-2x-3=0\Rightarrow(x-3)(x+1)=0$. The root $x=-1$ makes $\ln x$ undefined, so $x=3$ only.</p></details></div>
<div class="prob"><p>Show that $\log_ba=\dfrac1{\log_ab}$ and use it to evaluate $\log_{8}2$.</p><details><summary>Show solution</summary><p>$\log_ba=\frac{\ln a}{\ln b}$ and $\log_ab=\frac{\ln b}{\ln a}$, which are reciprocals. So $\log_82=\frac1{\log_28}=\frac13$.</p></details></div>
<div class="prob"><p>A town's population grows 3% per year. How long to double? How long to grow by a factor of 10?</p><details><summary>Show solution</summary><p>Doubling: $\frac{\ln2}{\ln1.03}=\frac{0.693}{0.02956}\approx23.4$ years (rule of 72 gives 24). Tenfold: $\frac{\ln10}{\ln1.03}=\frac{2.303}{0.02956}\approx77.9$ years.</p></details></div>
<div class="prob"><p>Data points $(x,y)=(1,6)$ and $(3,54)$ lie on $y=ab^x$. Find $a$ and $b$.</p><details><summary>Show solution</summary><p>Divide: $\frac{54}6=b^{2}=9$, so $b=3$ (positive). Then $6=3a$, $a=2$. The curve is $y=2\cdot3^x$.</p></details></div>
</div>
''', ['d1-1', 'd1-3'])
