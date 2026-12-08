import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

CODE = html.escape('''from scipy import signal
b, a = signal.butter(4, 40, btype="low", fs=500)      # 4th-order, 40 Hz cutoff
clean = signal.filtfilt(b, a, ecg)                    # zero-phase
f, pxx = signal.welch(clean, fs=500, nperseg=1024)''')

add('d9-22', 'Core', r'''
<p>An ECG recorded in a hospital ward arrives as 500 numbers per second, and it is a mess: the heartbeat is there, but so is a steady 50 Hz hum from the mains wiring, a slow wander as the patient breathes, and bursts of muscle noise when they move. A cardiologist wants clean beats and an accurate heart rate. Here is a surprise: averaging each group of 10 consecutive samples removes the 50 Hz hum <em>completely</em>, not just mostly. Why exactly 10, and why completely? Answering that takes us into the core ideas of <b>signal processing</b>: sampling, linear filters, and thinking in frequencies. These are the tools for extracting information from audio, sensor data, biomedical recordings, images and radio, the bridge between raw measurements and meaningful numbers.</p>

<h2>Core ideas</h2>
<p>A digital signal is a list of numbers taken at regular instants, and almost everything we do to it is either filtering (changing the strength of some frequencies relative to others) or analysing which frequencies it contains. Both rest on how sampling works, so we start there.</p>

<h3>1. Sampling and aliasing</h3>
<p>Sampling at rate $f_s$ records the signal every $1/f_s$ seconds and throws away everything in between. A sine wave of frequency $f$ and one of frequency $f-f_s$ (or $f+f_s$, or any $f\pm kf_s$) pass through exactly the same sample values, because between samples each one advances by a whole number of extra cycles. So after sampling, they are indistinguishable. Every frequency above $f_s/2$ folds down and masquerades as one below it: <b>aliasing</b>, the same effect that makes wagon wheels in films appear to spin backwards. Hence the <b>Nyquist criterion</b>: to represent a signal faithfully, sample faster than twice its highest frequency, $f_s&gt;2f_{max}$. Since you cannot remove an alias after sampling, an analog <b>anti-aliasing filter</b> must remove the high frequencies first.</p>

<h3>2. Quantisation</h3>
<p>An $n$-bit converter rounds each sample to one of $2^n$ levels separated by a step $q$. The rounding error is spread evenly between $-q/2$ and $+q/2$, and its root-mean-square value is $q/\sqrt{12}$. A full-scale sine wave has peak $2^nq/2$ and RMS value $2^nq/(2\sqrt2)$. Their ratio, in decibels, is</p>
$$\text{SNR}=20\log_{10}\left(2^n\sqrt{\tfrac32}\right)\approx6.02n+1.76\text{ dB}.$$
<p>Each extra bit halves the step and adds 6 dB. A 16-bit converter gives about 98 dB, far beyond most sensors' own noise.</p>

<h3>3. Linear time-invariant systems and convolution</h3>
<p>Most filters are <b>linear</b> (scaling or adding inputs scales or adds outputs) and <b>time-invariant</b> (the same input later gives the same output later). Such a system is completely described by its <b>impulse response</b> $h[n]$, its output when the input is a single 1 at $n=0$. Why is that enough? Any input is a sum of scaled, shifted impulses: $x[n]=\sum_kx[k]\delta[n-k]$. By linearity and time-invariance, the output is the same sum of scaled, shifted impulse responses:</p>
$$y[n]=\sum_kx[k]\,h[n-k]=(x*h)[n],$$
<p>the <b>convolution</b> of input and impulse response. Now feed in a sine wave. Shifting a sine wave gives a sine wave of the same frequency, and adding such sines gives another of the same frequency, so the output is a sine of the <em>same frequency</em>, just scaled and shifted in phase. The scaling and shift as a function of frequency is the <b>frequency response</b> $H(f)$. Since any signal is a sum of sines (Fourier's idea), the output spectrum is the input spectrum multiplied by $H$: convolution in time is multiplication in frequency, $Y=XH$. The z-transform is the discrete-time counterpart of the Laplace transform for analysing such systems.</p>

<h3>4. FIR filters: the moving average explained</h3>
<p>A <b>finite impulse response</b> (FIR) filter computes each output as a weighted sum of recent inputs: $y[n]=\sum_{k=0}^{M}b_kx[n-k]$. The simplest is the $N$-point moving average, all $b_k=1/N$. It smooths, but its frequency response has a striking property. Averaging over exactly one full period of a sine wave gives zero, since the positive and negative halves cancel. So any sine whose period fits a whole number of times into $N$ samples, $f=kf_s/N$, is removed completely. That explains the ECG trick: at 500 Hz, ten samples span 20 ms, exactly one period of 50 Hz hum. FIR filters are always stable (no feedback) and, with symmetric coefficients, have exactly linear phase: every frequency is delayed by the same time, so pulse shapes such as QRS complexes are not distorted.</p>

<h3>5. IIR filters: feedback for efficiency</h3>
<p>An <b>infinite impulse response</b> (IIR) filter also feeds back past outputs: $y[n]=\sum b_kx[n-k]-\sum a_ky[n-k]$. The simplest is <b>exponential smoothing</b>, $y[n]=\alpha x[n]+(1-\alpha)y[n-1]$: each output moves a fraction $\alpha$ of the way toward the new input. Its response to an impulse decays as $(1-\alpha)^n$, forever, hence "infinite", with a time constant of about $1/\alpha$ samples. It is the digital twin of an RC low-pass and costs one multiply. In general, the feedback gives sharp responses with few coefficients; designs are usually derived from analog prototypes (Butterworth, Chebyshev). The prices: phase that varies with frequency, which distorts waveforms, and possible instability, since feedback with a factor larger than 1 grows without bound (the filter's poles must lie inside the unit circle). For offline analysis, running an IIR filter forward and then backward (<code>filtfilt</code>) cancels the phase shift.</p>
<p>The demo below applies exactly this exponential smoother, a first-order low-pass, to a 1 Hz signal carrying 25 Hz interference and noise. Move the cutoff and watch the trade-off: a low cutoff removes the interference but delays and shrinks the signal itself.</p>
<div class="viz" data-viz="lowpass"></div>

<h3>6. Spectral analysis</h3>
<p>The <b>discrete Fourier transform</b> measures how much of each frequency a block of $N$ samples contains, essentially by correlating the signal with a sine and cosine at each of $N$ frequencies spaced $f_s/N$ apart. The <b>FFT</b> computes it in $N\log N$ operations instead of $N^2$, which made spectral analysis practical. The frequency resolution $f_s/N=1/T$ depends only on the record length $T$: to tell 10.0 Hz from 10.1 Hz you need at least 10 s of data. Chopping a signal into a block creates artificial jumps at its ends, which smear energy into neighbouring frequencies (<b>leakage</b>); tapering the block with a <b>window</b> (Hann, Hamming) reduces this. A single FFT of noise is itself noisy; <b>Welch's method</b> averages the spectra of overlapping segments to estimate the power spectral density smoothly. A <b>spectrogram</b> (short-time Fourier transform) shows how the spectrum changes over time; wavelets give better time resolution for short transients.</p>

<h3>7. Other tools</h3>
<p><b>Cross-correlation</b> slides one signal along another and finds the lag of best match: used to measure delays (sonar, GPS) and to find templates. <b>Autocorrelation</b> reveals periodicity, such as heart rate. Others: resampling, envelope detection, peak detection (heartbeats in ECG), adaptive filters (noise-cancelling headphones), Kalman filters (state estimation) and 2D convolution for images (blurring, edge detection). In Python, <code>scipy.signal</code> and <code>numpy.fft</code> do the heavy lifting:</p>
<pre><code>''' + CODE + r'''</code></pre>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: where does the hum land?</b>
<p>A sensor picks up 60 Hz interference and is sampled at 100 Hz without an anti-aliasing filter. Where does the hum appear?</p>
<p>60 Hz is above $f_s/2=50$ Hz, so it folds to $|60-100|=40$ Hz. It now sits inside the band of interest, looking like a genuine 40 Hz signal, and no digital filter can tell it apart.</p></div>
<div class="ex"><b>Example 2: designing a notch with a moving average</b>
<p>An ECG is sampled at 250 Hz. How many points should a moving average have to null 50 Hz hum? What else does it remove?</p>
<p>Nulls fall at $kf_s/N$. For 50 Hz, $N=250/50=5$ points. It also nulls 100 Hz, and it attenuates everything in between, so it smooths the QRS complex somewhat. A dedicated notch filter is gentler on the signal.</p></div>
<div class="ex"><b>Example 3: exponential smoothing</b>
<p>A 100 Hz sensor stream is smoothed with $\alpha=0.1$. Time constant and approximate cutoff frequency?</p>
<p>About $1/\alpha=10$ samples, i.e. 0.1 s. As for an RC filter, $f_c\approx\frac1{2\pi\tau}=1.6$ Hz. Faster changes are strongly smoothed.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Sampling without an analog anti-aliasing filter.</b> Aliases cannot be removed afterwards.</li>
<li><b>Expecting better frequency resolution from a higher sample rate.</b> Resolution is set by record length.</li>
<li><b>Using a causal IIR filter where waveform shape matters,</b> distorting timing of peaks; use linear-phase FIR or zero-phase filtering offline.</li>
<li><b>Forgetting windowing</b>, then reading leakage as real spectral content.</li>
<li><b>Running <code>filtfilt</code> in a real-time system</b>; it needs future samples.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why do frequencies above $f_s/2$ become indistinguishable from lower ones after sampling?</li>
<li>Why does each extra ADC bit add about 6 dB?</li>
<li>Why is an LTI system fully described by its impulse response?</li>
<li>Why does a sine wave come out of an LTI system at the same frequency?</li>
<li>Why does an $N$-point moving average completely remove certain frequencies?</li>
<li>What sets the frequency resolution of an FFT?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A 700 Hz tone is sampled at 1 kHz. Apparent frequency?</p><details><summary>Show solution</summary><p>$|700-1000|=300$ Hz.</p></details></div>
<div class="prob"><p>Ideal SNR of a 12-bit and a 16-bit converter?</p><details><summary>Show solution</summary><p>$6.02\times12+1.76=74$ dB; $6.02\times16+1.76=98$ dB.</p></details></div>
<div class="prob"><p>A signal sampled at 600 Hz has 60 Hz hum. Moving-average length to null it?</p><details><summary>Show solution</summary><p>$N=600/60=10$ points.</p></details></div>
<div class="prob"><p>Frequency resolution of an FFT of a 2 s recording at 1 kHz?</p><details><summary>Show solution</summary><p>$1/T=0.5$ Hz ($f_s/N=1000/2000$).</p></details></div>
<div class="prob"><p>Convolve $x=[1,2,3]$ with $h=[1,1]$.</p><details><summary>Show solution</summary><p>$[1,\ 1+2,\ 2+3,\ 3]=[1,3,5,3]$.</p></details></div>
<div class="prob"><p>Is $y[n]=x[n]+1.2\,y[n-1]$ stable? Why?</p><details><summary>Show solution</summary><p>No: the impulse response is $1.2^n$, growing without bound. The feedback coefficient must have magnitude below 1.</p></details></div>
<div class="prob"><p>The autocorrelation of a pulse signal peaks at a lag of 0.8 s. Heart rate?</p><details><summary>Show solution</summary><p>Period 0.8 s, so $60/0.8=75$ beats per minute.</p></details></div>
<div class="prob"><p>An ECG has useful content to 40 Hz and is digitised at 500 Hz. Does it satisfy Nyquist? What still matters?</p><details><summary>Show solution</summary><p>Yes, 500 is well above 80 Hz. An anti-aliasing filter is still needed to stop muscle noise and interference above 250 Hz from folding into the band.</p></details></div>
</div>
''', ['d1-37', 'd9-19'])
