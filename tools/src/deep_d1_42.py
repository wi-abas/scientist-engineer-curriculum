L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-42', 'Advanced', r'''
<p>Toss a coin every second and step one pace left or right depending on the result. After 100 seconds, how far from the start are you likely to be? Not 100 paces, and not 0 either: typically about 10. After 10,000 seconds, about 100. Distance grows like the <i>square root</i> of time. That single fact explains why a sugar molecule crosses a bacterium in a millisecond but would take years to cross a room by diffusion alone, why stock prices with zero average growth still wander far, and why ordinary calculus gives the wrong answer for anything driven by noise. This lesson builds the mathematics of random quantities that evolve in time, <b>stochastic processes</b>, and the calculus that handles them, which today sits underneath quantitative finance, molecular simulation and the diffusion models that generate images.</p>

<h2>Core ideas</h2>
<p>A stochastic process is a family of random variables $X_t$, one for each time $t$, describing a quantity whose path is uncertain. We start with the simplest discrete cases and build up to continuous noise.</p>

<h3>1. The random walk and the square-root law</h3>
<p>Let each step be $\xi_i=\pm1$ with equal probability, independent of the others, and let the position after $n$ steps be $S_n=\xi_1+\dots+\xi_n$. Each step has mean 0 and variance $E[\xi_i^2]=1$. Means add, so $E[S_n]=0$. Variances of <i>independent</i> variables also add, so $\operatorname{Var}(S_n)=n$. The typical distance from the start, the root-mean-square displacement, is therefore $\sqrt n$. The cancellation between left and right steps is what makes it grow so slowly: to double the typical distance you need four times as many steps. By the central limit theorem, for large $n$ the distribution of $S_n$ is close to normal with mean 0 and variance $n$, whatever the shape of a single step.</p>

<h3>2. Markov chains: memory only of the present</h3>
<p>The random walk has a special property: where it goes next depends only on where it is now, not on how it got there. A process with this property is a <b>Markov chain</b>. With finitely many states it is described by a <b>transition matrix</b> $P$, where $P_{ij}$ is the probability of moving from state $i$ to state $j$ in one step; each row sums to 1. If $\pi_t$ is the row vector of probabilities of being in each state at time $t$, then $\pi_{t+1}=\pi_tP$, because to be in $j$ tomorrow you must be in some $i$ today and then jump to $j$.</p>
<p>Run this long enough and many chains forget their starting point and settle into a <b>stationary distribution</b> $\pi$ that no longer changes: $\pi=\pi P$. In linear-algebra terms, $\pi$ is a left eigenvector of $P$ with eigenvalue 1. How fast the chain gets there is controlled by the next-largest eigenvalue: the gap between it and 1 (the <b>spectral gap</b>) sets the rate at which memory of the start decays. Markov chains model DNA sequences, ion channels flipping between open and closed, and web surfers (PageRank is the stationary distribution of a random surfer). <b>Markov chain Monte Carlo (MCMC)</b> turns the idea around: design a chain whose stationary distribution is a probability distribution you want to sample, such as a Bayesian posterior, then run it.</p>

<h3>3. Poisson processes: events at random times</h3>
<p>Now let time be continuous and suppose events (radioactive decays, mutations, customer arrivals) happen independently at a constant rate $\lambda$ per unit time. Split an interval of length $t$ into $n$ tiny pieces; each contains an event with probability $\lambda t/n$. The number of events is binomial, and as $n\to\infty$ it becomes <b>Poisson</b>: $P(k\text{ events})=e^{-\lambda t}(\lambda t)^k/k!$. In particular the probability of no event in time $t$ is $e^{-\lambda t}$, so the waiting time between events is <b>exponential</b> with mean $1/\lambda$. Building a simulation from these exponential waiting times, one reaction at a time, gives the <b>Gillespie algorithm</b>, used to model chemistry inside cells where only a few copies of a molecule exist and smooth rate equations fail.</p>

<h3>4. Brownian motion: the continuous limit of a random walk</h3>
<p>Shrink the random walk: take steps of size $\Delta x$ every $\Delta t$. After time $t$ there are $t/\Delta t$ steps, so the variance of position is $(t/\Delta t)\,\Delta x^2$. For a sensible limit as both shrink, the variance must stay finite and nonzero, which forces $\Delta x^2/\Delta t$ to stay constant. Calling that constant $\sigma^2$, the limit is a process whose variance at time $t$ is $\sigma^2t$. With $\sigma=1$ this is the standard <b>Brownian motion</b> or <b>Wiener process</b> $W_t$, defined by:</p>
<ul>
<li>$W_0=0$;</li>
<li>increments over non-overlapping intervals are independent;</li>
<li>$W_t-W_s$ is normal with mean 0 and variance $t-s$;</li>
<li>paths are continuous.</li>
</ul>
<p>The scaling $\Delta x\propto\sqrt{\Delta t}$ has a striking consequence. The slope over a short interval is $\Delta W/\Delta t\sim\sqrt{\Delta t}/\Delta t=1/\sqrt{\Delta t}$, which blows up as $\Delta t\to0$. Brownian paths are continuous but have no derivative anywhere: zoom in and they stay just as jagged. In physics, a particle with diffusion coefficient $D$ has $\langle x^2\rangle=2Dt$ in one dimension (so $\sigma^2=2D$). Einstein derived this in 1905 and linked $D$ to the size of molecules; Perrin's measurements of pollen-sized particles then confirmed that atoms are real.</p>

<h3>5. Stochastic differential equations</h3>
<p>A deterministic model says $dX=\mu(X,t)\,dt$: in a short time the change is the rate times the time. A <b>stochastic differential equation (SDE)</b> adds a noise kick proportional to a Brownian increment:</p>
$$dX_t=\mu(X_t,t)\,dt+\sigma(X_t,t)\,dW_t.$$
<p>Here $\mu$ is the <b>drift</b> (the average push) and $\sigma$ the <b>volatility</b> or noise strength. Two examples recur everywhere. The <b>Ornstein–Uhlenbeck (OU) process</b> $dX=-\theta X\,dt+\sigma\,dW$ is noise plus a spring pulling back toward 0: the velocity of a particle in a fluid, a mean-reverting interest rate, a gene's expression level fluctuating around its set point. <b>Geometric Brownian motion</b> $dS=\mu S\,dt+\sigma S\,dW$ has noise proportional to the current value, so it describes percentage changes: the standard model of a stock price.</p>
<p>The simplest way to simulate an SDE is the <b>Euler–Maruyama</b> method: $X_{n+1}=X_n+\mu\,\Delta t+\sigma\sqrt{\Delta t}\,Z_n$ with $Z_n$ a standard normal number. The noise term scales with $\sqrt{\Delta t}$, not $\Delta t$, because that is the standard deviation of a Brownian increment over $\Delta t$.</p>

<h3>6. Why ordinary calculus breaks: $(dW)^2=dt$</h3>
<p>In ordinary calculus, if $x$ changes by $dx$ then $f(x)$ changes by $f'(x)\,dx$; the second-order term $\frac12f''(x)\,dx^2$ is negligible because $dx^2$ is far smaller than $dx$. For Brownian motion this fails, because $dW$ is of size $\sqrt{dt}$, so $(dW)^2$ is of size $dt$, the same order as the drift term.</p>
<p>We can check this directly. Split $[0,t]$ into $n$ pieces of length $\Delta t=t/n$ and add up the squared increments $Q=\sum(\Delta W_i)^2$. Each $(\Delta W_i)^2$ has mean $\Delta t$ and variance $2\Delta t^2$ (for a normal variable with variance $v$, the square has variance $2v^2$). So $E[Q]=n\Delta t=t$ and $\operatorname{Var}(Q)=n\cdot2\Delta t^2=2t^2/n$, which goes to 0 as $n$ grows. The sum of squared increments is not random at all in the limit: it is exactly $t$. This is the <b>quadratic variation</b> of Brownian motion, and it is summarised by the rule $(dW)^2=dt$ (while $dt\,dW$ and $dt^2$ are negligible).</p>

<h3>7. Itô's lemma</h3>
<p>Now Taylor-expand $f(X_t)$ to second order, substitute $dX=\mu\,dt+\sigma\,dW$, and keep every term of order $dt$. The square $(dX)^2=\sigma^2(dW)^2+\dots=\sigma^2dt$. So</p>
$$df=f'(X)\,dX+\tfrac12f''(X)\,(dX)^2=\left(\mu f'+\tfrac12\sigma^2f''\right)dt+\sigma f'\,dW.$$
<p>The extra $\frac12\sigma^2f''$ is <b>Itô's lemma</b>, and it is the whole difference from ordinary calculus. Its meaning: if $f$ is curved, symmetric noise does not average out. For convex $f$ (curving up), a kick up raises $f$ more than an equal kick down lowers it, so noise alone pushes $f$ upward on average.</p>
<p>Apply it to geometric Brownian motion with $f=\ln S$: $f'=1/S$, $f''=-1/S^2$, so</p>
$$d(\ln S)=\left(\mu-\tfrac12\sigma^2\right)dt+\sigma\,dW.$$
<p>The log of the price grows at rate $\mu-\sigma^2/2$, not $\mu$. Volatility drags down typical long-run growth even though it does not change the average one-step return. A quick check without calculus: gaining 50% then losing 50% leaves $1.5\times0.5=0.75$ of what you started with, although the average of the two returns was zero.</p>

<h3>8. From paths to densities: Fokker–Planck</h3>
<p>Instead of following one random path, follow the probability density $p(x,t)$ of where the process might be. It obeys a deterministic partial differential equation, the <b>Fokker–Planck equation</b>:</p>
$$\frac{\partial p}{\partial t}=-\frac{\partial}{\partial x}(\mu p)+\frac12\frac{\partial^2}{\partial x^2}(\sigma^2p).$$
<p>The first term moves probability along with the drift; the second spreads it out. For pure noise ($\mu=0$, constant $\sigma$) it is the heat equation, whose solution starting from a point is a Gaussian with variance $\sigma^2t$: the square-root law again. Setting $\partial p/\partial t=0$ gives the stationary density. For the OU process it is a Gaussian with variance $\sigma^2/(2\theta)$: the balance point where spreading by noise matches pulling back by the spring.</p>

<h3>9. Running noise backwards: diffusion models</h3>
<p>Image generators of the diffusion type use exactly this machinery. A forward SDE gradually adds noise to an image until nothing but Gaussian noise remains. Remarkably, that process can be run in reverse if you know the <b>score</b> $\nabla_x\log p_t(x)$, the direction in which the noisy data become more probable at each noise level. A neural network is trained to estimate the score; starting from pure noise and integrating the reverse SDE then produces a new image. The lesson on diffusion models develops this in detail.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: diffusion of a pollen grain</b>
<p>A small particle in water has diffusion coefficient $D=0.5\ \mu\text{m}^2/\text{s}$. How far does it typically move along one axis in 1 minute, and how long to go 10 times as far?</p>
<p>$\langle x^2\rangle=2Dt=2\times0.5\times60=60\ \mu\text{m}^2$, so the RMS displacement is $\sqrt{60}\approx7.7\ \mu$m. Since distance grows as $\sqrt t$, going 10 times farther needs $10^2=100$ times longer: 100 minutes. This is why cells do not rely on diffusion over long distances: a nerve cell a metre long uses motor proteins walking along tracks instead.</p></div>

<div class="ex"><b>Example 2: a two-state chain</b>
<p>An ion channel is open (O) or closed (C). Each millisecond an open channel stays open with probability 0.9, and a closed one stays closed with probability 0.8. What fraction of time is it open in the long run?</p>
<p>At stationarity the probability flow each way must balance: $\pi_O\times0.1=\pi_C\times0.2$, so $\pi_O=2\pi_C$. With $\pi_O+\pi_C=1$: $\pi_O=2/3$, $\pi_C=1/3$. Check with the matrix: $\pi P=(\frac23\cdot0.9+\frac13\cdot0.2,\ \frac23\cdot0.1+\frac13\cdot0.8)=(0.667,0.333)$. Unchanged, as it should be.</p></div>

<div class="ex"><b>Example 3: volatility drag</b>
<p>Two assets have the same average return $\mu=7\%$ a year, with volatilities 10% and 40%. Compare typical long-run growth.</p>
<p>Growth of the log price is $\mu-\sigma^2/2$. First asset: $0.07-0.01/2=0.065$, i.e. 6.5% a year. Second: $0.07-0.16/2=-0.01$, i.e. about $-1\%$ a year. Over 30 years the median outcome of the first multiplies wealth by $e^{0.065\times30}=e^{1.95}\approx7.0$; the second shrinks it to $e^{-0.3}\approx0.74$, even though both have the same expected value. The expected value is held up by a few very lucky paths; the typical path is dragged down.</p></div>

<div class="ex"><b>Example 4: one Euler–Maruyama step</b>
<p>Simulate the OU process $dX=-2X\,dt+1\,dW$ from $X=1$ with $\Delta t=0.01$ and a drawn normal number $Z=0.5$.</p>
<p>Drift: $-2\times1\times0.01=-0.02$. Noise: $1\times\sqrt{0.01}\times0.5=0.1\times0.5=0.05$. New value $1-0.02+0.05=1.03$. Notice that the noise term is larger than the drift for this small step, because $\sqrt{0.01}=0.1$ is much bigger than $0.01$.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Scaling noise with $\Delta t$ instead of $\sqrt{\Delta t}$.</b> In a simulation this makes the noise vanish as the step shrinks, and the results depend on the step size.</li>
<li><b>Using the ordinary chain rule on a function of Brownian motion.</b> It omits the $\frac12\sigma^2f''$ term; for example it wrongly says $E[W_t^2]$ stays at 0.</li>
<li><b>Confusing the mean with the typical outcome.</b> Under geometric Brownian motion the mean grows at $\mu$ but the median grows at $\mu-\sigma^2/2$.</li>
<li><b>Assuming every Markov chain converges.</b> A chain that alternates deterministically between two states, or that has states it can never leave, may not reach a unique stationary distribution.</li>
<li><b>Treating diffusion as linear in time.</b> Displacement grows as $\sqrt t$, so time grows as distance squared.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does the variance of a random walk grow like $n$, and its typical distance like $\sqrt n$?</li>
<li>What equation does the stationary distribution of a Markov chain satisfy, and what is it in linear-algebra terms?</li>
<li>Why must $\Delta x^2/\Delta t$ stay constant in the limit that produces Brownian motion?</li>
<li>Explain in one sentence why $(dW)^2=dt$ and where it enters Itô's lemma.</li>
<li>Why does volatility lower the typical growth rate of a stock price?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A two-state chain: from A stay with probability 0.7, from B stay with probability 0.6. Find the stationary distribution.</p><details><summary>Show solution</summary><p>Balance: $0.3\pi_A=0.4\pi_B$, so $\pi_A:\pi_B=4:3$ and $\pi=(4/7,\,3/7)\approx(0.571,0.429)$.</p></details></div>
<div class="prob"><p>A random walk takes 400 independent steps of $\pm1$. What is its typical (RMS) distance from the start?</p><details><summary>Show solution</summary><p>Variance 400, so RMS distance $\sqrt{400}=20$.</p></details></div>
<div class="prob"><p>Decays occur at rate $\lambda=2$ per minute. What is the probability of no decay in one minute, and the mean waiting time between decays?</p><details><summary>Show solution</summary><p>$e^{-2}\approx0.135$; mean wait $1/\lambda=0.5$ minutes.</p></details></div>
<div class="prob"><p>Use Itô's lemma on $f=W_t^2$ and deduce $E[W_t^2]$.</p><details><summary>Show solution</summary><p>$\mu=0$, $\sigma=1$, $f'=2W$, $f''=2$: $d(W^2)=dt+2W\,dW$. The $dW$ term has mean zero, so $E[W_t^2]=t$, consistent with $\operatorname{Var}(W_t)=t$.</p></details></div>
<div class="prob"><p>Use Itô's lemma on $f=e^{W_t}$ to find how $E[e^{W_t}]$ grows.</p><details><summary>Show solution</summary><p>$f'=f''=e^W$: $d(e^W)=\frac12e^W\,dt+e^W\,dW$. Taking expectations, $m(t)=E[e^{W_t}]$ obeys $m'=\frac12m$, so $m=e^{t/2}$. The ordinary chain rule would wrongly give 1.</p></details></div>
<div class="prob"><p>A stock has $\mu=8\%$ and $\sigma=30\%$ per year. What is its median long-run growth rate?</p><details><summary>Show solution</summary><p>$\mu-\sigma^2/2=0.08-0.045=0.035$, i.e. 3.5% per year.</p></details></div>
<div class="prob"><p>For the OU process $dX=-2X\,dt+1\,dW$, what is the long-run standard deviation of $X$?</p><details><summary>Show solution</summary><p>Stationary variance $\sigma^2/(2\theta)=1/4$, so standard deviation $0.5$.</p></details></div>
<div class="prob"><p>A small molecule in water has $D\approx10^{-9}\ \text{m}^2/\text{s}$. Roughly how long does it take to diffuse 1 cm in one dimension? And 10 μm?</p><details><summary>Show solution</summary><p>$t=x^2/(2D)$. For $10^{-2}$ m: $10^{-4}/(2\times10^{-9})=5\times10^4$ s, about 14 hours. For $10^{-5}$ m: $10^{-10}/(2\times10^{-9})=0.05$ s. Diffusion is fast across a cell and hopeless across a room.</p></details></div>
</div>
''', ['d1-25', 'd1-32', 'd1-40'])
