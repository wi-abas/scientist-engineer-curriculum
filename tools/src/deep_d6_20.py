import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-20', 'Advanced', r'''
<p>Your group's analysis code started as one tidy script. Two years later it is 8,000 lines, and the institute is moving data from local CSV files to cloud storage. A simple change, you think: replace the file reading. But <code>pd.read_csv</code> appears in 140 places, inside statistics functions, plotting functions and even the code that computes quality scores. Each one also assumes a particular folder layout. Changing the storage means touching nearly every file, and you can't test anything without real data files on disk. The code isn't wrong; every function works. The problem is its <b>architecture</b>: the high-level shape of the system, meaning how it is divided into parts, how they communicate, and which parts are allowed to know about which others. Architecture decides whether a codebase stays easy to change as it grows, and <b>design patterns</b> are named, reusable solutions to the recurring problems that come up along the way.</p>

<h2>Core ideas</h2>

<h3>1. Coupling and cohesion</h3>
<p>Two measures explain most of good design. <b>Coupling</b> is how much one module depends on the details of another; <b>cohesion</b> is how closely the things inside one module belong together. The goal is <b>high cohesion, low coupling</b>: each module does one coherent job and knows as little as possible about the others.</p>
<p>Why does this matter so much? Think about the cost of a change. If every module may depend on every other, a change in one can ripple to all of them: with $n$ modules there are up to $n(n-1)$ possible dependencies to check. If each module depends only on a small, stable interface of a few others, a change stays local. In the opening example, the statistics functions were coupled to the file format and folder layout, so a storage change rippled through 140 places. The fix is to make that knowledge live in exactly one module.</p>

<h3>2. Separation of concerns and depending on abstractions</h3>
<p><b>Separation of concerns</b> means keeping different kinds of work in different places: input and output (files, networks, databases), the core logic (the science), and presentation (plots, reports, user interfaces). The core logic should receive data, not go and fetch it.</p>
<p>The key technique is to <b>depend on abstractions</b>: the core talks to an interface describing <em>what</em> it needs ("something that can give me the samples for a study"), not to a concrete implementation ("read this CSV path"). Then concrete implementations plug in at the edges.</p>
''' + C('''
from typing import Protocol
import pandas as pd

class SampleStore(Protocol):                 # the abstraction
    def samples(self, study: str) -> pd.DataFrame: ...

class CsvStore:                              # one implementation
    def __init__(self, root): self.root = root
    def samples(self, study):
        return pd.read_csv(f"{self.root}/{study}/samples.csv")

class S3Store:                               # another
    def samples(self, study): ...

def mean_quality(store: SampleStore, study: str) -> float:   # pure core
    return store.samples(study)["rin"].mean()
''') + r'''
<p>Now moving to the cloud means writing one new class. Testing <code>mean_quality</code> needs no files: pass a tiny fake store that returns a hand-made DataFrame. Passing collaborators in like this, rather than having functions create them, is called <b>dependency injection</b>.</p>

<h3>3. Architectural styles</h3>
<ul><li><b>Layered:</b> presentation, then application logic, then domain (core rules), then infrastructure (databases, files). Each layer may call only the layers below it, so you can replace the UI or the database without rewriting the rules.</li>
<li><b>Hexagonal, or ports and adapters:</b> a pure core surrounded by <em>ports</em> (interfaces like <code>SampleStore</code>) and <em>adapters</em> that implement them for specific technologies. The core depends on nothing outside itself; the dependencies all point inward.</li>
<li><b>Pipeline, or pipes and filters:</b> data flows through a chain of independent stages, each reading inputs and writing outputs. This is the natural shape of scientific workflows, and tools such as Snakemake and Nextflow build it from rules that declare each stage's inputs and outputs.</li>
<li><b>Event-driven:</b> components publish events ("sample registered") to a queue or bus, and others react, without the publisher knowing who listens.</li>
<li><b>Monolith versus microservices:</b> one deployable program versus many small services talking over the network. Microservices let large teams deploy independently, at the price of every call becoming a network call that can fail. For most research groups a well-structured monolith is the right choice.</li></ul>

<h3>4. Design patterns as vocabulary</h3>
<p>A design pattern is a known solution to a recurring problem, with a name, so that "use a strategy here" communicates a whole design in three words.</p>
<table><tr><th>Pattern</th><th>Problem it solves</th><th>Example</th></tr>
<tr><td>Strategy</td><td>swap algorithms at run time</td><td>pluggable optimisers or distance metrics</td></tr>
<tr><td>Factory</td><td>create objects without hard-coding classes</td><td><code>make_model(config)</code></td></tr>
<tr><td>Adapter</td><td>make incompatible interfaces work together</td><td>wrapping a vendor instrument SDK</td></tr>
<tr><td>Observer</td><td>notify subscribers of changes</td><td>training callbacks, UI updates</td></tr>
<tr><td>Decorator</td><td>add behaviour without changing a class</td><td>caching, logging, retries</td></tr>
<tr><td>Builder</td><td>construct complex objects step by step</td><td>query builders</td></tr>
<tr><td>Repository</td><td>hide data storage behind a collection-like interface</td><td><code>SampleRepository.get(id)</code></td></tr>
<tr><td>Dependency injection</td><td>pass collaborators in rather than creating them</td><td>testability</td></tr></table>
<p>Many of these were described for languages like Java where functions can't be passed around. In Python, a Strategy is often just a function argument, and the <code>@</code> decorator syntax is built in. Patterns are vocabulary, not goals: use one when you recognise its problem, not to make code look sophisticated.</p>

<h3>5. Keeping it simple, and writing decisions down</h3>
<p>Two counterweights stop architecture from becoming its own problem. <b>YAGNI</b> ("you aren't gonna need it"): don't build flexibility for futures you only imagine, because each abstraction is code to read and maintain. <b>KISS</b> ("keep it simple"): the simplest design that works wins. A good rule is to abstract the second or third time you need something, when you know what actually varies.</p>
<p>Record important choices in short <b>Architecture Decision Records</b> (ADRs): a page each giving the context, the decision and its consequences, so a newcomer (or you in a year) knows <em>why</em> things are as they are. Diagrams at a few zoom levels (system context, then containers, then components, as in the C4 model) help too.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: strategy plus factory</b><p>Run the same training loop with SGD, Adam or Lion chosen from a config file.</p>
''' + C('''
OPTIMISERS = {"sgd": make_sgd, "adam": make_adam, "lion": make_lion}

def make_optimiser(cfg, params):          # factory
    return OPTIMISERS[cfg["optimiser"]](params, lr=cfg["lr"])

def train(model, data, optimiser):        # works with any strategy
    for batch in data:
        loss = model.loss(batch)
        optimiser.step(loss)
''') + r'''
<p><code>train</code> never mentions a specific optimiser; adding a fourth means one new function and one dictionary entry, with <code>train</code> untouched.</p></div>

<div class="ex"><b>Example 2: an instrument dashboard</b><p>An instrument streams measurements, which must be stored and shown on a live dashboard.</p>
<p>An <b>adapter</b> wraps the vendor's SDK and turns its callbacks into plain measurement records. It publishes them to a <b>message queue</b>. Two independent consumers subscribe (<b>observer</b>/event-driven): a writer that stores records in a time-series database, and the dashboard. Processing logic (unit conversion, outlier flags) is a pure function in the middle. Replacing the instrument means a new adapter; adding an alerting service means one more subscriber; neither touches existing code.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>I/O buried in logic.</b> Functions that read files or call APIs deep inside calculations can't be tested or reused.</p>
<p><b>Over-engineering:</b> interfaces with a single implementation, factories for one class, microservices for a three-person project.</p>
<p><b>Dependencies pointing the wrong way,</b> such as core science code importing the plotting or web layer.</p>
<p><b>God objects:</b> one class or module that knows and does everything, with low cohesion and high coupling at once.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Define coupling and cohesion, and explain why low coupling makes changes cheaper.</li>
<li>How does depending on an abstraction make code easier to test?</li>
<li>In a hexagonal architecture, which direction do dependencies point, and why?</li>
<li>When should you <em>not</em> introduce an abstraction?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Your analysis code reads CSVs from disk inside every function. Why is that a problem, and what pattern helps?</p><details><summary>Show solution</summary><p>Logic is coupled to I/O: hard to test and hard to switch to Parquet or a database. Separate a loading layer (repository/adapter) and pass data into pure analysis functions.</p></details></div>
<div class="prob"><p>Which pattern fits "run the same training loop with SGD, Adam or Lion chosen from a config"?</p><details><summary>Show solution</summary><p>Strategy, with a factory building the chosen optimiser from the config.</p></details></div>
<div class="prob"><p>Sketch an architecture for a lab instrument that streams measurements, stores them, and shows a live dashboard.</p><details><summary>Show solution</summary><p>Instrument adapter, then a message queue, feeding (a) a writer service into a time-series database and (b) a dashboard subscribing to the stream. Pure processing logic in the middle, adapters at the edges.</p></details></div>
<div class="prob"><p>Which pattern: (a) add retry-with-backoff to several API functions without editing them; (b) make a vendor microscope SDK look like your <code>Camera</code> interface; (c) run code at the end of every training epoch?</p><details><summary>Show solution</summary><p>(a) Decorator. (b) Adapter. (c) Observer (callbacks).</p></details></div>
<div class="prob"><p>Write a fake <code>SampleStore</code> for testing <code>mean_quality</code>.</p><details><summary>Show solution</summary><p><code>class FakeStore: def samples(self, study): return pd.DataFrame({"rin": [6.0, 8.0]})</code>; then <code>assert mean_quality(FakeStore(), "x") == 7.0</code>.</p></details></div>
<div class="prob"><p>A colleague creates an abstract <code>DistanceMetric</code> base class, a factory and a registry for a script that only ever uses Euclidean distance. Comment.</p><details><summary>Show solution</summary><p>YAGNI: three extra pieces for one case. A plain function is enough; abstract when a second metric is actually needed.</p></details></div>
<div class="prob"><p>In a layered system, the domain layer imports the web framework to read request parameters. What's wrong and how do you fix it?</p><details><summary>Show solution</summary><p>A lower layer depends on a higher one, so the domain can't be used or tested without the web framework. The web layer should extract parameters and pass plain values into domain functions.</p></details></div>
<div class="prob"><p>What three headings make up a minimal Architecture Decision Record? Write one line under each for "store processed data as Parquet".</p><details><summary>Show solution</summary><p>Context: CSV reads are slow and lose types. Decision: processed tables are written as Parquet. Consequences: 5 to 10 times faster selective reads and smaller files; files are no longer human-readable, so we add a small preview tool.</p></details></div>
</div>
''', ['d6-12'])
