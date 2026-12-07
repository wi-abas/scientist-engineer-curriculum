L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d11-14', 'Core', r'''
<p>In 1854, cholera was killing hundreds of people in London's Soho district. The physician John Snow marked each death as a small bar on a street map. The bars piled up around one water pump on Broad Street, and the pattern made his case that cholera spread through water more convincingly than any table could. A good figure lets the reader's eye do the analysis. A bad one hides the pattern, and a dishonest one invents a pattern that is not there. Scientific visualisation is the craft of choosing the picture that shows the truth in your data most clearly, and the reasons behind its rules come from how human vision works.</p>

<h2>Core ideas</h2>

<h3>1. Start from the question, not the chart type</h3>
<p>Every figure should answer a specific question, and the question decides the form. The figure below maps common questions to chart types.</p>
<ul>
<li><b>How are values distributed?</b> Histogram, density curve, or box plot, ideally with the individual points shown.</li>
<li><b>How do groups compare?</b> Dot plot or strip plot with means and intervals; bars only for counts or totals that start at zero.</li>
<li><b>How does one variable relate to another?</b> Scatter plot, with a fitted line and its uncertainty band if a model is claimed.</li>
<li><b>How does something change over time?</b> Line plot.</li>
<li><b>What are the parts of a whole?</b> Stacked bars; pie charts only for two or three slices.</li>
<li><b>Many variables or conditions?</b> Small multiples: a grid of the same small plot, one per condition, with shared axes.</li>
</ul>

<h3>2. Why some encodings work better: how we see</h3>
<p>A chart turns numbers into visual properties: position, length, angle, area, colour. Experiments on perception (Cleveland and McGill, 1984) measured how accurately people read each one. The ranking is roughly: <b>position along a common scale</b> is judged most accurately, then length, then angle and slope, then area, then colour shade.</p>
<p>The reason is in how vision works. Comparing two positions against the same axis is a direct, nearly one-dimensional judgement. Area grows with the square of size, and we systematically underestimate the difference: a circle with twice the area looks only about 1.6 times bigger. Angles in a pie chart are judged poorly, especially when the slices are not side by side. So a dot plot conveys the same numbers as a pie chart or bubble chart much more accurately. Encode the comparison that matters most with position.</p>
<p>Small multiples work for the same reason: with a shared scale, the eye compares the same position across panels, instead of disentangling many coloured lines in one crowded panel.</p>

<h3>3. Colour: three jobs, three kinds of palette</h3>
<p>Colour does one of three jobs, and each needs a different palette. For ordered magnitudes (temperature, expression level), use a <b>sequential</b> palette that changes steadily from light to dark. For signed data with a meaningful midpoint (change from baseline, correlation), use a <b>diverging</b> palette with a neutral colour at zero. For unordered categories, use a <b>qualitative</b> palette of distinct hues, and no more than about eight.</p>
<p>Avoid the "rainbow" (jet) colour map for continuous data. Its colours are not perceptually even: the eye sees sharp boundaries at yellow and cyan where the data change smoothly, and flat regions where they change a lot. It also becomes meaningless in greyscale. Palettes such as <b>viridis</b> were designed so that equal steps in data look like equal steps in colour. Around 8% of men have some colour-vision deficiency, most often red–green, so check figures with a simulator and back colour up with a second cue such as shape, line style or a direct label.</p>

<h3>4. Honesty: show the data and its uncertainty</h3>
<p>The most common misleading figure in biology is the "dynamite plot": a bar showing a mean with a thin error bar on top. It hides the number of data points, the spread and the shape. Very different datasets give identical bars: a tight cluster, two separate subgroups, or one outlier among identical values. With small samples, plot every point and overlay the mean and its interval.</p>
<p>Other rules follow from the same principle. A bar's length encodes its value, so bar axes must start at zero; truncating them exaggerates differences. Line plots may zoom in, but make the axis range obvious. Always state what error bars show (SD, SE, or a 95% confidence interval: they differ by large factors). Use a logarithmic axis when values span orders of magnitude or when ratios matter more than differences, and label it clearly. For images (microscopy, gels), state how the "representative" example was chosen and show the quantification across all replicates.</p>

<h3>5. Craft: reproducible figures</h3>
<p>Make figures with code (matplotlib, seaborn or plotnine in Python; ggplot2 in R; Vega-Lite or D3 for interactive web figures). A scripted figure can be regenerated when the data change and checked by others. Export vector formats (PDF or SVG) so text stays sharp, keep labels large enough to read at final print size, label axes with quantities and units, and label lines directly instead of using a distant legend where you can. If you touch up a figure by hand in Inkscape or Illustrator, make that the last step and never alter data marks.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: rescuing a bar chart</b><p>A figure shows two bars, control mean 10 and treatment mean 14, with SE bars, $n=5$ per group. What is hidden, and what would you draw instead?</p>
<p>The individual values. The treatment group might be four values near 10 and one at 30, which would change the interpretation completely. Draw a strip plot of all ten points, with each group's mean and 95% confidence interval beside it. With $n=5$, every point fits easily.</p></div>

<div class="ex"><b>Example 2: choosing a scale</b><p>Bacterial counts in 6 samples range from 200 to 3,000,000. On a linear axis, five samples look like zero. What should you do?</p>
<p>Use a logarithmic axis (labelled, with ticks at 10², 10³, ... 10⁷). Growth and dilution are multiplicative, so equal distances on a log scale mean equal fold-changes, which is the meaningful comparison here.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Bars for continuous measurements with small $n$.</b> Show the points.</p>
<p><b>Rainbow colour maps</b> for continuous data.</p>
<p><b>Truncated bar axes</b>, or unexplained error bars.</p>
<p><b>Encoding the key comparison with area or angle</b> instead of position.</p>
<p><b>Colour as the only cue</b>, which fails for colour-blind readers and in print.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why is position read more accurately than area or angle?</li>
<li>When would you choose a sequential, a diverging and a qualitative palette?</li>
<li>What does a mean-and-error-bar plot hide?</li>
<li>Why must bars start at zero but line plots need not?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A bar chart of means shows a clear difference; the data in one group are bimodal. What is lost?</p><details><summary>Show solution</summary><p>The distribution: two subpopulations are hidden by a single mean. Plot the points, or a violin or density plot.</p></details></div>
<div class="prob"><p>Why avoid rainbow colour maps for continuous data?</p><details><summary>Show solution</summary><p>They are not perceptually uniform: equal data steps look unequal, and false boundaries appear where none exist. They also fail in greyscale and for many colour-blind readers.</p></details></div>
<div class="prob"><p>When is a log axis appropriate?</p><details><summary>Show solution</summary><p>When values span orders of magnitude, or when relative (multiplicative) change is what matters: gene expression, concentrations, growth.</p></details></div>
<div class="prob"><p>You need to show a correlation matrix of 20 genes, with values from −1 to 1. Which palette?</p><details><summary>Show solution</summary><p>Diverging, with a neutral colour at 0 and symmetric limits at ±1, so that positive and negative correlations of equal strength look equally strong.</p></details></div>
<div class="prob"><p>A bubble's area doubles. Roughly how much bigger does it look, and what does this imply?</p><details><summary>Show solution</summary><p>About 1.6 times. People underestimate area differences, so bubble sizes understate differences; use position where accuracy matters.</p></details></div>
<div class="prob"><p>Eight time series overlap in one panel and are hard to follow. Suggest an alternative.</p><details><summary>Show solution</summary><p>Small multiples: eight small panels with shared axes, perhaps each with the others in light grey for context.</p></details></div>
<div class="prob"><p>A bar chart's y-axis runs from 95 to 100, showing values 96 and 99. What impression does it give, and how should it be fixed?</p><details><summary>Show solution</summary><p>One bar looks four times taller than the other, though the values differ by about 3%. Start the axis at zero, or use dots on a zoomed axis, which do not encode value by length.</p></details></div>
<div class="prob"><p>Why are scripted figures preferred to figures edited by hand?</p><details><summary>Show solution</summary><p>They are reproducible: they can be regenerated exactly when data change, checked by others, and they cannot silently alter data marks.</p></details></div>
</div>
''', ['d8-29'])
