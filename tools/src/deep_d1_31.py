L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-31', 'Core', r'''
<p>Every time you see a padlock in your browser, your computer is doing something that sounds impossible. It agrees on a secret with a server it has never met, over a network anyone can eavesdrop on. Anyone can watch every message, yet nobody else can work out the secret. The trick rests on a few facts about whole numbers that were discovered centuries before computers: remainders, primes, and a theorem Fermat stated in 1640. For most of history number theory was the purest of pure mathematics, admired precisely because it had no use. Now it secures the internet, and it also powers hash tables, checksums, random-number generators and error-correcting codes. This lesson builds from division with remainder up to RSA encryption, proving each step.</p>

<h2>Core ideas</h2>

<h3>1. Division with remainder</h3>
<p>Divide 17 by 5: it goes 3 times with 2 left over, $17=3\cdot5+2$. In general, for whole numbers $a$ and $b&gt;0$ there are unique $q$ (quotient) and $r$ (remainder) with $a=qb+r$ and $0\le r&lt;b$. We write $r=a\bmod b$. We say $b$ <b>divides</b> $a$, written $b\mid a$, when the remainder is 0. Almost everything in this lesson follows from this one fact. The first thing it gives us is a fast way to find the largest number dividing two others.</p>

<h3>2. The greatest common divisor and Euclid's algorithm</h3>
<p>The <b>greatest common divisor</b> $\gcd(a,b)$ is the largest number dividing both $a$ and $b$. You could factor both numbers, but for large numbers factoring is very slow. Euclid's algorithm (about 300 BC) avoids it:</p>
$$\gcd(a,b)=\gcd(b,\;a\bmod b),\qquad\gcd(a,0)=a.$$
<p><b>Why it works.</b> Write $a=qb+r$. If $d$ divides both $a$ and $b$, then it divides $r=a-qb$. Conversely, if $d$ divides $b$ and $r$, it divides $a=qb+r$. So the pairs $(a,b)$ and $(b,r)$ have exactly the same common divisors, hence the same greatest one. Each step replaces the pair with smaller numbers, so it must reach a remainder of 0.</p>
<p>Example: $\gcd(252,105)$. $252=2\cdot105+42$; $105=2\cdot42+21$; $42=2\cdot21+0$. So the gcd is 21. It is fast: the remainder at least halves every two steps, so the number of steps grows only with the number of <em>digits</em>. Numbers with hundreds of digits take a few hundred steps.</p>
<p><b>Bézout's identity.</b> Running the steps backwards expresses the gcd as a combination of the original numbers: there are integers $x,y$ with $ax+by=\gcd(a,b)$. From the example: $21=105-2\cdot42=105-2(252-2\cdot105)=5\cdot105-2\cdot252$. This "extended" Euclidean algorithm is how computers compute modular inverses (section 5).</p>

<h3>3. Primes and unique factorisation</h3>
<p>A <b>prime</b> is a number greater than 1 whose only divisors are 1 and itself: 2, 3, 5, 7, 11, ... Every number greater than 1 can be broken into primes, and in only one way, apart from order: $360=2^3\cdot3^2\cdot5$. This is the <b>fundamental theorem of arithmetic</b>. Existence is easy: keep splitting any factor that isn't prime. Uniqueness rests on <b>Euclid's lemma</b>: if a prime $p$ divides a product $ab$, it divides $a$ or $b$. (Proof sketch: if $p\nmid a$ then $\gcd(p,a)=1$, so $px+ay=1$ for some $x,y$; multiply by $b$: $pbx+aby=b$, and $p$ divides both terms on the left, so $p\mid b$.) There are infinitely many primes: multiply any finite list of primes and add 1; the result leaves remainder 1 when divided by each, so its prime factors are new.</p>

<h3>4. Modular arithmetic: arithmetic on a clock</h3>
<p>On a 12-hour clock, 9 o'clock plus 5 hours is 2 o'clock: we only care about remainders when dividing by 12. Write $a\equiv b\pmod n$ ("$a$ is congruent to $b$ mod $n$") when $a$ and $b$ have the same remainder, i.e. $n\mid(a-b)$. So $14\equiv2\pmod{12}$ and $-1\equiv11\pmod{12}$.</p>
<p>The useful fact: <b>you can reduce at any point when adding, subtracting or multiplying</b>. If $a\equiv a'$ and $b\equiv b'$, then $a+b\equiv a'+b'$ and $ab\equiv a'b'$. (Proof for products: $a=a'+sn$ and $b=b'+tn$, so $ab=a'b'+n(\ldots)$.) That keeps numbers small. To find the last digit of $17\times23$, work mod 10: $7\times3=21\equiv1$. The last digit is 1, without multiplying the full numbers.</p>
<p><b>Fast powers.</b> To compute $a^k\bmod n$ for huge $k$, don't multiply $k$ times. Square repeatedly: $a,a^2,a^4,a^8,\dots$, reducing mod $n$ each time, then multiply together the powers that make up $k$ in binary. $3^{13}=3^8\cdot3^4\cdot3^1$ since $13=1101_2$. This takes about $2\log_2k$ multiplications instead of $k$, so a 2048-bit exponent needs a few thousand steps rather than $10^{616}$. Python's <code>pow(a, k, n)</code> does exactly this.</p>

<h3>5. Division mod $n$: inverses</h3>
<p>Can you divide mod $n$? Dividing by $a$ means multiplying by a number $a^{-1}$ with $a\cdot a^{-1}\equiv1$. Mod 7, the inverse of 3 is 5, since $3\cdot5=15\equiv1$. But mod 4, the number 2 has no inverse: $2\cdot0, 2\cdot1, 2\cdot2, 2\cdot3$ are $0,2,0,2$, never 1. The rule: <b>$a$ has an inverse mod $n$ exactly when $\gcd(a,n)=1$</b>. Why: if $\gcd(a,n)=1$, Bézout gives $ax+ny=1$, so $ax\equiv1$ and $x$ is the inverse. If $\gcd(a,n)=d&gt;1$, then every multiple of $a$ minus a multiple of $n$ is divisible by $d$, so it can never be 1. When $n=p$ is prime, every nonzero number has an inverse, and arithmetic mod $p$ behaves like ordinary fractions.</p>

<h3>6. Fermat's little theorem, and why it's true</h3>
<p>Take a prime $p$ and a number $a$ not divisible by $p$. Fermat's little theorem says</p>
$$a^{p-1}\equiv1\pmod p.$$
<p>Check with $p=7$, $a=3$: $3^6=729=104\cdot7+1$ ✓. <b>Why:</b> multiply each of $1,2,\dots,p-1$ by $a$ and reduce mod $p$. The results are all different (if $ai\equiv aj$, multiply by $a^{-1}$ to get $i\equiv j$) and none is 0. So they are the same numbers $1,\dots,p-1$ in a shuffled order. Multiply all of them together: $a^{p-1}\cdot(p-1)!\equiv(p-1)!$. Since $(p-1)!$ has an inverse mod $p$, cancel it: $a^{p-1}\equiv1$.</p>
<p><b>Euler's version</b> works for any $n$: $a^{\varphi(n)}\equiv1\pmod n$ when $\gcd(a,n)=1$, where $\varphi(n)$ counts the numbers from 1 to $n$ that share no factor with $n$. (Same proof, using only those numbers.) For a product of two primes, $n=pq$, the numbers that do share a factor are the multiples of $p$ or $q$, and removing them leaves $\varphi(pq)=(p-1)(q-1)$.</p>

<h3>7. RSA: public-key encryption</h3>
<p>Now the internet's trick. Alice wants anyone to be able to send her secret messages.</p>
<ol>
<li>She picks two large primes $p$ and $q$ (each about 300 digits), computes $n=pq$ and $\varphi=(p-1)(q-1)$.</li>
<li>She picks $e$ with $\gcd(e,\varphi)=1$ (commonly 65537) and computes its inverse $d$ with $ed\equiv1\pmod\varphi$, using the extended Euclidean algorithm.</li>
<li>She publishes $(n,e)$, the <b>public key</b>, and keeps $d$ secret.</li>
<li>To send a message $m$ (a number less than $n$), Bob computes $c=m^e\bmod n$ and sends $c$.</li>
<li>Alice computes $c^d\bmod n$ and gets $m$ back.</li>
</ol>
<p><b>Why decryption works.</b> $ed=1+k\varphi$ for some $k$, so $c^d=m^{ed}=m\cdot(m^{\varphi})^k\equiv m\cdot1^k=m\pmod n$ by Euler's theorem. (A short extra argument covers the rare $m$ sharing a factor with $n$.)</p>
<p><b>Why it's secure.</b> To find $d$, an eavesdropper needs $\varphi=(p-1)(q-1)$, which needs $p$ and $q$. Multiplying two primes is instant; recovering them from a 600-digit $n$ is far beyond any classical computer: the best known methods would take longer than the age of the universe. Everything Alice and Bob do uses fast operations (Euclid, fast powers); everything the attacker needs is slow. A large quantum computer running Shor's algorithm could factor efficiently, which is why new "post-quantum" schemes are being deployed now.</p>

<h3>8. The Chinese remainder theorem</h3>
<p>Find a number that leaves remainder 2 when divided by 3 and remainder 3 when divided by 5. Try numbers $\equiv3\pmod5$: 3, 8, 13, ... and 8 leaves 2 mod 3. So $x\equiv8\pmod{15}$. The theorem says: if the moduli share no common factors, such a system always has exactly one solution modulo their product. Knowing a number's remainders mod 3 and mod 5 is the same as knowing it mod 15. Computers use this to split one big modular calculation into several small ones (it makes RSA decryption about 4× faster).</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a huge power, reduced</b><p>Compute $3^{100}\bmod7$.</p>
<p>By Fermat, $3^6\equiv1\pmod7$. Divide the exponent: $100=6\cdot16+4$. So $3^{100}=(3^6)^{16}\cdot3^4\equiv1^{16}\cdot81$. And $81=11\cdot7+4$. Answer: 4.</p></div>

<div class="ex"><b>Example 2: a modular inverse</b><p>Find the inverse of 7 mod 26.</p>
<p>Euclid: $26=3\cdot7+5$; $7=1\cdot5+2$; $5=2\cdot2+1$. Back-substitute: $1=5-2\cdot2=5-2(7-5)=3\cdot5-2\cdot7=3(26-3\cdot7)-2\cdot7=3\cdot26-11\cdot7$. So $-11\cdot7\equiv1$, and $-11\equiv15\pmod{26}$. Check: $7\cdot15=105=4\cdot26+1$ ✓.</p></div>

<div class="ex"><b>Example 3: toy RSA</b><p>Use $p=5$, $q=11$, $e=3$. Find $d$, encrypt $m=2$, and decrypt.</p>
<p>$n=55$, $\varphi=4\cdot10=40$. Need $3d\equiv1\pmod{40}$: $d=27$ ($81=2\cdot40+1$). Encrypt: $c=2^3=8$. Decrypt: $8^{27}\bmod55$. Fast powers: $8^2=64\equiv9$, $8^4\equiv81\equiv26$, $8^8\equiv676\equiv16$, $8^{16}\equiv256\equiv36$. $27=16+8+2+1$, so $8^{27}\equiv36\cdot16\cdot9\cdot8$. $36\cdot16=576\equiv26$; $26\cdot9=234\equiv14$; $14\cdot8=112\equiv2$ ✓. The message is recovered.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Dividing mod $n$ as if it were ordinary division.</b> $2x\equiv2\pmod4$ has solutions $x=1$ and $x=3$; you can't simply cancel the 2, because 2 has no inverse mod 4.</p>
<p><b>Reducing exponents mod $n$.</b> Exponents reduce mod $\varphi(n)$ (or $p-1$), not mod $n$: $3^{100}\bmod7$ uses $100\bmod6$.</p>
<p><b>Negative remainders.</b> In maths $-1\bmod12=11$. Some programming languages return $-1$ for <code>-1 % 12</code> (C, Java); Python returns 11.</p>
<p><b>Toy security.</b> Small primes, or a home-made scheme, are trivially broken. Real cryptography uses vetted libraries, never your own implementation.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Explain why $\gcd(a,b)=\gcd(b,a\bmod b)$.</li>
<li>Why does 3 have an inverse mod 10 but 4 does not?</li>
<li>Walk through the proof of Fermat's little theorem for $p=5$, $a=2$, listing $2\cdot1,\dots,2\cdot4$ mod 5.</li>
<li>In RSA, which steps are easy for Alice and which are hard for an attacker, and why?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find $\gcd(1071,462)$ and express it as $1071x+462y$.</p><details><summary>Show solution</summary><p>$1071=2\cdot462+147$; $462=3\cdot147+21$; $147=7\cdot21$. GCD 21. Back: $21=462-3\cdot147=462-3(1071-2\cdot462)=7\cdot462-3\cdot1071$. So $x=-3$, $y=7$.</p></details></div>
<div class="prob"><p>What is the last digit of $7^{2026}$?</p><details><summary>Show solution</summary><p>Powers of 7 mod 10 cycle 7, 9, 3, 1 (period 4). $2026=4\cdot506+2$, so the last digit is the second in the cycle: 9.</p></details></div>
<div class="prob"><p>Find $x$ with $x\equiv2\pmod3$ and $x\equiv3\pmod5$, and then also $x\equiv1\pmod7$.</p><details><summary>Show solution</summary><p>First two: $x\equiv8\pmod{15}$. Candidates 8, 23, 38, 53, ... mod 7: $8\equiv1$ ✓. So $x\equiv8\pmod{105}$.</p></details></div>
<div class="prob"><p>Solve $5x\equiv3\pmod{12}$.</p><details><summary>Show solution</summary><p>$\gcd(5,12)=1$, so 5 has an inverse. $5\cdot5=25\equiv1$, so $5^{-1}=5$. $x\equiv5\cdot3=15\equiv3\pmod{12}$. Check: $15\equiv3$ ✓.</p></details></div>
<div class="prob"><p>Compute $\varphi(35)$ and $\varphi(13)$.</p><details><summary>Show solution</summary><p>$35=5\cdot7$: $\varphi=4\cdot6=24$. 13 is prime: $\varphi=12$.</p></details></div>
<div class="prob"><p>Compute $2^{50}\bmod13$ using Fermat.</p><details><summary>Show solution</summary><p>$2^{12}\equiv1\pmod{13}$. $50=4\cdot12+2$, so $2^{50}\equiv2^2=4$.</p></details></div>
<div class="prob"><p>Toy RSA with $p=3$, $q=11$, $e=7$. Find $d$ and encrypt $m=4$.</p><details><summary>Show solution</summary><p>$n=33$, $\varphi=20$. $7d\equiv1\pmod{20}$: $d=3$ ($21\equiv1$). $c=4^7\bmod33$: $4^2=16$, $4^4=256\equiv25$, $4^7=4^4\cdot4^2\cdot4\equiv25\cdot16\cdot4=1600\equiv1600-48\cdot33=16$. Decrypt: $16^3=4096=124\cdot33+4$ ✓.</p></details></div>
<div class="prob"><p>An ISBN-10 check digit makes $\sum_{i=1}^{10}i\cdot d_i\equiv0\pmod{11}$. Why does using a prime modulus catch every swap of two adjacent different digits?</p><details><summary>Show solution</summary><p>Swapping $d_i$ and $d_{i+1}$ changes the sum by $(i+1)d_i+id_{i+1}-id_i-(i+1)d_{i+1}=d_i-d_{i+1}$, which is between $-9$ and 9 and nonzero, so not divisible by 11. The check fails and the error is caught.</p></details></div>
</div>
''', ['d1-29'])
