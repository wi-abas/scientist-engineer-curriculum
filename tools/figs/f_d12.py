from dg import *

F = {}
F['d12-1'] = compare([('Code cell', ['Python you run with Shift+Enter', 'Output appears below']), ('Markdown cell', ['Notes, headings, equations', 'Explains the analysis']), ('Kernel', ['Keeps variables in memory', 'Restart and run all to check order'])],
                     'A Jupyter notebook is cells plus a kernel. Cells can run out of order, so always restart and run everything before trusting a result.')
F['d12-2'] = bars([('Pure Python loop', 100), ('NumPy vectorised', 1)], 'Rough relative run time for the same arithmetic on a million numbers. NumPy runs the loop in compiled C, often about 100 times faster.', unit='×', hl=(0,))
F['d12-3'] = flow([('Read', 'pd.read_csv()'), ('Filter', 'df[df.age > 30]'), ('Group', 'df.groupby("site")'), ('Aggregate', '.mean(), .count()'), ('Output', 'tidy table or plot')],
                  'Most data-frame work is a chain of these steps. Polars runs the same ideas faster and lazily.')
F['d12-4'] = layers([('Figure', 'the whole canvas · fig'), ('Axes', 'one plot area with its own coordinates · ax'), ('Artists', 'lines, points, text, ticks drawn on the axes')],
                    'The Matplotlib object model. Use fig, ax = plt.subplots() and call methods on ax for full control.')
F['d12-5'] = flow([('Define symbols', 'x = symbols("x")'), ('Build expression', 'x**2 − 4'), ('Manipulate', 'solve, diff, integrate, simplify'), ('Exact result', '[−2, 2]'), ('lambdify', 'turn into a fast numeric function')],
                  'SymPy does algebra exactly; lambdify hands the result to NumPy when you need numbers.')
F['d12-6'] = cycle([('Forward pass', 'pred = model(x)'), ('Loss', 'loss_fn(pred, y)'), ('Backward pass', 'loss.backward()'), ('Update', 'optimizer.step()'), ('Reset gradients', 'optimizer.zero_grad()')],
                   'The PyTorch training loop. Autograd records the forward pass so backward() can compute every gradient.', center='repeat per batch')
F['d12-7'] = flow([('Split', 'train_test_split'), ('Pipeline', 'scaler + model'), ('fit()', 'on training data'), ('predict()', 'on test data'), ('Score', 'cross_val_score, metrics')],
                  'scikit-learn gives every model the same fit / predict interface, so swapping algorithms is a one-line change.')
F['d12-8'] = compare([('Seq', ['Sequence object', 'reverse_complement(), translate()']), ('SeqIO', ['Read and write files', 'FASTA, FASTQ, GenBank']), ('Entrez', ['Query NCBI databases', 'Set your email first']), ('PDB', ['Parse 3-D structures', 'Atoms, residues, chains'])],
                     'The parts of Biopython you will use most.')
F['d12-9'] = raw('''
<rect x="180" y="70" width="280" height="150" rx="4" class="a"/><text x="320" y="140" class="t h" text-anchor="middle">X</text><text x="320" y="160" class="m" text-anchor="middle">cells × genes matrix</text>
<rect x="60" y="70" width="110" height="150" rx="4" class="b"/><text x="115" y="140" class="t h" text-anchor="middle">obs</text><text x="115" y="160" class="m" text-anchor="middle">per-cell metadata</text>
<rect x="180" y="10" width="280" height="50" rx="4" class="b"/><text x="320" y="32" class="t h" text-anchor="middle">var</text><text x="320" y="49" class="m" text-anchor="middle">per-gene metadata</text>
<rect x="470" y="70" width="110" height="150" rx="4" class="b"/><text x="525" y="132" class="t h" text-anchor="middle">obsm</text><text x="525" y="150" class="m" text-anchor="middle">PCA, UMAP</text><text x="525" y="165" class="m" text-anchor="middle">coordinates</text>
<text x="320" y="245" class="m" text-anchor="middle">plus layers (raw counts), uns (unstructured results)</text>
''', 640, 255, 'The AnnData object Scanpy is built on. Rows (obs) are cells, columns (var) are genes, and every annotation stays aligned with the matrix when you subset it.')
F['d12-10'] = compare([('Base R', ['Vectors, data frames', 'Statistics built in']), ('tidyverse', ['dplyr, ggplot2', 'Readable data pipelines']), ('Bioconductor', ['Genomics packages', 'DESeq2, edgeR, SummarizedExperiment'])],
                      'R for biology: the language, the tidy data toolkit, and the genomics ecosystem.')
F['d12-11'] = flow([('main', 'stable'), ('git switch -c feature', 'new branch'), ('commit, commit', 'work in small steps'), ('push + pull request', 'review on GitHub'), ('merge into main', '')],
                   'The feature-branch workflow: main always works, and each change arrives through a reviewed pull request.')
F['d12-12'] = grid(['ls, cd, pwd', 'cp, mv, mkdir', 'cat, head, less', 'grep', 'find', 'chmod', '| and >'], ['Does'],
                   [['list, move around, show where you are'], ['copy, move/rename, make folders'], ['show file contents'], ['search text'], ['search for files'], ['change permissions'], ['pipe output on, write it to a file']],
                   'The commands that cover most shell work. Put a sequence in a .sh file with set -euo pipefail and you have a script.')
F['d12-13'] = flow([('FROM', 'which tables'), ('WHERE', 'filter rows'), ('GROUP BY', 'form groups'), ('HAVING', 'filter groups'), ('SELECT', 'pick columns'), ('ORDER BY', 'sort')],
                   'The order SQL actually runs a query, which differs from the order you write it. That is why SELECT aliases cannot be used in WHERE.')
F['d12-14'] = flow([('Dockerfile', 'recipe'), ('docker build', ''), ('Image', 'frozen, shareable'), ('docker run', ''), ('Container', 'running instance')],
                   'Docker in one line: a recipe builds an image, and an image runs as any number of containers.')
F['d12-15'] = hub('IDE', ['Editor with autocomplete', 'Debugger: breakpoints', 'Integrated terminal', 'Git integration', 'Linting and formatting', 'Extensions, remote dev'],
                  'What an IDE like VS Code adds over a plain text editor.')
F['d12-16'] = flow([('Sketch', '2-D profile'), ('Constrain', 'dimensions, relations'), ('Feature', 'extrude, revolve, cut'), ('Assemble', 'mate parts together'), ('Drawing / export', 'PDF drawing, STL, STEP')],
                   'Parametric CAD: change a dimension and everything downstream updates.')
F['d12-17'] = flow([('Schematic editor', ''), ('Assign footprints', ''), ('PCB editor', 'place, route'), ('DRC', 'design rule check'), ('Plot Gerbers', 'send to manufacturer')],
                   'The KiCad workflow, matching the general PCB process.')
F['d12-18'] = compare([('.op', ['DC operating point', 'Bias voltages and currents']), ('.dc', ['Sweep a source', 'Transfer curves']), ('.ac', ['Small-signal frequency response', 'Bode plots']), ('.tran', ['Time-domain simulation', 'Waveforms over time'])],
                      'The four main SPICE analyses. Simulate before you build, then compare with measurements.')
F['d12-19'] = raw('''
<rect x="20" y="90" width="150" height="50" rx="8" class="a"/><text x="95" y="120" class="t h" text-anchor="middle">camera node</text>
<rect x="245" y="90" width="150" height="50" rx="8" class="b"/><text x="320" y="113" class="t h" text-anchor="middle">/image</text><text x="320" y="129" class="m" text-anchor="middle">topic</text>
<rect x="470" y="40" width="150" height="50" rx="8" class="a"/><text x="545" y="70" class="t h" text-anchor="middle">detector node</text>
<rect x="470" y="140" width="150" height="50" rx="8" class="a"/><text x="545" y="170" class="t h" text-anchor="middle">recorder node</text>
<line x1="172" y1="115" x2="241" y2="115" class="al" marker-end="AARROW"/><text x="206" y="106" class="m" text-anchor="middle">publish</text>
<line x1="397" y1="108" x2="466" y2="72" class="al" marker-end="AARROW"/><line x1="397" y1="122" x2="466" y2="158" class="al" marker-end="AARROW"/><text x="430" y="86" class="m" text-anchor="end">subscribe</text>
''', 640, 210, 'ROS 2 nodes communicate through named topics. Publishers and subscribers never need to know about each other, so you can add or swap nodes freely.')
F['d12-20'] = compare([('PubMed', ['Biomedical literature', 'Free, MeSH terms']), ('Google Scholar', ['Broadest coverage', 'Citation counts, less filtering']), ('arXiv / bioRxiv', ['Preprints', 'Newest work, not yet peer reviewed']), ('Scopus / Web of Science', ['Curated, citation analysis', 'Usually via an institution'])],
                      'Where to search, and what you get from each.')
F['d12-21'] = flow([('Open notebook', 'Colab in the browser'), ('Runtime → GPU', 'change runtime type'), ('Check', 'torch.cuda.is_available()'), ('Mount Drive', 'save data and checkpoints'), ('Train', 'sessions time out, so checkpoint often')],
                   'Getting a free or cheap GPU in a cloud notebook.')
F['d12-22'] = flow([('Run experiment', ''), ('Log', 'parameters, metrics, code version'), ('Store artifacts', 'model files, plots'), ('Compare runs', 'dashboards'), ('Pick and register', 'the best model')],
                   'Experiment tracking (MLflow, Weights & Biases): never lose track of which settings produced which result.')
