L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-26', 'Core', r'''
<p>A particle of SARS-CoV-2, the virus behind COVID-19, is about 100 nanometres across, a thousandth of the width of a hair. It carries about 30,000 letters of RNA, roughly a hundred-thousandth of the information in one human cell's DNA. It cannot move, eat, grow or make anything by itself. Yet a single infected cell in your airway can release hundreds to thousands of new copies within a day, and in 2020 that was enough to shut down much of the world. How can something so small and so inert be so powerful? Because a virus does not need to do any of those things: it brings a set of instructions and borrows everything else from the cell it enters. This lesson follows a virus through that hijacking, explains why some viruses mutate so fast that vaccines need updating, and shows how drugs and vaccines interfere at each step.</p>

<h2>Core ideas</h2>

<h3>1. What a virus is made of</h3>
<p>A virus particle, or <b>virion</b>, has two essential parts. The first is a <b>genome</b>: a nucleic acid that may be DNA or RNA, single-stranded or double-stranded, and anywhere from about 2,000 bases (2 kilobases, kb) to over 2 million. The second is a protein shell, the <b>capsid</b>, built from many copies of one or a few proteins. Using many identical subunits is efficient: a small genome can encode one capsid protein and the copies assemble themselves into a regular shape, usually an icosahedron (a 20-faced near-sphere) or a helix. Many viruses also have an <b>envelope</b>, a lipid membrane they take from the host cell as they leave, studded with viral <b>glycoproteins</b> (proteins with sugars attached) such as the coronavirus spike or influenza haemagglutinin.</p>
<p>The envelope is a weak point. Soap breaks lipid membranes apart and alcohol disrupts them, so enveloped viruses (influenza, coronaviruses, HIV) are easily inactivated by handwashing and sanitiser. Non-enveloped viruses such as norovirus and poliovirus have only a tough protein capsid and survive alcohol, drying and stomach acid much better.</p>
<p>Viruses have no ribosomes, no energy supply and no metabolism. Outside a cell a virion is a chemically inert package. This is why antibiotics, which target bacterial ribosomes, walls and enzymes, have no effect on viruses.</p>

<h3>2. The replication cycle: every step is borrowed</h3>
<p>Every virus goes through the same logical stages, and each is a possible point of attack for a drug.</p>
<ol>
<li><b>Attachment.</b> A viral surface protein binds a specific receptor molecule on the host cell, like a key in a lock. SARS-CoV-2 spike binds ACE2, a protein on airway and gut cells; HIV's gp120 binds CD4 and then a co-receptor (CCR5 or CXCR4) found on certain immune cells. The receptor explains the virus's <b>tropism</b>, which cells, tissues and species it can infect. People born with a broken CCR5 gene on both chromosomes are highly resistant to the common strains of HIV, because the key has no lock.</li>
<li><b>Entry and uncoating.</b> The virus gets its genome inside, either by fusing its envelope with the cell membrane or by being swallowed into a bubble (endocytosis) and escaping from it. The capsid then comes apart.</li>
<li><b>Gene expression and genome replication.</b> The cell's ribosomes translate viral messenger RNA (mRNA) into viral proteins, and the genome is copied many times, partly by host enzymes and partly by enzymes the virus encodes.</li>
<li><b>Assembly.</b> New capsids form around new genomes.</li>
<li><b>Release.</b> Non-enveloped viruses typically burst the cell (lysis); enveloped viruses bud out through the membrane, wrapping themselves in it.</li>
</ol>
<p>The numbers behind spread follow from this cycle. If each infected cell releases 1,000 virions and only 1% of them successfully infect a new cell, each cell still produces 10 new infected cells per cycle. With a cycle of about 8 hours, six cycles in two days gives $10^6$ infected cells from one. The immune system is in a race against this exponential growth.</p>
<p>Not every infection is a race. Some viruses can go quiet: herpesviruses hide in nerve cells in a dormant state called <b>latency</b> and reactivate years later (cold sores, shingles). HIV writes a DNA copy of itself into the chromosomes of long-lived immune cells, and that hidden reservoir is the main obstacle to curing it. Viruses that infect bacteria, <b>bacteriophages</b>, show the same two strategies: a <b>lytic</b> cycle that makes new phages and bursts the cell, and a <b>lysogenic</b> cycle in which the phage genome sits in the bacterial chromosome and is copied with it.</p>

<h3>3. The Baltimore classification: how does it make mRNA?</h3>
<p>A cell's ribosomes only read mRNA. So the central problem for every virus is: how do I get from my genome to mRNA? In 1971 David Baltimore sorted viruses into seven classes by the answer. The convention is that mRNA is the "plus" (+) strand; its complementary copy is the "minus" (−) strand.</p>
<table><tr><th>Genome</th><th>Route to mRNA</th><th>Examples</th></tr>
<tr><td>Double-stranded DNA</td><td>Host-style transcription, usually in the nucleus</td><td>herpesviruses, adenovirus</td></tr>
<tr><td>Single-stranded DNA</td><td>Made double-stranded first, then transcribed</td><td>parvovirus</td></tr>
<tr><td>Double-stranded RNA</td><td>Viral polymerase copies the − strand into mRNA</td><td>rotavirus</td></tr>
<tr><td>+ single-stranded RNA</td><td>The genome already is mRNA</td><td>coronaviruses, polio, hepatitis C</td></tr>
<tr><td>− single-stranded RNA</td><td>Viral polymerase, carried in the virion, copies it</td><td>influenza, measles, Ebola</td></tr>
<tr><td>+ ssRNA retroviruses</td><td>Reverse transcriptase makes DNA, which integrates into the host chromosome</td><td>HIV</td></tr>
<tr><td>Partly dsDNA with RNA step</td><td>Copies its DNA via an RNA intermediate</td><td>hepatitis B</td></tr></table>
<p>This table predicts experiments. Purified RNA from a + strand virus such as poliovirus, put into a cell, starts an infection on its own, because ribosomes can read it at once. Purified RNA from a − strand virus cannot, because no cellular enzyme copies RNA from RNA; the virion has to bring its own polymerase. It also explains drug targets: an enzyme that copies RNA from RNA, or DNA from RNA (reverse transcriptase), does not exist in our cells, so blocking it hits the virus and spares us.</p>

<h3>4. Why RNA viruses evolve so fast</h3>
<p>Cellular DNA polymerases check their work ("proofreading") and make roughly one error per $10^9$ to $10^{10}$ bases copied. Most RNA virus polymerases do not proofread and make about one error per $10^4$ to $10^6$ bases. A virus with a 10,000-base genome and an error rate of $10^{-4}$ makes, on average, one mutation in every new genome. Coronaviruses are an exception: their unusually long genomes (about 30 kb) encode a proofreading enzyme that lowers the rate to near $10^{-6}$, but their vast numbers still produce many variants.</p>
<p>Combine high error rates with huge populations and short cycles, and selection acts quickly. Mutations that change the parts of surface proteins recognised by antibodies let the virus reinfect people who were immune; small, gradual changes of this kind in influenza are called <b>antigenic drift</b>, and they are why the flu vaccine is reformulated every year. Influenza's genome is split into eight separate RNA segments. If two different flu viruses infect the same cell (say a bird strain and a human strain in a pig), their segments can be shuffled into a new combination, <b>reassortment</b>. A sudden swap of a whole surface protein gene is called <b>antigenic shift</b>, and it produced the pandemics of 1957, 1968 and 2009. Most new human viral diseases are <b>zoonoses</b>, jumps from animals, because a virus needs only a receptor-binding change to gain a new host.</p>

<h3>5. Antivirals: hit what only the virus has</h3>
<p>The same principle as antibiotics applies: target steps or enzymes the host lacks. Reverse transcriptase and protease inhibitors block HIV's copying and its cutting of viral protein chains into working pieces. Polymerase inhibitors such as sofosbuvir, a fake nucleotide that the hepatitis C polymerase builds into new RNA and then cannot extend, made hepatitis C curable in most patients. Neuraminidase inhibitors such as oseltamivir stop new influenza virions cutting themselves free of the cell surface. Nirmatrelvir blocks the main protease of SARS-CoV-2. Entry inhibitors block the receptor step, for example a drug that blocks CCR5.</p>
<p>Fast evolution makes single drugs fragile, which is the lesson of HIV. An infected person produces around $10^{10}$ new virions a day with an error-prone reverse transcriptase. Any single specific mutation arises in about $10^{-5}$ of new genomes, so about $10^5$ times a day: resistance to one drug is guaranteed within days. Needing three specific mutations at once has a probability of about $10^{-15}$ per genome, so with $10^{10}$ new genomes a day a triple mutant would appear only about once in $10^5$ days, and the combination suppresses replication so the number of new genomes falls far below $10^{10}$. Combination therapy turned HIV from a fatal disease into a manageable chronic one.</p>

<h3>6. Vaccines and viruses as tools</h3>
<p>A vaccine shows the immune system a harmless version of a virus's antigens so that memory cells are ready before the real infection. Types include live attenuated viruses (weakened, such as the measles vaccine), inactivated (killed) viruses, subunit vaccines (just a purified protein, such as hepatitis B surface antigen), viral vectors (a harmless virus carrying the gene for one antigen) and mRNA vaccines (lipid-wrapped mRNA that makes your cells produce the antigen for a short time).</p>
<p>The ability to deliver genes into cells also makes viruses useful. Emptied <b>vectors</b> keep the delivery machinery but carry a therapeutic gene instead of viral genes. Adeno-associated virus (AAV) vectors are used in approved gene therapies for spinal muscular atrophy, an inherited form of blindness and haemophilia. Lentiviral vectors (derived from HIV, with its disease genes removed) insert receptor genes into patients' T cells to make CAR-T cells against cancer. Oncolytic viruses are engineered to replicate preferentially in tumour cells, and phage display uses bacteriophages to evolve antibodies.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: counting infected cells</b>
<p>A virus has a cycle of 12 hours. Each infected cell releases 500 virions, of which 2% infect a new cell. Ignoring the immune response, how many cells are infected after 3 days, starting from one?</p>
<p>New infections per cell per cycle: $500\times0.02=10$. Three days is 6 cycles, so $10^6$ infected cells. If an antiviral cut the release to 50 virions, the factor would be 1 per cycle and the infection would stop growing. Drugs do not need to stop every virion, only push the per-cycle multiplication below 1.</p></div>
<div class="ex"><b>Example 2: mutations per genome</b>
<p>Influenza's genome is about 13,600 bases and its polymerase makes about $2\times10^{-5}$ errors per base per copy. How many mutations does a new genome carry on average? What fraction carry none?</p>
<p>Mean: $13{,}600\times2\times10^{-5}\approx0.27$ mutations. If mutations are random and rare, the number per genome follows a Poisson distribution, so the fraction with none is $e^{-0.27}\approx0.76$. About a quarter of all new genomes carry at least one mutation. In a person shedding billions of virions, every possible single mutation is being tried.</p></div>
<div class="ex"><b>Example 3: predicting a drug target</b>
<p>A new + ssRNA virus is discovered. Which of these would make the safest drug target: the host ribosome, the viral RNA-dependent RNA polymerase, or the host's DNA polymerase?</p>
<p>The viral RNA-dependent RNA polymerase. Human cells have no enzyme that copies RNA into RNA, so a drug that blocks it should spare host processes. Blocking ribosomes or DNA polymerase would poison our own cells too.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Treating viral infections with antibiotics.</b> Viruses have no cell walls or ribosomes of their own; antibiotics do nothing to them.</li>
<li><b>Thinking all viruses are fragile.</b> Only enveloped ones are easily killed by soap and alcohol; non-enveloped viruses are much tougher.</li>
<li><b>Confusing drift and shift.</b> Drift is gradual point mutation; shift is a sudden swap of a whole gene segment by reassortment.</li>
<li><b>Thinking mutation is directed.</b> Variants arise by random copying errors; immunity and drugs select which ones spread.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a virus's receptor determine which tissues it infects?</li>
<li>Why can + strand viral RNA start an infection on its own, while − strand RNA cannot?</li>
<li>Why does a high mutation rate make single-drug therapy fail?</li>
<li>Why does influenza have pandemics from reassortment, while a non-segmented virus cannot reassort in the same way?</li>
<li>What makes an enzyme like reverse transcriptase a good drug target?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why does hand sanitiser inactivate SARS-CoV-2 but not norovirus well?</p><details><summary>Show solution</summary><p>SARS-CoV-2 has a lipid envelope that alcohol disrupts; norovirus is non-enveloped, with a tough protein capsid that alcohol does not destroy.</p></details></div>
<div class="prob"><p>Why does HIV develop drug resistance quickly when a single drug is used?</p><details><summary>Show solution</summary><p>About $10^{10}$ virions a day are made by an error-prone reverse transcriptase, so every single point mutation arises many times daily and resistant ones are selected. A combination needs several specific mutations in the same genome at once, which is vanishingly rare.</p></details></div>
<div class="prob"><p>Purified RNA from a + ssRNA virus, injected into a cell, can start an infection. Why can't a − ssRNA virus's RNA?</p><details><summary>Show solution</summary><p>+ ssRNA can be translated directly as mRNA. − ssRNA must first be copied into + RNA by the viral polymerase that is normally packaged in the virion; cells have no such enzyme.</p></details></div>
<div class="prob"><p>A virus infects only cells of the human liver. Suggest the most likely reason.</p><details><summary>Show solution</summary><p>Its attachment protein binds a receptor found mainly on liver cells (hepatitis B, for example, uses a bile-acid transporter found on liver cells).</p></details></div>
<div class="prob"><p>Each infected cell produces 200 virions and 1% of them infect a new cell. Is the infection growing? What if 0.3% succeed?</p><details><summary>Show solution</summary><p>$200\times0.01=2$ new infected cells per cell per cycle: growing. $200\times0.003=0.6$: each cycle has fewer infected cells, so the infection dies out.</p></details></div>
<div class="prob"><p>A genome of 30,000 bases is copied with an error rate of $10^{-6}$ per base. What is the expected number of mutations per new genome?</p><details><summary>Show solution</summary><p>$30{,}000\times10^{-6}=0.03$: about one new genome in 33 carries a mutation.</p></details></div>
<div class="prob"><p>Why might a pig be an important "mixing vessel" for new flu strains?</p><details><summary>Show solution</summary><p>Pig airway cells carry receptors used by both bird and human flu viruses, so one cell can be infected by both, letting their eight genome segments reassort into a new combination.</p></details></div>
<div class="prob"><p>Why is HIV hard to cure even when drugs keep the blood free of detectable virus?</p><details><summary>Show solution</summary><p>Its DNA copy is integrated into the chromosomes of long-lived resting immune cells that make no virus and so are not affected by drugs that block replication. When drugs stop, these cells can reactivate and restart the infection.</p></details></div>
</div>
''', ['d4-10', 'd4-25'])
