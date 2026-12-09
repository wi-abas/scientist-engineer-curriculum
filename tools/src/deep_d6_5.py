import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-5', 'Core', r'''
<p>Your script downloads 1000 small records from a web API, one after another. Each record is only 2 kilobytes, and your connection moves 100 megabits per second, so the data itself should take about a sixth of a second. The script takes almost two minutes. Nothing is broken: no errors, no lost data. Where did the time go? The answer is that every request has to cross an ocean of cables and routers and come back before the next one starts, and that round trip costs about 100 milliseconds no matter how small the message is. To reason about delays like this, and to debug the classic "it can't connect", you need a picture of how a message actually travels from one program to another. This lesson builds that picture layer by layer.</p>

<h2>Core ideas</h2>

<h3>1. Packets: why messages are cut into pieces</h3>
<p>A <b>network</b> is a set of machines joined by links (copper, fibre, radio) and by <b>routers</b>, specialised computers that pass data along. Data does not travel as one continuous stream down a reserved wire, the way an old telephone call did. Instead it is cut into <b>packets</b>, chunks of typically up to about 1500 bytes, each carrying a label with its destination. Why? Because sharing is then easy: a link can carry packets from thousands of conversations interleaved, and if one router fails, later packets can take another route. The price is that packets can arrive late, out of order, duplicated, or not at all. Much of networking is about building reliable communication on top of this unreliable delivery.</p>

<h3>2. Layers: envelopes inside envelopes</h3>
<p>Sending a web page involves many separate problems: getting bits across one cable, finding a path across the world, delivering bytes to the right program, and agreeing on what the bytes mean. The internet solves each problem in its own <b>layer</b>, and each layer only talks to the layers directly above and below it.</p>
<table><tr><th>Layer</th><th>Job</th><th>Examples</th></tr>
<tr><td>Application</td><td>what programs say to each other</td><td>HTTP, DNS, SSH, SMTP</td></tr>
<tr><td>Transport</td><td>process-to-process delivery</td><td>TCP, UDP, QUIC</td></tr>
<tr><td>Network</td><td>routing between networks</td><td>IP (v4, v6)</td></tr>
<tr><td>Link</td><td>one hop on a physical medium</td><td>Ethernet, Wi-Fi</td></tr></table>
<p>When your browser sends a request, the application layer writes the text of the request. The transport layer adds a header saying which program (port) it is for and a sequence number. The network layer adds a header with the source and destination addresses. The link layer adds a header for the next hop on the local cable. Each layer wraps the one above, like envelopes inside envelopes, and the receiver unwraps them in reverse order. The benefit is independence: HTTP does not care whether the bits travel by Wi-Fi or fibre, and Wi-Fi does not care whether it carries a web page or a video call.</p>
<!--fig-->

<h3>3. IP addresses and routing</h3>
<p>The <b>Internet Protocol (IP)</b> gives every machine an address. An IPv4 address is 32 bits, written as four numbers from 0 to 255, such as 192.168.1.10. Thirty-two bits allow $2^{32}\approx4.3\times10^9$ addresses, fewer than the number of devices on Earth, which is why IPv6 uses 128 bits ($2^{128}\approx3.4\times10^{38}$). The shortage was also patched with private ranges (10.x.x.x, 192.168.x.x): your laptop's private address is used only inside your home network, and your router performs <b>NAT</b> (network address translation), rewriting outgoing packets so they all appear to come from the router's one public address.</p>
<p>No router knows the full map of the internet. Each holds a <b>routing table</b>: for each range of destination addresses, which neighbour to hand the packet to next. A packet from Brussels to California may pass through 15 to 20 routers, each making one local decision. This is like posting a letter: the local office only needs to know which sorting centre handles "USA", not the street layout of San Francisco.</p>

<h3>4. Ports, TCP and UDP</h3>
<p>IP delivers packets to a machine, but a machine runs many programs. The transport layer adds a <b>port</b>, a number from 0 to 65535 that identifies the program: 443 for HTTPS, 22 for SSH, 5432 for PostgreSQL. An address plus a port, such as 93.184.216.34:443, names one endpoint of a conversation.</p>
<p><b>UDP</b> (User Datagram Protocol) adds the ports and nothing else: each message is sent once, with no guarantee it arrives. <b>TCP</b> (Transmission Control Protocol) builds a reliable, ordered byte stream from unreliable packets. How? Three mechanisms:</p>
<ul><li><b>Sequence numbers.</b> Every byte is numbered, so the receiver can put packets back in order and spot gaps.</li>
<li><b>Acknowledgements and retransmission.</b> The receiver replies "I have everything up to byte 52,000". If the sender hears nothing within a timeout, it sends the missing data again.</li>
<li><b>The three-way handshake.</b> Before data flows, the two sides exchange SYN, SYN-ACK, ACK messages to agree on starting sequence numbers. That costs one full round trip before the first byte of real data.</li></ul>
<!--fig-->
<p>TCP also performs <b>congestion control</b>: it starts by sending a little, increases its rate while acknowledgements come back, and halves it when packets are lost, because loss usually means a router queue somewhere has overflowed. This is why a new connection starts slowly and why many connections share a link fairly.</p>
<p>When is unreliability better? In a video call, a packet that arrives 300 ms late is useless: the moment has passed. TCP would stall the whole stream waiting to retransmit it; UDP simply moves on. Games, live audio, and DNS lookups (one tiny question, one tiny answer) use UDP. <b>QUIC</b>, used by HTTP/3, runs over UDP and implements its own reliability per stream, so one lost packet doesn't hold up unrelated data.</p>

<h3>5. DNS: names to numbers</h3>
<p>Humans use names like <code>www.ebi.ac.uk</code>; IP needs numbers. The <b>Domain Name System (DNS)</b> translates. Your machine asks a <b>resolver</b> (run by your ISP or organisation). If the resolver has no cached answer, it asks a root server "who handles <code>.uk</code>?", then asks that server "who handles <code>.ac.uk</code>?", and so on down the tree until the domain's own server gives the address. Each answer carries a time-to-live, so it is cached and the full walk is rarely needed. The hierarchy is what lets billions of names be managed without any single master list. Because nearly every connection starts with a lookup, a broken or slow DNS looks like "the internet is down". "It's always DNS" is a well-earned joke among engineers.</p>

<h3>6. HTTP and HTTPS</h3>
<p><b>HTTP</b> is the application protocol of the web and of most APIs. It is a request/response exchange of plain structured text: a method (<code>GET</code> to read, <code>POST</code> to create, <code>PUT</code> to replace, <code>DELETE</code> to remove), a path, headers (metadata such as content type or credentials) and an optional body. The response starts with a three-digit <b>status code</b>, grouped by first digit: 2xx success (200 OK, 201 Created), 3xx redirect (301), 4xx "your request is wrong" (400 bad request, 401 not authenticated, 403 forbidden, 404 not found, 429 rate limited), 5xx "the server failed" (500 error, 503 unavailable). The first digit alone tells you whether to fix your code or retry later.</p>
<p><b>HTTPS</b> is HTTP inside <b>TLS</b> (Transport Layer Security), which encrypts the traffic and lets the client verify, using a certificate, that it is really talking to the named server. Setting up TLS costs another round trip or so on top of the TCP handshake.</p>

<h3>7. Latency versus bandwidth</h3>
<p>Two numbers describe a link. <b>Latency</b> is the delay for one bit to get there; <b>bandwidth</b> is how many bits per second flow once things are moving. Think of a motorway: latency is the driving time, bandwidth is how many lanes there are. Adding lanes does not shorten the journey.</p>
<p>Latency has a hard floor: the speed of light. In optical fibre light travels at about $2\times10^8$ m/s (two-thirds of its vacuum speed). Brussels to California is about 9000 km, so one way takes at least $\frac{9\times10^6}{2\times10^8}=0.045$ s, and real cable routes are longer: a round trip of 100 to 150 ms is normal. No upgrade can fix this.</p>
<p>The time to move a message of $B$ bits is roughly</p>
$$T\approx\text{RTT}+\frac{B}{\text{bandwidth}},$$
<p>where RTT is the round-trip time. For small messages the first term dominates (latency-bound); for big transfers the second does (bandwidth-bound). The cure is different in each case: for latency, do fewer round trips (batch requests, reuse connections, run them concurrently); for bandwidth, compress, or move less data, or move the computation to the data. For tens of terabytes, physically shipping disks can still beat the network.</p>
<!--fig-->

<h3>8. Debugging tools</h3>
<p>Debug layer by layer, from the bottom up. <code>ping host</code> checks whether a machine is reachable and measures RTT. <code>traceroute host</code> lists the routers along the path and where delay appears. <code>dig name</code> or <code>nslookup name</code> tests DNS by itself. <code>curl -v URL</code> shows a full HTTP exchange, including TLS and status codes. On a server, <code>ss -tlnp</code> lists which ports are listening. If ping by IP works but ping by name fails, the problem is DNS; if the port isn't listening, no client fix will help.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the opening puzzle</b><p>1000 sequential API calls, each with RTT 100 ms and a 2 KB response, over a 100 Mbit/s link. Estimate the time and speed it up.</p>
<p>Per call, transfer time is $\frac{2000\times8}{10^8}=1.6\times10^{-4}$ s, negligible. If each call opens a new HTTPS connection, it pays one RTT for the TCP handshake, roughly one for TLS and one for the request: about 300 ms, so 1000 calls take about 300 s. Reusing one connection (HTTP keep-alive, e.g. a <code>requests.Session</code>) cuts each call to one RTT: 100 s. Running 20 requests concurrently (a thread pool or async, within the API's rate limit) gives about $100/20=5$ s. A batch endpoint that returns all 1000 records in one request: about 0.1 s plus 0.16 s of transfer.</p></div>

<div class="ex"><b>Example 2: following one request</b><p>You type <code>https://example.org/data.csv</code>. List the steps.</p>
<p>(1) DNS: resolve example.org to an IP address (cached or via the resolver). (2) TCP: three-way handshake to port 443. (3) TLS: agree keys and check the certificate. (4) HTTP: send <code>GET /data.csv</code>. (5) The server replies 200 with the file, cut into packets; TCP acknowledges and reorders them. Each of the first three steps is a round trip before any data flows, which is why the first request to a new site feels slow.</p></div>

<div class="ex"><b>Example 3: a big transfer</b><p>Move 1 TB of sequencing data over a 1 Gbit/s link.</p>
<p>1 TB is $8\times10^{12}$ bits, so at best $\frac{8\times10^{12}}{10^9}=8000$ s, about 2.2 hours. In practice, with protocol overhead and shared links, expect 60 to 80% of the nominal rate, so around 3 hours. Latency is irrelevant here; only bandwidth matters. Compressing first (FASTQ often shrinks 3 to 4 times with gzip) is the main lever.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Confusing latency and bandwidth.</b> A faster connection does not speed up 1000 tiny sequential requests; fewer round trips does.</p>
<p><b>Opening a new connection per request.</b> Each one pays handshake round trips. Reuse sessions.</p>
<p><b>Retrying 4xx errors.</b> A 404 or 400 will fail again; fix the request. Retry only 5xx, 429 (after waiting) and timeouts.</p>
<p><b>Assuming the network is reliable.</b> Always set timeouts; a request with no timeout can hang forever.</p>
<p><b>Blaming the server first.</b> Check DNS and reachability (<code>dig</code>, <code>ping</code>) before anything else.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does the internet cut data into packets instead of reserving a wire per conversation?</li>
<li>Which three mechanisms make TCP reliable on top of unreliable IP?</li>
<li>Why can no amount of extra bandwidth bring a Brussels-California round trip below about 90 ms?</li>
<li>What does the first digit of an HTTP status code tell you?</li>
<li>Why is DNS organised as a tree with caching rather than one central list?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why does a video call use UDP rather than TCP?</p><details><summary>Show solution</summary><p>A late packet is useless for live audio and video; TCP would stall the stream waiting to retransmit it. UDP lets the application skip it and keep going.</p></details></div>
<div class="prob"><p>What does a 404 tell you, compared with a 503?</p><details><summary>Show solution</summary><p>404: the resource doesn't exist, so your URL is wrong; retrying won't help. 503: the server is temporarily unavailable; retry later, with a delay.</p></details></div>
<div class="prob"><p>Transfer 1 TB over a 1 Gbit/s link. What is the minimum time?</p><details><summary>Show solution</summary><p>$8\times10^{12}/10^9=8000$ s, about 2.2 hours.</p></details></div>
<div class="prob"><p>You can <code>ping</code> a server by IP but not by name. What's broken?</p><details><summary>Show solution</summary><p>DNS resolution: the network path works but the name can't be translated to an address. Test with <code>dig name</code>.</p></details></div>
<div class="prob"><p>How many IPv4 addresses exist, and why didn't the world run out sooner?</p><details><summary>Show solution</summary><p>$2^{32}\approx4.3$ billion. NAT lets whole homes and organisations share one public address, with private addresses inside.</p></details></div>
<div class="prob"><p>The distance from London to Sydney is about 17,000 km. What is the minimum round-trip time in fibre?</p><details><summary>Show solution</summary><p>Round trip 34,000 km at $2\times10^8$ m/s: $\frac{3.4\times10^7}{2\times10^8}=0.17$ s, so at least 170 ms; real routes give about 250 ms.</p></details></div>
<div class="prob"><p>A new HTTPS connection needs one RTT for TCP and one for TLS before the request. With RTT 80 ms, how long until the first byte of the response, compared with a reused connection?</p><details><summary>Show solution</summary><p>New: TCP 80 + TLS 80 + request/response 80 = 240 ms. Reused: 80 ms. Three times faster for small requests.</p></details></div>
<div class="prob"><p>Your web app works on the server itself (<code>curl localhost:8000</code>) but not from your laptop. Name two things to check.</p><details><summary>Show solution</summary><p>Whether the app listens on all interfaces (0.0.0.0) rather than only localhost (<code>ss -tlnp</code> shows this), and whether a firewall blocks port 8000.</p></details></div>
</div>
''', ['d6-3'])
