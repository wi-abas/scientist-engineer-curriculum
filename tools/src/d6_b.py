import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-15', 'Core', r'''
<p>Databases store data so it can be queried, updated and shared reliably by many users. SQL is the 50-year-old language for asking questions of relational data, and it's still one of the most valuable skills in data work.</p>
<h2>Core ideas</h2>
<h3>The relational model</h3>
<p>Data lives in <b>tables</b> (relations) of rows and columns. Each row has a <b>primary key</b> that uniquely identifies it; <b>foreign keys</b> reference rows in other tables. Instead of repeating a patient's details on every lab result, a <code>results</code> table stores <code>patient_id</code> pointing to the <code>patients</code> table.</p>
<h3>SQL essentials</h3>
''' + C('''
SELECT tissue, COUNT(*) AS n, AVG(rin) AS mean_rin
FROM samples
WHERE rin >= 7
GROUP BY tissue
HAVING COUNT(*) > 10
ORDER BY n DESC
LIMIT 5;
''') + r'''
<p>Logical order of evaluation: <code>FROM</code> → <code>WHERE</code> (filter rows) → <code>GROUP BY</code> → <code>HAVING</code> (filter groups) → <code>SELECT</code> → <code>ORDER BY</code> → <code>LIMIT</code>.</p>
<h3>Joins</h3>
''' + C('''
SELECT p.id, p.age, r.test, r.value
FROM patients p
JOIN results r ON r.patient_id = p.id      -- INNER: only matching rows
LEFT JOIN visits v ON v.patient_id = p.id; -- LEFT: keep all patients
''') + r'''
<p>Inner join keeps matches only; left join keeps every row from the left table, filling NULL where there's no match. Watch out for row multiplication when joining one-to-many relationships.</p>
<h3>Modifying data and transactions</h3>
<p><code>INSERT</code>, <code>UPDATE</code>, <code>DELETE</code>, and <code>CREATE TABLE</code> with constraints (<code>NOT NULL</code>, <code>UNIQUE</code>, <code>CHECK</code>, foreign keys). A <b>transaction</b> groups changes so they succeed or fail together, with the <b>ACID</b> guarantees: Atomicity, Consistency, Isolation, Durability. Transferring money: debit and credit must both happen or neither.</p>
<h3>Indexes</h3>
<p>An index (usually a B-tree) on a column turns a full-table scan $O(n)$ into $O(\log n)$ lookups. Index the columns you filter and join on. <code>EXPLAIN</code> shows the query plan. Indexes cost space and slow writes slightly.</p>
<h3>Window functions</h3>
''' + C('''
SELECT gene, sample, tpm,
       RANK() OVER (PARTITION BY sample ORDER BY tpm DESC) AS rank_in_sample
FROM expression;
''') + r'''
<p>Rankings, running totals and moving averages without collapsing rows.</p>
<h3>Which database</h3>
<p><b>SQLite:</b> a single file, zero setup, ideal for local projects. <b>PostgreSQL:</b> the go-to server database, with extensions for geospatial (PostGIS), vectors (pgvector), time series. <b>DuckDB:</b> in-process analytics on Parquet/CSV files, extremely fast for data science. Always use parameterised queries from code, never string formatting (SQL injection).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Count samples per patient, including patients with zero samples.</p><details><summary>Show solution</summary><p><code>SELECT p.id, COUNT(s.id) FROM patients p LEFT JOIN samples s ON s.patient_id = p.id GROUP BY p.id;</code> (<code>COUNT(s.id)</code> ignores NULLs, so unmatched patients get 0.)</p></details></div>
<div class="prob"><p>What's the difference between <code>WHERE</code> and <code>HAVING</code>?</p><details><summary>Show solution</summary><p><code>WHERE</code> filters rows before grouping; <code>HAVING</code> filters groups after aggregation.</p></details></div>
<div class="prob"><p>Find the top-expressed gene in each sample.</p><details><summary>Show solution</summary><p>Rank with a window function in a subquery, then <code>WHERE rank_in_sample = 1</code>.</p></details></div>
<div class="prob"><p>Why is <code>f"SELECT * FROM users WHERE name = '{name}'"</code> dangerous?</p><details><summary>Show solution</summary><p>A name like <code>' OR '1'='1</code> changes the query. Use placeholders: <code>cur.execute("... WHERE name = %s", (name,))</code>.</p></details></div>
</div>
''', ['d6-10'])

add('d6-16', 'Core', r'''
<p>Before writing code, decide what your data looks like, how it relates, and where it lives. Good data models make analysis easy and errors hard; bad ones haunt projects for years.</p>
<h2>Core ideas</h2>
<h3>Conceptual modelling</h3>
<p>Identify <b>entities</b> (Patient, Sample, Assay), their <b>attributes</b>, and <b>relationships</b> with cardinalities: one patient has many samples (1:N); samples and assays are many-to-many (N:M, needing a link table). Draw an entity–relationship diagram first.</p>
<h3>Normalisation</h3>
<p>Store each fact once. Normal forms formalise this: no repeating groups (1NF), every non-key column depends on the whole key (2NF) and only on the key (3NF). It prevents update anomalies (changing an address in one row but not another). For analytics, data is often deliberately <b>denormalised</b> into wide tables or star schemas (a fact table plus dimension tables) for faster reads.</p>
<h3>Tidy data</h3>
<p>For analysis: each variable a column, each observation a row, each type of observational unit a table. A gene expression matrix (genes × samples) is compact; the "long" form (gene, sample, value) is tidy and works directly with groupby and plotting libraries. Know how to pivot between them.</p>
<h3>Storage formats</h3>
<table><tr><th>Format</th><th>Use</th></tr>
<tr><td>CSV/TSV</td><td>simple, human-readable; no types, slow, ambiguous</td></tr>
<tr><td>JSON</td><td>nested records, APIs</td></tr>
<tr><td>Parquet</td><td>columnar, compressed, typed; the default for tabular analytics</td></tr>
<tr><td>HDF5 / Zarr</td><td>large n-dimensional arrays, chunked; Zarr is cloud-friendly</td></tr>
<tr><td>AnnData (.h5ad)</td><td>single-cell matrices with annotations</td></tr>
<tr><td>Domain formats</td><td>FASTQ, BAM, VCF, DICOM, NetCDF</td></tr></table>
<p><b>Row vs column storage:</b> row stores (PostgreSQL) are fast for fetching whole records and transactions; column stores (Parquet, DuckDB, BigQuery) are fast for aggregating a few columns over billions of rows and compress well.</p>
<h3>Storage systems</h3>
<ul><li>Relational databases for structured, transactional data.</li>
<li>Document stores (MongoDB) for flexible nested records.</li>
<li>Key-value stores (Redis) for caches and fast lookups.</li>
<li>Object storage (S3, GCS) for huge files: cheap, durable, accessed over HTTP; the base of "data lakes".</li>
<li>Vector databases for embedding similarity search (RAG systems).</li></ul>
<h3>Metadata and provenance</h3>
<p>Record units, versions, and where each file came from. Use consistent identifiers (Ensembl gene IDs, not symbols that change). FAIR principles: Findable, Accessible, Interoperable, Reusable.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A spreadsheet has columns <code>patient, sample1_date, sample1_value, sample2_date, sample2_value…</code>. Redesign it.</p><details><summary>Show solution</summary><p>Two tables: <code>patients(id, …)</code> and <code>samples(id, patient_id, date, value)</code>, one row per sample. Long/tidy form.</p></details></div>
<div class="prob"><p>Why does reading 2 columns from a 200-column Parquet file beat CSV?</p><details><summary>Show solution</summary><p>Parquet stores columns separately, so only those 2 are read and decompressed; CSV must parse every row entirely.</p></details></div>
<div class="prob"><p>Model students, courses and enrolments with grades.</p><details><summary>Show solution</summary><p><code>students(id,…)</code>, <code>courses(id,…)</code>, <code>enrolments(student_id, course_id, grade)</code> with a composite primary key.</p></details></div>
</div>
''', ['d6-15'])

add('d6-17', 'Advanced', r'''
<p>Modern software is many programs talking over networks. APIs define how they talk; distributed systems theory explains what can go wrong when machines fail, messages get lost and clocks disagree. You'll meet this when serving models, building data pipelines, or using cloud services.</p>
<h2>Core ideas</h2>
<h3>APIs</h3>
<p>An API is a contract: requests you can make and responses you'll get. Styles:</p>
<ul><li><b>REST:</b> resources as URLs, HTTP verbs as actions (<code>GET /samples/42</code>, <code>POST /samples</code>), JSON bodies. Simple and universal.</li>
<li><b>gRPC:</b> typed schemas (Protocol Buffers), binary, fast; good between internal services.</li>
<li><b>GraphQL:</b> the client asks for exactly the fields it needs.</li>
<li><b>Webhooks/streaming:</b> the server pushes events.</li></ul>
<p>Good APIs are versioned, documented (OpenAPI), use proper status codes, paginate large results, authenticate (API keys, OAuth tokens) and rate-limit. In Python, FastAPI builds one from type-hinted functions in minutes.</p>
''' + C('''
from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class Query(BaseModel):
    sequence: str
@app.post("/predict")
def predict(q: Query) -> dict:
    return {"gc": gc_content(q.sequence)}
''') + r'''
<h3>Why distributed is hard</h3>
<p>The fallacies of distributed computing: the network is reliable, latency is zero, bandwidth is infinite... none hold. A request can time out without you knowing whether it was processed.</p>
<ul><li><b>Idempotency:</b> design operations so repeating them is safe (e.g. a unique request ID), so retries don't double-charge or duplicate records.</li>
<li><b>Retries with exponential backoff and jitter</b>, plus timeouts on everything.</li>
<li><b>Partial failure:</b> some nodes up, some down. Design for it.</li></ul>
<h3>CAP and consistency</h3>
<p>During a network partition, a system must choose between <b>consistency</b> (everyone sees the same latest data) and <b>availability</b> (every request gets an answer). Many systems choose <b>eventual consistency</b>: replicas converge after a while. Banks choose consistency; social media likes often choose availability.</p>
<h3>Replication, sharding, consensus</h3>
<p><b>Replication</b> copies data for durability and read throughput. <b>Sharding</b> splits data across machines by key for scale. <b>Consensus</b> algorithms (Raft, Paxos) let a cluster agree on values despite failures; they underlie etcd, Kubernetes and distributed databases.</p>
<h3>Architectural patterns</h3>
<p>Load balancers spread traffic; caches (Redis, CDNs) cut latency; message queues (Kafka, RabbitMQ) decouple producers from consumers and absorb spikes; batch vs stream processing. Microservices split a system into independently deployed services, which adds operational complexity; start with a well-structured monolith unless you have a reason not to.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A payment request times out. Why is blindly retrying dangerous, and how do you make it safe?</p><details><summary>Show solution</summary><p>The first request may have succeeded, so retrying could charge twice. Send an idempotency key; the server ignores repeats with the same key.</p></details></div>
<div class="prob"><p>Design REST endpoints for experiments and their samples.</p><details><summary>Show solution</summary><p><code>GET/POST /experiments</code>, <code>GET/PATCH/DELETE /experiments/{id}</code>, <code>GET/POST /experiments/{id}/samples</code>, with pagination on list endpoints.</p></details></div>
<div class="prob"><p>Why add random jitter to retry delays?</p><details><summary>Show solution</summary><p>Without it, many clients that failed together retry together, overwhelming the recovering server in waves ("thundering herd").</p></details></div>
</div>
''', ['d6-5', 'd6-15'])

add('d6-18', 'Foundation', r'''
<p>Git records every version of your code (and small data and documents), lets you experiment safely on branches, and lets many people work together. Every serious project, and every reproducible analysis, should be in version control.</p>
<h2>Core ideas</h2>
<h3>The model</h3>
<p>A <b>repository</b> holds a history of <b>commits</b>. Each commit is a snapshot of the whole project, with a message, an author, and a pointer to its parent(s), identified by a hash. Files move through three areas: working directory → staging area (<code>git add</code>) → repository (<code>git commit</code>).</p>
''' + C('''
git init                       # or: git clone <url>
git status                     # what's changed?
git add analysis.py
git commit -m "Normalize counts by library size"
git log --oneline --graph
git diff                       # unstaged changes
''') + r'''
<h3>Branches</h3>
<p>A branch is just a movable pointer to a commit. Create one for each feature or experiment, so the main branch stays working:</p>
''' + C('''
git switch -c try-new-loss     # create and switch
# ...edit, commit...
git switch main
git merge try-new-loss         # bring the work back
''') + r'''
<p>If both branches changed the same lines, you get a <b>merge conflict</b>: Git marks the region, you edit it to the correct result, then add and commit. <code>git rebase</code> replays commits on top of another branch for a linear history; never rebase commits others already have.</p>
<h3>Remotes</h3>
<p><code>git push</code> sends commits to a remote (GitHub, GitLab); <code>git pull</code> fetches and merges others' work. The usual collaborative flow: branch, commit, push, open a pull request, get review, merge.</p>
<h3>Good habits</h3>
<ul><li>Small commits that do one thing, with messages saying why.</li>
<li>Commit early and often; push regularly (it's your backup).</li>
<li>A <code>.gitignore</code> for outputs, caches, environments and secrets. Never commit passwords or API keys; if you do, rotate them (history keeps them).</li>
<li>Don't put big data in Git; use Git LFS, DVC, or data repositories.</li>
<li>Tag the exact commit used for a paper's results.</li></ul>
<h3>Undoing things</h3>
<p><code>git restore file</code> (discard local changes), <code>git restore --staged file</code> (unstage), <code>git revert &lt;hash&gt;</code> (new commit undoing an old one, safe for shared history), <code>git reset</code> (move the branch pointer, rewriting local history), <code>git reflog</code> (find "lost" commits). Almost nothing committed is ever truly lost.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>You committed to <code>main</code> but meant to start a branch. Fix it (not yet pushed).</p><details><summary>Show solution</summary><p><code>git branch feature</code> (keeps the commit), then <code>git reset --hard HEAD~1</code> on main, then <code>git switch feature</code>.</p></details></div>
<div class="prob"><p>Find which commit introduced a bug between v1.0 (good) and HEAD (bad).</p><details><summary>Show solution</summary><p><code>git bisect start; git bisect bad; git bisect good v1.0</code>, then test and mark each step. Binary search through history.</p></details></div>
<div class="prob"><p>What's the difference between <code>git revert</code> and <code>git reset</code> for undoing a pushed commit?</p><details><summary>Show solution</summary><p>Revert adds a new commit and is safe on shared branches; reset rewrites history and breaks collaborators' copies.</p></details></div>
</div>
''', ['d6-4'])

add('d6-19', 'Core', r'''
<p>Testing shows your code does what you think; debugging finds out why it doesn't; profiling finds where time and memory go. In science, these are how you make sure the number in your figure is right.</p>
<h2>Core ideas</h2>
<h3>Testing</h3>
<ul><li><b>Unit tests</b> check small pieces in isolation; <b>integration tests</b> check pieces together; <b>end-to-end</b> tests run the whole pipeline on a small dataset.</li>
<li>Test known cases (analytic solutions, hand-computed values), edge cases (empty input, one element, NaN, huge values) and invariants (probabilities sum to 1; energy is conserved).</li>
<li><b>Regression tests:</b> when you fix a bug, add a test that would have caught it.</li>
<li><b>Property-based testing</b> (Hypothesis) generates random inputs to check properties: reverse-complementing twice returns the original.</li></ul>
''' + C('''
# test_seq.py  (run with: pytest)
import pytest
from seq import gc_content, revcomp

def test_gc_simple():
    assert gc_content("GGCC") == 1.0
    assert gc_content("ATAT") == 0.0

def test_gc_empty():
    assert gc_content("") == 0.0

def test_revcomp_involution():
    s = "ATGCGTA"
    assert revcomp(revcomp(s)) == s

def test_float_close():
    assert 0.1 + 0.2 == pytest.approx(0.3)
''') + r'''
<p>Run tests automatically on every push with continuous integration (GitHub Actions).</p>
<h3>Debugging</h3>
<ol><li><b>Reproduce</b> the bug reliably, with the smallest input you can.</li>
<li><b>Read the traceback</b> from the bottom up.</li>
<li><b>Form a hypothesis</b> and test it: print/log values, assertions, or a debugger (<code>breakpoint()</code> in Python, or your IDE's) to step through and inspect state.</li>
<li><b>Bisect:</b> comment out half the code, or <code>git bisect</code> through history.</li>
<li>Explain the problem out loud ("rubber duck debugging"): you'll often spot it yourself.</li></ol>
<h3>Profiling</h3>
<p>Never optimise by guessing. Measure:</p>
<ul><li><code>%timeit</code> in Jupyter for small snippets.</li>
<li><code>cProfile</code> / <code>snakeviz</code> for which functions take the time; <code>py-spy</code> for live sampling of running programs.</li>
<li><code>line_profiler</code> for per-line timing; <code>memray</code> or <code>tracemalloc</code> for memory.</li>
<li>PyTorch profiler and <code>nvidia-smi</code> for GPU work.</li></ul>
<p>Typically, 90% of the time is in 10% of the code. Fix the algorithm first, then vectorise, then compile.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Write a property-based test idea for a sorting function.</p><details><summary>Show solution</summary><p>For random lists: output is ordered, has the same length, and is a permutation of the input (same multiset).</p></details></div>
<div class="prob"><p>Your simulation gives slightly different results each run. List likely causes.</p><details><summary>Show solution</summary><p>Unseeded randomness; non-deterministic GPU operations; floating-point sums in parallel in different orders; uninitialised state; iteration over unordered sets.</p></details></div>
<div class="prob"><p>Your pipeline takes 2 hours. What's the first step to speed it up?</p><details><summary>Show solution</summary><p>Profile to find where the time actually goes.</p></details></div>
</div>
''', ['d6-7'])

add('d6-20', 'Advanced', r'''
<p>Architecture is the high-level shape of a system: how it's split into parts, how they communicate, and what's allowed to depend on what. Design patterns are named, reusable solutions to recurring design problems. Both determine whether a codebase stays easy to change as it grows.</p>
<h2>Core ideas</h2>
<h3>Principles</h3>
<ul><li><b>Separation of concerns:</b> I/O, business logic and presentation live in different places.</li>
<li><b>High cohesion, low coupling:</b> modules do one coherent job and know little about each other.</li>
<li><b>Depend on abstractions:</b> logic talks to an interface (<code>Storage</code>), not to a specific S3 client; easy to test and swap.</li>
<li><b>YAGNI and KISS:</b> don't build for imagined futures; the simplest working design wins.</li></ul>
<h3>Architectural styles</h3>
<ul><li><b>Layered:</b> presentation → application → domain → infrastructure.</li>
<li><b>Hexagonal / ports and adapters:</b> pure core logic surrounded by adapters for databases, APIs, UIs.</li>
<li><b>Pipeline / pipes and filters:</b> data flows through stages, the natural shape of scientific workflows (Snakemake, Nextflow).</li>
<li><b>Event-driven:</b> components react to events on a bus or queue.</li>
<li><b>Monolith vs microservices:</b> one deployable unit vs many small services. Microservices help large teams at the cost of distributed-system complexity.</li></ul>
<h3>Classic design patterns</h3>
<table><tr><th>Pattern</th><th>Problem it solves</th><th>Example</th></tr>
<tr><td>Strategy</td><td>swap algorithms at runtime</td><td>pluggable optimisers or distance metrics</td></tr>
<tr><td>Factory</td><td>create objects without hard-coding classes</td><td><code>make_model(config)</code></td></tr>
<tr><td>Adapter</td><td>make incompatible interfaces work together</td><td>wrapping a vendor instrument SDK</td></tr>
<tr><td>Observer</td><td>notify subscribers of changes</td><td>training callbacks, UI updates</td></tr>
<tr><td>Decorator</td><td>add behaviour without changing a class</td><td>caching, logging, retries</td></tr>
<tr><td>Builder</td><td>construct complex objects step by step</td><td>query builders</td></tr>
<tr><td>Repository</td><td>hide data storage behind a collection-like interface</td><td><code>SampleRepository.get(id)</code></td></tr>
<tr><td>Dependency injection</td><td>pass collaborators in rather than creating them</td><td>testability</td></tr></table>
<p>Patterns are vocabulary, not goals. In Python, many reduce to passing functions around.</p>
<h3>Documenting decisions</h3>
<p>Write short Architecture Decision Records: context, decision, consequences. Draw diagrams at a few zoom levels (system context → containers → components; the C4 model).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Your analysis code reads CSVs from disk inside every function. Why is that a problem and what pattern helps?</p><details><summary>Show solution</summary><p>Logic is coupled to I/O: hard to test and to switch to Parquet or a database. Separate a loading layer (repository/adapter) and pass data into pure analysis functions.</p></details></div>
<div class="prob"><p>Which pattern fits "run the same training loop with SGD, Adam or Lion chosen from a config"?</p><details><summary>Show solution</summary><p>Strategy (with a factory building the chosen optimiser from the config).</p></details></div>
<div class="prob"><p>Sketch an architecture for a lab instrument that streams measurements, stores them, and shows a live dashboard.</p><details><summary>Show solution</summary><p>Instrument adapter → message queue → (a) writer service into a time-series database, (b) dashboard subscribing to the stream. Pure processing logic in the middle, adapters at the edges.</p></details></div>
</div>
''', ['d6-12'])

add('d6-21', 'Advanced', r'''
<p>Security engineering is building systems that keep working correctly when someone is actively trying to break them. Threat modelling is the structured habit of asking "what could go wrong, and who would make it go wrong?" before attackers do. Medical, biological and AI systems hold especially sensitive data.</p>
<h2>Core ideas</h2>
<h3>The goals: CIA</h3>
<p><b>Confidentiality</b> (only authorised people read data), <b>Integrity</b> (data isn't tampered with), <b>Availability</b> (the system stays up). Plus authenticity and accountability (audit logs).</p>
<h3>Threat modelling</h3>
<ol><li>What are we building? Draw the data flows and mark <b>trust boundaries</b> (where data crosses from users, the internet, or another team's system).</li>
<li>What can go wrong? Use <b>STRIDE</b>: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege.</li>
<li>What will we do about it? Mitigate, transfer, accept or remove each risk.</li>
<li>Did we do a good job? Review and revisit as the system changes.</li></ol>
<h3>Core principles</h3>
<ul><li><b>Least privilege:</b> every user, service and token gets only the access it needs.</li>
<li><b>Defence in depth:</b> several independent layers, so one failure isn't fatal.</li>
<li><b>Secure defaults</b> and <b>fail closed</b>.</li>
<li><b>Never trust input:</b> validate, and encode outputs for their context.</li>
<li>Keep it simple: complexity hides vulnerabilities.</li></ul>
<h3>Common vulnerability classes</h3>
<p>Injection (SQL, shell commands); broken authentication and access control (users reaching other users' data by changing an ID in a URL); cross-site scripting; insecure deserialisation (never <code>pickle.load</code> untrusted files, including some model checkpoints; prefer <code>safetensors</code>); secrets committed to Git; outdated dependencies with known CVEs; misconfigured cloud storage left public. The OWASP Top 10 is the standard list for web applications.</p>
<h3>Practices</h3>
<p>Use well-reviewed libraries for authentication and crypto; enable multi-factor authentication; keep secrets in a secrets manager or environment, never in code; scan dependencies; log security events; patch promptly; and have a plan for incidents.</p>
<h3>AI-specific threats</h3>
<p>Prompt injection (instructions hidden in data an LLM reads), training-data poisoning, model extraction, leakage of private training data, and adversarial inputs. Treat anything an AI agent reads as untrusted input, and limit what actions it can take.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Apply STRIDE to a web form where clinicians upload patient scans.</p><details><summary>Show solution</summary><p>Spoofing: stolen clinician logins (use MFA). Tampering: altered scans (integrity checks). Repudiation: deny uploading (audit logs). Disclosure: scans leaked (encryption, access control). DoS: huge uploads (size limits, rate limiting). Elevation: a user reaching admin functions (role checks server-side).</p></details></div>
<div class="prob"><p>A URL <code>/reports/1043</code> shows a patient's report. What must the server check?</p><details><summary>Show solution</summary><p>That the logged-in user is authorised for report 1043 specifically, not just logged in (preventing insecure direct object references).</p></details></div>
<div class="prob"><p>You find an AWS key committed to a public repo last month. Steps?</p><details><summary>Show solution</summary><p>Revoke/rotate the key immediately, check logs for misuse, then remove it from history and add secret scanning to prevent recurrence.</p></details></div>
</div>
''', ['d6-5'])

add('d6-22', 'Core', r'''
<p>Cryptography protects data from eavesdroppers and forgers. You'll rarely implement it yourself (and shouldn't), but you need to know which tool does what to use it correctly: HTTPS, SSH keys, password storage, signed software, encrypted patient data.</p>
<h2>Core ideas</h2>
<h3>Symmetric encryption</h3>
<p>One shared key encrypts and decrypts. <b>AES</b> is the standard, used in an authenticated mode like <b>AES-GCM</b> (or ChaCha20-Poly1305) that also detects tampering. Fast enough for bulk data. The problem: how do two parties agree on the key?</p>
<h3>Public-key (asymmetric) cryptography</h3>
<p>Each party has a public key (shared freely) and a private key (secret). Based on problems easy one way and hard to reverse: factoring (RSA) or discrete logarithms on elliptic curves (ECC: X25519, Ed25519).</p>
<ul><li><b>Key exchange</b> (Diffie–Hellman): two parties derive a shared secret over a public channel. TLS uses it to set up an AES key.</li>
<li><b>Digital signatures:</b> sign with your private key; anyone verifies with your public key. Proves authorship and integrity (software updates, Git commits, certificates).</li></ul>
<h3>Hash functions</h3>
<p>A cryptographic hash (SHA-256, SHA-3, BLAKE3) maps any data to a fixed-size digest. Properties: one-way, collision-resistant, and a one-bit input change flips about half the output bits. Uses: file integrity checksums, content addressing (Git commit IDs), signatures, Merkle trees. MD5 and SHA-1 are broken for security.</p>
<h3>Password storage</h3>
<p>Never store passwords, encrypted or plain. Store a slow, salted hash: <b>Argon2</b>, bcrypt or scrypt. The salt (random per user) defeats precomputed tables; slowness makes brute force expensive.</p>
<h3>Message authentication</h3>
<p>A MAC (e.g. HMAC-SHA256) with a shared key proves a message came from someone with the key and wasn't modified. Webhooks and API request signing use it.</p>
<h3>Putting it together: TLS</h3>
<p>The server proves its identity with a certificate signed by a trusted authority; client and server do an ephemeral Diffie–Hellman exchange (giving forward secrecy: stealing the server's key later doesn't decrypt past traffic); then AES-GCM or ChaCha20 protects the data.</p>
<h3>Rules</h3>
<div class="callout warn"><p>Don't invent your own crypto or protocols. Use high-level, well-reviewed libraries (libsodium/PyNaCl, <code>cryptography</code>'s Fernet). Use <code>secrets</code>, not <code>random</code>, for tokens. Never reuse a nonce with the same key. Quantum computers threaten RSA and ECC; post-quantum standards (ML-KEM, ML-DSA) are being deployed now.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Which primitive: (a) verify a downloaded dataset wasn't corrupted; (b) prove a software update came from the vendor; (c) store user passwords?</p><details><summary>Show solution</summary><p>(a) A hash (SHA-256 checksum). (b) A digital signature. (c) A slow salted password hash (Argon2).</p></details></div>
<div class="prob"><p>Why is encrypting without authentication (e.g. AES-CBC alone) risky?</p><details><summary>Show solution</summary><p>An attacker can modify ciphertext to cause predictable changes or exploit padding errors. Authenticated encryption detects any tampering.</p></details></div>
<div class="prob"><p>Why salt password hashes?</p><details><summary>Show solution</summary><p>So identical passwords give different hashes, defeating precomputed rainbow tables and forcing per-user cracking.</p></details></div>
</div>
''', ['d1-31'])

add('d6-23', 'Core', r'''
<p>Cloud platforms rent you computers, storage, GPUs and managed services by the hour. Deployment is getting your code running reliably for others. Together they let one person train models on hundreds of GPUs or serve an app to the world.</p>
<h2>Core ideas</h2>
<h3>Service models</h3>
<ul><li><b>IaaS:</b> virtual machines, disks, networks (AWS EC2, Google Compute Engine, Azure VMs). You manage the OS.</li>
<li><b>PaaS / managed services:</b> databases, Kubernetes clusters, ML platforms; the provider runs the infrastructure.</li>
<li><b>Serverless:</b> functions or containers that scale to zero and bill per request (Lambda, Cloud Run).</li>
<li><b>SaaS:</b> finished software.</li></ul>
<h3>Building blocks</h3>
<p>Compute (CPU and GPU instances; spot/preemptible instances are 60–90% cheaper but can be reclaimed), object storage (S3), block storage, managed databases, networking (VPCs, load balancers, firewalls), identity and access management (IAM roles with least privilege), and monitoring. Regions and availability zones give redundancy.</p>
<h3>Infrastructure as code</h3>
<p>Define infrastructure in version-controlled files (Terraform, Pulumi, CloudFormation) rather than clicking in consoles. Reproducible, reviewable, and easy to tear down so you stop paying.</p>
<h3>Deployment pipeline</h3>
<ol><li>Code pushed to Git.</li><li>CI runs tests and builds a container image.</li><li>CD deploys it to staging, then production.</li><li>Monitoring and alerts watch it.</li></ol>
<p>Strategies: rolling updates, blue–green (switch traffic between two environments), canary releases (send 5% of traffic to the new version first), and fast rollback.</p>
<h3>Observability</h3>
<p>Logs (what happened), metrics (numbers over time: latency, error rate, GPU utilisation), traces (one request's path across services). Define what "healthy" means and alert on it.</p>
<h3>Cost</h3>
<div class="callout warn"><p>Cloud bills surprise people. Set budgets and alerts, shut down idle GPUs, use spot instances for fault-tolerant jobs, delete old snapshots, watch data egress charges, and tag resources by project.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>You need to run 500 independent 20-minute simulations once. What setup?</p><details><summary>Show solution</summary><p>A batch service or array job on spot instances, with results written to object storage; checkpoint so pre-empted tasks restart. No always-on servers.</p></details></div>
<div class="prob"><p>An 8-GPU instance costs €30/hour and you forget it over a 3-day weekend. Cost?</p><details><summary>Show solution</summary><p>72 × 30 = €2,160. Hence idle shutdown scripts and budget alerts.</p></details></div>
<div class="prob"><p>Why use infrastructure as code for a research lab's cloud setup?</p><details><summary>Show solution</summary><p>Reproducibility, review, documentation, and the ability to recreate or destroy everything with one command.</p></details></div>
</div>
''', ['d6-5', 'd6-24'])

add('d6-24', 'Core', r'''
<p>"It works on my machine" is one of the oldest problems in computing. Containers package code with its exact dependencies so it runs the same everywhere; virtual machines go further and package an entire operating system. They're how modern software and reproducible science are shipped.</p>
<h2>Core ideas</h2>
<h3>Virtual machines</h3>
<p>A hypervisor (KVM, VMware, Hyper-V) runs multiple complete operating systems on one physical machine, each believing it has its own hardware. Strong isolation, but each VM carries a full OS kernel: GBs of size, slow to boot. Cloud instances are VMs.</p>
<h3>Containers</h3>
<p>Containers share the host's kernel but isolate processes using Linux <b>namespaces</b> (own view of processes, network, files) and <b>cgroups</b> (limits on CPU and memory). They're megabytes, start in milliseconds, and many run on one machine.</p>
<h3>Docker workflow</h3>
''' + C('''
# Dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "pipeline.py"]
''') + C('''
docker build -t rnaseq-pipeline:1.0 .
docker run --rm -v $(pwd)/data:/app/data rnaseq-pipeline:1.0
docker push registry.example.org/rnaseq-pipeline:1.0
''') + r'''
<p>An <b>image</b> is a layered, read-only template; a <b>container</b> is a running instance. Layers are cached, so put rarely-changing steps (installing dependencies) before frequently-changing ones (copying code). Volumes (<code>-v</code>) persist data outside the container. Pin versions for reproducibility.</p>
<h3>Orchestration</h3>
<p><b>Docker Compose</b> runs multi-container apps locally (app + database + cache). <b>Kubernetes</b> runs containers across a cluster: scheduling, scaling, restarts, rolling updates, service discovery. Powerful but complex; use a managed service if you need it.</p>
<h3>In science and HPC</h3>
<p>HPC clusters usually forbid Docker (it needs root) and use <b>Apptainer/Singularity</b>, which can run Docker images. Workflow managers (Nextflow, Snakemake) run each step in its own container. Publishing the container image alongside a paper lets others rerun the analysis exactly.</p>
<h3>GPUs</h3>
<p>The NVIDIA Container Toolkit exposes GPUs to containers (<code>docker run --gpus all</code>); base images like <code>pytorch/pytorch</code> or NVIDIA's NGC images include CUDA.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why is <code>COPY . .</code> placed after <code>pip install</code> in the Dockerfile?</p><details><summary>Show solution</summary><p>Layer caching: code changes often, dependencies rarely. Editing code then only rebuilds the last layer instead of reinstalling everything.</p></details></div>
<div class="prob"><p>Container vs VM for running an untrusted student submission?</p><details><summary>Show solution</summary><p>A VM (or a hardened sandbox like gVisor/Firecracker) gives stronger isolation, since containers share the host kernel.</p></details></div>
<div class="prob"><p>Your container writes results to <code>/app/out</code> but they vanish after it stops. Why, and how to fix?</p><details><summary>Show solution</summary><p>The container filesystem is ephemeral. Mount a volume: <code>-v $(pwd)/out:/app/out</code>.</p></details></div>
</div>
''', ['d6-3', 'd6-4'])

add('d6-25', 'Advanced', r'''
<p>Compilers and interpreters turn the text you write into something a machine executes. Understanding them demystifies error messages and performance, and the same techniques power domain-specific languages, ML compilers (XLA, Triton, TorchInductor) and query engines.</p>
<h2>Core ideas</h2>
<h3>The pipeline</h3>
<ol><li><b>Lexing:</b> characters → tokens (<code>x</code>, <code>=</code>, <code>3</code>, <code>+</code>, <code>y</code>).</li>
<li><b>Parsing:</b> tokens → an <b>abstract syntax tree</b> (AST) according to a grammar. Syntax errors come from here.</li>
<li><b>Semantic analysis:</b> name resolution and type checking.</li>
<li><b>Intermediate representation (IR)</b>: a simpler, machine-independent form (LLVM IR, SSA form).</li>
<li><b>Optimisation:</b> constant folding, dead-code elimination, inlining, loop transformations, vectorisation.</li>
<li><b>Code generation:</b> machine code for the target CPU or GPU.</li></ol>
<p>Python lets you look inside: <code>import ast; ast.dump(ast.parse("x = 3 + y"))</code> and <code>dis.dis(func)</code> shows bytecode.</p>
<h3>Compiled vs interpreted vs JIT</h3>
<ul><li><b>Ahead-of-time compiled</b> (C, Rust, Go): fast at runtime, slower edit-compile cycle.</li>
<li><b>Interpreted</b> (CPython): compiles to bytecode, then a virtual machine loop executes each instruction, with type checks at every step. Flexible, slow.</li>
<li><b>Just-in-time</b> (JavaScript V8, Julia, PyPy, Numba, JAX): compiles hot code at runtime using observed types. Often near-native speed.</li></ul>
<h3>Why Python loops are slow</h3>
<p>For <code>a + b</code>, CPython must look up both objects' types, find the right add method, allocate a new object for the result and update reference counts. C does one machine instruction. Numba decorates a function and compiles it with LLVM for known types:</p>
''' + C('''
from numba import njit
@njit
def pairwise_min_dist(x):          # x: (n, 3) float64 array
    n = x.shape[0]; best = 1e300
    for i in range(n):
        for j in range(i + 1, n):
            d = ((x[i] - x[j]) ** 2).sum()
            if d < best: best = d
    return best ** 0.5
''') + r'''
<h3>ML compilers</h3>
<p>Neural networks are computation graphs. Compilers like XLA (JAX, TensorFlow), TorchInductor (<code>torch.compile</code>) and TVM fuse operations (avoid writing intermediates to memory), choose memory layouts and generate GPU kernels. Triton lets you write GPU kernels in a Python-like language.</p>
<h3>Build your own</h3>
<p>Writing a small calculator or Lisp interpreter (tokenizer, recursive-descent parser, evaluator) is one of the best programming exercises there is. Parser generators (Lark in Python) help for real grammars.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Draw the AST for <code>2 * (x + 3)</code>.</p><details><summary>Show solution</summary><p>A Mul node with children Num(2) and Add(Name(x), Num(3)). Parentheses disappear: the tree structure encodes precedence.</p></details></div>
<div class="prob"><p>What optimisation turns <code>y = 60 * 60 * 24</code> into <code>y = 86400</code>?</p><details><summary>Show solution</summary><p>Constant folding.</p></details></div>
<div class="prob"><p>Why does the first call to a Numba or <code>torch.compile</code>'d function take much longer than later calls?</p><details><summary>Show solution</summary><p>The first call triggers compilation for those input types; later calls reuse the compiled code.</p></details></div>
</div>
''', ['d6-1', 'd6-11'])

add('d6-26', 'Advanced', r'''
<p>High-performance computing (HPC) uses many processors at once to solve problems too big or slow for one: climate models, molecular dynamics, genome analysis at population scale, and training large AI models. The challenge isn't just more hardware, but keeping it all busy.</p>
<h2>Core ideas</h2>
<h3>Levels of parallelism</h3>
<ul><li><b>SIMD/vector</b> within a core.</li><li><b>Multicore</b> shared memory within a node (threads, OpenMP).</li>
<li><b>Distributed memory</b> across nodes connected by a fast network (MPI).</li><li><b>Accelerators</b>: GPUs with thousands of cores (CUDA, HIP, SYCL).</li></ul>
<h3>Amdahl's and Gustafson's laws</h3>
<p>If a fraction $s$ of the work is serial, the speedup on $p$ processors is at most</p>
$$S(p)=\frac{1}{s+(1-s)/p}\le\frac1s.$$
<p>With 5% serial work, you can never exceed 20×, no matter how many cores. Gustafson's view: with more processors, we usually solve bigger problems, so the parallel fraction grows (weak scaling) and efficiency stays high.</p>
<h3>Performance limits: compute vs memory</h3>
<p>The <b>roofline model</b>: performance is capped by either peak FLOP/s or memory bandwidth × arithmetic intensity (FLOPs per byte moved). Most scientific kernels (and LLM inference) are memory-bound: the processor waits for data. Optimisations aim to reuse data in cache and registers (tiling, blocking, fusion).</p>
<h3>GPU programming model</h3>
<p>A kernel runs on a grid of thread blocks; threads in a block share fast on-chip memory and synchronise. Warps of 32 threads execute in lockstep, so divergent branches serialise. Coalesced memory access (neighbouring threads reading neighbouring addresses) is crucial. Most people use libraries (cuBLAS, cuDNN, CuPy, PyTorch) rather than writing raw CUDA.</p>
<h3>Distributed memory with MPI</h3>
<p>Each process owns part of the data (e.g. a slab of a simulation grid) and exchanges boundary data ("halo exchange") with neighbours via messages; collectives like all-reduce combine results. The same all-reduce sums gradients across GPUs in data-parallel deep learning.</p>
<h3>Working on a cluster</h3>
''' + C('''
#!/bin/bash
#SBATCH --job-name=md-sim
#SBATCH --nodes=2 --ntasks-per-node=64
#SBATCH --gres=gpu:4 --time=12:00:00
module load gromacs
srun gmx_mpi mdrun -deffnm production
''') + r'''
<p>Jobs are submitted to a scheduler (Slurm) and queued. Use array jobs for many independent tasks (embarrassingly parallel: the easiest and most common case). Checkpoint long jobs. Use the parallel file system wisely: avoid millions of tiny files.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A program is 10% serial. Max speedup on 16 cores? On infinitely many?</p><details><summary>Show solution</summary><p>$1/(0.1+0.9/16)=6.4\times$. Limit $10\times$.</p></details></div>
<div class="prob"><p>Vector addition <code>c = a + b</code> in float32: what's its arithmetic intensity, and is it compute- or memory-bound?</p><details><summary>Show solution</summary><p>1 FLOP per 12 bytes moved (two reads, one write): ~0.08 FLOP/byte. Strongly memory-bound.</p></details></div>
<div class="prob"><p>You must run the same analysis on 2000 genomes. Best parallel strategy?</p><details><summary>Show solution</summary><p>A Slurm array job (or workflow manager) with one task per genome: embarrassingly parallel, no communication.</p></details></div>
</div>
''', ['d6-14', 'd6-1'])

add('d6-27', 'Core', r'''
<p>Scientific programming is writing code whose output is a claim about the world. It needs everything good software needs, plus numerical care, reproducibility and a habit of checking results against reality.</p>
<h2>Core ideas</h2>
<h3>The scientific Python stack</h3>
<p>NumPy (arrays), SciPy (algorithms: integration, optimisation, linear algebra, statistics, signal processing), pandas/Polars (tables), Matplotlib (plots), scikit-learn (ML), SymPy (symbolic maths), plus domain libraries. Julia, R, MATLAB and C++/Fortran are also common; the principles are the same.</p>
<h3>Vectorise and use libraries</h3>
''' + C('''
import numpy as np
# Simulate 10,000 random walks of 1,000 steps, all at once
steps = np.random.default_rng(42).choice([-1, 1], size=(10_000, 1_000))
paths = steps.cumsum(axis=1)
msd = (paths**2).mean(axis=0)        # mean squared displacement vs time
# For a random walk, msd[t] ≈ t+1: check it
assert abs(msd[-1] / 1000 - 1) < 0.05
''') + r'''
<p>Broadcasting, boolean masks and axis-wise reductions replace most loops.</p>
<h3>Verification and validation</h3>
<ul><li><b>Verification:</b> does the code solve the equations correctly? Test against analytic solutions, conservation laws, symmetry, and convergence as the step size shrinks.</li>
<li><b>Validation:</b> are they the right equations? Compare with experiment.</li>
<li>Check units (the <code>pint</code> library tracks them). Non-dimensionalise.</li>
<li>Sanity-check magnitudes by hand first.</li></ul>
<h3>Reproducibility</h3>
<ul><li>Version control everything; tag the commit used for each result.</li>
<li>Pin environments (lock files, containers).</li>
<li>Seed random generators explicitly and record seeds.</li>
<li>Scripts that go from raw data to figure with one command (Make, Snakemake, Nextflow). No manual steps.</li>
<li>Keep raw data read-only; save intermediate results with metadata.</li>
<li>Record parameters in config files, not hard-coded.</li></ul>
<h3>Notebooks vs scripts</h3>
<p>Notebooks are great for exploration and explaining results; they encourage hidden state (cells run out of order). Move stable code into modules with tests; restart and run all before trusting a notebook.</p>
<h3>Project structure</h3>
''' + C('''
project/
  data/raw/        # never edited
  data/processed/
  src/project/     # importable code, tested
  notebooks/       # exploration
  scripts/         # entry points
  results/figures/
  environment.yml  README.md  Snakefile
''') + r'''
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Your ODE solver gives energy that drifts upward over a long orbit simulation. What does that suggest?</p><details><summary>Show solution</summary><p>A non-conservative integrator or too large a step. Use a symplectic integrator (velocity Verlet) for Hamiltonian systems and check convergence.</p></details></div>
<div class="prob"><p>Replace this loop with NumPy: <code>out = [x if x &gt; 0 else 0 for x in arr]</code>.</p><details><summary>Show solution</summary><p><code>np.maximum(arr, 0)</code> (or <code>np.clip(arr, 0, None)</code>).</p></details></div>
<div class="prob"><p>List three things a reader needs to reproduce a figure from your paper.</p><details><summary>Show solution</summary><p>Raw data access, code at the exact version, and the software environment (plus parameters and seeds).</p></details></div>
</div>
''', ['d6-7', 'd1-34'])

add('d6-28', 'Core', r'''
<p>Much of the world's scientific software is open source, and contributing to it is one of the best ways to learn, build a reputation and have impact. Code review is the practice that keeps both open-source and team code healthy.</p>
<h2>Core ideas</h2>
<h3>Open source basics</h3>
<p>Source code anyone can read, use, modify and share under a <b>license</b>. Permissive licenses (MIT, BSD, Apache-2.0) allow nearly any use; copyleft (GPL) requires derivatives to stay open. No license means "all rights reserved", so others legally can't reuse your code. For data and text, Creative Commons licenses are common.</p>
<h3>How projects work</h3>
<p>A typical repository has a README (what and how), CONTRIBUTING guide, code of conduct, issue tracker, CI tests and maintainers who review changes. Governance ranges from a single maintainer to foundations (NumFOCUS sponsors NumPy, pandas, Jupyter).</p>
<h3>Making your first contribution</h3>
<ol><li>Use the project; find a real bug or gap. Look for "good first issue" labels.</li>
<li>Read the contributing guide; comment on the issue before big changes.</li>
<li>Fork, branch, make a focused change with tests and docs.</li>
<li>Open a pull request explaining what and why; link the issue.</li>
<li>Respond to review graciously; iterate.</li></ol>
<p>Documentation fixes, bug reports with minimal reproducible examples, and tests are all valuable contributions.</p>
<h3>Code review</h3>
<p><b>As an author:</b> keep PRs small (under ~400 lines), self-review first, describe the change and how you tested it, and point reviewers to risky parts.</p>
<p><b>As a reviewer,</b> check in rough priority order:</p>
<ol><li>Correctness: does it do what it claims? Edge cases? For scientific code, are the maths and units right?</li>
<li>Design: does it fit the architecture? Is there a simpler way?</li>
<li>Tests: do they cover the change and would they catch regressions?</li>
<li>Readability: names, structure, comments explaining why.</li>
<li>Security and performance where relevant.</li></ol>
<p>Be kind and specific; ask questions rather than issue commands; separate blocking issues from nits; approve when it's better than before, not when it's perfect. Let formatters and linters (Ruff, Black, Prettier) handle style automatically.</p>
<h3>Publishing your own</h3>
<p>Package it (<code>pyproject.toml</code>), write a clear README with a quick example, add tests and CI, pick a license, archive releases with a DOI (Zenodo) so papers can cite exact versions, and add a <code>CITATION.cff</code>.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>You want others to freely use your analysis library, including commercially. Which license family?</p><details><summary>Show solution</summary><p>Permissive: MIT, BSD-3 or Apache-2.0 (the last adds an explicit patent grant).</p></details></div>
<div class="prob"><p>Rewrite this review comment constructively: "This is wrong, use a dict."</p><details><summary>Show solution</summary><p>"Lookup here is O(n) per item since <code>ids</code> is a list, which could get slow on full datasets. Would a set or dict keyed by ID work? Happy to discuss."</p></details></div>
<div class="prob"><p>What makes a good bug report?</p><details><summary>Show solution</summary><p>Versions and environment, minimal code that reproduces it, expected vs actual behaviour, full error messages.</p></details></div>
</div>
''', ['d6-18', 'd6-19'])
