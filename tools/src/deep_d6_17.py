import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-17', 'Advanced', r'''
<p>Your lab's ordering app sends "charge the grant account USD 4,000 for a new centrifuge" to the finance service. Thirty seconds pass with no reply, and the request times out. Did the charge go through? You can't tell. Perhaps the request never arrived; perhaps it arrived, the charge was made, and the reply was lost on the way back; perhaps the finance server is still working on it. If you retry, you might pay twice. If you don't, you might never pay. On a single computer this question never comes up: a function call either returns or the whole program crashes. Once programs talk over a network, a third outcome appears, "I don't know", and handling it well is the core of distributed systems. This lesson covers how programs define their conversations (APIs) and what it takes to keep a system correct when machines and messages fail.</p>

<h2>Core ideas</h2>

<h3>1. An API is a contract</h3>
<p>An <b>API</b> (application programming interface) is the agreed set of requests one program can make of another and the responses it will get back. It is a contract: the client relies on it, and the server may change anything behind it as long as the contract holds. That separation is what lets a team rewrite a service's internals, or swap its database, without breaking the dozens of programs that call it.</p>
<p>Several styles are common.</p>
<ul><li><b>REST:</b> data is organised as <em>resources</em> named by URLs (<code>/samples/42</code>), and the HTTP method says what to do: <code>GET /samples/42</code> reads it, <code>POST /samples</code> creates one, <code>PATCH</code> modifies, <code>DELETE</code> removes. Bodies are usually JSON. Simple and universal.</li>
<li><b>gRPC:</b> the interface is defined in a typed schema (Protocol Buffers) from which client and server code is generated; messages are compact binary. Fast and strict, common between internal services.</li>
<li><b>GraphQL:</b> the client sends a query naming exactly the fields it wants, avoiding several round trips.</li>
<li><b>Webhooks and streaming:</b> the server pushes events to the client instead of being polled.</li></ul>
<p>A good API is versioned (<code>/v1/</code>) so old clients keep working, documented in a machine-readable format (OpenAPI), uses correct status codes, <b>paginates</b> large results (returns 100 at a time with a link to the next page, rather than a million rows at once), authenticates callers (API keys, OAuth tokens) and rate-limits them. In Python, FastAPI turns type-hinted functions into an API with validation and documentation:</p>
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

<h3>2. Why distributed is hard: the third outcome</h3>
<p>A <b>distributed system</b> is a set of programs on different machines cooperating over a network. Engineers list the "fallacies of distributed computing", assumptions that feel true and are not: the network is reliable, latency is zero, bandwidth is infinite, the network is secure, nothing changes. In reality messages are lost, delayed or duplicated, and machines crash and restart.</p>
<p>The deepest consequence is the one in the opening. When a request times out, there are three possibilities: it never arrived, it arrived and failed, or it succeeded and the reply was lost. From the client's side, these look identical. No amount of cleverness can tell them apart, because the only evidence would be a message, and messages are exactly what's unreliable. So a distributed system can't avoid uncertainty; it has to be designed so that uncertainty is harmless.</p>

<h3>3. Idempotency: making retries safe</h3>
<p>An operation is <b>idempotent</b> if doing it twice has the same effect as doing it once. "Set the sample's status to <em>sequenced</em>" is idempotent; "add USD 4,000 to the bill" is not. If every operation were idempotent, the answer to "I don't know" would be simple: retry until you get a reply.</p>
<p>Non-idempotent operations can be made idempotent with an <b>idempotency key</b>. The client generates a unique ID for the logical operation (say <code>order-8f3a</code>) and sends it with every attempt. The server stores which keys it has already processed, and their results. A repeated key returns the stored result without charging again. Now the client can retry freely: at most one charge happens, and eventually it learns the result. Payment APIs work exactly this way.</p>

<h3>4. Timeouts, retries and backoff</h3>
<p>Every network call needs a <b>timeout</b>; without one, a call to a hung server waits forever and ties up your program. When a call fails with a temporary error, retry, but not immediately. If a server is struggling under load, instant retries from every client multiply its load and keep it down. <b>Exponential backoff</b> waits $1, 2, 4, 8, \dots$ seconds between attempts, so total pressure falls quickly. Add <b>jitter</b>, a random factor in each delay. Why? If 10,000 clients all failed at the same instant (because the server restarted), they would otherwise all retry at exactly 1 s, then exactly 2 s, hitting the recovering server in synchronised waves: the <b>thundering herd</b>. Random delays spread them out.</p>

<h3>5. Replication and the CAP trade-off</h3>
<p><b>Replication</b> keeps copies of data on several machines, so the data survives a disk failure and reads can be spread across copies. But copies must agree. Suppose two replicas, one in Europe and one in the US, and the link between them breaks: a <b>network partition</b>. A user in Europe updates a record. The system has two choices. It can refuse the write (or the US replica can refuse reads) until the link is back, keeping every answer up to date: this is <b>consistency</b>. Or both sides keep answering, accepting that the US side may return stale data for a while: this is <b>availability</b>. It cannot have both during the partition, because the US replica simply has no way to learn about the European write. This is the <b>CAP theorem</b>: under a partition, choose consistency or availability.</p>
<p>Many systems choose availability with <b>eventual consistency</b>: replicas accept writes independently and converge once messages flow again. A like-counter on social media can be slightly off for a few seconds; a bank balance or a sample-tracking database usually should not be.</p>

<h3>6. Sharding and consensus</h3>
<p>When data no longer fits on one machine, <b>sharding</b> splits it by key: samples with IDs hashing to 0 go to machine 0, and so on. Each machine handles a fraction of the load. The difficulty is queries that span shards, and moving data when machines are added.</p>
<p>Some decisions need every machine to agree: which node is the leader, whether a transaction committed. <b>Consensus</b> algorithms such as <b>Raft</b> and <b>Paxos</b> achieve this despite crashes. The key idea is the <b>majority</b>. A value is decided once a majority of nodes have accepted it. Any two majorities of the same group overlap in at least one node (two sets each larger than half must share a member), so two conflicting decisions can never both win. With 5 nodes, a majority is 3, so the cluster tolerates 2 failures. Consensus underlies etcd, Kubernetes and distributed databases.</p>

<h3>7. Architectural building blocks</h3>
<p><b>Load balancers</b> spread requests over several identical servers. <b>Caches</b> (Redis in memory, CDNs at the network edge) keep recent answers close to users. <b>Message queues</b> (Kafka, RabbitMQ) let a producer hand work to consumers without waiting: a spike of 10,000 uploads queues up instead of crashing the processing service. <b>Microservices</b> split a system into small, independently deployed services, which helps large teams but turns every function call into a network call with all the problems above. For most scientific and small-team projects, a well-structured single application (a <b>monolith</b>) is the better start.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the safe payment retry</b><p>Design the centrifuge order so a timeout is harmless.</p>
<p>The client generates <code>key = "order-8f3a"</code> once and sends <code>POST /charges</code> with header <code>Idempotency-Key: order-8f3a</code>. Attempt 1 times out. After 1 s plus jitter it retries with the same key. Case A: the first attempt never arrived; the server charges now and returns 201. Case B: it had succeeded; the server finds the key and returns the stored 201 without charging. Either way, exactly one charge, and the client learns the outcome.</p></div>

<div class="ex"><b>Example 2: backoff numbers</b><p>A client retries up to 5 times with base delay 1 s, doubling each time, with full jitter (a random wait between 0 and the current delay). What is the maximum and expected total wait?</p>
<p>Caps: $1+2+4+8+16=31$ s maximum. With full jitter each wait averages half its cap, so the expected total is about 15.5 s. Meanwhile 10,000 clients that failed together are spread across each window instead of arriving at the same millisecond.</p></div>

<div class="ex"><b>Example 3: REST design for a lab</b><p>Design endpoints for experiments and their samples.</p>
<p><code>GET /v1/experiments?page=2</code> (list, paginated); <code>POST /v1/experiments</code> (create, returns 201 and the new URL); <code>GET/PATCH/DELETE /v1/experiments/{id}</code>; <code>GET/POST /v1/experiments/{id}/samples</code>. Nouns in URLs, verbs as HTTP methods. <code>GET</code>, <code>PUT</code> and <code>DELETE</code> are idempotent by convention; <code>POST</code> is not, so it takes an idempotency key.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>No timeouts.</b> The default in many HTTP libraries is to wait forever.</p>
<p><b>Retrying non-idempotent calls blindly,</b> creating duplicate records or double charges.</p>
<p><b>Retrying immediately and in lockstep,</b> keeping a recovering server down. Use backoff with jitter.</p>
<p><b>Treating a timeout as a failure.</b> It means "unknown"; the operation may have happened.</p>
<p><b>Starting with microservices</b> for a small project, buying all the distributed-systems problems with none of the benefits.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why can't a client distinguish "request lost" from "reply lost"?</li>
<li>What makes an operation idempotent, and how does an idempotency key make a charge safe to retry?</li>
<li>Why does jitter help when many clients fail at once?</li>
<li>During a partition, why must a replicated system give up either consistency or availability?</li>
<li>Why does a majority rule prevent two conflicting decisions in consensus?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A payment request times out. Why is blindly retrying dangerous, and how do you make it safe?</p><details><summary>Show solution</summary><p>The first request may have succeeded, so retrying could charge twice. Send an idempotency key; the server returns the stored result for repeats with the same key.</p></details></div>
<div class="prob"><p>Design REST endpoints for experiments and their samples.</p><details><summary>Show solution</summary><p><code>GET/POST /experiments</code>, <code>GET/PATCH/DELETE /experiments/{id}</code>, <code>GET/POST /experiments/{id}/samples</code>, with pagination on list endpoints.</p></details></div>
<div class="prob"><p>Why add random jitter to retry delays?</p><details><summary>Show solution</summary><p>Without it, many clients that failed together retry together, overwhelming the recovering server in waves (the thundering herd).</p></details></div>
<div class="prob"><p>Which are idempotent: (a) <code>DELETE /samples/42</code>; (b) "append a log line"; (c) "set temperature to 4 °C"; (d) "increment counter"?</p><details><summary>Show solution</summary><p>(a) and (c) are idempotent: repeating leaves the same state. (b) and (d) are not: each repeat changes the state again.</p></details></div>
<div class="prob"><p>A Raft cluster has 7 nodes. How many can fail while it still makes decisions?</p><details><summary>Show solution</summary><p>A majority is 4, so it tolerates 3 failures.</p></details></div>
<div class="prob"><p>Why do consensus clusters usually have an odd number of nodes?</p><details><summary>Show solution</summary><p>4 nodes need a majority of 3 and tolerate 1 failure, the same as 3 nodes. The extra even node adds cost without adding tolerance.</p></details></div>
<div class="prob"><p>A sample-tracking system and a "number of page views" counter both replicate across two sites. Which should prefer consistency during a partition?</p><details><summary>Show solution</summary><p>Sample tracking: two sites assigning the same freezer slot, or disagreeing about a sample's status, causes real errors. A page-view count can be briefly wrong.</p></details></div>
<div class="prob"><p>An endpoint returns all 2 million rows of a table in one JSON response. What problems does this cause, and what's the fix?</p><details><summary>Show solution</summary><p>Huge memory use on server and client, long transfers that time out, and repeated full downloads. Paginate (e.g. 500 rows per page with a cursor to the next page) and let clients filter.</p></details></div>
</div>
''', ['d6-5', 'd6-15'])
