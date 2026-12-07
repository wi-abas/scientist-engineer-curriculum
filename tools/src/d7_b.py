import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d7-20', 'Core', r'''
<p>Retrieval-augmented generation (RAG) gives a language model access to an external knowledge source at question time: retrieve relevant documents, put them in the prompt, and have the model answer from them. It reduces hallucination, keeps knowledge current, and enables citations.</p>
<h2>Core ideas</h2>
<h3>The pipeline</h3>
<ol><li><b>Ingest:</b> collect documents; clean; split into chunks (a few hundred tokens, often overlapping, respecting sections).</li>
<li><b>Index:</b> embed each chunk into a vector; store with metadata (source, date, section) in a vector index. Often also a keyword index (BM25).</li>
<li><b>Retrieve:</b> embed the query; find nearest chunks (and keyword matches: <b>hybrid search</b>); filter by metadata.</li>
<li><b>Rerank:</b> a cross-encoder scores query–chunk pairs more accurately; keep the top few.</li>
<li><b>Generate:</b> prompt the LLM with the question and retrieved chunks, instructing it to answer only from them and cite sources.</li></ol>
<h3>Where RAG fails, and fixes</h3>
<ul><li><b>Retrieval misses:</b> the answer isn't in the top-k. Fix chunking, add hybrid search, query rewriting, multiple query variants, better embeddings.</li>
<li><b>Lost context:</b> chunks lack surrounding information (a table without its caption). Add parent documents or contextual chunk summaries.</li>
<li><b>Multi-hop questions</b> needing several documents: iterative or agentic retrieval.</li>
<li><b>Model ignores or contradicts sources:</b> stronger instructions, citation requirements, answer verification.</li>
<li><b>Stale or conflicting documents:</b> metadata, dates, deduplication.</li>
<li><b>Prompt injection</b> hidden in retrieved documents: treat retrieved text as data, not instructions.</li></ul>
<h3>Evaluation</h3>
<p>Measure retrieval (recall@k, MRR on a labelled question set) separately from generation (faithfulness to sources, answer correctness, citation accuracy). Build a test set of real questions with known answers before tuning anything.</p>
''' + C('''
def answer(question, index, llm, k=5):
    hits = index.search(embed(question), k=20)          # vector (+ keyword) search
    top = rerank(question, hits)[:k]
    context = "\n\n".join(f"[{i+1}] {h.text} (source: {h.source})" for i, h in enumerate(top))
    prompt = (f"Answer using only the sources below and cite them like [1]. "
              f"If the answer isn't there, say so.\n\n{context}\n\nQuestion: {question}")
    return llm(prompt)
''') + r'''
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Users ask about "EGFR T790M" and vector search returns generic EGFR text. What retrieval change helps?</p><details><summary>Show solution</summary><p>Hybrid search with keyword matching (exact mutation names), plus reranking.</p></details></div>
<div class="prob"><p>How would you check whether bad answers come from retrieval or generation?</p><details><summary>Show solution</summary><p>Inspect whether the correct passage was retrieved (retrieval recall). If it was and the answer is still wrong, the problem is generation.</p></details></div>
<div class="prob"><p>Why are long chunks not always better?</p><details><summary>Show solution</summary><p>Embeddings of long chunks blur several topics, reducing retrieval precision, and they use up context with irrelevant text.</p></details></div>
</div>
''', ['d7-17'])
