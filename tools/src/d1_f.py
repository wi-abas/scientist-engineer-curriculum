L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-42', 'Advanced', r'''
<p>Stochastic processes are random quantities evolving in time: stock prices, molecules jostled by thermal noise, gene expression bursts in single cells, queues at a server, neuron spikes. Stochastic calculus extends ordinary calculus to the extremely jagged paths of Brownian motion, and it underlies quantitative finance, diffusion models in generative AI, and models of noisy biological systems.</p>

<h2>Core ideas</h2>
<h3>Markov chains</h3>
<p>A process where the future depends only on the present state, not the history. Described by transition probabilities $P_{ij}$. Key questions: the <b>stationary distribution</b> $\pi=\pi P$ (an eigenvector!), how fast it's reached (the spectral gap), and hitting times. Applications: PageRank, DNA sequence models, hidden Markov models for gene finding, and <b>MCMC</b> (Markov chain Monte Carlo), which designs a chain whose stationary distribution is a Bayesian posterior you want to sample.</p>

<h3>Poisson processes</h3>
<p>Events at random times with constant rate $\lambda$: counts in an interval are Poisson, gaps are exponential. Radioactive decays, mutations along a genome, customer arrivals. Generalisations (birth–death processes, the Gillespie algorithm) simulate chemical reactions molecule by molecule, essential when copy numbers are small, as in gene expression.</p>

<h3>Random walks and Brownian motion</h3>
<p>Take a random walk with tiny steps and rescale: you get <b>Brownian motion</b> $W_t$ (the Wiener process). Defining properties: $W_0=0$; independent increments; $W_t-W_s\sim N(0,t-s)$; continuous paths. Its typical displacement grows like $\sqrt t$, not $t$, which is the signature of diffusion. Einstein used this in 1905 to prove atoms exist. Paths are continuous everywhere but differentiable nowhere.</p>

<h3>Stochastic differential equations</h3>
$$dX_t=\mu(X_t,t)\,dt+\sigma(X_t,t)\,dW_t$$
<p>Drift plus noise. Examples: the <b>Ornstein–Uhlenbeck</b> process $dX=-\theta X\,dt+\sigma\,dW$ (noise with a restoring force: velocity of a particle in a fluid, mean-reverting interest rates); <b>geometric Brownian motion</b> $dS=\mu S\,dt+\sigma S\,dW$ (stock prices in Black–Scholes); Langevin dynamics for molecular simulation.</p>

<h3>Itô's lemma: why ordinary calculus breaks</h3>
<p>Because $dW\sim\sqrt{dt}$, the term $(dW)^2$ is of order $dt$, not negligible. Taylor-expanding $f(X_t)$ to second order and using $(dW)^2=dt$:</p>
$$df=\left(f'\mu+\tfrac12f''\sigma^2\right)dt+f'\sigma\,dW.$$
<p>The extra $\frac12f''\sigma^2$ term is the whole difference from ordinary calculus. Applied to $\ln S$ for geometric Brownian motion, it shows the typical growth rate is $\mu-\sigma^2/2$, not $\mu$: volatility drags down long-run growth.</p>

<h3>Fokker–Planck: from paths to densities</h3>
<p>The probability density $p(x,t)$ of an SDE obeys a deterministic PDE, $p_t=-\partial_x(\mu p)+\frac12\partial_{xx}(\sigma^2p)$. Pure noise gives the heat equation.</p>

<h3>Diffusion models</h3>
<p>Image generators like Stable Diffusion define a forward SDE that gradually turns images into noise, then train a neural network to approximate the <b>score</b> $\nabla\log p$, which lets them run the process in reverse, turning noise into images. That's stochastic calculus at the heart of generative AI.</p>

<h3>Simulating</h3>
<p>Euler–Maruyama: $X_{n+1}=X_n+\mu\Delta t+\sigma\sqrt{\Delta t}\,Z_n$ with $Z_n\sim N(0,1)$. Note the $\sqrt{\Delta t}$.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A pollen grain has diffusion coefficient $D=0.5\,\mu\text{m}^2/\text{s}$. How far does it typically move in 1 minute in 1D?</p>
<p>$\langle x^2\rangle=2Dt=60\,\mu\text{m}^2$, so RMS displacement $\approx7.7\,\mu$m. To go 10 times farther takes 100 times longer, which is why cells need active transport over long distances.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A 2-state chain: from A stay with prob 0.7, from B stay with prob 0.6. Stationary distribution?</p><details><summary>Show solution</summary><p>Balance: $0.3\pi_A=0.4\pi_B$, so $\pi=(4/7,3/7)$.</p></details></div>
<div class="prob"><p>Use Itô's lemma on $f=W_t^2$.</p><details><summary>Show solution</summary><p>$\mu=0,\sigma=1$: $d(W^2)=dt+2W\,dW$. So $E[W_t^2]=t$, consistent with variance $t$.</p></details></div>
<div class="prob"><p>A stock has $\mu=8\%$, $\sigma=30\%$ per year. Median long-run growth rate?</p><details><summary>Show solution</summary><p>$\mu-\sigma^2/2=0.08-0.045=3.5\%$ per year.</p></details></div>
<div class="prob"><p>Write one Euler–Maruyama step for the OU process with $\theta=2,\sigma=1,\Delta t=0.01$, $X=1$, $Z=0.5$.</p><details><summary>Show solution</summary><p>$1-2(1)(0.01)+1\cdot0.1\cdot0.5=1-0.02+0.05=1.03$.</p></details></div>
</div>
''', ['d1-25', 'd1-32', 'd1-40'])

