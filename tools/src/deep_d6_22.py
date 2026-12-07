import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-22', 'Core', r'''
<p>You open a hospital's website for the first time, from a café's public Wi-Fi. Anyone else on that network can record every byte you send. You have never met the hospital, never exchanged a password or a secret with it, and yet within a fraction of a second your browser and its server agree on a key that the eavesdropper cannot work out, even though the eavesdropper saw every message of the agreement. How can two strangers create a shared secret in public? And how does your browser know it is talking to the real hospital and not to someone pretending? The answers rest on a handful of mathematical tools. You will rarely build them yourself (and should not), but you need to know what each one does to use it correctly: HTTPS, SSH keys, password storage, signed software, encrypted patient data.</p>

<h2>Core ideas</h2>

<h3>1. Symmetric encryption: one key for both directions</h3>
<p><b>Encryption</b> turns readable data (the <b>plaintext</b>) into scrambled data (the <b>ciphertext</b>) using a <b>key</b>, so that only someone with the right key can reverse it. In <b>symmetric</b> encryption the same key encrypts and decrypts. The standard algorithm is <b>AES</b> (Advanced Encryption Standard), with keys of 128 or 256 bits. Why is that safe? A 128-bit key has $2^{128}\approx3.4\times10^{38}$ possible values. A machine testing $10^{12}$ keys per second would need about $3.4\times10^{26}$ seconds to try them all, some $10^{19}$ years, a billion times the age of the universe. Security comes not from hiding the algorithm (AES is public) but from the size of the key space.</p>
<p>Encryption alone hides content but does not stop tampering: an attacker who flips bits in the ciphertext can cause predictable changes in the decrypted plaintext. So modern systems use <b>authenticated encryption</b>, such as <b>AES-GCM</b> or <b>ChaCha20-Poly1305</b>, which also attaches a tag that fails to verify if a single bit has been changed. Each message also needs a <b>nonce</b> ("number used once"), so that encrypting the same message twice gives different ciphertexts. Reusing a nonce with the same key can leak the plaintext, so it must never happen.</p>
<p>Symmetric encryption is fast, gigabytes per second, but it leaves the opening puzzle unsolved: both sides need the same key, and you can't send the key over the café's Wi-Fi.</p>

<h3>2. One-way functions: easy forwards, hard backwards</h3>
<p>Public-key cryptography rests on mathematical operations that are easy to do and practically impossible to undo. Multiplying two 300-digit primes takes a computer microseconds; given only their 600-digit product, nobody knows how to find the primes in less than astronomical time. That is the basis of <b>RSA</b>.</p>
<p>A second example powers key exchange. Pick a large prime $p$ and a number $g$. Computing $g^a \bmod p$ (the remainder after dividing $g^a$ by $p$) is fast, even for 600-digit $a$, by repeated squaring. But given the result, finding $a$ (the <b>discrete logarithm</b>) is infeasible for well-chosen $p$. Modern systems use the same idea on <b>elliptic curves</b> (X25519, Ed25519), which give equal security with much shorter keys.</p>

<h3>3. Diffie–Hellman: a shared secret in public</h3>
<p>Here is how two strangers solve the opening puzzle, with toy numbers. Alice and Bob publicly agree on $p=23$ and $g=5$. Alice secretly picks $a=6$; Bob secretly picks $b=15$.</p>
<ul><li>Alice sends $A=g^a \bmod p=5^6 \bmod 23=8$.</li>
<li>Bob sends $B=g^b \bmod p=5^{15} \bmod 23=19$.</li>
<li>Alice computes $B^a \bmod p=19^6 \bmod 23=2$.</li>
<li>Bob computes $A^b \bmod p=8^{15} \bmod 23=2$.</li></ul>
<p>Both get 2. Why must they agree? $B^a=(g^b)^a=g^{ab}$ and $A^b=(g^a)^b=g^{ab}$: the same number. The eavesdropper saw $p$, $g$, $A=8$ and $B=19$, but to get $g^{ab}$ she needs $a$ or $b$, which means solving a discrete logarithm. With 23 she could try every value; with a 2048-bit $p$ or an elliptic curve, she cannot. The shared number then becomes the AES key. This is <b>key exchange</b>.</p>

<h3>4. Public and private keys, and signatures</h3>
<p>In <b>public-key</b> (asymmetric) cryptography each party has a pair of keys: a <b>private key</b> kept secret and a <b>public key</b> derived from it and shared freely. The derivation is one of the one-way functions above, so the public key reveals nothing useful about the private one.</p>
<p>The most important use is the <b>digital signature</b>. The signer combines a message with her private key to produce a signature; anyone can check it against her public key. A valid signature proves two things: the message came from the holder of the private key (<b>authenticity</b>), and it hasn't been changed by even one bit (<b>integrity</b>). Software updates, Git commits, and the certificates that identify websites are all signed.</p>
<p>That answers the second half of the puzzle. Diffie–Hellman alone does not tell you <em>who</em> you share a key with; an attacker in the middle could run one exchange with you and another with the hospital. So the hospital's server presents a <b>certificate</b>: a document saying "this public key belongs to hospital.org", signed by a <b>certificate authority</b> whose public key is built into your browser. The server signs its part of the key exchange with the matching private key, which only the real hospital holds.</p>

<h3>5. Hash functions: fingerprints for data</h3>
<p>A <b>cryptographic hash function</b> (SHA-256, SHA-3, BLAKE3) maps any amount of data to a fixed-size <b>digest</b>, 256 bits for SHA-256. Three properties matter. It is <b>one-way</b>: from the digest you can't recover the input. It is <b>collision-resistant</b>: nobody can find two inputs with the same digest. And it shows an <b>avalanche effect</b>: changing one input bit flips about half the output bits, so similar files have unrelated digests.</p>
<p>Why is collision resistance believable when infinitely many inputs share $2^{256}$ outputs? Collisions must exist, but finding one by trial takes about $2^{128}$ attempts (the birthday bound: among $k$ random digests, a pair matches once $k$ is near the square root of the number of possible outputs), which is as infeasible as brute-forcing AES. Uses: verifying downloads (compare the file's SHA-256 with the published one), naming data by its content (Git commit IDs), and signing (you sign the short digest rather than the whole file). MD5 and SHA-1 have known collision attacks and must not be used for security.</p>

<h3>6. Message authentication codes</h3>
<p>A <b>MAC</b> (message authentication code), such as <b>HMAC-SHA256</b>, is a hash computed with a shared secret key mixed in. Only someone with the key can produce the right MAC for a message, so a valid MAC proves the message came from a key holder and wasn't altered. It is the symmetric cousin of a signature: faster, but both sides need the key, and anyone who can verify can also forge. Webhooks and API request signing use MACs.</p>

<h3>7. Storing passwords</h3>
<p>Never store passwords, either plainly or encrypted (whoever steals the key gets them all). Store a <b>slow, salted hash</b> made with <b>Argon2</b>, bcrypt or scrypt. When the user logs in, hash what they typed and compare. Two details matter. The <b>salt</b> is a random value stored with each user's hash and mixed into it, so two users with the same password get different hashes, and an attacker can't use a precomputed table of hashes of common passwords. <b>Slowness</b> is deliberate: SHA-256 is designed to be fast, so a GPU can test about $10^{10}$ guesses per second; Argon2 can be tuned to take, say, 0.1 s and lots of memory per guess, cutting an attacker to a handful per second per machine.</p>

<h3>8. Putting it together: TLS</h3>
<p>When your browser connects with HTTPS, <b>TLS</b> combines everything above. (1) The server sends its certificate; the browser checks the signature chain up to a trusted authority (signatures, hashes). (2) Both sides perform an <b>ephemeral</b> Diffie–Hellman exchange with fresh secrets, signed by the server. (3) The shared secret is turned into AES-GCM or ChaCha20 keys, which protect all the data. Because the Diffie–Hellman secrets are thrown away afterwards, stealing the server's private key later does not decrypt recorded past traffic: this is <b>forward secrecy</b>.</p>
<p>Large quantum computers would break RSA and elliptic-curve cryptography, because they could solve factoring and discrete logarithms efficiently. New <b>post-quantum</b> standards (ML-KEM for key exchange, ML-DSA for signatures) are being deployed now, often combined with X25519.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: Diffie–Hellman with your own numbers</b><p>With $p=23$, $g=5$, Alice picks $a=4$ and Bob picks $b=3$. Find the shared secret.</p>
<p>$A=5^4 \bmod 23=625 \bmod 23$. Since $23\times27=621$, $A=4$. $B=5^3 \bmod 23=125 \bmod 23=125-115=10$. Alice: $10^4 \bmod 23=10000 \bmod 23$; $23\times434=9982$, so 18. Bob: $4^3 \bmod 23=64 \bmod 23=18$. Shared secret 18.</p></div>

<div class="ex"><b>Example 2: choosing the tool</b><p>(a) Check a downloaded 50 GB reference genome isn't corrupted. (b) Prove a release of your lab's software came from you. (c) Let a webhook receiver confirm a message came from your server, which shares a secret with it.</p>
<p>(a) Hash: compare its SHA-256 with the published value. (b) Signature with your private key; users verify with your public key. (c) HMAC with the shared secret.</p></div>

<div class="ex"><b>Example 3: how much a salt and slow hash buy</b><p>A database of 1 million unsalted SHA-256 password hashes leaks. Then compare salted Argon2 at 0.1 s per guess.</p>
<p>Unsalted fast hash: the attacker hashes a 10-billion-word dictionary once (about 1 s on a GPU) and looks up every user at the same time. Salted Argon2: each user must be attacked separately, and each guess costs 0.1 s, so trying even 1000 common passwords per user takes $10^6\times1000\times0.1=10^8$ s, about 3 years of computing for one machine.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Inventing your own cryptography or protocol.</b> Use high-level, well-reviewed libraries (libsodium/PyNaCl, the <code>cryptography</code> package's Fernet).</p>
<p><b>Using <code>random</code> for tokens or keys.</b> It is predictable; use <code>secrets</code>.</p>
<p><b>Encrypting without authentication,</b> or reusing a nonce with the same key.</p>
<p><b>Hashing passwords with a fast hash</b> (MD5, SHA-256) or without a salt.</p>
<p><b>Confusing hashing with encryption.</b> A hash can't be decrypted; encryption is meant to be reversed by the key holder.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why is a 128-bit key enough to defeat brute force?</li>
<li>In Diffie–Hellman, why do both sides arrive at the same number, and why can't the eavesdropper?</li>
<li>What does a certificate add that Diffie–Hellman alone lacks?</li>
<li>Why must a password hash be slow, when most hashes are designed to be fast?</li>
<li>What is forward secrecy, and which part of TLS provides it?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Which primitive: (a) verify a downloaded dataset wasn't corrupted; (b) prove a software update came from the vendor; (c) store user passwords?</p><details><summary>Show solution</summary><p>(a) A hash (SHA-256 checksum). (b) A digital signature. (c) A slow salted password hash (Argon2).</p></details></div>
<div class="prob"><p>Why is encrypting without authentication (e.g. AES-CBC alone) risky?</p><details><summary>Show solution</summary><p>An attacker can modify ciphertext to cause predictable changes, or exploit padding errors. Authenticated encryption detects any tampering.</p></details></div>
<div class="prob"><p>Why salt password hashes?</p><details><summary>Show solution</summary><p>So identical passwords give different hashes, defeating precomputed tables and forcing the attacker to crack each user separately.</p></details></div>
<div class="prob"><p>With $p=23$, $g=5$, $a=2$, $b=5$, compute $A$, $B$ and the shared secret.</p><details><summary>Show solution</summary><p>$A=25 \bmod 23=2$. $B=5^5=3125$; $23\times135=3105$, so $B=20$. Alice: $20^2=400$, $400-391=9$. Bob: $2^5=32 \bmod 23=9$. Secret 9.</p></details></div>
<div class="prob"><p>A 64-bit key can be tested at $10^{12}$ keys per second. How long to try all keys?</p><details><summary>Show solution</summary><p>$2^{64}\approx1.8\times10^{19}$, so $1.8\times10^7$ s, about 7 months: feasible for a determined attacker. That is why 128 bits is the minimum.</p></details></div>
<div class="prob"><p>Why does a signature on a large file sign its hash rather than the file itself?</p><details><summary>Show solution</summary><p>Public-key operations are slow and work on small numbers. A 256-bit digest stands in for the file, and collision resistance means no one can find a different file with the same digest.</p></details></div>
<div class="prob"><p>An attacker in the café intercepts your Diffie–Hellman exchange and runs one with you and another with the server. What stops this in TLS?</p><details><summary>Show solution</summary><p>The server signs its key-exchange message with the private key matching its certificate. The attacker can't produce that signature, so your browser rejects the forged exchange.</p></details></div>
<div class="prob"><p>An attacker records a TLS session today and steals the server's private key next year. Can she decrypt the recording?</p><details><summary>Show solution</summary><p>Not with ephemeral Diffie–Hellman: the session key came from temporary secrets that were discarded. The long-term key only signed the exchange. This is forward secrecy.</p></details></div>
</div>
''', ['d1-31'])
