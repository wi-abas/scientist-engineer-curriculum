L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

add('d0-1', 'Foundation', r'''
<p>This is a complete curriculum for becoming a scientist-engineer: someone who can understand the underlying sciences, derive the mathematics, write the software, run experiments and eventually invent things. It covers <b>348 topics across 12 disciplines</b>, from arithmetic to quantum computing, each one a self-contained lesson, arranged into a <b>16-stage study path</b> that tells you what to learn next.</p>

<h2>The study path</h2>
<p>You could study the disciplines one at a time, all of mathematics, then all of physics, and so on. But you'd spend months on advanced maths before seeing why it matters, and meet physics long after the maths it needs has gone cold. The path instead interleaves them: a little maths, then the science that uses it, then the code to compute it. Each stage relies only on the stages before it.</p>
<table>
<tr><th>Stage</th><th>Draws on</th><th>Lessons</th><th>Study time</th></tr>
<tr><td><b>First</b></td><td></td><td></td><td></td></tr>
<tr><td>1 · Foundations of maths and scientific thinking</td><td>I, XI</td><td>11 + preface</td><td>≈ 19 h</td></tr>
<tr><td>2 · Programming and discrete maths</td><td>VI, I, XII</td><td>14</td><td>≈ 25 h</td></tr>
<tr><td><b>Early</b></td><td></td><td></td><td></td></tr>
<tr><td>3 · Calculus and linear algebra</td><td>I</td><td>14</td><td>≈ 25 h</td></tr>
<tr><td>4 · Classical physics</td><td>II</td><td>17</td><td>≈ 30 h</td></tr>
<tr><td>5 · General and organic chemistry</td><td>III</td><td>16</td><td>≈ 28 h</td></tr>
<tr><td><b>Intermediate</b></td><td></td><td></td><td></td></tr>
<tr><td>6 · Probability, statistics and scientific computing</td><td>I, XII, XI, II</td><td>17</td><td>≈ 30 h</td></tr>
<tr><td>7 · Cell and molecular biology</td><td>IV, III</td><td>25</td><td>≈ 44 h</td></tr>
<tr><td>8 · Software engineering</td><td>VI, XII, XI</td><td>25</td><td>≈ 44 h</td></tr>
<tr><td>9 · Machine learning and deep learning</td><td>VII, I, XII</td><td>24</td><td>≈ 42 h</td></tr>
<tr><td><b>Advanced</b></td><td></td><td></td><td></td></tr>
<tr><td>10 · Advanced physics and chemistry</td><td>II, III, I</td><td>28</td><td>≈ 49 h</td></tr>
<tr><td>11 · The human body and medicine</td><td>V, IV, XI, III</td><td>38</td><td>≈ 66 h</td></tr>
<tr><td>12 · Bioinformatics and computational biology</td><td>VIII, IV, XII, XI</td><td>40</td><td>≈ 70 h</td></tr>
<tr><td>13 · Engineering: mechanics, electronics and control</td><td>IX, XII</td><td>33</td><td>≈ 58 h</td></tr>
<tr><td>14 · Frontier AI</td><td>VII, XII, I</td><td>13</td><td>≈ 23 h</td></tr>
<tr><td><b>Long-term</b></td><td></td><td></td><td></td></tr>
<tr><td>15 · Interdisciplinary frontiers</td><td>X</td><td>25</td><td>≈ 44 h</td></tr>
<tr><td>16 · Research practice and your own project</td><td>XI</td><td>8</td><td>≈ 14 h</td></tr>
</table>
<p>Study time assumes about 1¾ hours per lesson: reading it, working the examples and doing the practice problems. That's roughly 610 hours in total, or a year to eighteen months at 10 hours a week. The Roman numerals refer to the 12 disciplines below.</p>

<h2>What's in each lesson</h2>
<ul>
<li><b>Core ideas</b> explained from the ground up, assuming you know only what came before.</li>
<li><b>Worked examples</b> with the reasoning shown, not just the answer.</li>
<li><b>Practice problems</b> with hidden step-by-step solutions. Try them before looking.</li>
<li><b>Interactive figures</b> where seeing something move explains it better than words: the unit circle generating a sine wave, a matrix deforming space, gradient descent descending, genetic drift drifting.</li>
<li><b>"Before this" links</b> to the topics a lesson builds on, so you can always step back when something doesn't land.</li>
<li><b>Code</b> in Python, R or the shell wherever an idea is best understood by running it.</li>
</ul>

<h2>Depth is tiered, not uniform</h2>
<p>Every lesson carries a label:</p>
<ul>
<li><b>Foundation</b>: the basics, explained plainly and quickly.</li>
<li><b>Core</b>: the working knowledge a practitioner uses daily.</li>
<li><b>Advanced</b>: treated at length and built up from prerequisites. Quantum mechanics starts from the experiments that broke classical physics; general relativity starts from the equivalence principle; the singular value decomposition starts from what a matrix does to space. These lessons are longer on purpose.</li>
</ul>

<h2>The 12 disciplines</h2>
<p>Every lesson belongs to one discipline. The sidebar can show them this way too: use the <b>Disciplines</b> switch at its top.</p>
<table>
<tr><th>#</th><th>Discipline</th><th>What it gives you</th></tr>
<tr><td>I</td><td>Mathematics (43)</td><td>The language everything else is written in</td></tr>
<tr><td>II</td><td>Physics (30)</td><td>How the physical world behaves, from mechanics to cosmology</td></tr>
<tr><td>III</td><td>Chemistry (28)</td><td>Matter, reactions and the molecules of life and materials</td></tr>
<tr><td>IV</td><td>Biology (40)</td><td>Cells, genomes, bodies and evolution</td></tr>
<tr><td>V</td><td>Medicine and biomedical science (25)</td><td>Disease, drugs, diagnosis and clinical evidence</td></tr>
<tr><td>VI</td><td>Computer science and software engineering (28)</td><td>How computers work and how to build reliable software</td></tr>
<tr><td>VII</td><td>Artificial intelligence and machine learning (30)</td><td>From linear regression to transformers and agents</td></tr>
<tr><td>VIII</td><td>Bioinformatics and computational biology (29)</td><td>Turning biological data into knowledge</td></tr>
<tr><td>IX</td><td>Engineering and invention (29)</td><td>Designing and building physical things that work</td></tr>
<tr><td>X</td><td>Advanced interdisciplinary sciences (25)</td><td>Where fields meet: neural engineering, quantum computing, climate modelling</td></tr>
<tr><td>XI</td><td>Research and scientific thinking (19)</td><td>How to find out what's true and communicate it</td></tr>
<tr><td>XII</td><td>Practical tools (22)</td><td>The software you'll actually use every day</td></tr>
</table>

<h2>How to use this site</h2>
<ul>
<li><b>Follow the study path.</b> The home page splits all 348 topics into 16 stages, ordered so prerequisites come first and disciplines are mixed the way you'll actually use them: some maths, then the science that uses it, then the code to compute it. Press <b>Start the path</b> (later, <b>Continue the path</b>) to jump to your next unmastered lesson.</li>
<li><b>Two ways to browse the sidebar.</b> It opens on the <b>study path</b> (stage 1, stage 2…), with the Roman numeral next to each lesson telling you its discipline. The <b>Disciplines</b> switch at the top shows the same lessons by subject instead: all of mathematics, all of physics, and so on.</li>
<li><b>Next and Previous follow the sidebar.</b> With the sidebar on <b>Study path</b>, they (and the arrow keys) step through the path in order; switch it to <b>Disciplines</b> and they step through one discipline at a time. Each lesson shows which stage of the path it belongs to.</li>
<li><b>Tick "I've mastered this"</b> only when you can explain the topic without notes <em>and</em> solve problems with it. Your progress is saved in this browser, and the path picks up from it.</li>
<li><b>Search</b> any topic from the sidebar; filter to lessons written, or hide what you've mastered. A filled dot marks a written lesson.</li>
<li><b>Pick a theme</b> under the sidebar switch: <b>Light</b> (black on white, the default) or <b>Dark</b> (white on black).</li>
</ul>

<div class="callout">
<p><b>One honest warning.</b> This is a map, not the territory. Reading a lesson gives you the shape of an idea; it does not give you the fluency that comes from working problems, writing code that fails, and running experiments that don't behave. The lessons are designed to make that work possible, not to replace it.</p>
</div>

<h2>What this is not</h2>
<p>It isn't a textbook replacement for a field you intend to specialise in: when you reach that point, go to the primary literature and the standard texts. It isn't a certification. And it isn't static knowledge: fast-moving areas (AI, genomics, materials) will need updating, and anything that matters for a real decision should be checked against a current source.</p>
''')

add('d0-2', 'Foundation', r'''
<p>The checklist this curriculum is built on sets one standard above all others: <b>tick a topic only when you can explain it and solve problems with it</b>. This page is about how to get there, and how to avoid the comfortable illusion of learning.</p>

<h2>The four levels for every subject</h2>
<table>
<tr><th>Level</th><th>Test</th><th>Example (linear algebra)</th></tr>
<tr><td><b>1. Understand</b></td><td>Explain the concept from memory, to someone else, without notes</td><td>Say what an eigenvector is and why it matters</td></tr>
<tr><td><b>2. Calculate</b></td><td>Solve problems independently, including unfamiliar ones</td><td>Find eigenvalues of a 3×3 matrix by hand</td></tr>
<tr><td><b>3. Implement</b></td><td>Reproduce it in code or in an experiment</td><td>Write power iteration in NumPy and watch it converge</td></tr>
<tr><td><b>4. Create</b></td><td>Use it to build something new</td><td>Build a neural network from scratch; run PCA on your own data</td></tr>
</table>
<p>Most people stop at level 1 and mistake recognition for knowledge. The jump from 1 to 2 is where real learning happens, and the jump from 2 to 3 is where it sticks.</p>

<h2>What actually works</h2>
<ul>
<li><b>Retrieval practice.</b> Close the page and write down what you remember. Recalling something strengthens memory far more than rereading it, which mostly builds familiarity.</li>
<li><b>Spaced repetition.</b> Review at increasing intervals (a day, a week, a month). Forgetting a little and then recovering is the mechanism, not a failure.</li>
<li><b>Interleaving.</b> Mix problem types rather than drilling one kind. It feels worse and works better, because real problems don't come labelled.</li>
<li><b>Work problems before reading solutions.</b> A failed attempt primes you to learn the answer. That's why every solution here is hidden behind a click.</li>
<li><b>Explain it out loud.</b> If you can't explain it simply, you have a gap, and explaining reveals exactly where it is.</li>
<li><b>Implement it.</b> Code is an unforgiving examiner: it fails when your understanding is vague.</li>
<li><b>Desirable difficulty.</b> If studying feels effortless, you're probably not learning. Struggling productively is the point.</li>
</ul>

<h2>The rule that makes it stick: build something</h2>
<p>For every major subject, finish with a project that forces you to use it:</p>
<ul>
<li>Linear algebra → build a neural network from scratch in NumPy.</li>
<li>Genetics → analyse a real RNA-seq dataset from GEO end to end.</li>
<li>Mechanics → simulate a robotic arm and compare it with the analytic solution.</li>
<li>Electromagnetism → design, build and test a circuit, and measure where it deviates from theory.</li>
<li>Statistics → re-analyse a published dataset and see whether you reach the same conclusion.</li>
</ul>
<p>Projects also reveal what you only thought you understood, which is their real value.</p>

<h2>Pacing</h2>
<p>348 topics is a multi-year undertaking at any sane pace. Some suggestions:</p>
<ul>
<li><b>Depth over speed.</b> Two topics properly mastered beat ten skimmed.</li>
<li><b>Follow the path, not curiosity alone.</b> It's fine to read ahead for motivation (look at quantum mechanics early if it's why you're here), but master topics in order.</li>
<li><b>Advanced topics are long-term specialisations</b>, not prerequisites for everything else. You do not need measure theory to do good machine learning, nor general relativity to be an excellent engineer.</li>
<li><b>Keep a notebook</b> of what you've worked through, with your own derivations and failed attempts. It becomes the most valuable document you own.</li>
<li><b>Expect to revisit.</b> The second pass through a hard topic, months later with more context, is where it often finally clicks.</li>
</ul>

<div class="callout">
<p><b>The target.</b> Not a collection of facts, but the ability to move between disciplines and see how they connect: to recognise that a damped oscillator, an RLC circuit and a drug clearing from the bloodstream are the same differential equation; that natural selection, gradient descent and directed evolution are the same search; that entropy in thermodynamics, information theory and machine learning is one idea. That's where the genuinely interesting inventions come from.</p>
</div>
''', ['d0-1'])
