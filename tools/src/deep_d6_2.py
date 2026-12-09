import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-2', 'Foundation', r'''
<p>Type <code>0.1 + 0.2 == 0.3</code> into Python and it answers <code>False</code>. Add 1 to the largest number a 32-bit counter can hold and you get a large <em>negative</em> number. A file of French text opens full of symbols like "Ã©". These are not bugs in Python or your editor. They are consequences of one fact: inside a computer, everything (numbers, text, colours, sound, DNA) is stored as a fixed number of bits, 0s and 1s, and there are only so many patterns a fixed number of bits can make. This lesson shows how each kind of data is encoded, and why each encoding has exactly the quirks it has.</p>

<h2>Core ideas</h2>

<h3>1. Place value, in any base</h3>
<p>The decimal number 347 means $3\times100+4\times10+7\times1$: each place is worth ten times the one to its right. Nothing is special about ten except that we have ten fingers. A computer is built from switches with two states, so it uses <b>base 2</b> (binary), where each place is worth twice the one to its right: 1, 2, 4, 8, 16, ...</p>
$$1011_2=1\cdot8+0\cdot4+1\cdot2+1\cdot1=11.$$
<p>To convert the other way, ask which powers of 2 fit. 200: the largest power of 2 that fits is 128, leaving 72; then 64, leaving 8; then 8, leaving 0. So $200=128+64+8=11001000_2$. Equivalently, divide by 2 repeatedly and read the remainders from the bottom up.</p>
<p>Binary strings get long, so programmers write them in <b>hexadecimal</b>, base 16, with digits 0–9 then A–F for 10–15. Since $16=2^4$, <b>one hex digit is exactly four bits</b>, and you can convert by splitting into groups of four: $1100\,1000_2=\text{C8}_{16}$ (1100 is 12, which is C; 1000 is 8). Hex is just a compact way of writing binary. In code it is written with a prefix: <code>0xC8</code>.</p>
<div class="viz" data-viz="binary"></div>
<p>Eight bits make a <b>byte</b>, which can hold $2^8=256$ different patterns. Memory sizes go up in powers of 2: $2^{10}=1024$ bytes is a kibibyte (KiB), close to but not exactly 1000.</p>

<h3>2. Counting the patterns</h3>
<p>Each extra bit doubles the number of possible patterns: 1 bit gives 2, 2 bits give 4 (00, 01, 10, 11), and $n$ bits give $2^n$. This one fact sets every limit in this lesson. An 8-bit number has 256 possible values; a 32-bit number about 4.3 billion; a 64-bit number about $1.8\times10^{19}$. Any value outside the range simply cannot be stored.</p>

<h3>3. Negative numbers: two's complement</h3>
<p>How do you store $-5$ with no minus sign available? The trick used by every modern computer is <b>two's complement</b>. Picture an 8-bit counter as a car's odometer that rolls over: going down one step from 00000000 gives 11111111. So let 11111111 <em>mean</em> $-1$, 11111110 mean $-2$, and so on. Formally, the top bit is given a negative weight: in 8 bits, the place values are $-128, 64, 32, 16, 8, 4, 2, 1$.</p>
$$11111011_2=-128+64+32+16+8+0+2+1=-5.$$
<p>The quick recipe to negate: <b>invert every bit and add 1</b>. For 5 = 00000101: invert to 11111010, add 1 to get 11111011. Why does this work? Inverting $x$ gives $11111111-x$, which is $-1-x$ under our rule, and adding 1 gives $-x$.</p>
<p>The payoff: <b>the same adding circuit works for negative numbers</b>. $5+(-5)$: 00000101 + 11111011 = 1 00000000, and the ninth bit falls off the end, leaving 0. No special hardware is needed for subtraction. An 8-bit signed number covers $-128$ to $127$.</p>
<!--fig-->

<h3>4. Overflow</h3>
<p>What is $127+1$ in 8-bit signed arithmetic? 01111111 + 1 = 10000000, which under two's complement is $-128$. The counter rolls over. This is <b>overflow</b>, and the hardware usually does not complain. It has caused real disasters. The Ariane 5 rocket (1996) self-destructed 37 seconds after launch when a 64-bit floating-point velocity was converted to a 16-bit integer that could not hold it. Many systems that store time as seconds since 1970 in a signed 32-bit integer will overflow in January 2038.</p>
<p>Python's own integers grow as needed and never overflow, but NumPy arrays use fixed-width types and wrap around silently: <code>np.int8(127) + np.int8(1)</code> gives $-128$ (with at most a warning).</p>

<h3>5. Floating point: scientific notation in binary</h3>
<p>To store very large and very small numbers, computers use the binary version of scientific notation. Just as $6.02\times10^{23}$ is a few significant digits times a power of ten, a floating-point number is stored as</p>
$$\pm\,1.\text{(fraction bits)}\times2^{\text{exponent}}.$$
<p>The IEEE 754 standard <b>float64</b> ("double") uses 1 sign bit, 11 exponent bits and 52 fraction bits. 52 bits of fraction give about $52\times\log_{10}2\approx16$ significant decimal digits; the exponent reaches about $10^{\pm308}$. <b>float32</b> has about 7 digits; float16 and bfloat16 about 3, which is enough for many neural-network calculations and uses a quarter of the memory.</p>
<!--fig-->
<p><b>Why $0.1+0.2\ne0.3$.</b> In base 10, $\frac13=0.3333\ldots$ never ends, because 3 does not divide a power of 10. In base 2, only fractions whose denominator is a power of 2 terminate. $\frac1{10}$ has a factor of 5 in its denominator, so in binary it is $0.000110011001100\ldots$ repeating forever. The computer stores the nearest 52-bit approximation. The tiny errors in 0.1 and 0.2 do not cancel, so their sum lands on a slightly different float from the one nearest 0.3. The lesson: <b>never test floats for exact equality</b>; check whether they are close (<code>math.isclose</code>, <code>np.allclose</code>).</p>
<p>Special values handle the edge cases: $+\infty$ and $-\infty$ (from overflow or dividing by zero), <b>NaN</b> ("not a number", e.g. $0/0$), and $-0$. NaN is not equal to anything, even itself, so <code>x != x</code> is a classic NaN test.</p>

<h3>6. Text: characters are numbers too</h3>
<p>Text is stored by giving every character a number. <b>ASCII</b> (1963) used 7 bits for 128 characters: English letters, digits, punctuation. 'A' is 65, 'a' is 97 (the lowercase letters are exactly 32 = $100000_2$ later, so changing case flips one bit). That is not enough for the world's languages, so <b>Unicode</b> assigns a number (a <b>code point</b>) to every character in every script, over 150,000 of them, including emoji.</p>
<p>Code points then have to be turned into bytes. <b>UTF-8</b>, the dominant encoding, uses 1 byte for ASCII characters and 2–4 bytes for others. A clever design: plain English text in UTF-8 is byte-for-byte identical to ASCII. The garbled "Ã©" happens when the two UTF-8 bytes for "é" (0xC3 0xA9) are read by a program that assumes an older one-byte-per-character encoding, where 0xC3 is "Ã" and 0xA9 is "©". The bytes are right; the interpretation is wrong. Always state the encoding when you read or write text files.</p>

<h3>7. Working with bits directly</h3>
<p>Bitwise operators act on each bit position independently: <code>&amp;</code> (AND), <code>|</code> (OR), <code>^</code> (XOR), <code>~</code> (NOT), and shifts <code>&lt;&lt;</code>, <code>&gt;&gt;</code>. Shifting left by $k$ places multiplies by $2^k$, just as appending a zero in decimal multiplies by 10. A <b>mask</b> picks out some bits: AND with 1s where you want to keep bits and 0s elsewhere.</p>
''' + C('''
rgb = 0x1A7F5C            # a colour: red 0x1A, green 0x7F, blue 0x5C
green = (rgb >> 8) & 0xFF # shift green into the lowest byte, then keep 8 bits
print(green)              # 127
flags = 0b0000
flags |= 0b0100           # set bit 2
is_set = bool(flags & 0b0100)
''') + r'''
<p>XOR has a special property: $x\oplus k\oplus k=x$. Applying the same key twice undoes it, which is why XOR appears in checksums, simple ciphers and RAID storage.</p>

<h3>8. Everything else is an agreed encoding</h3>
<p>A colour <code>#1A7F5C</code> is three bytes: red, green, blue. An image is a grid of such pixels. Sound is a list of amplitude samples, typically 44,100 per second at 16 bits each. A DNA base needs only 2 bits (A, C, G, T are 00, 01, 10, 11), so a human genome of 3.1 billion bases fits in about 775 MB. A file format is just an agreement about what each byte means. One more agreement matters: <b>endianness</b>, the order in which the bytes of a multi-byte number are stored. Little-endian machines (x86, most ARM) store the least significant byte first; network protocols use big-endian. Mixing them up turns 1 into 16,777,216.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: conversions</b><p>Convert 200 to binary and hex, and $\text{3F}_{16}$ to decimal.</p>
<p>$200=128+64+8=11001000_2$. Split into nibbles: $1100=\text{C}$, $1000=8$, so $\text{C8}_{16}$. $\text{3F}_{16}=3\times16+15=63$, which in binary is $0011\,1111$.</p></div>

<div class="ex"><b>Example 2: a negative number and an overflow</b><p>Represent $-20$ in 8-bit two's complement, then compute $100+50$ in 8-bit signed arithmetic.</p>
<p>$20=00010100$. Invert: 11101011. Add 1: <b>11101100</b>. Check with negative top weight: $-128+64+32+8+4=-20$ ✓.</p>
<p>$100+50=150$, but the largest 8-bit signed value is 127. In bits, $01100100+00110010=10010110$, which reads as $-128+16+4+2=-106$. The true answer minus 256: overflow wraps by exactly $2^8$.</p></div>

<div class="ex"><b>Example 3: how big is the data?</b><p>A microscope records 2048 × 2048 images, 16 bits per pixel, 3 colour channels, 10 images per second for an hour. How much data?</p>
<p>One image: $2048\times2048\times3\times2$ bytes $=25.2$ MB. Per hour: $25.2\text{ MB}\times10\times3600\approx906$ GB, nearly a terabyte. Storing it as float64 instead of 16-bit integers would quadruple that. Choosing data types is a real engineering decision.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Testing floats with ==.</b> Use a tolerance. Also, adding a tiny number to a huge one can lose it entirely: in float64, $10^{16}+1=10^{16}$.</p>
<p><b>Ignoring integer width.</b> NumPy, C, databases and image formats use fixed widths. Values beyond the range wrap or are clipped without warning.</p>
<p><b>Assuming one byte per character.</b> In UTF-8, "é" is 2 bytes and an emoji is 4. String length in characters and size in bytes differ.</p>
<p><b>Confusing KB and KiB.</b> 1 KB is 1000 bytes; 1 KiB is 1024. Disk makers use the first; operating systems often the second.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why is one hexadecimal digit exactly four binary digits?</li>
<li>Explain why "invert and add 1" negates a two's-complement number.</li>
<li>Why can 0.5 be stored exactly in binary floating point but 0.1 cannot?</li>
<li>What actually goes wrong when "café" displays as "cafÃ©"?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Convert 200 to binary and hex, then 0xFF to decimal.</p><details><summary>Show solution</summary><p>$11001000_2=\text{C8}_{16}$. $\text{FF}=15\times16+15=255$.</p></details></div>
<div class="prob"><p>What is $-5$ in 8-bit two's complement?</p><details><summary>Show solution</summary><p>$5=00000101$; invert: 11111010; add 1: 11111011 (0xFB).</p></details></div>
<div class="prob"><p>How many distinct values fit in 32 bits? What is the largest signed int32?</p><details><summary>Show solution</summary><p>$2^{32}\approx4.29\times10^9$. The largest signed value is $2^{31}-1=2{,}147{,}483{,}647$.</p></details></div>
<div class="prob"><p>An RGB image is 4000 × 3000 pixels at 8 bits per channel. What is its uncompressed size?</p><details><summary>Show solution</summary><p>$4000\times3000\times3=36{,}000{,}000$ bytes $=36$ MB.</p></details></div>
<div class="prob"><p>Compute <code>0b1100 ^ 0b1010</code>, <code>0x0F &amp; 0x3C</code> and <code>5 &lt;&lt; 3</code>.</p><details><summary>Show solution</summary><p>XOR: 0110 = 6. AND: 0000 1111 &amp; 0011 1100 = 0000 1100 = 12. $5\times2^3=40$.</p></details></div>
<div class="prob"><p>Write $0.625$ in binary. Can it be stored exactly in a float?</p><details><summary>Show solution</summary><p>$0.625=\frac12+\frac18=0.101_2$. Yes: its denominator (8) is a power of 2, so the binary expansion ends.</p></details></div>
<div class="prob"><p>A signed 32-bit counter of seconds since 1 January 1970 overflows when? (A year is about $3.156\times10^7$ s.)</p><details><summary>Show solution</summary><p>$\frac{2^{31}}{3.156\times10^7}=\frac{2.147\times10^9}{3.156\times10^7}\approx68.05$ years after 1970: January 2038.</p></details></div>
<div class="prob"><p>How many bytes does a 10,000-base DNA sequence take as ASCII text, and as 2 bits per base?</p><details><summary>Show solution</summary><p>ASCII: 1 byte per base, 10,000 bytes. 2-bit packing: $10{,}000\times2/8=2500$ bytes, four times smaller.</p></details></div>
</div>
''', ['d6-1'])
