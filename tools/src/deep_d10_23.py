L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d10-23', 'Advanced', r'''
<p>A wind turbine's gearbox is making a slightly unusual vibration. You have three options: replace it now, at the cost of a crane, a crew and three days of lost generation; wait for the next scheduled maintenance in four months; or wait until it fails, which is more expensive and may damage the nacelle. To choose rationally you need something no generic engineering model can give you: a prediction about <em>this</em> gearbox, with its own load history and wear, and an honest statement of how confident that prediction is. A digital twin is the machinery for producing exactly that. It is not a simulation of turbines; it is a simulation of this turbine, continuously corrected by what the sensors say.</p>

<h2>Core ideas</h2>
<p>The interesting content lies in three questions: what makes a twin different from a model, how measurements and physics are combined, and why the whole thing is useless without uncertainty.</p>

<h3>1. Model, shadow, twin</h3>
<p>Three levels demand different engineering. A <b>digital model</b> has no automatic link to a physical object: valuable but static. A <b>digital shadow</b> receives data automatically, tracking reality without acting on it. A <b>digital twin</b> closes the loop both ways, so decisions and control actions flow back; getting there needs someone to trust it enough to act, which is why validation rather than modelling is the usual bottleneck. The defining property is <em>identity</em>: a twin carries this unit's parameters, estimated from its own measurements and updated as it ages, so two turbines of one type on different sites have genuinely different twins.</p>

<h3>2. Data assimilation: the core calculation</h3>
<p>Assimilation is a weighted compromise between model and sensor, weighted by how far each is trusted. With prediction variance $\sigma_p^2$ and measurement variance $\sigma_m^2$, the Kalman gain is</p>
$$K=\frac{\sigma_p^2}{\sigma_p^2+\sigma_m^2},$$
<p>the update is $\hat x=x_p+K(z-x_p)$, and the posterior variance is $(1-K)\sigma_p^2$. With $\sigma_p^2=4$ and $\sigma_m^2=1$, $K=0.8$: move 80% of the way to the measurement and finish with variance 0.8, better than either source alone. Run this forward in time, inflating the variance at each prediction step and shrinking it at each measurement, and you have a filter that tracks the machine. The same machinery estimates <b>parameters</b> as well as states: append a stiffness or a fouling factor to the state vector and the filter calibrates it from data, which is precisely how a generic model becomes this unit's twin. Real systems need the nonlinear versions, with ensemble Kalman filters the workhorse for large systems, as operational weather forecasting has used for decades: digital twins are a new name for a mature idea.</p>

<h3>3. Speed: reduced-order models</h3>
<p>A twin that must answer in seconds, or be evaluated thousands of times inside a filter, cannot call an hours-long simulation. <b>Reduced-order modelling</b> exploits the fact that a system's solutions usually live near a low-dimensional subspace: take snapshots, extract their principal components (<b>proper orthogonal decomposition</b>), keep the few modes carrying most of the energy, and project the governing equations onto them. A million degrees of freedom may reduce to twenty, thousands of times faster. The catch is that the modes came from the snapshots, so off that manifold the model fails silently, which is why one pairs it with an indicator that flags when the live state leaves the trained region.</p>

<h3>4. Uncertainty is the product, not a caveat</h3>
<p>Return to the gearbox. A twin that says "failure in 97 days" invites a decision but supports none, because the right action depends on the spread: if the 5th percentile of remaining useful life is 20 days you act now, and if it is 80 days you wait for the scheduled window. The decision is a function of the whole distribution and of asymmetric costs, since unplanned failure may cost ten times a planned replacement, so the twin must deliver a predictive distribution a cost model can integrate against. Keep the sources of uncertainty separate: sensor noise, parameter uncertainty, the model's structural error, which is hardest and most often ignored, and future loading, which is genuinely unknown.</p>

<h3>5. What twins are for, and why they fail</h3>
<p><b>Predictive maintenance</b> is the commercial mainstay. <b>Virtual sensing</b> infers quantities no instrument can reach, such as the temperature inside a motor winding or the stress at a weld root, and is often the highest-value function because those drive degradation. <b>What-if analysis</b> tests a control change on the twin before the plant, and fleet data feeds back into design. In medicine the same structure appears with higher stakes and sparser data: cardiac models personalised to a patient's imaging inform the planning of some procedures, and image-based flow models estimate the significance of a coronary narrowing without an invasive measurement, with validation clinical rather than merely numerical.</p>
<p>The failure modes are instructive. <b>Identifiability</b>: with three sensors you cannot calibrate thirty parameters, and a filter asked to do so produces confident nonsense by letting one error compensate another. <b>Drift</b>: calibration goes stale as the asset ages, so recalibration must be continuous. <b>Data integration</b> consumes more effort than the modelling, <b>validation</b> is hard because the interesting events are rare by construction, and a twin wired into a control system is an attack surface.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: calibrating fouling in a heat exchanger</b>
<p>The measured outlet temperature runs 3 °C below prediction and the model's sensitivity is $-1.5$ °C per unit of fouling resistance, implying $R_f\approx2$ units. With 0.5 °C of sensor noise and about 1 °C of model error the discrepancy carries $\sqrt{0.5^2+1^2}=1.1$ °C, so $R_f=2.0\pm0.7$. Tracking that weekly gives a trend, and extrapolating to the threshold where cleaning pays turns a physics model into a maintenance date. Model error dominates sensor noise here, which is typical and is why adding sensors often does not help.</p></div>
<div class="ex"><b>Example 2: a decision from a distribution</b>
<p>Remaining useful life is roughly normal with mean 100 days and standard deviation 30. Planned replacement costs 1 unit, unplanned failure 10. Waiting 60 days gives $P(T&lt;60)=\Phi(-1.33)=9\%$ and an expected cost of $0.09\times10+0.91\times1=1.81$; waiting 30 days gives $\Phi(-2.33)=1\%$ and $1.09$; acting now costs 1.0 but forfeits 100 days of life. The optimum trades those against the value of the remaining life, and the whole calculation needs the standard deviation: halve it to 15 days and waiting 60 days becomes almost free.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Calling a dashboard a digital twin.</b> Without calibration to the individual asset and a predictive model it is a shadow at best.</li>
<li><b>Calibrating more parameters than the sensors can identify.</b> The fit improves and the predictions get worse.</li>
<li><b>Reporting a single number for remaining useful life.</b> The decision needs the distribution and the asymmetric costs.</li>
<li><b>Ignoring model structural error.</b> Attributing all residuals to sensor noise makes the posterior far too confident.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What exactly distinguishes a digital twin from a digital shadow?</li>
<li>Why is parameter estimation, not just state estimation, what turns a model into a twin?</li>
<li>Why does a Kalman update always end below both input variances?</li>
<li>Why can a point prediction of remaining useful life not support a decision?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A filter has prediction variance 16 and measurement variance 4. Find the gain, the posterior variance, and the update if the prediction was 100 and the measurement 115.</p><details><summary>Show solution</summary><p>$K=16/20=0.8$; posterior variance $0.2\times16=3.2$; estimate $100+0.8\times15=112$. The filter trusts the sensor four times as much as the model and ends more confident than either.</p></details></div>
<div class="prob"><p>Same filter, but the measurement variance is now 100. What changes, and what does that mean operationally?</p><details><summary>Show solution</summary><p>$K=16/116=0.138$, so the estimate moves only to 102.1 and the variance to 13.8: the sensor is largely ignored. That is correct behaviour but a warning, because if the measurement keeps disagreeing while being formally untrusted, the model may be wrong rather than the sensor. Monitor the residuals for bias instead of treating them as noise.</p></details></div>
<div class="prob"><p>A high-fidelity model with 2 million degrees of freedom runs in 4 hours; a 30-mode reduction runs in 0.5 s. How many evaluations become feasible per day, and what must you check?</p><details><summary>Show solution</summary><p>Six become about 170,000, which makes Monte Carlo uncertainty quantification and optimisation possible. Check that the retained modes capture enough of the snapshot energy, that the snapshots spanned the regime to be queried, and that errors against the full model on held-out cases are small; then monitor a reconstruction residual online to catch the state leaving the trained subspace.</p></details></div>
<div class="prob"><p>A pump twin has 12 unknown parameters and the plant has 4 sensors. How would you proceed?</p><details><summary>Show solution</summary><p>Run a sensitivity and identifiability analysis first: fix parameters whose effect is negligible, and lump those acting on the outputs in nearly the same way, since only their combination is identifiable. Calibrate the reduced set. If an important parameter stays unidentifiable, add instrumentation, design a test that excites it, or carry it as an explicit uncertainty.</p></details></div>
<div class="prob"><p>A twin predicts a bearing will last 200 ± 15 days; it fails on day 150. Is the twin wrong?</p><details><summary>Show solution</summary><p>Almost certainly, and diagnosably: 150 is more than three standard deviations below the mean, so either the uncertainty was badly underestimated (likely, if structural error was ignored), or an unmodelled mechanism acted, or the loading differed from assumption. Widen the uncertainty model, add the missing failure mode, and check whether other units show the same residual pattern. A twin occasionally wrong with honest uncertainty is useful; one confidently wrong is dangerous.</p></details></div>
<div class="prob"><p>Why is virtual sensing often the most valuable function of a twin?</p><details><summary>Show solution</summary><p>Because it supplies information no instrument can: stress at an inaccessible weld, temperature inside a winding, concentration gradients in a battery electrode. These are frequently the quantities that drive degradation, so the twin converts cheap accessible measurements into the expensive inaccessible one.</p></details></div>
</div>
''', ['d10-22', 'd9-21', 'd2-28'])
