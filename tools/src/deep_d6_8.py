import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-8', 'Core', r'''
<p>You build a web dashboard for your lab's instruments. When the user clicks "Load", the page fetches 3 seconds' worth of data from a server. In most languages, a program that asks for data simply waits until it arrives. But if the browser waited, the whole page would freeze for 3 seconds: no scrolling, no clicking, the cursor stuck. Yet JavaScript runs your code on a <em>single</em> thread, one statement at a time. How can one thread wait for the network and keep the page responsive at the same time? The answer, the <b>event loop</b>, shapes everything about how JavaScript is written. JavaScript is the language every web browser runs, and TypeScript is JavaScript with type checking added; you need them to build interactive tools, dashboards, instrument interfaces and front ends for your models.</p>

<h2>Core ideas</h2>

<h3>1. The basics, compared with Python</h3>
<p>JavaScript looks like a cousin of C with Python-like dynamic types. Variables are declared with <code>const</code> (the name can't be reassigned) or <code>let</code> (it can); prefer <code>const</code>, and avoid the old <code>var</code>, whose scoping rules are confusing. Objects are written like Python dicts, functions can be written as compact <b>arrow functions</b> (<code>x =&gt; x * 2</code>), and arrays have <code>map</code>, <code>filter</code> and <code>reduce</code> methods.</p>
''' + C('''
const genes = ["TP53", "MYC"];               // const: binding can't be reassigned
let count = 0;                               // let: block-scoped variable
const sample = { id: "S1", reads: 1.2e6 };   // object literal
const doubled = [1, 2, 3].map(x => x * 2);   // [2, 4, 6]
const big = runs.filter(r => r.reads > 1e6).map(r => r.id);
console.log(`Sample ${sample.id} has ${sample.reads} reads`);
''') + r'''
<p>Two traps catch Python programmers. First, <code>==</code> converts types before comparing, with surprising results: <code>"0" == 0</code> is true, and so is <code>"" == 0</code>. Always use <code>===</code>, which is true only when the type and value both match. Second, JavaScript has only one number type, the 64-bit floating-point double, so <code>0.1 + 0.2</code> gives <code>0.30000000000000004</code>, exactly as in Python, and integers above $2^{53}\approx9\times10^{15}$ lose precision (use <code>BigInt</code> for those).</p>

<h3>2. The event loop: one thread that never waits</h3>
<p>Here is how the puzzle is solved. The browser keeps a <b>task queue</b>, a line of pieces of work waiting to run: "the user clicked", "a timer fired", "the server's response arrived". The <b>event loop</b> repeats one cycle forever: take the next task from the queue, run its JavaScript to completion, update the screen, repeat. Your code never blocks waiting for slow things. Instead, when you start a network request, the browser (which has its own internal threads for networking) does the waiting, and when the response arrives it puts a task in the queue saying "run this code with the result".</p>
<p>Two consequences follow. A slow network request doesn't freeze the page, because no JavaScript is running while it is in flight, so the loop keeps processing clicks and scrolls. But a slow <em>computation</em> does freeze it: a loop that takes 3 seconds of pure arithmetic holds the single thread, and nothing else, not even screen updates, can happen until it finishes. Heavy computation belongs in a <b>Web Worker</b>, a separate background thread.</p>

<h3>3. Promises and async/await</h3>
<p>How does your code say "when the result arrives, do this"? A function like <code>fetch</code> immediately returns a <b>promise</b>: an object standing for a value that isn't available yet. A promise is either pending, fulfilled (with a value) or rejected (with an error). The <code>await</code> keyword, usable inside an <code>async</code> function, pauses that function until the promise settles and then gives you the value, while the event loop carries on with other tasks in the meantime.</p>
''' + C('''
async function loadSamples() {
  const res = await fetch("/api/samples");   // pause here; page stays live
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return await res.json();                   // parsing is async too
}
''') + r'''
<p>The code reads top to bottom like ordinary sequential code, but each <code>await</code> is really a point where the function is set aside and resumed later as a new task. An <code>async</code> function always returns a promise itself, so callers <code>await</code> it in turn. To run several requests at once rather than one after another, start them all and wait for all: <code>await Promise.all(ids.map(id =&gt; fetch(`/api/s/${id}`)))</code>.</p>
<!--fig-->

<h3>4. The DOM: the page as a tree of objects</h3>
<p>The browser represents the page as a tree of objects, the <b>Document Object Model</b> (DOM): the document contains a body, which contains divs, which contain buttons and text. JavaScript can find elements, change them, and register <b>event listeners</b>, functions to call when something happens:</p>
''' + C('''
const btn = document.querySelector("#load");
btn.addEventListener("click", async () => {
  const data = await loadSamples();
  document.querySelector("#count").textContent = `${data.length} samples`;
});
''') + r'''
<p>Changing the DOM by hand gets messy as an interface grows, because you must remember every place that depends on each piece of data. Frameworks such as <b>React</b>, Vue and Svelte invert this: you describe the interface as a function of the current state, and the framework works out which DOM changes are needed when the state changes.</p>

<h3>5. TypeScript: catching mistakes before running</h3>
<p>In plain JavaScript, writing <code>sample.raeds</code> (a typo) gives <code>undefined</code> silently, and the error shows up far away, if at all. <b>TypeScript</b> lets you declare the shape of your data; a compiler checks every use before the code runs, then strips the types and outputs plain JavaScript.</p>
''' + C('''
interface Sample { id: string; reads: number; tissue?: string }   // ? = optional

function totalReads(samples: Sample[]): number {
  return samples.reduce((sum, s) => sum + s.reads, 0);
}
totalReads([{ id: "S1", reads: "12" }]);   // error: string is not number
''') + r'''
<p>The checker also makes editors far more helpful (autocomplete knows every field). The types exist only at compile time: if data from a server doesn't match the declared interface, nothing checks it at run time unless you validate it yourself (a library such as Zod does this).</p>

<h3>6. Outside the browser</h3>
<p><b>Node.js</b> (and Deno, Bun) run JavaScript on servers and the command line, with the same event loop, which suits servers that juggle many network connections. <b>npm</b> hosts the package ecosystem. For data visualisation, D3, Plotly and Observable Plot are excellent.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: sequential versus parallel awaits</b><p>Load 10 samples, each request taking 300 ms.</p>
<p>A <code>for</code> loop with <code>await fetch(...)</code> inside waits for each before starting the next: $10\times0.3=3$ s. <code>await Promise.all(ids.map(id =&gt; fetch(...)))</code> starts all 10 at once and waits for the slowest: about 0.3 s. Both keep the page responsive; only the second is fast.</p></div>

<div class="ex"><b>Example 2: predicting the order</b><p>What does this print?</p>
''' + C('''
console.log("A");
setTimeout(() => console.log("B"), 0);
console.log("C");
''') + r'''
<p>A, C, B. <code>setTimeout</code> with 0 ms doesn't run its function immediately: it places a task in the queue, and the queue is only served after the current code finishes. Even "zero delay" means "after everything currently running".</p></div>

<div class="ex"><b>Example 3: chaining array methods</b><p>Evaluate <code>[1, 2, 3, 4].filter(x =&gt; x % 2).map(x =&gt; x * 10)</code>.</p>
<p><code>x % 2</code> is 1 for odd numbers and 0 for even; <code>filter</code> treats 1 as true and 0 as false, keeping <code>[1, 3]</code>. Then <code>map</code> gives <code>[10, 30]</code>.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Using <code>==</code>.</b> Its type conversions produce surprises; use <code>===</code>.</p>
<p><b>Forgetting <code>await</code>.</b> You get a pending promise object instead of the data.</p>
<p><b>Awaiting in a loop when requests are independent,</b> making them sequential. Use <code>Promise.all</code>.</p>
<p><b>Heavy computation on the main thread,</b> freezing the page. Use a Web Worker or do it on the server.</p>
<p><b>Trusting TypeScript types for data from outside.</b> Validate API responses at run time.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>How does a single-threaded event loop keep a page responsive during a network request?</li>
<li>Why does a long computation freeze the page when a long download doesn't?</li>
<li>What is a promise, and what does <code>await</code> do to the function that uses it?</li>
<li>What does TypeScript check, and when does that checking happen?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>What does <code>[1, 2, 3, 4].filter(x =&gt; x % 2).map(x =&gt; x * 10)</code> return?</p><details><summary>Show solution</summary><p><code>[10, 30]</code>.</p></details></div>
<div class="prob"><p>Why doesn't a slow <code>await fetch(...)</code> freeze the page?</p><details><summary>Show solution</summary><p><code>await</code> pauses only that async function; the event loop keeps handling other events until the response arrives as a new task.</p></details></div>
<div class="prob"><p>Write a TypeScript type for a gene with a symbol, a chromosome and an optional list of aliases.</p><details><summary>Show solution</summary><p><code>type Gene = { symbol: string; chrom: string; aliases?: string[] }</code></p></details></div>
<div class="prob"><p>What is <code>0.1 + 0.2</code> in JavaScript, and why?</p><details><summary>Show solution</summary><p><code>0.30000000000000004</code>. All JS numbers are IEEE 754 doubles, which can't represent 0.1 or 0.2 exactly.</p></details></div>
<div class="prob"><p>Is <code>"" == 0</code> true or false? And <code>"" === 0</code>?</p><details><summary>Show solution</summary><p><code>==</code> converts the empty string to the number 0, so true. <code>===</code> compares types first (string versus number), so false.</p></details></div>
<div class="prob"><p>In what order are the numbers printed? <code>console.log(1); Promise.resolve().then(() =&gt; console.log(2)); setTimeout(() =&gt; console.log(3), 0); console.log(4);</code></p><details><summary>Show solution</summary><p>1, 4, 2, 3. The synchronous code runs first. Promise callbacks go into a high-priority "microtask" queue that is emptied right after the current code finishes, before ordinary tasks such as timers.</p></details></div>
<div class="prob"><p>A page computes statistics over 50 million numbers in a loop when the user clicks, and the page freezes for 4 seconds. Name two fixes.</p><details><summary>Show solution</summary><p>Move the computation to a Web Worker so the main thread stays free, or compute on the server and fetch the result. (Splitting the loop into small chunks scheduled as separate tasks also works.)</p></details></div>
<div class="prob"><p>Rewrite with <code>Promise.all</code>: <code>for (const id of ids) results.push(await getSample(id));</code></p><details><summary>Show solution</summary><p><code>const results = await Promise.all(ids.map(id =&gt; getSample(id)));</code> All requests start together and results keep the order of <code>ids</code>.</p></details></div>
</div>
''', ['d6-6'])
