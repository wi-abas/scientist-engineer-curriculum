L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d7-17', 'Core', r'''
<p>A neural network can only multiply and add numbers. So before a language model can read "The cat sat", two things must happen. The text must be cut into pieces from a fixed list (but which pieces: words, letters, something in between?), and each piece must become a list of numbers. The obvious encoding, giving "cat" the number 517 and "dog" the number 518, is useless: those numbers say nothing about cats and dogs being similar, and 518 is not "more" than 517 in any meaningful way. The answer, learned vectors whose positions encode meaning, turns out to be one of the most useful ideas in AI. The same <b>embeddings</b> power search engines, recommendation systems and the retrieval behind modern assistants, and they work just as well for proteins, cells and molecules.</p>

<h2>Core ideas</h2>

<h3>1. Choosing the pieces</h3>
<p>Whole words make a short sequence, but there are millions of them, new ones appear constantly ("COVID-19"), and a word never seen in training is unreadable. Single characters are a small fixed set and can spell anything, but sequences become five times longer, which costs a lot in a transformer whose attention cost grows with the square of the length. <b>Subword tokenisation</b> takes the middle road: frequent words become one token, rare words are split into familiar pieces, and anything at all can be spelled out from bytes as a last resort.</p>

<h3>2. Byte-pair encoding, step by step</h3>
<p><b>Byte-pair encoding (BPE)</b> builds the vocabulary from data. Start with single characters (or bytes). Count every adjacent pair in a large corpus, merge the most frequent pair into a new token, and repeat until the vocabulary reaches the target size, typically 30,000 to 200,000. Example on the tiny corpus "low lower lowest": the pair "l o" is most common, so "lo" becomes a token; then "lo w" merges into "low"; then perhaps "e r" and "e s". After enough merges, common words like "the" are single tokens and "unbelievably" might be "un", "believ", "ably". The learned merges are then applied in order to tokenise any new text. WordPiece and the Unigram method (used in SentencePiece) are variations that choose merges by likelihood rather than raw counts.</p>

<h3>3. Consequences you can observe</h3>
<ul>
<li><b>Costs and limits are in tokens.</b> In English one token is about $\frac34$ of a word, so 1,000 tokens is roughly 750 words. Languages less represented in the tokeniser's training data split into more tokens per word, so the same text costs more and fills the context faster.</li>
<li><b>Letters are hidden.</b> "strawberry" may be the tokens "str", "aw", "berry". Asked how many r's it contains, the model must recall spelling facts about tokens rather than look at letters, which is why such questions can trip models up.</li>
<li><b>Numbers split unevenly.</b> "12345" might become "123" and "45", which complicates arithmetic. Some tokenisers split digits individually for this reason.</li>
<li><b>Other sequences.</b> DNA is tokenised as single bases or as k-mers (overlapping words of $k$ bases); proteins as amino acids; molecules as pieces of SMILES strings, or as atoms in a graph.</li>
</ul>

<h3>4. Embeddings: a learned table of vectors</h3>
<p>An <b>embedding layer</b> is a table with one row of $d$ numbers per token: token 517 simply looks up row 517. The rows start random and are learned by backpropagation along with everything else. (It is equivalent to multiplying a one-hot vector by a weight matrix, but a lookup is cheaper.)</p>
<p>Why should the learned vectors capture meaning? Because the network must use them to predict. Words that appear in similar contexts ("cat" and "dog" both fill the gap in "I fed the ..." and "the ... sat on the mat") need similar treatment from the rest of the network to predict their surroundings, and gradient descent achieves that most easily by giving them similar vectors. This is the <b>distributional hypothesis</b>, "you shall know a word by the company it keeps", turned into an algorithm. The classic word2vec model (2013) learned vectors by predicting neighbouring words, and found that directions carry meaning: vector(king) − vector(man) + vector(woman) lands near vector(queen); the direction from a country to its capital is roughly constant.</p>

<h3>5. Contextual embeddings</h3>
<p>One vector per word cannot capture that "bank" means different things in "river bank" and "bank loan". In a transformer, the input embedding is only the starting point. Every layer mixes in information from the surrounding tokens through attention, so by the middle layers the vector for "bank" differs depending on context. These <b>contextual embeddings</b> are what make transformers so effective at language understanding.</p>

<h3>6. Measuring similarity</h3>
<p>Closeness between embeddings is usually measured by the angle between them, through <b>cosine similarity</b>:</p>
$$\cos\theta=\frac{\mathbf a\cdot\mathbf b}{|\mathbf a||\mathbf b|}.$$
<p>It is 1 for vectors pointing the same way, 0 for perpendicular (unrelated), $-1$ for opposite. Why angle rather than distance? Vector length often reflects incidental things like word frequency or text length, while direction carries meaning. If vectors are normalised to length 1, cosine similarity is just the dot product, which is fast to compute.</p>

<h3>7. Embedding whole texts</h3>
<p>To compare sentences or documents, we want one vector per text. <b>Contrastive training</b> produces this: take pairs that should match (a question and its answer, a title and its abstract, two paraphrases), and train the model so that each matching pair's vectors have high cosine similarity while non-matching pairs in the same batch have low similarity. The loss (InfoNCE) is cross-entropy over "which of these candidates is my partner?". The resulting embeddings enable <b>semantic search</b> (find documents by meaning, not keywords), deduplication, clustering, simple classifiers on top, recommendations, and <b>retrieval-augmented generation</b>, where an assistant fetches the most relevant passages before answering.</p>

<h3>8. Searching millions of vectors</h3>
<p>Comparing a query against 100 million vectors one by one is slow. <b>Approximate nearest-neighbour</b> methods trade a little accuracy for huge speed-ups: HNSW builds a layered graph of neighbours and walks it toward the query; IVF groups vectors into clusters and searches only the nearest clusters; product quantisation compresses vectors so more fit in memory. Libraries (FAISS) and databases (pgvector, dedicated vector databases) provide them.</p>

<h3>9. Embeddings of everything</h3>
<p>CLIP trains image and text encoders contrastively so that a photo and its caption land near each other, enabling search of images by text. Protein language models give each protein (or residue) a vector that predicts function and structure. Single-cell models embed cells; recommender systems embed users and items, with a rating predicted from their dot product. Whenever you can define "these two should be similar", you can learn an embedding.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: two BPE merges</b>
<p>Corpus word counts: "hug" 10, "pug" 5, "hugs" 5. Start from characters. Which pairs merge first?</p>
<p>Pair counts: "u g" appears in all, $10+5+5=20$; "h u" $15$; "p u" 5; "g s" 5. Merge "ug" first. Then "h ug" appears 15 times, more than any other, so "hug" becomes a token. Now "hugs" is "hug"+"s" and "pug" is "p"+"ug".</p></div>
<div class="ex"><b>Example 2: cosine similarity</b>
<p>$\mathbf a=(1,2,2)$, $\mathbf b=(2,1,2)$, $\mathbf c=(-2,-1,-2)$.</p>
<p>$\mathbf a\cdot\mathbf b=2+2+4=8$, both lengths 3, so $\cos=\frac89=0.89$: very similar. $\mathbf c=-\mathbf b$, so $\cos(\mathbf a,\mathbf c)=-0.89$.</p></div>
<div class="ex"><b>Example 3: the cost of an embedding table</b>
<p>Vocabulary 128,000, dimension 4,096. Parameters? Memory in 16-bit?</p>
<p>$128{,}000\times4{,}096=524$ million parameters, about 1 GB. In small models the embedding table can be a large share of all parameters, which is one reason vocabularies are not made even larger.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Estimating cost in words.</b> Billing and context limits count tokens, and the ratio varies by language and content (code and numbers use more).</li>
<li><b>Mixing embeddings from different models.</b> Vectors from two models live in unrelated spaces; similarity between them is meaningless.</li>
<li><b>Using raw dot products on unnormalised vectors</b> when you mean semantic similarity: long vectors win regardless of meaning.</li>
<li><b>Expecting character-level reliability</b> (counting letters, exact spelling) from a subword model.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why are subword tokens a better choice than words or characters?</li>
<li>How does BPE decide what to merge?</li>
<li>Why do words used in similar contexts end up with similar embeddings?</li>
<li>Why is cosine similarity preferred over Euclidean distance for comparing embeddings?</li>
<li>How does contrastive training produce embeddings for whole texts?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Cosine similarity of $(1,2,2)$ and $(2,1,2)$?</p><details><summary>Show solution</summary><p>Dot 8; lengths 3 and 3; $\frac89\approx0.89$.</p></details></div>
<div class="prob"><p>Why might a model fail to count the letter "r" in "strawberry"?</p><details><summary>Show solution</summary><p>It sees subword tokens, not individual letters, so character-level facts are not directly visible.</p></details></div>
<div class="prob"><p>An embedding table has a 50,000-token vocabulary and dimension 1,024. Parameters?</p><details><summary>Show solution</summary><p>51.2 million.</p></details></div>
<div class="prob"><p>A 3,000-word English report: roughly how many tokens?</p><details><summary>Show solution</summary><p>About $3{,}000/0.75=4{,}000$ tokens.</p></details></div>
<div class="prob"><p>How many distinct 3-mers of DNA are there? Of 6-mers?</p><details><summary>Show solution</summary><p>$4^3=64$; $4^6=4{,}096$.</p></details></div>
<div class="prob"><p>Cosine similarity of $(3,0)$ and $(0,5)$? Of $(1,1)$ and $(10,10)$?</p><details><summary>Show solution</summary><p>0 (perpendicular); 1 (same direction, length does not matter).</p></details></div>
<div class="prob"><p>You want to find papers similar in meaning to a query, across 5 million abstracts. Outline the system.</p><details><summary>Show solution</summary><p>Embed every abstract with a text-embedding model and store the normalised vectors in an approximate nearest-neighbour index (HNSW, FAISS). Embed the query with the same model and return the nearest vectors by cosine similarity.</p></details></div>
<div class="prob"><p>Why does "bank" get different vectors in "river bank" and "bank loan" in a transformer but the same vector in word2vec?</p><details><summary>Show solution</summary><p>word2vec has one fixed vector per word. A transformer starts from the same input embedding but each layer mixes in context through attention, producing a contextual vector.</p></details></div>
</div>
''', ['d7-16'])
