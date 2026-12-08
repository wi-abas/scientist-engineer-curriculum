L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d10-2', 'Advanced', r'''
<p>In the 1960s the psychologist Stanley Milgram asked people in Nebraska to pass a letter, hand to hand through acquaintances, to a stranger in Boston. The letters that arrived took about six steps. How can a planet of eight billion people be only six handshakes wide, when most of your friends know each other and live near you? And why do the same few patterns (a handful of enormous hubs, tight clusters, short paths) turn up in the web, airline routes, protein interactions and the spread of disease? These are questions about <b>complex systems</b>: many parts whose collective behaviour cannot be read off from any single part. <b>Network science</b> answers them by studying the pattern of connections itself.</p>

<h2>Core ideas</h2>
<p>We will build the subject from one object, the graph, and three simple random models that each explain one striking feature of real networks. Then we will see why those features decide how diseases spread and how systems fail.</p>

<h3>1. Complex systems and why connections matter</h3>
<p>A system is called <b>complex</b> when its interesting behaviour is <b>emergent</b>: it appears at the level of the whole and not in any part. A traffic jam moves backwards even though every car moves forwards; a flock turns as one with no leader; a cell's decision to divide comes from a web of interacting proteins. Common features are nonlinearity (doubling a cause need not double the effect), feedback loops, self-organisation, tipping points, and heavy-tailed statistics in which rare extreme events dominate. In many such systems the key information is <em>who interacts with whom</em>. Abstracting that into a <b>network</b> (also called a graph) lets us reason about systems as different as brains and power grids with one toolkit.</p>

<h3>2. Graphs, degree and sparseness</h3>
<p>A network has $N$ <b>nodes</b> (people, proteins, routers) joined by $M$ <b>edges</b> (friendships, physical binding, cables). The <b>degree</b> $k$ of a node is its number of edges. Because every edge has two ends, the degrees add up to $2M$, so the mean degree is</p>
$$\langle k\rangle=\frac{2M}{N}.$$
<p>The network can be stored as an <b>adjacency matrix</b> $A$, with $A_{ij}=1$ if $i$ and $j$ are linked. Real networks are <b>sparse</b>: you have a few hundred acquaintances, not eight billion, so $\langle k\rangle\ll N$ and almost every entry of $A$ is zero. The <b>degree distribution</b> $p_k$, the fraction of nodes with degree $k$, turns out to be the single most revealing summary of a network.</p>

<h3>3. The random graph: short paths and a sudden giant</h3>
<p>The simplest model (Erdős and Rényi) links each pair of nodes independently with probability $p$. Each node has $N-1$ chances to gain an edge, so its degree is binomial with mean $c=p(N-1)$. With many chances each of small probability, the binomial becomes a <b>Poisson distribution</b>, $p_k=e^{-c}c^k/k!$, which is sharply peaked: in a random graph with $c=6$ the chance that a node has 30 or more links is about $3\times10^{-12}$. Random graphs have no hubs.</p>
<p><b>Why paths are short.</b> Start at a node and count how many nodes you can reach. In one step, about $c$; in two steps about $c^2$ (each neighbour has about $c$ further neighbours, nearly all new while the network is large); in $\ell$ steps about $c^\ell$. You have reached everyone when $c^\ell\approx N$, so the typical distance is</p>
$$\ell\approx\frac{\ln N}{\ln c}.$$
<p>Distance grows only with the logarithm of size. With $N=8\times10^9$ people each knowing 150, $\ell\approx\ln(8\times10^9)/\ln150\approx4.6$. Exponential growth is why the world is small.</p>
<p><b>Why a giant component appears suddenly.</b> Explore outward from a node as a branching process. If each node you reach leads on average to fewer than one new node ($c&lt;1$), the exploration dies out: all clusters are small. If $c&gt;1$, it can grow without limit. So at $c=1$ the network jumps from fragments to having a <b>giant component</b> containing a finite fraction $S$ of all nodes. To find $S$, note that a node is outside the giant component only if none of its neighbours lead into it. A neighbour fails to connect with probability $1-S$, so for a Poisson degree the chance of being outside is $\sum_k p_k(1-S)^k=e^{-cS}$. Hence</p>
$$S=1-e^{-cS}.$$
<p>For $c=2$, iterating gives $S\approx0.80$: 80% of nodes are mutually reachable once each has just two random links. This is a <b>phase transition</b>, like water freezing, and the same mathematics describes when an epidemic can take off.</p>

<h3>4. Clustering and the small world</h3>
<p>Random graphs get path length right but miss something obvious about real networks: your friends tend to know each other. The <b>clustering coefficient</b> $C$ of a node is the fraction of pairs of its neighbours that are themselves linked. In a random graph any two nodes are linked with probability $p=c/(N-1)$, so $C\approx c/N$, essentially zero for a large network. Social networks have $C$ of 0.1 to 0.5.</p>
<p>Watts and Strogatz showed how to get both features. Start with a ring where each node links to its nearest few neighbours: high clustering (your neighbours are each other's neighbours), but long paths, since you must walk around the ring, about $N/(2k)$ steps for a ring of $N$ nodes where each links to its $k$ nearest. Now rewire a small fraction of edges to random targets. Each shortcut collapses distances for every pair of nodes near its two ends, so even 1% rewiring slashes the average path length; but so few local triangles are broken that clustering barely changes. Real networks live in this <b>small-world</b> regime: local cliques plus a few long-range ties. Milgram's letters went through exactly those ties.</p>

<h3>5. Hubs and preferential attachment</h3>
<p>Measure the degree distribution of the web, citation networks or protein interaction maps and you do not find a Poisson bump. You find a <b>heavy tail</b>, roughly a power law $p_k\propto k^{-\gamma}$ with $\gamma$ between 2 and 3: most nodes have a few links and a few hubs have thousands. Such networks are called <b>scale-free</b> because a power law has no typical size. Where do hubs come from?</p>
<p>Barabási and Albert proposed two ingredients: <b>growth</b> (nodes keep arriving) and <b>preferential attachment</b> (a newcomer links to existing nodes with probability proportional to their degree; popular web pages get linked more). Let us derive what this produces. Each new node brings $m$ edges, so after $t$ arrivals the total degree is about $2mt$. Node $i$ gains links at rate</p>
$$\frac{dk_i}{dt}=m\cdot\frac{k_i}{2mt}=\frac{k_i}{2t}.$$
<p>Separating variables and using $k_i=m$ when node $i$ arrived at time $t_i$ gives $k_i(t)=m\sqrt{t/t_i}$: old nodes are richer, and the rich get richer. A node has degree below $k$ if it arrived after $t_i=m^2t/k^2$. Since arrival times are spread uniformly, the fraction of nodes with degree below $k$ is $1-m^2/k^2$. Differentiating with respect to $k$ gives the distribution</p>
$$p_k=\frac{2m^2}{k^3},$$
<p>a power law with $\gamma=3$. Neither ingredient alone works: growth without preference gives an exponential tail, and preference without growth eventually saturates.</p>

<h3>6. Who matters: centrality and communities</h3>
<p>Degree is the crudest measure of importance. <b>Betweenness</b> counts how many shortest paths between other pairs pass through a node; high-betweenness nodes are bridges between groups, and removing them fragments the network. <b>Eigenvector centrality</b> says a node is important if its neighbours are important: $x_i\propto\sum_jA_{ij}x_j$, i.e. $A\mathbf x=\lambda\mathbf x$, solved by the leading eigenvector of $A$. Google's <b>PageRank</b> is a variant: the long-run fraction of time a random surfer, following links and occasionally jumping to a random page, spends on each page. <b>Communities</b> are groups with many internal and few external edges. Algorithms such as Louvain and Leiden maximise <b>modularity</b>: the fraction of edges falling inside groups minus the fraction you would expect if edges were placed at random with the same degrees. The subtraction matters, because hubs create many edges anywhere.</p>

<h3>7. Spreading and robustness: why hubs dominate</h3>
<p>Suppose a disease passes along each edge with probability $T$. Take an infected person who caught it from someone. How many others can they pass it to? Here is the subtle step: you reach a node by <em>following an edge</em>, and a node with $k$ edges is $k$ times more likely to be reached that way. So the degree of a node reached by an edge is not $p_k$ but $kp_k/\langle k\rangle$. This is the <b>friendship paradox</b>: on average your friends have more friends than you do. Such a node has $k-1$ onward edges, so the mean number of onward edges is</p>
$$\sum_k\frac{kp_k}{\langle k\rangle}(k-1)=\frac{\langle k^2\rangle-\langle k\rangle}{\langle k\rangle},$$
<p>and the epidemic grows if the reproduction number $R=T\,\frac{\langle k^2\rangle-\langle k\rangle}{\langle k\rangle}$ exceeds 1. The second moment $\langle k^2\rangle$ is dominated by hubs. For a power law with $\gamma\le3$ it grows without bound as the network grows, so for large scale-free networks almost any transmissibility can spread. The same calculation explains <b>robustness</b>: removing random nodes mostly hits low-degree ones and barely dents $\langle k^2\rangle$, so the giant component survives; removing the few largest hubs collapses $\langle k^2\rangle$ and shatters it. Scale-free networks are robust to accidents and fragile to attack. It also explains a clever vaccination strategy: pick random people and vaccinate <em>one of their friends</em>, which preferentially finds hubs without needing to map the network.</p>

<h3>8. Networks in biology and medicine</h3>
<p>Protein interaction networks have hub proteins, and genes whose loss is lethal are enriched among hubs; disease genes cluster in network modules, which helps prioritise candidates. Metabolic networks, gene regulatory networks and neuronal connectomes are analysed with the same measures. Drug–target networks reveal side effects through shared targets, and contact networks shape epidemics. Software such as NetworkX, igraph and Cytoscape implements everything above.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: summarising a network</b>
<p>A network has 1000 nodes and 3000 edges. If it were random, what would its typical path length and clustering be?</p>
<p>$\langle k\rangle=2\times3000/1000=6$. Path length $\approx\ln1000/\ln6=6.91/1.79\approx3.9$ steps. Clustering $\approx c/N=6/1000=0.006$. If the measured clustering is 0.3, the network is far more cliquish than chance: a small world, not a random graph.</p></div>
<div class="ex"><b>Example 2: hubs and the epidemic threshold</b>
<p>In a contact network 90% of people have 2 contacts and 10% have 20. A pathogen passes along each contact with probability $T=0.1$. Can it spread?</p>
<p>$\langle k\rangle=0.9\times2+0.1\times20=3.8$. $\langle k^2\rangle=0.9\times4+0.1\times400=43.6$. Onward edges $=(43.6-3.8)/3.8=10.5$, so $R=0.1\times10.5=1.05&gt;1$: it can spread. A network where everyone had 3.8 contacts would give $R=0.1\times2.8=0.28$ and die out. Same average, opposite outcome, because of the hubs. The average friend here has $\langle k^2\rangle/\langle k\rangle=11.5$ contacts, three times the average person.</p></div>
<div class="ex"><b>Example 3: the rich get richer</b>
<p>In a preferential-attachment network with $m=2$, node 100 arrived when $t=100$. What is its degree when $t=10\,000$, and what fraction of nodes have degree at least 20?</p>
<p>$k=2\sqrt{10\,000/100}=20$. The fraction with degree at least $k$ is $m^2/k^2=4/400=1\%$: exactly the nodes that arrived before node 100, as the derivation says.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Calling every heavy tail a power law.</b> Log-normal and stretched-exponential distributions look similar on a log-log plot; fit and compare models properly, over more than a decade of data.</li>
<li><b>Using the average degree to predict spreading.</b> Spreading and robustness depend on $\langle k^2\rangle$, i.e. on the hubs.</li>
<li><b>Treating a network as complete.</b> Protein interaction maps and contact networks have many missing and false edges; hubs can be artefacts of how much a protein was studied.</li>
<li><b>Ignoring the null model.</b> High clustering or modularity means something only relative to a random network with the same degrees.</li>
<li><b>Reading centrality as causation.</b> A central gene is a candidate for importance, not proof.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does typical path length grow like $\ln N$ in a random graph?</li>
<li>Why does a giant component appear at mean degree 1 and not, say, at 5?</li>
<li>How can a network have both high clustering and short paths?</li>
<li>Which two ingredients does preferential attachment need to make a power law, and why does the degree of old nodes grow like $\sqrt t$?</li>
<li>Why do your friends, on average, have more friends than you?</li>
<li>Why are scale-free networks robust to random failure but fragile to targeted attack?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A network of 500 nodes has mean degree 8. How many edges does it have?</p><details><summary>Show solution</summary><p>$M=N\langle k\rangle/2=500\times8/2=2000$.</p></details></div>
<div class="prob"><p>A random graph has $N=10^6$ nodes and mean degree 10. Estimate the typical path length.</p><details><summary>Show solution</summary><p>$\ln10^6/\ln10=6$ steps.</p></details></div>
<div class="prob"><p>A random graph has mean degree 0.8. Is there a giant component? What about mean degree 3?</p><details><summary>Show solution</summary><p>At 0.8, no: each explored node leads on average to fewer than one new node, so clusters stay small. At 3, yes: solving $S=1-e^{-3S}$ gives $S\approx0.94$.</p></details></div>
<div class="prob"><p>A node has 4 neighbours, and 3 of the 6 possible pairs among them are linked. What is its clustering coefficient?</p><details><summary>Show solution</summary><p>$3/6=0.5$.</p></details></div>
<div class="prob"><p>Why might immunising the most-connected individuals stop an epidemic more efficiently than random vaccination?</p><details><summary>Show solution</summary><p>The spreading condition depends on $\langle k^2\rangle/\langle k\rangle$, which hubs dominate. Removing hubs cuts that ratio sharply, pushing $R$ below 1; random vaccination mostly removes low-degree people who carry few transmission chains.</p></details></div>
<div class="prob"><p>In a network every node has degree exactly 4. A pathogen transmits along each edge with probability $T$. What is the epidemic threshold?</p><details><summary>Show solution</summary><p>Onward edges $=(16-4)/4=3$, so it spreads if $3T&gt;1$, i.e. $T&gt;1/3$.</p></details></div>
<div class="prob"><p>In a preferential-attachment model with $m=3$, what fraction of nodes have degree at least 30?</p><details><summary>Show solution</summary><p>$m^2/k^2=9/900=1\%$.</p></details></div>
<div class="prob"><p>A protein has modest degree but very high betweenness. What does that suggest, and how could you test it?</p><details><summary>Show solution</summary><p>It bridges two otherwise weakly connected modules, so disrupting it may cut communication between pathways. Test by removing it in silico (does the network fragment?) and experimentally by knockdown and measuring effects on both modules.</p></details></div>
</div>
''', ['d1-30', 'd4-35'])
