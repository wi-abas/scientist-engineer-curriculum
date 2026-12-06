import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

def P(*items):
    out = '<h2>Practice</h2><div class="probs">'
    for q, a in items:
        out += f'<div class="prob"><p>{q}</p><details><summary>Show solution</summary><p>{a}</p></details></div>'
    return out + '</div>'

add('d12-11', 'Foundation', r'''
<p>Git tracks versions of your work; GitHub (or GitLab) hosts repositories and adds collaboration: issues, pull requests, reviews and automation. The concepts are in the version control lesson; this one is the practical day-to-day workflow.</p>
<h2>Core ideas</h2>
<h3>Daily commands</h3>
''' + C('''
git clone https://github.com/lab/project.git && cd project
git switch -c feature/normalisation        # branch for this piece of work
git status                                  # what changed
git add -p                                  # stage changes hunk by hunk (review as you go)
git commit -m "Normalise counts by library size"
git push -u origin feature/normalisation    # publish the branch
# open a pull request, get review, merge, then:
git switch main && git pull && git branch -d feature/normalisation
''') + r'''
<h3>Collaboration workflow</h3>
<p>Branch per feature or experiment → commit small, logical changes → push → <b>pull request</b> with a description of what and why → review and discussion → automated checks pass → merge (squash merge keeps history tidy). For projects you don't have write access to, <b>fork</b> first, then open a pull request from your fork.</p>
<p>Handle conflicts by editing the marked regions to the correct result, then <code>git add</code> and continue. <code>git pull --rebase</code> keeps a linear history for your own branches. Never rewrite history that others have pulled.</p>
<h3>Repository hygiene</h3>
<ul><li><code>.gitignore</code> for data, outputs, caches, environments, secrets. If a secret is ever committed, rotate it: history keeps it.</li>
<li>A good README (what it does, install, quick start, citation), LICENSE, CONTRIBUTING and a tag or release for each published result.</li>
<li>Large files: Git LFS or data repositories (Zenodo, Figshare), not Git itself.</li>
<li>Issues to track bugs and tasks; link commits to issues (<code>Fixes #42</code>); projects or milestones for planning.</li></ul>
<h3>Automation (CI)</h3>
<p>GitHub Actions runs workflows on push or pull request: tests, linting, formatting, building documentation, publishing packages or containers.</p>
''' + C('''
# .github/workflows/test.yml
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: "3.12"}
      - run: pip install -e ".[dev]" && pytest -q && ruff check .
''') + P(('You committed an API key yesterday and pushed it. Steps?', 'Revoke and rotate the key immediately, remove it from the code, then purge history (filter-repo) and force-push if necessary; assume it is compromised.'),
('Why squash-merge a branch with 30 messy commits?', 'It puts one clear, reviewable change on the main branch, keeping history readable and bisectable.'),
('How do you contribute to a repository you cannot push to?', 'Fork it, branch, commit, push to your fork, and open a pull request upstream.')), ['d6-18', 'd6-28'])

add('d12-12', 'Foundation', r'''
<p>Shell scripting turns repeated command-line work into reproducible, automated pipelines. It's the glue of bioinformatics and scientific computing, and the language of cluster job scripts.</p>
<h2>Core ideas</h2>
<h3>Script anatomy</h3>
''' + C('''
#!/usr/bin/env bash
set -euo pipefail          # exit on error, on unset variables, and on pipeline failures
IFS=$'\\n\\t'

usage() { echo "usage: $0 -i INPUT_DIR -o OUT_DIR [-t THREADS]"; exit 1; }
THREADS=4
while getopts "i:o:t:" opt; do
  case $opt in
    i) IN=$OPTARG ;; o) OUT=$OPTARG ;; t) THREADS=$OPTARG ;; *) usage ;;
  esac
done
[[ -z "${IN:-}" || -z "${OUT:-}" ]] && usage
mkdir -p "$OUT"

for fq in "$IN"/*_R1.fastq.gz; do
  sample=$(basename "$fq" _R1.fastq.gz)
  echo "[$(date +%F_%T)] processing $sample" >&2
  if [[ -s "$OUT/$sample.done" ]]; then continue; fi     # resumable
  salmon quant -i index -l A -1 "$fq" -2 "${fq/_R1/_R2}" \
               -p "$THREADS" -o "$OUT/$sample" && touch "$OUT/$sample.done"
done
''') + r'''
<p><code>set -euo pipefail</code> is the single most valuable line: without it, scripts continue happily after failures and produce silently wrong results. Always quote <code>"$variables"</code> (spaces in filenames break unquoted ones).</p>
<h3>Building blocks</h3>
<p>Variables and command substitution <code>$(...)</code>, conditionals <code>[[ ... ]]</code>, loops, functions, arrays, exit codes (<code>$?</code>), redirection (<code>&gt;</code>, <code>&gt;&gt;</code>, <code>2&gt;&amp;1</code>), pipes, <code>xargs -P</code> and GNU <code>parallel</code> for running jobs concurrently, <code>trap</code> for cleanup, and here-documents.</p>
<h3>Text-processing tools</h3>
<p><code>grep</code> (search, with <code>-E</code> for regex, <code>-v</code> invert, <code>-c</code> count), <code>sed</code> (substitute: <code>sed 's/old/new/g'</code>), <code>awk</code> (column-wise processing: <code>awk -F'\t' '$3 &gt; 10 {sum += $5} END {print sum}'</code>), <code>cut</code>, <code>sort</code>, <code>uniq -c</code>, <code>join</code>, <code>tr</code>, <code>jq</code> for JSON. These handle files too large for memory, streaming line by line.</p>
<h3>Scheduling and clusters</h3>
<p><code>cron</code> for periodic jobs; Slurm on clusters (<code>sbatch</code> scripts with resource directives, <code>--array</code> for many similar tasks, <code>squeue</code>, <code>sacct</code>). For anything with multiple steps and dependencies, graduate from bash to a workflow manager (Snakemake, Nextflow): you get resumability, parallelism, containers and provenance for free.</p>
<h3>Quality</h3>
<p>Run <code>shellcheck</code> on every script (it catches most quoting and portability bugs), test with a tiny dataset first, log to stderr with timestamps, and make scripts idempotent so reruns are safe.</p>
''' + P(('Why does <code>set -e</code> matter in a pipeline script?', 'Without it, a failing step is ignored and later steps run on missing or partial files, producing silently wrong results.'),
('Count how many lines in a TSV have more than 100 in column 4.', '<code>awk -F\'\\t\' \'$4 &gt; 100\' file.tsv | wc -l</code>'),
('When should you stop writing bash and use Snakemake or Nextflow?', 'As soon as you have several dependent steps, want to resume after failures, parallelise across samples or a cluster, or need reproducible environments per step.')), ['d6-4'])

add('d12-13', 'Core', r'''
<p>SQL queries relational databases; PostgreSQL is the most capable open-source one. For datasets that outgrow spreadsheets and CSV files, or that several people share, a database gives speed, integrity and concurrent access. The SQL language lesson covers syntax; this one is about using it in practice.</p>
<h2>Core ideas</h2>
<h3>Choosing a database</h3>
<p><b>SQLite</b>: a single file, no server, perfect for local projects and shipping data with an analysis. <b>PostgreSQL</b>: a full server for shared, concurrent, production use. <b>DuckDB</b>: in-process analytics that queries Parquet and CSV files directly at high speed, ideal for data science (think "SQLite for analytics").</p>
''' + C('''
import duckdb
duckdb.sql("""
  SELECT tissue, count(*) AS n, avg(log(tpm + 1)) AS mean_log
  FROM 'data/*.parquet'
  WHERE quality > 7
  GROUP BY tissue ORDER BY mean_log DESC
""").df()                      # straight to a pandas DataFrame
''') + r'''
<h3>Designing a schema</h3>
<p>Give every table a primary key; use foreign keys to enforce relationships; choose correct types (<code>timestamptz</code>, <code>numeric</code> for exact decimals, <code>jsonb</code> for semi-structured data, arrays, <code>enum</code>); add <code>NOT NULL</code>, <code>UNIQUE</code> and <code>CHECK</code> constraints so bad data can't enter. Constraints are cheaper than cleaning later.</p>
<h3>Performance</h3>
<p>Index the columns you filter and join on; <code>EXPLAIN ANALYZE</code> shows the real query plan and where time goes. Avoid <code>SELECT *</code> in production code, batch inserts (<code>COPY</code> is far faster than many <code>INSERT</code>s), and use connection pooling. For analytics over hundreds of millions of rows, columnar engines (DuckDB, ClickHouse, BigQuery) beat row stores.</p>
<h3>Using databases from Python</h3>
<p><code>psycopg</code> (PostgreSQL driver), SQLAlchemy (connections, Core and ORM), <code>pandas.read_sql</code> / <code>to_sql</code>, Polars and DuckDB readers. Always use <b>parameterised queries</b>, never string formatting (SQL injection, and it breaks on quotes).</p>
''' + C('''
import sqlalchemy as sa, pandas as pd
engine = sa.create_engine("postgresql+psycopg://user:pw@host/db")
df = pd.read_sql(sa.text("SELECT * FROM samples WHERE tissue = :t"),
                 engine, params={"t": "liver"})
''') + r'''
<h3>Postgres extras</h3>
<p>Window functions and CTEs for complex analytics, full-text search, <b>PostGIS</b> (geospatial), <b>pgvector</b> (embedding similarity search for RAG), TimescaleDB (time series), JSON support, materialised views, transactions and row-level security. Back up (<code>pg_dump</code>), version your schema with migrations (Alembic, Flyway), and keep credentials in environment variables or a secrets manager.</p>
''' + P(('A query on 50 million rows filtering by <code>sample_id</code> takes minutes. First thing to try?', 'Add an index on <code>sample_id</code> and check the plan with <code>EXPLAIN ANALYZE</code>.'),
('Why use DuckDB rather than loading 40 GB of Parquet into pandas?', 'It queries files directly, out of core and multi-threaded, so you never need the whole dataset in RAM.'),
('Why parameterise queries?', 'It prevents SQL injection and handles quoting and types correctly.')), ['d6-15', 'd12-3'])

add('d12-14', 'Core', r'''
<p>Docker packages software with its dependencies so it runs identically anywhere. For science it solves the "it worked last year on my laptop" problem, and it's how analyses are shipped to clusters, clouds and collaborators. The containers lesson covers the concepts; this one is practical usage.</p>
<h2>Core ideas</h2>
<h3>A scientific Dockerfile</h3>
''' + C('''
FROM mambaorg/micromamba:1.5-jammy
COPY env.yaml /tmp/env.yaml
RUN micromamba install -y -n base -f /tmp/env.yaml && micromamba clean --all --yes
WORKDIR /work
COPY src/ ./src/
ENV MPLBACKEND=Agg PYTHONUNBUFFERED=1
ENTRYPOINT ["python", "-m", "src.pipeline"]
''') + C('''
docker build -t lab/rnaseq:1.2 .
docker run --rm -v "$PWD/data:/work/data" -v "$PWD/out:/work/out" \
           -u $(id -u):$(id -g) lab/rnaseq:1.2 --input /work/data --out /work/out
docker run --rm --gpus all -it pytorch/pytorch:2.4.0-cuda12.1-cudnn9-runtime python
''') + r'''
<h3>Practical rules</h3>
<ul><li><b>Pin versions</b> everywhere: base image tags (never <code>latest</code>), package versions, conda lock files. An unpinned image is not reproducible.</li>
<li>Order layers from least to most frequently changed (dependencies before code) so the cache helps.</li>
<li>Keep images small: slim bases, clean caches, multi-stage builds, <code>.dockerignore</code>.</li>
<li>Don't bake data or secrets into images; mount data as volumes and pass secrets as environment variables or mounts.</li>
<li>Run as a non-root user (and <code>-u $(id -u)</code> so output files aren't owned by root).</li>
<li>Tag images meaningfully and push to a registry (Docker Hub, GitHub Container Registry, Quay); record the image digest in your methods.</li></ul>
<h3>Compose and orchestration</h3>
<p><code>docker compose</code> runs multi-container setups (app + database + cache) from one YAML file: ideal for development. Kubernetes runs containers across clusters in production.</p>
<h3>On HPC: Apptainer</h3>
<p>Clusters usually forbid Docker (it needs root) and use <b>Apptainer/Singularity</b>, which runs unprivileged and reads Docker images directly: <code>apptainer exec docker://lab/rnaseq:1.2 python script.py</code>. Workflow managers (Nextflow, Snakemake) can run each step in its own container automatically, which is the cleanest way to make a pipeline reproducible.</p>
<h3>Alternatives</h3>
<p>conda/mamba environments with lock files are lighter and often enough; <code>uv</code> and <code>pixi</code> give fast, reproducible Python environments; use containers when you need system-level dependencies, exact reproducibility or deployment.</p>
''' + P(('Why avoid <code>FROM python:latest</code>?', 'The image changes over time, so builds are not reproducible; pin a specific version tag or digest.'),
('Your container writes files owned by root on the host. Fix?', 'Run with <code>-u $(id -u):$(id -g)</code> and create a non-root user in the image.'),
('How do you run a Docker-built pipeline on a cluster that bans Docker?', 'Use Apptainer/Singularity, which can pull and run the same Docker image without root.')), ['d6-24', 'd12-12'])

add('d12-15', 'Foundation', r'''
<p>Your editor is where you spend most of your working hours. Learning one well, with its debugger, refactoring tools and extensions, pays for itself many times over. VS Code is the most common choice; the same ideas apply to PyCharm, Neovim, RStudio or Positron.</p>
<h2>Core ideas</h2>
<h3>What a good IDE gives you</h3>
<ul><li><b>Language intelligence:</b> completion, go-to-definition, find-references, inline documentation, type checking as you type (Pylance, mypy, ruff).</li>
<li><b>Debugger:</b> breakpoints, step in/over/out, watch expressions, inspect variables, conditional breakpoints, and post-mortem debugging. Far faster than print statements for anything non-trivial.</li>
<li><b>Integrated terminal, Git and notebooks:</b> diff, stage, resolve conflicts and run notebooks without leaving the editor.</li>
<li><b>Remote development:</b> edit locally while code runs on a server, cluster or container (VS Code Remote SSH, Dev Containers): essential for GPU and big-data work.</li>
<li><b>Refactoring:</b> rename a symbol everywhere, extract a function, organise imports.</li></ul>
<h3>Configuration worth doing once</h3>
<p>Format on save (<code>ruff format</code> or Black for Python), lint on save, select the right interpreter or environment per project, a <code>.editorconfig</code> for shared conventions, workspace settings committed to the repository so the team shares them, and snippets for boilerplate you type often.</p>
''' + C('''
// .vscode/settings.json
{
  "python.defaultInterpreterPath": ".venv/bin/python",
  "editor.formatOnSave": true,
  "editor.rulers": [88],
  "[python]": {"editor.defaultFormatter": "charliermarsh.ruff"},
  "files.trimTrailingWhitespace": true
}
''') + r'''
<h3>Keyboard fluency</h3>
<p>Learn the command palette, multi-cursor editing, go-to-file and go-to-symbol, search across the project with regex, and integrated test running. A handful of shortcuts removes most friction.</p>
<h3>AI assistance in the editor</h3>
<p>Inline completion and chat (Copilot, Claude Code, Cursor, Continue) genuinely speed up boilerplate, tests and unfamiliar APIs. Treat suggestions as drafts: read every line, run the tests, and be sceptical of code that calls functions you haven't verified exist. Check your institution's policy before sending proprietary or patient data to a hosted model.</p>
''' + P(('Why use a debugger rather than print statements for a logic error in a loop?', 'You can inspect all state at any iteration, change values, and step through the real execution path without editing and rerunning code.'),
('How do you work on a dataset that only exists on a GPU server?', 'Use remote development (Remote SSH or Dev Containers): the editor runs locally, the code and data stay on the server.'),
('Why commit workspace settings to the repository?', 'Everyone gets the same formatter, linter and interpreter conventions, avoiding noisy diffs and environment mismatches.')), ['d6-19', 'd12-11'])
