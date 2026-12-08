L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d7-22', 'Advanced', r'''
<p>Destroying an image is easy: add a little random static, then a little more, and after a few hundred rounds you have pure noise with no trace of the picture. Running that film backwards looks impossible, because countless images could have produced the same static. Yet if each frame differs from the next by only a tiny amount of noise, undoing <i>one</i> small step is a modest problem: look at a slightly grainy image and guess what the grain was. A <b>diffusion model</b> is a neural network trained to make exactly that guess, applied hundreds of times in a row to turn random static into a new image. The same recipe now generates audio, video, molecules and protein backbones. This lesson builds it from the noising formula to the tricks that make it follow a text prompt.</p>

<h2>Core ideas</h2>
<p>A <b>generative model</b> learns a probability distribution $p(\mathbf x)$ from examples (images, molecules, sentences) so that it can draw new samples that look like they came from the same source. The challenge is that $p(\mathbf x)$ lives in a space with millions of dimensions and is concentrated on a tiny, complicated region of it.</p>

<h3>1. Ways to build a generator</h3>
<p>Several families of models attack this differently. <b>Autoregressive models</b> generate one piece at a time, each conditioned on the previous ones; language models work this way. <b>Variational autoencoders</b> compress data to a simple latent distribution and learn to decode it, but their samples tend to be blurry. <b>Generative adversarial networks (GANs)</b> train a generator against a discriminator that tries to spot fakes; samples are sharp, but the two-player game is unstable and the generator may cover only part of the data (<b>mode collapse</b>). <b>Normalising flows</b> use invertible maps, which constrains the architecture. Diffusion models trade speed for something valuable: a training objective that is a plain regression, stable and covering the whole distribution.</p>

<h3>2. The forward process: noising with a recipe</h3>
<p>Take a data point $\mathbf x_0$ (scaled so its entries have variance about 1). At each step $t=1,\dots,T$, shrink it slightly and add a little Gaussian noise:</p>
$$\mathbf x_t=\sqrt{1-\beta_t}\,\mathbf x_{t-1}+\sqrt{\beta_t}\,\boldsymbol\epsilon_t,\qquad\boldsymbol\epsilon_t\sim N(0,I),$$
<p>where $\beta_t$ is a small number (for example from 0.0001 rising to 0.02). Why shrink by $\sqrt{1-\beta_t}$? Because then the variance stays at 1: $(1-\beta_t)\cdot1+\beta_t\cdot1=1$. Without the shrink, variance would keep growing.</p>
<p>Because sums of independent Gaussians are Gaussian, many steps collapse into one. Write $\alpha_t=1-\beta_t$ and $\bar\alpha_t=\alpha_1\alpha_2\cdots\alpha_t$. Applying the step twice gives signal $\sqrt{\alpha_1\alpha_2}\,\mathbf x_0$ plus noise with variance $\alpha_2\beta_1+\beta_2=1-\alpha_1\alpha_2$, and by induction</p>
$$\mathbf x_t=\sqrt{\bar\alpha_t}\,\mathbf x_0+\sqrt{1-\bar\alpha_t}\,\boldsymbol\epsilon.$$
<p>So we can jump straight to any noise level without simulating the steps. $\bar\alpha_t$ falls from nearly 1 (clean) to nearly 0 (pure noise), and $\sqrt{\bar\alpha_t}$ and $\sqrt{1-\bar\alpha_t}$ measure how much signal and noise there are. Nothing in the forward process is learned.</p>

<h3>3. Learning to denoise</h3>
<p>Train a network $\boldsymbol\epsilon_\theta(\mathbf x_t,t)$ to look at a noisy input and the noise level and predict the noise that was added. Training is simple: pick a real example, a random $t$ and a random $\boldsymbol\epsilon$, form $\mathbf x_t$ with the formula above, and minimise</p>
$$\mathcal L=\mathbb E\left\|\boldsymbol\epsilon-\boldsymbol\epsilon_\theta(\mathbf x_t,t)\right\|^2.$$
<p>This is ordinary regression with a squared error, which is why training is stable. Predicting the noise is equivalent to predicting the clean image, because the formula can be inverted: $\hat{\mathbf x}_0=(\mathbf x_t-\sqrt{1-\bar\alpha_t}\,\hat{\boldsymbol\epsilon})/\sqrt{\bar\alpha_t}$. Image denoisers are usually built from U-Nets or transformers that see the whole image at once.</p>

<h3>4. What the network really learns: averages and scores</h3>
<p>A noisy image is ambiguous: many clean images could have produced it. A network trained with squared error learns the <b>average</b> of all clean images consistent with what it sees, $E[\mathbf x_0\mid\mathbf x_t]$. That sounds like a recipe for blur, and at high noise it is. The key is what happens across noise levels.</p>
<p>Take a toy world where the "data" are just two numbers, $+1$ and $-1$, equally likely. Given a noisy value $x_t=a x_0+s\epsilon$ with $a=\sqrt{\bar\alpha_t}$ and $s^2=1-\bar\alpha_t$, Bayes' rule gives the odds of $+1$ versus $-1$ as $\exp(2ax_t/s^2)$, and the best guess is</p>
$$E[x_0\mid x_t]=\tanh\!\left(\frac{a\,x_t}{s^2}\right).$$
<p>At heavy noise ($\bar\alpha=0.25$, $x_t=0.3$) this is $\tanh(0.2)\approx0.2$: the model hedges near the middle. At light noise ($\bar\alpha=0.99$, $x_t=0.3$) it is $\tanh(29.9)\approx1$: the model commits. Sampling therefore works coarse-to-fine. Early steps decide the broad layout (which "mode": a cat or a dog, where the horizon is); late steps commit to sharp details. Each step only needs to resolve a little of the remaining ambiguity, which is why many small steps succeed where one big jump would produce a blurry average.</p>
<p>There is a second way to read the noise prediction. For a Gaussian, the gradient of the log density points back toward the centre: $\nabla_{\mathbf x_t}\log q(\mathbf x_t\mid\mathbf x_0)=-(\mathbf x_t-\sqrt{\bar\alpha_t}\mathbf x_0)/(1-\bar\alpha_t)=-\boldsymbol\epsilon/\sqrt{1-\bar\alpha_t}$. Averaged over the possible clean images, this gives the <b>score</b> of the noisy data distribution:</p>
$$\nabla_{\mathbf x}\log p_t(\mathbf x)\approx-\frac{\boldsymbol\epsilon_\theta(\mathbf x,t)}{\sqrt{1-\bar\alpha_t}}.$$
<p>The score is an arrow pointing toward regions where data are more likely. Following it while gradually lowering the noise carries a random point onto the data. This is the link to the reverse-time stochastic differential equations of the lesson on stochastic calculus.</p>

<h3>5. Sampling: running the film backwards</h3>
<p>Start from pure noise $\mathbf x_T\sim N(0,I)$. At each step, use the network to estimate the noise, remove a portion of it to move to a slightly lower noise level, and (in stochastic samplers) add back a smaller amount of fresh noise, which corrects accumulated errors. The original method used about 1000 steps, each a full pass through a large network, so sampling was slow. Two durable ideas cut the cost. First, the same process can be written as a deterministic <b>probability-flow ODE</b>, and good ODE solvers take far larger steps (DDIM and DPM-Solver are examples, reaching good quality in tens of steps). Second, <b>distillation</b> trains a student to match many teacher steps in one or a few.</p>
<p><b>Flow matching</b> reframes the whole thing. Choose the path from data to noise to be a straight line, $\mathbf x_t=(1-t)\mathbf x_0+t\boldsymbol\epsilon$ for $t$ from 0 to 1, and train the network to predict the velocity $\boldsymbol\epsilon-\mathbf x_0$ along it. Straighter paths need fewer integration steps, and the training loss is again a simple regression.</p>

<h3>6. Following a prompt: conditioning and guidance</h3>
<p>To generate "a red bicycle in the snow", give the denoiser the prompt as an extra input, usually through cross-attention to text embeddings from a language encoder. Conditioning alone often yields images that only loosely follow the text. <b>Classifier-free guidance</b> exaggerates the difference that the prompt makes. Train one network that sometimes sees the prompt and sometimes sees an empty prompt, and at sampling time combine the two predictions:</p>
$$\tilde{\boldsymbol\epsilon}=\boldsymbol\epsilon_\theta(\mathbf x_t,\varnothing)+w\left[\boldsymbol\epsilon_\theta(\mathbf x_t,c)-\boldsymbol\epsilon_\theta(\mathbf x_t,\varnothing)\right].$$
<p>Why this works: by Bayes' rule, $\log p(\mathbf x\mid c)=\log p(\mathbf x)+\log p(c\mid\mathbf x)+\text{const}$, so the conditional score is the unconditional score plus a term pushing toward images that match the prompt. The bracket estimates that extra term, and $w&gt;1$ amplifies it. With $w=1$ you get plain conditional sampling; typical values of a few times larger give closer prompt-following at the cost of diversity, and very large values give oversaturated, unnatural images.</p>

<h3>7. Working in a compressed space: latent diffusion</h3>
<p>A $512\times512$ colour image has $512\times512\times3=786{,}432$ numbers, and most of them encode imperceptible detail. <b>Latent diffusion</b> first trains an autoencoder that compresses the image to, say, a $64\times64\times4$ latent of $16{,}384$ numbers (48 times fewer) and decodes it back faithfully. Diffusion then runs in the latent space, and the decoder produces the final pixels. Each denoising step becomes much cheaper, which is what made high-resolution generation practical on ordinary hardware.</p>

<h3>8. Diffusion in science, and its limits</h3>
<p>Nothing in the method is specific to images. Anything that can be represented as numbers and noised can be diffused: protein backbone coordinates for designing new proteins, atom positions and types for molecules and crystals, weather fields for ensembles of forecasts, and MRI or telescope images, where a learned prior helps reconstruct a picture from incomplete measurements. A generated molecule or protein is a hypothesis, not a result: it must still be checked by simulation and experiment. Broader concerns include realistic fakes, copyright and consent around training data, memorisation (models can occasionally reproduce near-copies of training images, especially duplicated ones), and bias inherited from data. Provenance metadata and watermarking help, though none is foolproof.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: signal and noise at a given step</b>
<p>With a constant $\beta=0.02$, what is $\bar\alpha_t$ after 10 steps, and how much signal and noise are in $\mathbf x_{10}$?</p>
<p>$\bar\alpha_{10}=0.98^{10}\approx0.817$. Signal coefficient $\sqrt{0.817}\approx0.904$; noise coefficient $\sqrt{0.183}\approx0.428$. The squares add to 1, so the total variance stays 1. After 200 steps, $0.98^{200}\approx0.018$, leaving signal coefficient about 0.13: nearly pure noise.</p></div>

<div class="ex"><b>Example 2: from predicted noise to a clean estimate</b>
<p>At a step with $\bar\alpha_t=0.64$, a pixel has value $x_t=0.8$ and the network predicts noise $\hat\epsilon=0.5$. What clean value does that imply, and what is the score?</p>
<p>$\sqrt{\bar\alpha_t}=0.8$, $\sqrt{1-\bar\alpha_t}=0.6$. $\hat x_0=(0.8-0.6\times0.5)/0.8=0.5/0.8=0.625$. Score estimate $-\hat\epsilon/0.6\approx-0.83$. The negative sign says the noisy density increases toward smaller values of this pixel. That fits: without the noise, $x_t$ would be $\sqrt{\bar\alpha_t}\,\hat x_0=0.8\times0.625=0.5$, which lies below the current 0.8, so the arrow points down.</p></div>

<div class="ex"><b>Example 3: guidance arithmetic</b>
<p>For one pixel the unconditional prediction is $0.2$ and the conditional prediction is $0.5$. What does guidance with $w=1$, $w=3$ and $w=7$ produce?</p>
<p>$w=1$: $0.2+1(0.3)=0.5$, the conditional prediction. $w=3$: $0.2+0.9=1.1$. $w=7$: $0.2+2.1=2.3$. Large $w$ extrapolates far beyond either prediction, which explains why strong guidance sharpens prompt-following but can push images into unnatural, oversaturated territory.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Thinking the forward process is learned.</b> It is a fixed recipe; only the denoiser is trained.</li>
<li><b>Thinking one denoising pass should produce the image.</b> A single pass gives the blurry average $E[\mathbf x_0\mid\mathbf x_t]$; quality comes from many small steps.</li>
<li><b>Equating higher guidance with better images.</b> Guidance trades diversity and naturalness for prompt adherence.</li>
<li><b>Forgetting the $\sqrt{\ }$ in the noise schedule.</b> $\bar\alpha_t$ is a variance fraction; the signal coefficient is its square root.</li>
<li><b>Treating generated scientific designs as validated.</b> A plausible-looking protein or molecule still needs testing.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does the forward step multiply by $\sqrt{1-\beta_t}$ before adding noise?</li>
<li>Why is the diffusion training objective more stable than a GAN's?</li>
<li>In the two-point toy example, why does the best guess hedge at high noise and commit at low noise?</li>
<li>What is the score, and how is it related to the predicted noise?</li>
<li>What does classifier-free guidance amplify, and why does that follow from Bayes' rule?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>At a step with $\bar\alpha_t=0.25$, how much of $\mathbf x_t$ is signal versus noise, in standard-deviation terms?</p><details><summary>Show solution</summary><p>Signal coefficient $\sqrt{0.25}=0.5$; noise coefficient $\sqrt{0.75}\approx0.87$. Noise dominates but the signal is still recoverable in outline.</p></details></div>
<div class="prob"><p>With constant $\beta=0.01$, after how many steps does $\bar\alpha_t$ fall below 0.5?</p><details><summary>Show solution</summary><p>$0.99^t&lt;0.5$ gives $t&gt;\ln0.5/\ln0.99\approx69$, so about 69 steps.</p></details></div>
<div class="prob"><p>At $\bar\alpha_t=0.36$, $x_t=0.4$ and $\hat\epsilon=-0.2$. Estimate $\hat x_0$.</p><details><summary>Show solution</summary><p>$\sqrt{0.36}=0.6$, $\sqrt{0.64}=0.8$. $\hat x_0=(0.4-0.8\times(-0.2))/0.6=0.56/0.6\approx0.93$.</p></details></div>
<div class="prob"><p>In the two-point toy model, what is $E[x_0\mid x_t]$ for $\bar\alpha_t=0.5$ and $x_t=0.5$?</p><details><summary>Show solution</summary><p>$a=\sqrt{0.5}\approx0.707$, $s^2=0.5$. $\tanh(0.707\times0.5/0.5)=\tanh(0.707)\approx0.61$: leaning toward $+1$ but not committed.</p></details></div>
<div class="prob"><p>Why are diffusion models easier to train than GANs?</p><details><summary>Show solution</summary><p>They minimise a fixed regression loss rather than balancing an adversarial game, so training does not oscillate or collapse, and every training example contributes to the loss, so the model covers the whole distribution instead of a few modes.</p></details></div>
<div class="prob"><p>Unconditional prediction $-0.1$, conditional $0.3$, guidance $w=5$. What is the guided prediction?</p><details><summary>Show solution</summary><p>$-0.1+5(0.4)=1.9$.</p></details></div>
<div class="prob"><p>A $1024\times1024$ RGB image is compressed to a $128\times128\times4$ latent. By what factor does the number of values shrink?</p><details><summary>Show solution</summary><p>$1024^2\times3=3{,}145{,}728$; $128^2\times4=65{,}536$. Ratio 48.</p></details></div>
<div class="prob"><p>Why do flow-matching models with straight paths tend to need fewer sampling steps?</p><details><summary>Show solution</summary><p>Sampling integrates a velocity field from noise to data. If the paths are nearly straight, the velocity barely changes along them, so large integration steps make little error; curved paths force small steps to follow the bends.</p></details></div>
</div>
''', ['d7-12', 'd1-42'])
