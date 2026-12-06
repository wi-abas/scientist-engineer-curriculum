import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

def P(*items):
    out = '<h2>Practice</h2><div class="probs">'
    for q, a in items:
        out += f'<div class="prob"><p>{q}</p><details><summary>Show solution</summary><p>{a}</p></details></div>'
    return out + '</div>'

add('d12-1', 'Foundation', r'''
<p>Jupyter notebooks mix code, output, plots and prose in one document. They're the standard environment for exploratory data analysis and for sharing analyses that others can read and rerun.</p>
<h2>Core ideas</h2>
<h3>How notebooks work</h3>
<p>A notebook is a JSON file of cells (code or markdown) executed by a <b>kernel</b> (a running Python process). Output is stored with the notebook. Interfaces: JupyterLab, VS Code, Google Colab (free GPUs), Positron, marimo (reactive alternative).</p>
<h3>Essential workflow</h3>
<ul><li>Run cells with Shift+Enter; restart the kernel and run all before trusting results.</li>
<li>Markdown cells for narrative, headings and equations (LaTeX with <code>$...$</code>).</li>
<li>Magics: <code>%timeit</code> (benchmark), <code>%matplotlib inline</code>, <code>%load_ext autoreload</code> + <code>%autoreload 2</code> (pick up edits to your own modules), <code>!pip install</code> or shell commands with <code>!</code>, <code>%debug</code> after an exception.</li>
<li><code>?object</code> and <code>??object</code> for docs and source; Tab for completion.</li></ul>
<h3>The hidden-state problem</h3>
<p>Cells can be run in any order, so what you see may not be reproducible: a variable may come from a cell you deleted. Discipline: restart and run all regularly; keep cells short and ordered top to bottom; avoid redefining variables across the notebook.</p>
<h3>Notebooks and real projects</h3>
<p>Use notebooks for exploration and reporting; move stable code into <code>.py</code> modules with tests and import them. Version control is awkward because outputs create huge diffs: use <code>nbstripout</code> or Jupytext (pairs a notebook with a plain-text script). For reproducible reports, Quarto renders notebooks to HTML or PDF. Parameterise and batch-run with Papermill.</p>
''' + C('''
%load_ext autoreload
%autoreload 2
from src.analysis import load_counts, normalise   # your own tested module
import matplotlib.pyplot as plt

counts = load_counts("data/raw/counts.tsv")
tpm = normalise(counts)
fig, ax = plt.subplots(figsize=(4, 3))
ax.hist(tpm.values.flatten(), bins=50); ax.set_xlabel("log TPM")
''') + P(('Why "Restart kernel and run all" before sharing a notebook?', 'It proves the notebook runs top to bottom in a clean state; otherwise results may depend on deleted or out-of-order cells.'),
('Your notebook diffs are unreadable in Git. Two fixes?', 'Strip outputs (nbstripout) before committing, or pair with Jupytext and version the .py file.'),
('When should code leave the notebook?', 'Once it is reused, needs tests, or is part of a pipeline: move it to a module and import it.')), ['d6-7'])

add('d12-2', 'Foundation', r'''
<p>NumPy provides the array, the foundation of scientific Python; SciPy adds the algorithms: integration, optimisation, linear algebra, statistics, signal processing. Nearly every scientific library is built on them.</p>
<h2>Core ideas</h2>
<h3>The array</h3>
<p>A contiguous block of same-typed numbers with a shape. Operations are <b>vectorised</b>: implemented in compiled code over whole arrays, typically 10–100× faster than Python loops.</p>
''' + C('''
import numpy as np
a = np.array([[1., 2, 3], [4, 5, 6]])        # shape (2, 3)
a.shape, a.dtype, a.ndim
a.mean(axis=0)            # column means -> shape (3,)
a[:, 1]                   # second column (a view, not a copy)
a[a > 3]                  # boolean mask -> 1D array of matching values
np.where(a > 3, a, 0)     # element-wise conditional
''') + r'''
<h3>Broadcasting</h3>
<p>Arrays of different shapes are combined by stretching dimensions of size 1. Compare shapes from the right: they must be equal or one of them 1. So <code>(100, 3) - (3,)</code> subtracts a per-column mean; <code>(100, 1) * (1, 50)</code> gives a (100, 50) outer product. This eliminates most loops.</p>
<h3>Views, copies and memory</h3>
<p>Slicing returns a <b>view</b> sharing memory (changing it changes the original); fancy indexing returns a copy. <code>reshape</code>, <code>ravel</code>, <code>transpose</code> are usually views. Know your dtypes (float64 vs float32 halves memory), and use in-place operations (<code>a += 1</code>) to avoid temporaries on large arrays.</p>
<h3>SciPy highlights</h3>
<table><tr><th>Module</th><th>Use</th></tr>
<tr><td><code>scipy.optimize</code></td><td>curve fitting (<code>curve_fit</code>), minimisation, root finding</td></tr>
<tr><td><code>scipy.integrate</code></td><td><code>quad</code> for integrals, <code>solve_ivp</code> for ODEs</td></tr>
<tr><td><code>scipy.stats</code></td><td>distributions, statistical tests, bootstrapping</td></tr>
<tr><td><code>scipy.signal</code></td><td>filtering, spectra, peak finding</td></tr>
<tr><td><code>scipy.linalg</code>, <code>scipy.sparse</code></td><td>decompositions; sparse matrices for huge, mostly-zero data</td></tr>
<tr><td><code>scipy.spatial</code></td><td>distances, KD-trees, convex hulls</td></tr></table>
''' + C('''
from scipy.optimize import curve_fit
from scipy.integrate import solve_ivp

def michaelis(S, vmax, km): return vmax * S / (km + S)
popt, pcov = curve_fit(michaelis, S_data, v_data, p0=[1.0, 1.0])
perr = np.sqrt(np.diag(pcov))          # parameter standard errors

sol = solve_ivp(lambda t, y: -0.5 * y, [0, 10], [1.0], dense_output=True)
''') + P(('Shapes (5, 1) and (1, 4) are multiplied. Result shape?', '(5, 4) by broadcasting.'),
('Why might changing <code>b = a[:3]</code> also change <code>a</code>?', 'Basic slicing returns a view sharing the same memory; use <code>a[:3].copy()</code> for an independent array.'),
('Replace this loop: <code>out = [x**2 for x in arr if x > 0]</code>.', '<code>out = arr[arr > 0] ** 2</code>.')), ['d6-7', 'd1-18'])

add('d12-3', 'Foundation', r'''
<p>pandas is the standard tool for tabular data in Python: loading, cleaning, joining, grouping and summarising. Polars is a newer, much faster alternative with a cleaner API, increasingly used for large data.</p>
<h2>Core ideas</h2>
<h3>DataFrames</h3>
<p>A DataFrame is a table of columns (Series), each with a dtype and a shared index. Read with <code>pd.read_csv</code>, <code>read_parquet</code>, <code>read_excel</code>, <code>read_sql</code>. Always inspect: <code>df.head()</code>, <code>df.info()</code>, <code>df.describe()</code>, <code>df.isna().sum()</code>, <code>df["col"].value_counts()</code>.</p>
''' + C('''
import pandas as pd
df = pd.read_csv("samples.csv", parse_dates=["collected"])
df = df.loc[df.quality > 7, ["sample", "tissue", "tpm", "collected"]]   # label-based
summary = (df
    .assign(log_tpm=lambda d: np.log1p(d.tpm))
    .groupby("tissue", as_index=False)
    .agg(n=("sample", "size"), mean_log=("log_tpm", "mean"), sd=("log_tpm", "std"))
    .sort_values("mean_log", ascending=False))
merged = df.merge(meta, on="sample", how="left", validate="many_to_one")
''') + r'''
<h3>The core verbs</h3>
<p>Select (<code>loc</code> by label, <code>iloc</code> by position), filter (boolean masks), create columns (<code>assign</code>), <b>group-by → aggregate</b> (split-apply-combine), join (<code>merge</code>: always check row counts and use <code>validate=</code>), reshape (<code>pivot</code>, <code>melt</code> between wide and long), sort, window functions (<code>rolling</code>, <code>shift</code>, <code>rank</code>), and time series resampling.</p>
<h3>Practical advice</h3>
<ul><li>Chain operations rather than reassigning repeatedly; avoid chained indexing (<code>df[cond]["col"] = x</code>), which triggers SettingWithCopyWarning.</li>
<li>Use categorical dtype for repeated strings (big memory savings) and nullable integer types for missing integers.</li>
<li>Prefer Parquet over CSV for storage: typed, compressed and far faster.</li>
<li>Vectorise: <code>apply</code> with a Python function is a loop in disguise.</li></ul>
<h3>Polars</h3>
<p>A Rust-based DataFrame library: multi-threaded, memory-efficient, with a lazy API that optimises whole query plans and streams data larger than RAM. Expressions are explicit and composable, which also makes code easier to reason about.</p>
''' + C('''
import polars as pl
out = (pl.scan_parquet("counts/*.parquet")          # lazy: nothing read yet
         .filter(pl.col("quality") > 7)
         .group_by("tissue")
         .agg(pl.col("tpm").log1p().mean().alias("mean_log"), pl.len().alias("n"))
         .sort("mean_log", descending=True)
         .collect())                                 # executes the optimised plan
''') + P(('After a merge the row count grew. What should you check?', 'Duplicate keys in the right table (a one-to-many join); use <code>validate="many_to_one"</code> to catch it.'),
('Convert a wide table (one column per timepoint) to long format.', '<code>df.melt(id_vars="sample", var_name="timepoint", value_name="value")</code>.'),
('Why is Parquet usually better than CSV for intermediate data?', 'It stores types, compresses well, and reads selected columns quickly, so it is far faster and avoids parsing errors.')), ['d12-2'])

add('d12-4', 'Foundation', r'''
<p>Matplotlib is the foundation of plotting in Python: everything from a quick look at data to publication-quality figures. Seaborn builds statistical plots on top of it with far less code.</p>
<h2>Core ideas</h2>
<h3>Figure and axes</h3>
<p>Use the object-oriented interface: a <b>Figure</b> holds one or more <b>Axes</b> (the plot area with its own x and y axis). Avoid the stateful <code>plt.plot</code> style in anything but a quick check.</p>
''' + C('''
import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 2, figsize=(7, 3), constrained_layout=True, sharey=True)
axes[0].scatter(x, y, s=12, alpha=0.6, edgecolor="none")
axes[0].set(xlabel="dose (µM)", ylabel="viability (%)", title="Raw data")
axes[1].plot(xfit, yfit, lw=2, label="fit")
axes[1].fill_between(xfit, lo, hi, alpha=0.2, label="95% CI")
axes[1].legend(frameon=False)
for ax in axes: ax.spines[["top", "right"]].set_visible(False)
fig.savefig("figure1.pdf", dpi=300, bbox_inches="tight")   # vector for papers
''') + r'''
<h3>Useful plot types</h3>
<p><code>plot</code> (lines), <code>scatter</code>, <code>bar</code>, <code>hist</code>, <code>errorbar</code>, <code>fill_between</code> (uncertainty bands), <code>imshow</code> and <code>pcolormesh</code> (images, heatmaps), <code>contour</code>, <code>boxplot</code>, <code>violinplot</code>, twin axes, insets, and 3D via <code>mpl_toolkits</code>.</p>
<h3>Control and style</h3>
<p>Set limits, ticks and scales (<code>ax.set_xscale("log")</code>), annotate (<code>ax.annotate</code>), use colormaps deliberately (<code>viridis</code> for sequential, <code>coolwarm</code> for diverging), and apply a consistent style with <code>plt.style.use</code> or an <code>rcParams</code> dictionary (fonts, sizes, line widths) so all your figures match. Save as PDF or SVG for papers (vector, scalable), PNG at 300+ dpi for slides.</p>
<h3>Seaborn</h3>
<p>Statistical plots from tidy DataFrames in one line, with automatic aggregation and uncertainty.</p>
''' + C('''
import seaborn as sns
sns.set_theme(style="ticks", context="paper")
g = sns.catplot(data=df, x="tissue", y="log_tpm", hue="treatment",
                kind="box", height=3, aspect=1.4)
sns.stripplot(data=df, x="tissue", y="log_tpm", hue="treatment",
              dodge=True, size=3, alpha=0.6, ax=g.ax)     # show the points
sns.relplot(data=df, x="dose", y="response", col="cell_line", kind="line", errorbar="ci")
''') + r'''
<p>Also worth knowing: plotnine (ggplot2 grammar in Python), Plotly and Bokeh (interactive), Altair (declarative), and specialised libraries (scanpy for single-cell, nilearn for brain images).</p>
''' + P(('Which file format for a journal figure, and why?', 'PDF or SVG: vector graphics stay sharp at any size and keep text selectable.'),
('How do you show both the distribution and individual data points for groups?', 'Overlay a stripplot or swarmplot on a box or violin plot (as above).'),
('Your figures look different between scripts. Fix?', 'Define one style (rcParams or a .mplstyle file) and apply it in every script.')), ['d12-3', 'd11-14'])

add('d12-5', 'Core', r'''
<p>SymPy does mathematics symbolically: exact algebra, calculus and equation solving with variables rather than numbers. It's a computer algebra system inside Python, useful for deriving formulas, checking hand derivations and generating code.</p>
<h2>Core ideas</h2>
<h3>Symbols and expressions</h3>
''' + C('''
import sympy as sp
x, t, k, m = sp.symbols("x t k m", positive=True)
expr = sp.sin(x)**2 + sp.cos(x)**2
sp.simplify(expr)                     # 1
sp.expand((x + 2)**3)                 # x**3 + 6*x**2 + 12*x + 8
sp.factor(x**3 - 3*x**2 + 3*x - 1)    # (x - 1)**3
''') + r'''
<h3>Calculus</h3>
''' + C('''
sp.diff(sp.exp(-k*t)*sp.sin(t), t)            # derivative
sp.integrate(x*sp.exp(-x), (x, 0, sp.oo))     # 1  (exact)
sp.limit(sp.sin(x)/x, x, 0)                   # 1
sp.series(sp.exp(x), x, 0, 5)                 # Taylor expansion
''') + r'''
<h3>Equations and systems</h3>
''' + C('''
sp.solve(sp.Eq(x**2 - 5*x + 6, 0), x)         # [2, 3]
y = sp.Function("y")
sol = sp.dsolve(sp.Eq(m*y(t).diff(t, 2) + k*y(t), 0), y(t))   # harmonic oscillator
A = sp.Matrix([[2, 1], [1, 2]])
A.eigenvals(), A.inv(), A.det()
''') + r'''
<h3>From symbols to numbers</h3>
<p><code>lambdify</code> turns a symbolic expression into a fast NumPy function, so you can derive a formula exactly and then evaluate it on arrays. <code>sp.latex(expr)</code> gives LaTeX for your paper, and code printers emit C or Fortran. Use <code>sp.Rational(1,3)</code> rather than <code>1/3</code> to stay exact, and <code>.evalf(50)</code> for arbitrary-precision numerics.</p>
''' + C('''
f = sp.lambdify((x, k), sp.exp(-k*x)*sp.sin(x), "numpy")
import numpy as np; f(np.linspace(0, 10, 100), 0.3)
''') + r'''
<h3>When to use it</h3>
<p>Deriving and checking analytic results (Jacobians, gradients, error propagation formulas, series expansions), simplifying messy algebra, verifying textbook derivations, generating code for simulations, and unit handling (<code>sympy.physics.units</code>). For heavy symbolic work, Mathematica and Maple remain more powerful, but SymPy is free and integrates with the Python stack.</p>
''' + P(('How would you derive the uncertainty propagation formula for $f=xy/z$ symbolically?', 'Differentiate symbolically: <code>[sp.diff(x*y/z, v) for v in (x, y, z)]</code>, then combine in quadrature with each variable\'s uncertainty.'),
('Why does <code>sp.sqrt(8)</code> return <code>2*sqrt(2)</code> rather than 2.828?', 'SymPy works exactly; use <code>.evalf()</code> for a numeric value.'),
('You derived a long expression and need it in a simulation loop. What next?', 'Use <code>lambdify</code> to compile it into a NumPy function.')), ['d12-2', 'd1-11'])
