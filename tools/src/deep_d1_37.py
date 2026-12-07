L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-37', 'Advanced', r'''
<p>Play a middle A on a piano and on a violin. Both vibrate 440 times a second, yet you can tell them apart instantly. Your ear is doing something remarkable: it splits the pressure wave into its separate frequencies and hears that the piano and the violin mix different amounts of 880, 1320, 1760 Hz and so on. In 1807 Joseph Fourier claimed that <em>any</em> reasonable signal can be built from sine waves in this way, and that the recipe can be read off with an integral. The idea turned out to be one of the most useful in all of science: it compresses music (MP3) and photos (JPEG), reconstructs MRI scans, decodes X-ray crystal patterns into protein structures, solves the heat equation, and sits at the heart of quantum mechanics. This lesson builds it from the ground up.</p>

<h2>Core ideas</h2>

<h3>1. Building shapes from sine waves</h3>
<p>Start with a test: can sines make a square wave, which jumps between $+1$ and $-1$ every half period? Take $\sin x$. It has the right period and sign but is too rounded. Add $\frac13\sin3x$: it pushes the middle of each half-cycle down and the edges up, making the shape flatter and steeper. Add $\frac15\sin5x$, then $\frac17\sin7x$, and the sum gets closer and closer to the square wave:</p>
$$\text{square}(x)=\frac4\pi\left(\sin x+\frac{\sin3x}3+\frac{\sin5x}5+\cdots\right).$$
<p>Watch it build below. The general claim is that a function with period $2\pi$ can be written as a <b>Fourier series</b>:</p>
$$f(x)=\frac{a_0}2+\sum_{n=1}^\infty\big(a_n\cos nx+b_n\sin nx\big).$$
<p>Each term is a <b>harmonic</b>: a wave fitting exactly $n$ times into one period. The coefficients $a_n,b_n$ say how much of each harmonic is present, the "recipe" of the signal. The question is how to find them.</p>
<div class="viz" data-viz="fourier"></div>

<h3>2. Finding the coefficients: orthogonality</h3>
<p>The key fact is that different harmonics are <b>orthogonal</b> over a full period: the integral of their product is zero. For example,</p>
$$\int_{-\pi}^{\pi}\sin mx\,\sin nx\,dx=0\quad(m\ne n).$$
<p>Why? The product-to-sum identity gives $\sin mx\sin nx=\frac12[\cos(m-n)x-\cos(m+n)x]$, and each cosine completes a whole number of cycles, with equal positive and negative areas. The same holds for any pair of different cosines, and for any sine with any cosine. But a harmonic with itself gives $\int_{-\pi}^{\pi}\sin^2nx\,dx=\pi$, because $\sin^2$ averages $\frac12$.</p>
<p>Now multiply both sides of the series by $\sin nx$ and integrate over a period. Every term vanishes except the one containing $b_n$, which gives $b_n\pi$. So</p>
$$b_n=\frac1\pi\int_{-\pi}^{\pi}f(x)\sin nx\,dx,\qquad a_n=\frac1\pi\int_{-\pi}^{\pi}f(x)\cos nx\,dx.$$
<p>This is exactly like finding the components of a vector. To get the $x$-component of $\mathbf v$, take the dot product with the unit vector $\mathbf i$; the other directions drop out because they are perpendicular. Here functions are the vectors, the integral of a product is the dot product, and the harmonics form a perpendicular basis. Integrating $f$ against $\sin nx$ measures "how much $f$ looks like $\sin nx$".</p>

<h3>3. Smoothness and coefficient decay; the Gibbs overshoot</h3>
<p>How fast the coefficients shrink tells you how smooth the function is. A function with a jump (the square wave) has coefficients falling like $\frac1n$: you need many harmonics to build a sharp edge. A function that is continuous but has corners (a triangle wave) has coefficients like $\frac1{n^2}$. Very smooth functions have coefficients that drop off extremely fast. This is the basis of compression: for smooth signals, a few coefficients carry almost all the information.</p>
<p>Near a jump, the partial sums always overshoot by about 9% of the jump size, however many terms you include; the overshoot just gets narrower. This <b>Gibbs phenomenon</b> shows up as "ringing" artefacts next to sharp edges in compressed images and in MRI.</p>

<h3>4. The complex form</h3>
<p>Euler's formula $e^{i\theta}=\cos\theta+i\sin\theta$ combines each sine and cosine pair into one term. Since $\cos nx=\frac{e^{inx}+e^{-inx}}2$ and $\sin nx=\frac{e^{inx}-e^{-inx}}{2i}$, the series becomes</p>
$$f(x)=\sum_{n=-\infty}^{\infty}c_ne^{inx},\qquad c_n=\frac1{2\pi}\int_{-\pi}^{\pi}f(x)\,e^{-inx}\,dx.$$
<p>The same orthogonality argument gives $c_n$: $\int_{-\pi}^{\pi}e^{imx}e^{-inx}dx$ is 0 for $m\ne n$ and $2\pi$ for $m=n$. Each $c_n$ is a complex number whose size $|c_n|$ is the amplitude of that frequency and whose angle is its phase (where the wave starts). Negative $n$ appear because a real cosine is the sum of two counter-rotating complex exponentials. The complex form is shorter and is how it is done in practice.</p>

<h3>5. From series to transform: non-repeating signals</h3>
<p>A heartbeat recording or a single drum hit does not repeat. Treat it as periodic with a period $T$ that you let grow without limit. The allowed frequencies are multiples of $\frac{2\pi}T$, so as $T\to\infty$ they crowd together into a continuum, the sum becomes an integral, and we get the <b>Fourier transform</b>:</p>
$$\hat f(\omega)=\int_{-\infty}^{\infty}f(t)\,e^{-i\omega t}\,dt,\qquad f(t)=\frac1{2\pi}\int_{-\infty}^{\infty}\hat f(\omega)\,e^{i\omega t}\,d\omega.$$
<p>$\hat f(\omega)$ is the <b>spectrum</b>: how much of angular frequency $\omega$ the signal contains. The second formula rebuilds the signal from its spectrum, so nothing is lost; time and frequency are two complete descriptions of the same thing.</p>

<h3>6. Why the transform is so powerful</h3>
<p><b>Derivatives become multiplication.</b> Differentiating $e^{i\omega t}$ gives $i\omega e^{i\omega t}$, so in frequency space $\widehat{f'}=i\omega\hat f$. A linear differential equation turns into algebra: solve for $\hat f$, then transform back. This is how Fourier himself solved the heat equation.</p>
<p><b>Convolution becomes multiplication.</b> Blurring an image, echo in a room, and the output of any linear system that behaves the same at all times are all <b>convolutions</b>: each output point is a weighted sum of nearby inputs, $(f*g)(t)=\int f(s)g(t-s)\,ds$. In frequency space, $\widehat{f*g}=\hat f\,\hat g$. So a filter simply multiplies each frequency by a factor: a low-pass filter keeps low frequencies and suppresses high ones.</p>
<p><b>The uncertainty principle.</b> Squeeze a pulse in time and its spectrum spreads out. A Gaussian of width $\sigma$ in time transforms into a Gaussian of width $\frac1\sigma$ in frequency, and no signal can be narrow in both: (time width)×(frequency width) has a minimum. A short click contains all frequencies; a pure tone must last a long time. In quantum mechanics the position and momentum wavefunctions are Fourier transforms of each other, and this exact mathematics becomes Heisenberg's uncertainty principle.</p>

<h3>7. Sampled data: the DFT and the FFT</h3>
<p>Computers work with $N$ samples $x_0,\dots,x_{N-1}$. The <b>discrete Fourier transform</b> is</p>
$$X_k=\sum_{n=0}^{N-1}x_n\,e^{-2\pi ikn/N},\qquad k=0,\dots,N-1,$$
<p>with $X_k$ measuring frequency $k$ cycles per $N$ samples. Done directly this takes $N^2$ multiplications. The <b>Fast Fourier Transform</b> (Cooley and Tukey, 1965) notices that the sum splits into the even-numbered and odd-numbered samples, each of which is itself a DFT of half the size, combined with one extra multiplication per term. Split again and again: $\log_2N$ levels, each costing about $N$ operations, so $N\log_2N$ in total. For a million points that is about 20 million operations instead of a trillion, roughly 50,000 times faster. The FFT is one of the most important algorithms ever written; in Python it is <code>numpy.fft</code>.</p>
<p><b>Sampling and aliasing.</b> To capture a frequency, you need at least two samples per cycle. The <b>Nyquist–Shannon theorem</b>: sampling at rate $f_s$ faithfully captures frequencies below $\frac{f_s}2$. Higher frequencies are not lost but disguised: they appear as false lower frequencies, called <b>aliasing</b>. That is why wagon wheels in films seem to turn backwards, and why CD audio samples at 44.1 kHz, a little over twice the roughly 20 kHz limit of human hearing, after filtering out anything higher.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the series for $f(x)=x$</b><p>Find the Fourier series of $f(x)=x$ on $(-\pi,\pi)$, repeated periodically.</p>
<p>$f$ is odd and cosine is even, so $f\cos nx$ is odd and $a_n=0$. Integrate by parts: $b_n=\frac1\pi\int_{-\pi}^{\pi}x\sin nx\,dx=\frac1\pi\left[-\frac{x\cos nx}n\right]_{-\pi}^{\pi}+\frac1{\pi n}\int_{-\pi}^{\pi}\cos nx\,dx=\frac{2(-1)^{n+1}}n.$ So $x=2\left(\sin x-\frac{\sin2x}2+\frac{\sin3x}3-\cdots\right)$. The coefficients fall like $\frac1n$ because the periodic version jumps at $\pm\pi$. Setting $x=\frac\pi2$: $\frac\pi4=1-\frac13+\frac15-\cdots$, the Leibniz series for $\pi$.</p></div>

<div class="ex"><b>Example 2: reading a spectrum</b><p>A sensor records $3\sin(2\pi\cdot50t)+\sin(2\pi\cdot120t)$ plus noise. What does the FFT show?</p>
<p>Two sharp peaks: at 50 Hz with amplitude 3 and 120 Hz with amplitude 1 (plus mirror images at negative frequencies), on top of a flat noise floor. Noise that is hopeless to see in the time trace stands out clearly in the spectrum, because the signal's energy is concentrated in two frequencies while the noise is spread over all of them. A 50 Hz peak in lab data is usually interference from mains electricity.</p></div>

<div class="ex"><b>Example 3: aliasing</b><p>A 700 Hz tone is sampled at 1000 Hz. What frequency do the samples show?</p>
<p>The Nyquist limit is 500 Hz, so 700 Hz is too high. Samples taken every millisecond cannot distinguish $\cos(2\pi\cdot700t)$ from $\cos(2\pi\cdot300t)$: at $t=\frac n{1000}$, the angles differ by $2\pi n$, a whole number of turns. The tone appears at $|700-1000|=300$ Hz. The fix is an analogue low-pass filter before sampling.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Mixing conventions.</b> Some texts use frequency $f$ in Hz with $e^{-2\pi ift}$, others $\omega$ with $\frac1{2\pi}$ in the inverse. Pick one and keep the factors consistent.</p>
<p><b>Forgetting that the DFT assumes periodicity.</b> If the record does not contain a whole number of cycles, the jump between end and start leaks energy into neighbouring frequencies. Multiplying by a smooth <b>window</b> (such as Hann) reduces this leakage.</p>
<p><b>Sampling too slowly.</b> Aliasing cannot be undone after sampling; filter first.</p>
<p><b>Expecting the Gibbs overshoot to vanish with more terms.</b> It narrows but stays about 9% high.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does integrating $f$ against $\sin nx$ isolate $b_n$? Relate it to dot products.</li>
<li>What does the decay rate of Fourier coefficients say about a function's smoothness?</li>
<li>Why does differentiation become multiplication by $i\omega$?</li>
<li>State the uncertainty principle for signals in words, and give an example.</li>
<li>Explain the even/odd splitting that makes the FFT fast.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Show $\int_{-\pi}^{\pi}\sin mx\,\sin nx\,dx=0$ for integers $m\ne n$.</p><details><summary>Show solution</summary><p>$\sin mx\sin nx=\frac12[\cos(m-n)x-\cos(m+n)x]$; each cosine has a whole number of periods in $[-\pi,\pi]$ and integrates to zero.</p></details></div>
<div class="prob"><p>You sample a 700 Hz tone at 1000 Hz. At what frequency does it appear?</p><details><summary>Show solution</summary><p>Aliased to 300 Hz.</p></details></div>
<div class="prob"><p>Is $f(x)=|x|$ on $(-\pi,\pi)$ made of sines, cosines or both? How fast do its coefficients decay?</p><details><summary>Show solution</summary><p>$|x|$ is even, so only cosines (and $a_0$). It is continuous with corners, so coefficients fall like $\frac1{n^2}$ (in fact $a_n=-\frac4{\pi n^2}$ for odd $n$, 0 for even $n\ge2$).</p></details></div>
<div class="prob"><p>Blurring a 4000×4000 image with a large kernel: why is the FFT faster than direct convolution?</p><details><summary>Show solution</summary><p>Direct convolution with a $k\times k$ kernel costs about $N^2k^2$ operations. Transforming both, multiplying pointwise and transforming back costs about $N^2\log N$, independent of $k$.</p></details></div>
<div class="prob"><p>Roughly how many operations does a direct DFT of $2^{20}$ points take, compared with the FFT?</p><details><summary>Show solution</summary><p>Direct: $N^2\approx10^{12}$. FFT: $N\log_2N\approx2\times10^7$. About 50,000 times fewer.</p></details></div>
<div class="prob"><p>Use $\widehat{f'}=i\omega\hat f$ to solve $y'+ay=g(t)$ in frequency space.</p><details><summary>Show solution</summary><p>$i\omega\hat y+a\hat y=\hat g$, so $\hat y=\frac{\hat g}{a+i\omega}$. The system multiplies each frequency by $\frac1{a+i\omega}$: low frequencies pass, high ones are damped. It is a low-pass filter.</p></details></div>
<div class="prob"><p>A 1 ms pulse and a 1 s pulse: which has the wider spectrum, and roughly how wide?</p><details><summary>Show solution</summary><p>The short pulse. Bandwidth is about the inverse of duration: around 1 kHz for 1 ms, 1 Hz for 1 s.</p></details></div>
<div class="prob"><p>From the square-wave series at $x=\frac\pi2$, derive a series for $\pi$.</p><details><summary>Show solution</summary><p>$1=\frac4\pi\left(1-\frac13+\frac15-\cdots\right)$ since $\sin\frac{n\pi}2$ alternates $1,-1$ for odd $n$. So $\frac\pi4=1-\frac13+\frac15-\cdots$.</p></details></div>
</div>
''', ['d1-21', 'd1-8', 'd1-12'])
