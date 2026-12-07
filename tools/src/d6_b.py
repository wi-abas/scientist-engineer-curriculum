import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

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
