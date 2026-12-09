import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-4', 'Foundation', r'''
<p>Almost all scientific computing, servers, clusters and cloud machines run Linux, and you'll drive them from a command line. Fluency in the shell lets you inspect huge files instantly, automate repetitive work and run jobs remotely.</p>
<h2>Core ideas</h2>
<h3>The file system and navigation</h3>
<p>One tree rooted at <code>/</code>. Your home is <code>~</code>. Paths are absolute (<code>/home/ana/data</code>) or relative (<code>../data</code>; <code>.</code> is here, <code>..</code> is up one).</p>
''' + C('''
pwd                  # where am I?
ls -lh               # list, long format, human-readable sizes
cd ~/projects/rnaseq
mkdir -p results/plots
cp raw.csv backup.csv; mv old.txt archive/; rm -i junk.tmp
''') + r'''
<h3>Looking at data</h3>
''' + C('''
head -n 5 reads.fastq        # first lines
tail -f train.log            # follow a growing log
less big.txt                 # scroll (q to quit)
wc -l samples.csv            # count lines
grep -c "ERROR" app.log      # count matching lines
cut -d, -f2,5 data.csv | sort | uniq -c | sort -rn | head
''') + r'''
<h3>Pipes and redirection: the Unix philosophy</h3>
<p>Small tools that do one thing, connected by pipes <code>|</code> that feed one program's output into the next. <code>&gt;</code> writes output to a file, <code>&gt;&gt;</code> appends, <code>2&gt;</code> redirects errors, <code>&lt;</code> reads input from a file. The last line above counts the most common values in column 2 of a CSV in one line, on files too big to open in a spreadsheet.</p>
<!--fig-->
<h3>Permissions</h3>
<p><code>ls -l</code> shows <code>-rwxr-x---</code>: read/write/execute for owner, group, others. <code>chmod +x script.sh</code> makes a script executable; <code>sudo</code> runs a command as administrator (use sparingly).</p>
<h3>Processes and remote work</h3>
''' + C('''
top / htop                   # what's running, CPU and memory
ps aux | grep python
kill 12345
ssh ana@cluster.example.org  # log in remotely
scp results.tar.gz ana@server:~/   # copy files over SSH
rsync -avz data/ server:data/      # sync, resumable
tmux                         # sessions that survive disconnects
''') + r'''
<h3>Environment and packages</h3>
<p><code>PATH</code> lists the directories searched for commands. <code>export VAR=value</code> sets environment variables. Packages come from <code>apt</code> (Debian/Ubuntu) or <code>dnf</code>; for scientific work, use conda/mamba or Python virtual environments so projects don't conflict.</p>
<h3>Searching and finding</h3>
<p><code>find . -name "*.csv" -mtime -7</code> (CSV files changed in the last week); <code>grep -rn "def train" src/</code> (search code recursively); <code>du -sh *</code> (what's using disk space).</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>How many reads are in a gzipped FASTQ file?</p>
<p>Each read takes 4 lines: <code>zcat sample.fastq.gz | wc -l</code> then divide by 4, or in one go: <code>echo $(( $(zcat sample.fastq.gz | wc -l) / 4 ))</code>.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Show the 10 largest files in the current directory tree.</p><details><summary>Show solution</summary><p><code>find . -type f -exec du -h {} + | sort -rh | head -10</code></p></details></div>
<div class="prob"><p>Save both the output and the errors of <code>python run.py</code> into <code>log.txt</code>.</p><details><summary>Show solution</summary><p><code>python run.py &gt; log.txt 2&gt;&amp;1</code></p></details></div>
<div class="prob"><p>Count unique values in the third tab-separated column of <code>genes.tsv</code>, skipping the header.</p><details><summary>Show solution</summary><p><code>tail -n +2 genes.tsv | cut -f3 | sort -u | wc -l</code></p></details></div>
<div class="prob"><p>What does <code>chmod 750 run.sh</code> mean?</p><details><summary>Show solution</summary><p>Owner rwx (7), group r-x (5), others nothing (0).</p></details></div>
</div>
''', ['d6-3'])

