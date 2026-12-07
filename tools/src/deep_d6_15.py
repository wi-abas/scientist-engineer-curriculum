import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-15', 'Core', r'''
<p>A clinical study keeps everything in one big spreadsheet: one row per lab result, with the patient's name, date of birth and address copied into every row. Patient 17 moves house. Someone updates her address in three of her forty rows. Now the spreadsheet holds two addresses for one person, and nobody can say which is right. A second problem: finding all results above a threshold for patients over 60 means scrolling, filtering and copying by hand, and the file takes a minute to open. Databases were invented to fix exactly these two problems: store each fact <em>once</em> so it can't contradict itself, and let anyone ask precise questions of millions of rows in milliseconds. SQL, the language for asking those questions, is fifty years old and still one of the most useful skills in data work.</p>

<h2>Core ideas</h2>

<h3>1. Tables, keys and relations</h3>
<p>A <b>relational database</b> stores data in <b>tables</b> (also called relations): each row is one thing, each column one attribute of it, and every value in a column has the same type. The fix for the spreadsheet is to split it by <em>kind of thing</em>. A <code>patients</code> table has one row per patient, holding name, birth date and address exactly once. A <code>results</code> table has one row per lab result, holding the test, value and date, plus a column <code>patient_id</code> saying whose result it is. Now the address lives in one place; changing it once changes it everywhere.</p>
<p>Two kinds of column make this work. A <b>primary key</b> is a column whose value is unique to each row and never changes, such as <code>patients.id</code>; it is the row's identity. A <b>foreign key</b> is a column in one table that holds primary-key values of another, such as <code>results.patient_id</code>. The database can enforce that every foreign key points to an existing row, so a result can never belong to a patient who doesn't exist. Splitting data this way so each fact is stored once is called <b>normalisation</b>.</p>

<h3>2. Asking questions: the shape of a query</h3>
<p>SQL (Structured Query Language) is <b>declarative</b>: you describe the result you want, and the database works out how to compute it. A typical query:</p>
''' + C('''
SELECT tissue, COUNT(*) AS n, AVG(rin) AS mean_rin
FROM samples
WHERE rin >= 7
GROUP BY tissue
HAVING COUNT(*) > 10
ORDER BY n DESC
LIMIT 5;
''') + r'''
<p>It reads top to bottom in English, but it is <em>evaluated</em> in a different order, and knowing that order explains most beginner errors:</p>
<ol><li><code>FROM samples</code>: start with all rows of the table.</li>
<li><code>WHERE rin &gt;= 7</code>: keep only rows passing the test (RIN is an RNA quality score).</li>
<li><code>GROUP BY tissue</code>: sort the surviving rows into one bucket per tissue.</li>
<li><code>HAVING COUNT(*) &gt; 10</code>: keep only buckets with more than 10 rows.</li>
<li><code>SELECT</code>: compute one output row per bucket: the tissue, the count, the mean.</li>
<li><code>ORDER BY n DESC</code>, then <code>LIMIT 5</code>: sort and keep the top 5.</li></ol>
<p>So <code>WHERE</code> filters individual rows <em>before</em> grouping and cannot use aggregates like <code>COUNT</code>, because the groups don't exist yet; <code>HAVING</code> filters groups <em>after</em>. And an alias defined in <code>SELECT</code> (like <code>n</code>) can be used in <code>ORDER BY</code> but not in <code>WHERE</code>, which runs earlier.</p>

<h3>3. Joins: putting the pieces back together</h3>
<p>Normalisation splits data apart; a <b>join</b> recombines it for a question. Conceptually, a join pairs every row of one table with every row of the other and keeps the pairs where the condition holds:</p>
''' + C('''
SELECT p.id, p.age, r.test, r.value
FROM patients p
JOIN results r ON r.patient_id = p.id;
''') + r'''
<p>Suppose patients has 3 rows (ids 1, 2, 3) and results has 4 rows: two for patient 1, one for patient 2, one for patient 9 (a data-entry error). An <b>inner join</b> (plain <code>JOIN</code>) keeps only matching pairs: 3 rows (two for patient 1, one for patient 2). Patient 3, who has no results, disappears, and so does the orphan result for patient 9. A <b>left join</b> keeps every row of the left table, filling the right side with <code>NULL</code> (the SQL marker for "no value") where nothing matches: 4 rows, including patient 3 with NULL test and value.</p>
<p>Watch the row counts. Joining patients to results, then to medications, gives one row per (result, medication) pair for each patient: 10 results and 5 medications become 50 rows, and any sum over results is now five times too large. This "fan-out" is the most common source of silently wrong SQL numbers.</p>

<h3>4. Indexes: why a lookup in a billion rows is instant</h3>
<p>Without help, <code>WHERE patient_id = 4711</code> must read every row: a <b>full table scan</b>, $O(n)$ work. An <b>index</b> is a separate sorted structure, usually a <b>B-tree</b>, mapping column values to row locations. A B-tree node holds hundreds of keys, so each level narrows the search by a factor of a few hundred. With 500 keys per node, three levels cover $500^3=1.25\times10^8$ rows, and four cover $6\times10^{10}$. A lookup then reads 3 or 4 blocks instead of a hundred million rows: $O(\log n)$.</p>
<p>Indexes are not free: each one takes disk space, and every insert or update must also update every index on the table. So index the columns you filter and join on, not everything. Prefix a query with <code>EXPLAIN</code> to see the <b>query plan</b>, the database's chosen strategy, and check whether it uses an index or scans.</p>

<h3>5. Transactions and ACID</h3>
<p>Moving 100 units of stock from freezer A to freezer B takes two updates: subtract from A, add to B. If the power fails between them, 100 units vanish. A <b>transaction</b> groups statements so they succeed or fail as a unit:</p>
''' + C('''
BEGIN;
UPDATE stock SET qty = qty - 100 WHERE freezer = 'A';
UPDATE stock SET qty = qty + 100 WHERE freezer = 'B';
COMMIT;      -- or ROLLBACK; to undo both
''') + r'''
<p>Databases promise four properties, <b>ACID</b>. <b>Atomicity</b>: all or nothing. <b>Consistency</b>: constraints (<code>NOT NULL</code>, <code>UNIQUE</code>, <code>CHECK (qty &gt;= 0)</code>, foreign keys) hold after every transaction. <b>Isolation</b>: concurrent transactions don't see each other's half-finished work. <b>Durability</b>: once committed, the change survives a crash. How does durability work? Before changing the data files, the database appends a description of the change to a <b>write-ahead log</b> and forces it to disk. After a crash it replays committed log entries and discards uncommitted ones.</p>

<h3>6. Window functions</h3>
<p>Grouping collapses rows. Sometimes you want a per-group calculation while keeping every row, for example each gene's rank within its sample. <b>Window functions</b> do this:</p>
''' + C('''
SELECT gene, sample, tpm,
       RANK() OVER (PARTITION BY sample ORDER BY tpm DESC) AS rank_in_sample
FROM expression;
''') + r'''
<p><code>PARTITION BY</code> defines the groups, <code>ORDER BY</code> the order within each; the function sees the whole partition but outputs one value per row. Running totals (<code>SUM(x) OVER (ORDER BY date)</code>) and moving averages work the same way.</p>

<h3>7. Choosing a database, and using it safely</h3>
<p><b>SQLite</b> is a single file with zero setup, ideal for local projects and apps. <b>PostgreSQL</b> is the standard server database, with extensions for geospatial data (PostGIS), vectors (pgvector) and time series. <b>DuckDB</b> runs inside your Python process and queries Parquet and CSV files directly, very fast for analysis.</p>
<p>From code, always use <b>parameterised queries</b>: send the SQL with placeholders and the values separately. Never build SQL by pasting user input into a string. If a name field contains <code>' OR '1'='1</code>, pasting it into <code>WHERE name = '...'</code> turns the condition into "always true" and returns every row. This <b>SQL injection</b> is among the most exploited bugs on the web. With placeholders, the database treats the input purely as a value, never as SQL.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: counting with zeros</b><p>Count samples per patient, including patients with none.</p>
''' + C('''
SELECT p.id, COUNT(s.id) AS n_samples
FROM patients p
LEFT JOIN samples s ON s.patient_id = p.id
GROUP BY p.id;
''') + r'''
<p>The left join keeps patients without samples, with <code>s.id</code> NULL. <code>COUNT(s.id)</code> counts only non-NULL values, so those patients get 0. <code>COUNT(*)</code> would count the row itself and wrongly give 1.</p></div>

<div class="ex"><b>Example 2: top gene per sample</b><p>Find the most expressed gene in each sample.</p>
''' + C('''
SELECT sample, gene, tpm FROM (
  SELECT sample, gene, tpm,
         RANK() OVER (PARTITION BY sample ORDER BY tpm DESC) AS r
  FROM expression
) ranked
WHERE r = 1;
''') + r'''
<p>The window function must be computed in a subquery, because <code>WHERE</code> runs before <code>SELECT</code> and can't see <code>r</code> otherwise. Ties both get rank 1, so a sample may return two genes; use <code>ROW_NUMBER()</code> to force one.</p></div>

<div class="ex"><b>Example 3: an index in numbers</b><p>A results table has $2\times10^8$ rows. A query filters on <code>patient_id</code>. Compare scan and index.</p>
<p>Scan: read all $2\times10^8$ rows; at about $10^8$ rows per second from cache, 2 s, and much longer from disk. B-tree with 500 keys per node: $\log_{500}(2\times10^8)\approx3.1$, so 4 levels, a few block reads: well under a millisecond. For one query the scan is tolerable; for a web page making 50 such queries, it is not.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Using an aggregate in <code>WHERE</code>.</b> <code>WHERE COUNT(*) &gt; 10</code> is an error; group filters belong in <code>HAVING</code>.</p>
<p><b>Fan-out from joining two one-to-many tables.</b> Check row counts after joins; aggregate each child table separately first.</p>
<p><b>Inner join when you meant left join,</b> silently dropping rows with no match.</p>
<p><b>Comparing with <code>= NULL</code>.</b> NULL is never equal to anything, even NULL; use <code>IS NULL</code>.</p>
<p><b>Building SQL with string formatting.</b> Use placeholders.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>How does splitting a table into patients and results remove update anomalies?</li>
<li>Why can't <code>WHERE</code> use <code>COUNT(*)</code>?</li>
<li>How many rows does an inner join of a 3-row and a 4-row table return at most, and at least?</li>
<li>Why does a B-tree index with wide nodes need only 3 or 4 levels for a billion rows?</li>
<li>What does the write-ahead log make possible?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Count samples per patient, including patients with zero samples.</p><details><summary>Show solution</summary><p><code>SELECT p.id, COUNT(s.id) FROM patients p LEFT JOIN samples s ON s.patient_id = p.id GROUP BY p.id;</code> (<code>COUNT(s.id)</code> ignores NULLs, so unmatched patients get 0.)</p></details></div>
<div class="prob"><p>What's the difference between <code>WHERE</code> and <code>HAVING</code>?</p><details><summary>Show solution</summary><p><code>WHERE</code> filters rows before grouping; <code>HAVING</code> filters groups after aggregation.</p></details></div>
<div class="prob"><p>Find the top-expressed gene in each sample.</p><details><summary>Show solution</summary><p>Rank with a window function in a subquery (<code>RANK() OVER (PARTITION BY sample ORDER BY tpm DESC)</code>), then keep <code>WHERE r = 1</code> in the outer query.</p></details></div>
<div class="prob"><p>Why is <code>f"SELECT * FROM users WHERE name = '{name}'"</code> dangerous?</p><details><summary>Show solution</summary><p>A name like <code>' OR '1'='1</code> changes the query's logic. Use placeholders: <code>cur.execute("... WHERE name = %s", (name,))</code>.</p></details></div>
<div class="prob"><p>Each of 100 patients has 10 results and 4 medications. How many rows does <code>patients JOIN results JOIN medications</code> produce (joined on patient)?</p><details><summary>Show solution</summary><p>$100\times10\times4=4000$. Summing result values over this would count each result 4 times.</p></details></div>
<div class="prob"><p>Write the evaluation order of FROM, SELECT, WHERE, ORDER BY, GROUP BY, HAVING, LIMIT.</p><details><summary>Show solution</summary><p>FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY, LIMIT.</p></details></div>
<div class="prob"><p>A B-tree has 200 keys per node. How many levels are needed for $10^9$ rows?</p><details><summary>Show solution</summary><p>$200^3=8\times10^6$ is too few; $200^4=1.6\times10^9$ is enough. So 4 levels.</p></details></div>
<div class="prob"><p>Write a query for the average result value per test, only for tests with at least 50 results, highest average first.</p><details><summary>Show solution</summary><p><code>SELECT test, AVG(value) AS m FROM results GROUP BY test HAVING COUNT(*) &gt;= 50 ORDER BY m DESC;</code></p></details></div>
</div>
''', ['d6-10'])
