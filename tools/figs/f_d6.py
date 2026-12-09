import math
from dg import *

F = {}
F['d6-1'] = [cycle(['Fetch instruction', 'Decode', 'Execute', 'Write back'], 'The fetch–decode–execute cycle. A modern CPU repeats it billions of times a second, overlapping several instructions at once (pipelining).', center='program counter moves on'),
             scale([(1, 'Register', '≈ 0.3 ns'), (3, 'L1 cache', '≈ 1 ns'), (12, 'L2 cache', '≈ 4 ns'), (100, 'L3 cache', '≈ 15 ns'), (300, 'RAM', '≈ 100 ns'), (3e5, 'SSD', '≈ 100 µs'), (3e7, 'Hard disk', '≈ 10 ms')],
                   'The memory hierarchy, with rough access times (log scale). Each step down is bigger and cheaper but slower, which is why caches and data locality matter so much.', log=True, left='fast, small', right='slow, big')]
F['d6-3'] = flow([('New', 'process created'), ('Ready', 'waiting for a CPU'), ('Running', 'on a CPU'), ('Blocked', 'waiting for I/O'), ('Terminated', '')],
                 'Process states. The scheduler moves processes between Ready and Running many times per second; a process that asks for disk or network goes to Blocked until the data arrives.', hl=(2,))
F['d6-4'] = flow([('cat data.csv', 'print the file'), ('grep "error"', 'keep matching lines'), ('sort', 'order them'), ('uniq -c', 'count duplicates')],
                 'The Unix pipe: small programs each do one thing, and | joins them so one\'s output is the next one\'s input.')
F['d6-5'] = layers([('Application', 'HTTP, DNS, SSH · what the program means'), ('Transport', 'TCP (reliable), UDP (fast) · ports'), ('Internet', 'IP · addresses and routing between networks'), ('Link', 'Ethernet, Wi-Fi · frames on one physical network')],
                   'The TCP/IP stack. Sending wraps data in one header per layer; receiving unwraps them in reverse.', side='closer to the user')
F['d6-6'] = compare([('Variables and types', ['Name a value', 'int, float, string, bool, list']), ('Control flow', ['if / else: choose', 'for / while: repeat']), ('Functions', ['Name a reusable piece of logic', 'Inputs → outputs']), ('Data structures', ['Group values', 'lists, dictionaries, sets'])],
                    'The four building blocks that every programming language shares.')
F['d6-7'] = flow([('Write code', 'script or notebook'), ('Interpreter', 'compiles to bytecode on the fly'), ('Python VM', 'runs it line by line'), ('Libraries in C', 'NumPy, pandas do the heavy lifting')],
                 'Why Python is both easy and fast enough: your code is simple and interpreted, while the expensive loops run inside compiled libraries.')
F['d6-8'] = flow([('Call stack', 'runs synchronous code'), ('Web APIs', 'timers, fetch run elsewhere'), ('Task queue', 'finished callbacks wait'), ('Event loop', 'moves a task onto the empty stack')],
                 'The JavaScript event loop. One thread, but it never blocks on slow work: it hands it off and handles the result later. That is what async/await is built on.')
F['d6-9'] = compare([('Ownership', ['Every value has one owner', 'Value is freed when the owner goes out of scope']), ('Borrowing', ['Many readers (&T) or one writer (&mut T), never both', 'Checked at compile time']),
                     ('Result', ['No garbage collector', 'No use-after-free or data races in safe code'])], "Rust's three rules for memory safety without a garbage collector.")
F['d6-10'] = grid(['Array', 'Linked list', 'Hash table', 'Balanced tree', 'Heap'], ['Lookup', 'Insert', 'Good for'],
                  [['O(1) by index', 'O(n)', 'fast iteration, indexing'], ['O(n)', 'O(1) at a known spot', 'frequent insertions'], ['O(1) average', 'O(1) average', 'key → value lookups'],
                   ['O(log n)', 'O(log n)', 'sorted data, range queries'], ['O(1) for the min', 'O(log n)', 'priority queues']],
                  'Common data structures and their costs. Choosing the right one often matters more than optimising code.')
F['d6-12'] = hub('Object-oriented programming', [('Encapsulation', 'hide internal state'), ('Abstraction', 'expose a simple interface'), ('Inheritance', 'reuse a parent class'), ('Polymorphism', 'one call, many behaviours')],
                 'The four pillars of OOP. Modern style favours composition (objects containing objects) over deep inheritance trees.')
F['d6-13'] = flow([('[1, 2, 3, 4, 5]', ''), ('filter(odd)', '[1, 3, 5]'), ('map(square)', '[1, 9, 25]'), ('reduce(+)', '35')],
                  'Functional style: build programs by chaining pure functions that take data in and give new data out, never changing the original.')
F['d6-14'] = compare([('Stack', ['Function locals', 'Freed automatically when the function returns', 'Fast, small, fixed size']), ('Heap', ['Data that outlives a function call', 'Freed by you, a garbage collector, or ownership rules', 'Large, flexible, slower'])],
                     'Where a program keeps its data. Concurrency bugs mostly come from two threads touching the same heap data without coordination.')
F['d6-15'] = grid(['students', 'enrolments', 'courses'], ['Columns', 'Key'], [['id, name, year', 'id (primary)'], ['student_id, course_id, grade', 'student_id, course_id (foreign keys)'], ['id, title, credits', 'id (primary)']],
                  'A relational schema. JOIN follows the foreign keys: SELECT name, title FROM students JOIN enrolments ON students.id = student_id JOIN courses ON courses.id = course_id.')
F['d6-16'] = compare([('Relational (SQL)', ['Tables with a fixed schema', 'Strong consistency, joins', 'PostgreSQL']), ('Document', ['JSON-like records', 'Flexible schema', 'MongoDB']), ('Key–value', ['Lookup by key only', 'Very fast caching', 'Redis']), ('Columnar', ['Stores columns together', 'Fast analytics', 'Parquet, BigQuery'])],
                     'Storage models suit different access patterns. Model the data around the questions you will ask of it.')
F['d6-17'] = flow([('Client', 'GET /users/42'), ('Load balancer', 'picks a server'), ('API server', 'checks auth, applies logic'), ('Database / cache', 'fetches the data'), ('Response', '200 OK + JSON')],
                  'A request through a typical distributed web service. Any hop can fail or be slow, so real systems add timeouts, retries and monitoring.')
F['d6-18'] = flow([('Working directory', 'edit files'), ('Staging area', 'git add'), ('Local repository', 'git commit'), ('Remote (GitHub)', 'git push')],
                  'The three local areas of Git plus the remote. git pull brings others\' commits back down.')
F['d6-19'] = layers([('End-to-end tests', 'few · slow · test the whole system'), ('Integration tests', 'some · components working together'), ('Unit tests', 'many · fast · one function at a time')],
                    'The testing pyramid: lots of cheap, fast unit tests at the base and a few expensive end-to-end tests on top.')
F['d6-20'] = layers([('Presentation', 'UI, API endpoints'), ('Application', 'use cases, orchestration'), ('Domain', 'business rules'), ('Infrastructure', 'database, files, external services')],
                    'A layered architecture. Each layer depends only on the ones below, so you can swap the database or the UI without rewriting the rules.')
F['d6-21'] = grid(['Spoofing', 'Tampering', 'Repudiation', 'Information disclosure', 'Denial of service', 'Elevation of privilege'], ['Threat to', 'Defence'],
                  [['authentication', 'strong auth, MFA'], ['integrity', 'signatures, checksums'], ['non-repudiation', 'audit logs'], ['confidentiality', 'encryption, access control'], ['availability', 'rate limits, redundancy'], ['authorisation', 'least privilege']],
                  'STRIDE: a checklist for threat modelling. For each component, ask which of the six could happen and what stops it.')
F['d6-22'] = compare([('Symmetric', ['One shared secret key', 'Fast: bulk data (AES)', 'Problem: how to share the key?']), ('Asymmetric', ['Public key encrypts, private key decrypts', 'Slow; used for key exchange and signatures (RSA, ECC)']), ('Hash', ['One-way fingerprint (SHA-256)', 'Detects any change', 'Passwords: slow salted hashes'])],
                     'The three primitives of cryptography. HTTPS uses asymmetric crypto to agree a key, then symmetric crypto for the data.')
F['d6-23'] = layers([('SaaS', 'you use the software · Gmail'), ('PaaS', 'you deploy code · Heroku, App Engine'), ('IaaS', 'you manage virtual machines · EC2'), ('On-premises', 'you manage everything, including hardware')],
                    'Cloud service models: each step up hands more of the stack to the provider.', side='less for you to manage')
F['d6-24'] = compare([('Virtual machine', ['Full guest OS on a hypervisor', 'Strong isolation', 'Gigabytes, minutes to boot']), ('Container', ['Shares the host kernel', 'Packages app + dependencies', 'Megabytes, starts in seconds'])],
                     'Containers are lighter than VMs because they virtualise the operating system, not the hardware.')
F['d6-25'] = flow([('Source code', 'x = a + 2'), ('Lexer', 'tokens'), ('Parser', 'syntax tree'), ('Semantic analysis', 'types, scopes'), ('Optimiser', 'faster equivalent code'), ('Code generator', 'machine code or bytecode')],
                  'The stages of a compiler. An interpreter shares the front end but executes the tree or bytecode directly.')
F['d6-26'] = plot([(lambda k, p=p: 1 / ((1 - p) + p / 2 ** k), f'{int(p * 100)}% parallel', c, 8.5) for p, c in ((0.5, 'm'), (0.9, 'w'), (0.99, 'a'))],
                  "Amdahl's law: the serial part of a program caps the speed-up. Even with 99% of the work parallel, no number of processors gets you past 100×.",
                  (0, 10), (0, 100), 'number of processors', 'speed-up', xticks=[(k, str(2 ** k)) for k in range(11)])
F['d6-27'] = flow([('Raw data', 'never edit it'), ('Scripts', 'versioned in Git'), ('Environment', 'pinned versions'), ('Outputs', 'figures, tables'), ('Paper', 'regenerated by one command')],
                  'A reproducible scientific-computing workflow: anyone can rerun the whole chain and get the same results.')
F['d6-28'] = flow([('Fork + branch', ''), ('Commit changes', 'small, focused'), ('Open pull request', 'explain why'), ('Review + CI', 'comments, tests'), ('Merge', '')],
                  'The open-source contribution loop. Reviews catch bugs, spread knowledge and keep the code consistent.')


# ================================================================ extra figures (build-up rewrite)
def X(k, *figs):
    """Append figures to lesson k (they go at its <!--fig--> markers, in order)."""
    v = F.get(k, [])
    F[k] = (v if isinstance(v, list) else [v]) + list(figs)


def R(x, y, w, h, c='b', rx=4, st=''):
    s = f' style="{st}"' if st else ''
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" class="{c}"{s}/>'


def T(x, y, s, c='t', a='middle'):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{c}" text-anchor="{a}">{esc(s)}</text>'


_AR = {'': '', 'm': ' marker-end="ARROW"', 'a': ' marker-end="AARROW"'}


def Ln(x1, y1, x2, y2, c='ln', arr=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{c}"{_AR[arr]}/>'


def Pl(pts, c='ln', arr=''):
    return '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" class="{c}" style="fill:none"{_AR[arr]}/>'


def Bx(x, y, w, h, s, c='b', tc='t h', sub=None):
    o = R(x, y, w, h, c) + T(x + w / 2, y + h / 2 + (4.5 if not sub else -3), s, tc)
    if sub: o += T(x + w / 2, y + h / 2 + 12, sub, 'm')
    return o


INK = 'stroke:var(--ink);stroke-width:2'


# ---- d6-1: memory hierarchy (existing), cache lines, pipeline
def _d6_1_cache():
    s = ''; cw = 18; x0 = 150
    s += T(320, 14, 'A 4 × 16 grid of 8-byte numbers stored row by row; each thick box is one 64-byte cache line', 'm')
    for r in range(4):
        y = 28 + r * 26
        s += T(x0 - 10, y + 16, f'row {r}', 'm', 'end')
        for c in range(16):
            s += R(x0 + c * cw, y, cw, 22, 'a' if r == 0 else 'b', 0)
        for k in range(2):
            s += R(x0 + k * 8 * cw, y, 8 * cw, 22, 'ln', 0, 'stroke-width:2.6')
        s += f'<circle cx="{x0 + 9:.1f}" cy="{y + 11:.1f}" r="5" class="wf"/>'
    s += Ln(x0 + 4, 142, x0 + 16 * cw - 4, 142, 'al', 'a') + T(x0 + 8 * cw, 160, 'along a row (blue): 1 miss, then 7 hits in each line', 't')
    xr = x0 + 16 * cw + 14
    s += T(xr, 44, 'down a column (red):', 't', 'start') + T(xr, 62, 'each step jumps a whole', 'm', 'start')
    s += T(xr, 77, 'row, landing in a new', 'm', 'start') + T(xr, 92, 'cache line: every access', 'm', 'start') + T(xr, 107, 'is a miss', 'm', 'start')
    return raw(s, 640, 170, 'Why row order beats column order. Walking along a row uses all 8 numbers in each 64-byte cache line; walking down a column touches a different line every time.')


def _d6_1_pipe():
    st = ['F', 'D', 'E', 'M', 'W']
    s = ''; cw = 52; x0 = 120; y0 = 34; rh = 28
    s += T(x0 - 10, y0 - 12, 'cycle', 'm', 'end')
    for c in range(9):
        s += T(x0 + c * cw + cw / 2, y0 - 12, f'{c + 1}', 'm')
    for i in range(5):
        y = y0 + i * rh
        s += T(x0 - 10, y + 18, f'instruction {i + 1}', 't', 'end')
        for k in range(5):
            s += Bx(x0 + (i + k) * cw + 2, y + 2, cw - 4, rh - 4, st[k], 'a' if k == 4 else 'b')
    yb = y0 + 5 * rh + 10
    s += Ln(x0 + 4 * cw + 4, yb, x0 + 9 * cw - 4, yb, 'al')
    s += T(x0 + 6.5 * cw, yb + 18, 'pipeline full: one instruction finishes every cycle', 't')
    s += T(320, yb + 40, 'F fetch · D decode · E execute · M memory access · W write back', 'm')
    return raw(s, 640, yb + 50, 'A 5-stage pipeline. Each instruction still takes 5 cycles, but a new one starts every cycle, so 5 instructions finish in 9 cycles instead of 25.')


X('d6-1', _d6_1_cache(), _d6_1_pipe())


# ---- d6-2: place value + hex, two's complement wheel, float64 layout
def _d6_2_place():
    bits = '11001000'; s = ''; bw = 58; x0 = 320 - 4 * bw
    for i, b in enumerate(bits):
        x = x0 + i * bw; w = 2 ** (7 - i)
        s += T(x + bw / 2, 18, str(w), 'm')
        s += Bx(x + 3, 26, bw - 6, 36, b, 'a' if b == '1' else 'b')
    s += T(x0 - 12, 18, 'place value', 'm', 'end') + T(x0 - 12, 49, 'bit', 'm', 'end')
    s += T(320, 86, '128 + 64 + 8 = 200', 't h')
    for k, (lab, v) in enumerate([('1100 = 12 = C', 'C'), ('1000 = 8', '8')]):
        x = x0 + k * 4 * bw
        s += Pl([(x + 4, 100), (x + 4, 108), (x + 4 * bw - 4, 108), (x + 4 * bw - 4, 100)])
        s += Ln(x + 2 * bw, 108, x + 2 * bw, 122)
        s += T(x + 2 * bw, 138, lab, 'm')
        s += Bx(x + 2 * bw - 22, 146, 44, 30, v, 'a')
    s += T(320, 200, 'so 200 = 11001000₂ = 0xC8', 't h')
    return raw(s, 640, 210, 'Binary is place value with powers of 2. Each group of four bits is one hex digit, so 11001000 splits into C and 8.')


def _d6_2_wheel():
    cx, cy, r = 250, 170, 118; s = ''
    s += f'<circle cx="{cx}" cy="{cy}" r="{r}" class="ln" style="fill:none"/>'
    for k in range(16):
        a = 2 * math.pi * k / 16
        x, y = cx + r * math.sin(a), cy - r * math.cos(a)
        v = k if k < 8 else k - 16
        s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" class="{"wf" if k in (7, 8) else "af" if v < 0 else "mf"}"/>'
        xo, yo = cx + (r + 30) * math.sin(a), cy - (r + 30) * math.cos(a) + 4
        s += T(xo, yo, format(k, '04b'), 'm')
        xi, yi = cx + (r - 24) * math.sin(a), cy - (r - 24) * math.cos(a) + 5
        s += T(xi, yi, str(v).replace('-', '−'), 't h')
    # overflow arc between 0111 and 1000 (bottom)
    a0, a1 = 2 * math.pi * 7.15 / 16, 2 * math.pi * 7.85 / 16
    pts = [(cx + (r + 8) * math.sin(a0 + (a1 - a0) * t / 10), cy - (r + 8) * math.cos(a0 + (a1 - a0) * t / 10)) for t in range(11)]
    s += Pl(pts, 'w', 'm')
    s += T(cx, cy - 8, '4-bit patterns', 'm') + T(cx, cy + 10, '(outside) and', 'm') + T(cx, cy + 28, 'signed value (inside)', 'm')
    xr = 450
    s += T(xr, 70, 'Counting up from 0 goes', 't', 'start') + T(xr, 88, 'clockwise. Past 7 (0111)', 't', 'start')
    s += T(xr, 106, 'the next pattern, 1000,', 't', 'start') + T(xr, 124, 'means −8: overflow.', 't', 'start')
    s += T(xr, 162, 'Top bit 1 ⇒ negative.', 't', 'start') + T(xr, 180, 'Weights: −8, 4, 2, 1', 'm', 'start')
    s += T(xr, 198, '1011 = −8 + 2 + 1 = −5', 'm', 'start')
    s += T(xr, 236, 'Going down from 0000', 't', 'start') + T(xr, 254, 'rolls over to 1111 = −1,', 't', 'start') + T(xr, 272, 'like an odometer.', 't', 'start')
    return raw(s, 640, 330, "Two's complement on a 4-bit wheel (8 bits work the same way with 256 positions). Adding 1 always moves one step clockwise, so one adder handles positive and negative numbers alike, and overflow is the jump from the largest positive value to the most negative.")


def _d6_2_float():
    s = ''; x0 = 20; W = 600; u = W / 64
    parts = [(1, 'sign', '1 bit', 'w'), (11, 'exponent', '11 bits: range 10⁻³⁰⁸ to 10³⁰⁸', 'a'), (52, 'fraction', '52 bits: ≈ 16 significant digits', 'b')]
    x = x0
    for n, lab, sub, c in parts:
        w = n * u
        s += R(x, 30, w, 40, 'a' if c == 'a' else 'b', 2, 'stroke-width:2' if c == 'w' else '')
        if n > 1:
            s += T(x + w / 2, 55, lab, 't h')
        if n > 1: s += T(x + w / 2, 90, sub, 'm')
        x += w
    s += Pl([(x0 + u / 2, 28), (x0 + u / 2, 16), (x0 + 14, 16)]) + T(x0 + 18, 20, 'sign: 1 bit (+ or −)', 'm', 'start')
    s += T(x0, 120, 'value = ± 1.fraction × 2^(exponent − 1023)', 't h', 'start')
    s += T(x0, 142, '0.1 in binary = 0.000110011001100…  (repeats forever, so the 52 fraction bits hold only the nearest approximation)', 'm', 'start')
    return raw(s, 640, 152, 'The 64 bits of a float64 (IEEE 754 double). The fraction sets the precision, the exponent sets the range.')


X('d6-2', _d6_2_place(), _d6_2_wheel(), _d6_2_float())


# ---- d6-3: user/kernel boundary (replaces flow), process states, page translation
def _d6_3_modes():
    s = ''
    s += R(10, 8, 620, 92, 'b', 8) + T(22, 26, 'USER MODE', 'm', 'start')
    for i, n in enumerate(['your Python script', 'web browser', 'music player']):
        s += Bx(60 + i * 190, 36, 160, 44, n, 'a')
    s += R(10, 128, 620, 76, 'b', 8) + T(22, 146, 'KERNEL MODE', 'm', 'start')
    s += Bx(40, 152, 470, 40, 'kernel: scheduler · memory · file system · drivers')
    s += R(10, 232, 620, 46, 'b', 8) + T(22, 250, 'HARDWARE', 'm', 'start')
    s += T(320, 262, 'CPU cores · RAM · disk · network card', 't')
    s += Ln(140, 82, 140, 148, 'al', 'a') + T(150, 112, 'system call: open, read, write', 't', 'start') + T(150, 126, '(the only door; the kernel checks permission)', 'm', 'start')
    s += Ln(275, 194, 275, 228, 'ln', 'm')
    s += Pl([(540, 82), (540, 226)], 'w') + T(548, 150, 'direct access', 'm', 'start') + T(548, 166, 'is forbidden:', 'm', 'start') + T(548, 182, 'it traps ✗', 'm', 'start')
    return raw(s, 640, 286, 'User programs cannot touch the hardware. Every request goes through a system call, which switches the CPU into kernel mode at a fixed, checked entry point.')


def _d6_3_states():
    s = ''; H = 34; W = 112
    P = {'New': (10, 30), 'Ready': (170, 30), 'Running': (360, 30), 'Terminated': (520, 30), 'Blocked': (265, 170)}
    for k, (x, y) in P.items():
        s += Bx(x, y, W if k != 'Terminated' else 112, H, k, 'a' if k == 'Running' else 'b')
    c = lambda k: (P[k][0] + W / 2, P[k][1] + H / 2)
    s += Ln(10 + W + 2, 47, 168, 47, 'ln', 'm')
    s += Ln(170 + W + 2, 40, 358, 40, 'al', 'a') + T(328, 30, 'scheduled', 'm')
    s += Ln(358, 56, 170 + W + 2, 56, 'ln', 'm') + T(328, 74, 'time slice up', 'm')
    s += Ln(360 + W + 2, 47, 518, 47, 'ln', 'm') + T(496, 38, 'exit', 'm')
    s += Ln(400, 66, 345, 168, 'w', 'm') + T(392, 130, 'waits for disk,', 'm', 'start') + T(392, 144, 'network, a key', 'm', 'start')
    s += Ln(282, 168, 230, 66, 'ln', 'm') + T(232, 130, 'data arrives', 'm', 'end')
    s += T(320, 228, 'Most of a laptop’s ~400 processes sit in Blocked; only a few are Ready at any moment.', 'm')
    return raw(s, 640, 238, 'The life of a process. The scheduler moves it between Ready and Running every few milliseconds; asking for slow I/O sends it to Blocked so the core can run someone else.')


def _d6_3_pages():
    s = ''; y0 = 58
    s += T(20, 18, 'virtual address 0x3A7F', 't h', 'start')
    s += Bx(20, y0, 60, 40, '3', 'a', sub='page') + Bx(80, y0, 120, 40, 'A7F', sub='offset (12 bits)')
    x = 270; s += T(x + 70, 18, 'page table (this process)', 't h')
    for i, f in enumerate(['5', '2', '7', '9', '—']):
        y = y0 + i * 26
        s += Bx(x, y, 60, 24, str(i), 'a' if i == 3 else 'b', 't') + Bx(x + 70, y, 70, 24, f, 'a' if i == 3 else 'b', 't')
    s += T(x + 30, y0 + 146, 'virtual page', 'm') + T(x + 105, y0 + 146, 'frame', 'm')
    s += Pl([(50, y0 + 40), (50, y0 + 90), (266, y0 + 90)], 'al', 'a')
    s += T(540, 18, 'physical address 0x9A7F', 't h')
    s += Bx(460, y0, 60, 40, '9', 'a', sub='frame') + Bx(520, y0, 100, 40, 'A7F', sub='offset')
    s += Pl([(412, y0 + 90), (434, y0 + 90), (434, y0 + 20), (456, y0 + 20)], 'al', 'a')
    s += Pl([(140, y0), (140, 30), (570, 30), (570, y0 - 2)], 'dash', 'm')
    s += T(355, 48, 'offset copied unchanged', 'm')
    s += T(460, 120, 'An unmapped page (—)', 'm', 'start') + T(460, 135, 'gives a segmentation', 'm', 'start') + T(460, 150, 'fault or a page fault.', 'm', 'start')
    return raw(s, 640, y0 + 156, 'Address translation with 4 KiB pages (worked example 1). The MMU looks up the page number in the process’s page table and keeps the offset, so 0x3A7F becomes 0x9A7F.')


F['d6-3'] = [_d6_3_modes(), _d6_3_states(), _d6_3_pages()]


# ---- d6-4: directory tree (new first figure), pipeline moved to its section
def _d6_4_tree():
    s = ''
    N = {'/': (330, 14), 'home': (210, 74), 'usr': (330, 74), 'tmp': (450, 74), 'ana': (210, 134),
         'projects': (140, 194), 'data': (290, 194), 'rnaseq': (140, 254), 'results': (90, 314), 'raw.csv': (200, 314)}
    E = [('/', 'home'), ('/', 'usr'), ('/', 'tmp'), ('home', 'ana'), ('ana', 'projects'), ('ana', 'data'), ('projects', 'rnaseq'), ('rnaseq', 'results'), ('rnaseq', 'raw.csv')]
    for a, b in E:
        s += Ln(N[a][0], N[a][1] + 26, N[b][0], N[b][1], 'ln')
    for k, (x, y) in N.items():
        s += Bx(x - 42, y, 84, 26, k, 'a' if k in ('rnaseq',) else 'b', 't h' if k == '/' else 't')
    s += T(258, 151, '= ~ (your home)', 'm', 'start')
    s += T(92, 264, 'you are', 'm', 'end') + T(92, 278, 'here (pwd)', 'm', 'end')
    xr = 400
    s += T(xr, 170, 'absolute path, from the root:', 'm', 'start') + T(xr, 188, '/home/ana/data', 't h', 'start')
    s += T(xr, 222, 'relative path, from rnaseq:', 'm', 'start') + T(xr, 240, '../../data', 't h', 'start')
    s += T(xr, 256, '.. = up one level, . = here', 'm', 'start')
    s += Pl([(168, 252), (168, 223), (232, 166), (286, 192)], 'al', 'a').replace('style="fill:none"', 'style="fill:none;stroke-dasharray:5 4"')
    s += T(178, 240, '..', 't h', 'start') + T(206, 196, '..', 't h', 'start')
    return raw(s, 640, 346, 'The Linux file system is one tree rooted at /. A path names a route through it: absolute paths start at /, relative ones start where you are.')


F['d6-4'] = [_d6_4_tree(),
             flow([('cut -f2,5', 'keep columns 2 and 5 of data.csv'), ('sort', 'equal values become neighbours'), ('uniq -c', 'count each run'), ('sort -rn', 'biggest count first'), ('head', 'top 10')],
                  'The one-line pipeline from the lesson. Each | joins one program’s standard output to the next one’s standard input, so five small tools make a frequency table of a file too big for a spreadsheet.', vertical=False)]


# ---- d6-5: packets over routers (replaces stack), encapsulation, handshake timeline, latency vs bandwidth
def _d6_5_packets():
    s = ''
    N = {'R1': (170, 60), 'R2': (300, 40), 'R3': (300, 140), 'R4': (430, 60), 'R5': (430, 150), 'R6': (200, 160)}
    E = [('R1', 'R2'), ('R1', 'R3'), ('R1', 'R6'), ('R6', 'R3'), ('R2', 'R4'), ('R3', 'R4'), ('R3', 'R5'), ('R4', 'R5'), ('R2', 'R3')]
    s += Bx(10, 80, 90, 40, 'laptop', 'a', sub='Brussels') + Bx(540, 80, 90, 40, 'server', 'a', sub='California')
    s += Ln(100, 92, 152, 66, 'ln') + Ln(448, 70, 540, 94, 'ln') + Ln(448, 146, 540, 108, 'ln')
    for a, b in E:
        s += Ln(*N[a], *N[b], 'ln')
    # two routes
    s += Pl([(112, 84), (170, 48), (300, 28), (430, 48), (528, 84)], 'al', 'a')
    s += Pl([(112, 112), (176, 76), (300, 156), (430, 166), (528, 116)], 'w', 'm')
    for k, (x, y) in N.items():
        s += f'<circle cx="{x}" cy="{y}" r="15" class="b"/>' + T(x, y + 4, k, 'm')
    for i, (x, y, c) in enumerate([(235, 32, 'a'), (365, 32, 'a'), (240, 113, 'w')]):
        s += R(x - 10, y - 9, 20, 16, c if c == 'a' else 'b', 2) + T(x, y + 3, str([1, 3, 2][i]), 'm')
    s += T(320, 205, 'packets of ≤ 1500 bytes, each labelled with the destination address; routers pick the next hop', 'm')
    s += T(320, 222, 'independently, so packets can take different paths and arrive out of order', 'm')
    return raw(s, 640, 230, 'A message cut into packets. Each router makes one local decision about where to send each packet; if a link fails, later packets simply go another way.')


def _d6_5_encap():
    s = ''; y = 12
    rows = [('Application', [('HTTP request: GET /data.csv', 'a', 220)]),
            ('Transport', [('TCP header', 'b', 90), ('HTTP request', 'a', 220)]),
            ('Network', [('IP header', 'b', 80), ('TCP hdr', 'b', 64), ('HTTP request', 'a', 220)]),
            ('Link', [('Ethernet hdr', 'b', 96), ('IP hdr', 'b', 54), ('TCP hdr', 'b', 64), ('HTTP request', 'a', 220), ('trailer', 'b', 56)])]
    for i, (lay, parts) in enumerate(rows):
        yy = y + i * 46
        s += T(100, yy + 21, lay, 't h', 'end')
        x = 574 - sum(w for _, c, w in parts) + (56 if lay == 'Link' else 0)
        for lab, c, w in parts:
            s += Bx(x, yy, w, 32, lab, c, 't')
            x += w
    s += T(320, y + 4 * 46 + 12, 'Sending: each layer adds its own header going down. Receiving: unwrap in reverse, going up.', 'm')
    return raw(s, 640, y + 4 * 46 + 20, 'Envelopes inside envelopes. The HTTP request is the same bytes all the way down; each layer adds only the header it needs for its own job (ports and sequence numbers for TCP, addresses for IP, the next hop for Ethernet).')


def _d6_5_hand():
    s = ''; xc, xs = 150, 490; y0 = 40; dy = 26
    s += T(xc, 20, 'your laptop', 't h') + T(xs, 20, 'server :443', 't h')
    s += Ln(xc, 28, xc, 330, 'ln') + Ln(xs, 28, xs, 330, 'ln')
    msgs = [('SYN', 1, 'b'), ('SYN-ACK', -1, 'b'), ('ACK', 1, 'b'), ('TLS hello', 1, 'w'), ('TLS keys, certificate', -1, 'w'), ('GET /data.csv', 1, 'a'), ('200 OK + data', -1, 'a')]
    y = y0
    for i, (m, d, c) in enumerate(msgs):
        y1 = y + dy * 1.0
        a, b = (xc, xs) if d == 1 else (xs, xc)
        cls = {'b': 'ln', 'w': 'w', 'a': 'al'}[c]
        s += Ln(a, y, b - 6 * d, y1, cls, 'a' if c == 'a' else 'm')
        s += T((xc + xs) / 2, (y + y1) / 2 - 4, m, 'm')
        y = y1 + (14 if i in (2, 4) else 4)
    # RTT braces
    s += Pl([(xc - 14, y0), (xc - 22, y0), (xc - 22, y0 + 2 * dy + 4), (xc - 14, y0 + 2 * dy + 4)]) + T(xc - 28, y0 + dy + 6, 'TCP: 1 RTT', 'm', 'end')
    y2 = y0 + 3 * dy + 18
    s += Pl([(xc - 14, y2), (xc - 22, y2), (xc - 22, y2 + 2 * dy + 4), (xc - 14, y2 + 2 * dy + 4)]) + T(xc - 28, y2 + dy + 6, 'TLS: ≈ 1 RTT', 'm', 'end')
    y3 = y2 + 2 * dy + 18
    s += Pl([(xc - 14, y3), (xc - 22, y3), (xc - 22, y3 + 2 * dy + 4), (xc - 14, y3 + 2 * dy + 4)]) + T(xc - 28, y3 + dy + 6, 'request: 1 RTT', 'm', 'end')
    s += T(xs + 14, 300, 'time ↓', 'm', 'start')
    s += T(xs + 14, 110, 'With RTT = 100 ms:', 'm', 'start') + T(xs + 14, 126, '≈ 300 ms before', 'm', 'start') + T(xs + 14, 142, 'the data arrives', 'm', 'start')
    return raw(s, 640, 336, 'A new HTTPS request costs about three round trips: the TCP handshake, the TLS setup and the request itself. Reusing the connection skips the first two.')


def _d6_5_lat():
    rtt = 0.1; bw = 1e8
    f = lambda lb: rtt + 10 ** lb * 8 / bw
    return plot([(f, '', 'a'), (lambda lb: rtt, '', 'i'), (lambda lb: 10 ** lb * 8 / bw, '', 'm')],
                'Time to move one message over a link with RTT 100 ms and 100 Mbit/s (log scales). Small messages pay only latency (flat part); beyond about 1 MB the bandwidth term takes over and time grows in proportion to size.',
                (2, 10), (0.01, 1000), 'message size B', 'time (s)', logy=True,
                xticks=[(3, '1 KB'), (6, '1 MB'), (9, '1 GB'), (10, '10 GB')], yticks=[0.01, 0.1, 1, 10, 100],
                pts=[(math.log10(2000), f(math.log10(2000)), 'a', '2 KB API reply: 0.1 s'), (math.log10(1.25e6), f(math.log10(1.25e6)), 'w')],
                notes=[(2.2, 300, 'blue: T ≈ RTT + B / bandwidth'), (2.2, 110, 'grey: B / bandwidth alone'), (2.2, 40, 'dashed: RTT alone'), (6.2, 0.04, 'crossover ≈ 1.25 MB (B / bandwidth = RTT)')])


F['d6-5'] = [_d6_5_packets(), _d6_5_encap(), _d6_5_hand(), _d6_5_lat()]


# ---- d6-6: names vs objects, the call stack for fact(3)
def _d6_6_names():
    s = ''
    for i, (nm, y) in enumerate([('a', 40), ('b', 100)]):
        s += Bx(40, y - 16, 50, 32, nm, 'b')
        s += Ln(92, y, 250, 70 + (i * 2 - 1) * 8, 'al', 'a')
    s += R(254, 44, 190, 52, 'a', 8)
    for k, v in enumerate(['1', '2', '3']):
        s += Bx(268 + k * 56, 54, 48, 32, v, 'b' if k < 2 else 'b')
    s += T(349, 116, 'one list object in memory', 'm')
    s += T(270 + 2 * 56 + 24, 36, 'appended via b', 'm')
    s += Ln(270 + 2 * 56 + 24, 40, 270 + 2 * 56 + 24, 52, 'ln', 'm')
    s += T(65, 140, 'names', 'm')
    s += T(470, 56, 'b = a copies the arrow,', 't', 'start') + T(470, 74, 'not the list. Use', 't', 'start') + T(470, 92, 'b = a.copy() for a', 't', 'start') + T(470, 110, 'separate list.', 't', 'start')
    return raw(s, 640, 150, 'Two names, one object. After b = a, both names refer to the same list, so b.append(3) is visible through a as well.')


def _d6_6_stack():
    s = ''; cw = 104; x0 = 14; fh = 30; base = 142
    snaps = [[('fact(3)', 'n = 3')], [('fact(3)', 'n = 3'), ('fact(2)', 'n = 2')], [('fact(3)', 'n = 3'), ('fact(2)', 'n = 2'), ('fact(1)', 'returns 1')],
             [('fact(3)', 'n = 3'), ('fact(2)', 'returns 2 × 1 = 2')], [('fact(3)', 'returns 3 × 2 = 6')]]
    labs = ['call fact(3)', 'calls fact(2)', 'base case', 'fact(1) popped', 'fact(2) popped']
    for i, sn in enumerate(snaps):
        x = x0 + i * (cw + 20)
        s += Ln(x, base, x + cw, base, 'ln')
        for j, (f, note) in enumerate(sn):
            y = base - (j + 1) * (fh + 6)
            top = j == len(sn) - 1
            s += R(x, y, cw, fh, 'a' if top else 'b', 4) + T(x + cw / 2, y + 13, f, 't h') + T(x + cw / 2, y + 26, note, 'm')
        s += T(x + cw / 2, base + 18, labs[i], 'm')
        if i < 4:
            s += Ln(x + cw + 3, base - 50, x + cw + 17, base - 50, 'ln', 'm')
    s += T(x0, 16, 'the call stack over time (top frame = the one running)', 'm', 'start')
    return raw(s, 640, base + 28, 'Recursion on the call stack. Each call gets its own frame with its own n; frames pile up until the base case, then return one by one, each multiplying by its own n.')


X('d6-6', _d6_6_names(), _d6_6_stack())


# ---- d6-7: list of pointers vs NumPy array
def _d6_7_layout():
    s = ''
    s += T(10, 16, 'Python list [0.37, 1.5, 2.0, 0.81]', 't h', 'start')
    objs = [(330, 18), (480, 52), (220, 78), (420, 116)]
    vals = ['0.37', '1.5', '2.0', '0.81']
    for k, (x, y) in enumerate(objs):
        cy = 40 + k * 30
        s += Bx(20, cy - 13, 44, 26, '•', 'b')
        s += Ln(64, cy, x - 2, y + 20, 'ln', 'm')
        s += R(x, y, 112, 40, 'b', 4) + T(x + 6, y + 15, 'type: float', 'm', 'start') + T(x + 6, y + 31, f'refcount · {vals[k]}', 'm', 'start')
    s += T(20, 170, 'pointers (8 bytes each) to full objects scattered around memory (≈ 24 bytes each)', 'm', 'start')
    y = 214
    s += T(10, y - 10, 'NumPy array of float64', 't h', 'start')
    for k, v in enumerate(vals + ['…', '…']):
        s += Bx(20 + k * 64, y, 64, 30, v, 'a', 't')
    s += T(420, y + 12, 'raw 8-byte numbers, side by side,', 'm', 'start') + T(420, y + 27, 'all the same type: compiled code', 'm', 'start') + T(420, y + 42, 'loops with no checks, using SIMD', 'm', 'start')
    return raw(s, 640, y + 52, 'Why a NumPy dot product is about 100 times faster than a Python loop. A list holds pointers to full Python objects that must be fetched and type-checked one by one; an array holds plain numbers contiguously, ideal for caches and vector instructions.')


X('d6-7', _d6_7_layout())


# ---- d6-8: sequential vs parallel awaits
def _d6_8_await():
    s = ''; x0 = 150; sc = 150  # px per second
    for t in range(0, 4):
        x = x0 + t * sc
        s += Ln(x, 20, x, 236, 'gr') + T(x, 252, f'{t} s', 'm')
    s += T(x0 - 10, 14, 'for … await (one at a time)', 't h', 'end').replace('text-anchor="end"', 'text-anchor="start"').replace(f'x="{x0 - 10:.1f}"', 'x="10.0"')
    for i in range(10):
        y = 24 + i * 9
        s += R(x0 + i * 0.3 * sc, y, 0.3 * sc - 2, 7, 'wf', 1)
    s += T(x0 + 3 * sc - 4, 64, '3 s in total', 't h', 'end')
    s += T(10, 136, 'Promise.all (all at once)', 't h', 'start')
    for i in range(10):
        y = 146 + i * 9
        s += R(x0, y, 0.3 * sc, 7, 'af', 1)
    s += T(x0 + 0.3 * sc + 8, 196, '≈ 0.3 s: wait only for the slowest', 't h', 'start')
    for i, l in enumerate(['10 requests,', '300 ms each']):
        s += T(10, 60 + i * 16, l, 'm', 'start')
    return raw(s, 640, 258, 'Example 1 as a timeline. Awaiting inside a loop runs the 10 requests end to end; starting them all and awaiting Promise.all lets them overlap, because the waiting happens in the network, not on the JavaScript thread.')


X('d6-8', _d6_8_await())


# ---- d6-9: move semantics; why push invalidates a borrow
def _d6_9_move():
    s = ''
    for k, (title, sa, ta) in enumerate([('let s = String::from("ACGT");', True, None), ('let t = s;   (move)', False, True)]):
        x = 10 + k * 320
        s += T(x, 16, title, 't h', 'start')
        s += T(x + 4, 40, 'stack', 'm', 'start') + T(x + 170, 40, 'heap', 'm', 'start')
        s += Bx(x, 50, 70, 30, 's', 'a' if sa else 'b', 't h' if sa else 'm')
        if ta: s += Bx(x, 96, 70, 30, 't', 'a')
        s += R(x + 170, 64, 120, 34, 'b', 4)
        for i, c in enumerate('ACGT'):
            s += T(x + 185 + i * 28, 86, c, 't h')
        if sa:
            s += Ln(x + 72, 65, x + 166, 78, 'al', 'a')
        else:
            s += Ln(x + 72, 111, x + 166, 86, 'al', 'a')
            s += T(x + 35, 146, 's is no longer usable', 'm')
    s += T(320, 176, 'One owner at a time, so the compiler knows exactly where to free: when t goes out of scope.', 'm')
    return raw(s, 640, 186, 'A move hands ownership of the heap string from s to t. The bytes are not copied, and using s afterwards is a compile error, which rules out a double free.')


def _d6_9_dangle():
    s = ''
    s += T(10, 16, 'before v.push(4)', 't h', 'start')
    s += Bx(10, 40, 60, 28, 'v', 'b') + Bx(10, 84, 60, 28, 'first', 'a', 't')
    for i, c in enumerate('123'):
        s += Bx(150 + i * 36, 52, 36, 28, c, 'b', 't')
    s += Ln(72, 54, 146, 64, 'ln', 'm') + Ln(72, 98, 166, 82, 'al', 'a')
    s += T(250, 112, 'buffer full (capacity 3)', 'm')
    s += T(340, 16, 'after a push that reallocates', 't h', 'start')
    s += Bx(340, 40, 60, 28, 'v', 'b') + Bx(340, 84, 60, 28, 'first', 'a', 't')
    for i, c in enumerate('123'):
        s += R(430 + i * 36, 102, 36, 28, 'b', 4, 'stroke-dasharray:4 3') + T(448 + i * 36, 121, c, 'm')
    s += T(484, 146, 'old buffer freed', 'm')
    for i, c in enumerate('1234'):
        s += Bx(470 + i * 36, 34, 36, 28, c, 'b', 't')
    s += Ln(402, 54, 466, 48, 'ln', 'm') + Ln(402, 98, 444, 108, 'w', 'm')
    s += T(392, 134, 'dangling', 'm', 'end')
    s += T(320, 176, 'Rust rejects v.push(4) while the shared borrow first is still in use: shared and mutable at once.', 'm')
    return raw(s, 640, 186, 'The bug the borrow checker prevents. Pushing can move the vector to a bigger buffer and free the old one, leaving a reference into freed memory.')


X('d6-9', _d6_9_move(), _d6_9_dangle())


# ---- d6-10: array address arithmetic (replaces cost grid), amortised append, hash table, heap
def _d6_10_array():
    s = ''; x0 = 70; w = 64
    s += T(x0, 18, 'an array of 8-byte numbers starting at address A = 1000', 'm', 'start')
    for i in range(7):
        x = x0 + i * w
        s += Bx(x, 30, w, 34, f'item {i}', 'a' if i == 4 else 'b', 't')
        s += T(x, 82, str(1000 + 8 * i), 'm')
    s += T(x0 + 7 * w + 6, 52, '…', 't h', 'start')
    s += T(x0 - 22, 82, 'address', 'm', 'end')
    s += Pl([(x0 + 4 * w + w / 2, 96), (x0 + 4 * w + w / 2, 66)], 'al', 'a')
    s += T(x0 + 4 * w + w / 2, 116, 'item 4 is at A + 4 × 8 = 1032: one multiply and one add, however long the array', 't')
    return raw(s, 640, 126, 'Why indexing an array is O(1). Items of equal size sit side by side, so the address of item i is computed directly as A + i·s.')


def _d6_10_amort():
    def cost(n):
        n = int(n)
        k = 1; c = 0
        while k < n: c += k; k *= 2
        return n + c
    return plot([(lambda n: cost(n) / int(n), '', 'a')],
                'Average work per append (writes plus copies, divided by n) for a list that doubles when full. It jumps after each copy and then falls back, staying between 2 and 3 for ever: a constant, which is what amortised O(1) means.',
                (1, 130), (0, 4), 'number of appends n', 'operations per append', hlines=[(2, ''), (3, '')],
                pts=[(2 ** k, cost(2 ** k) / 2 ** k, 'a') for k in range(1, 8)] + [(2 ** k + 1, cost(2 ** k + 1) / (2 ** k + 1), 'w') for k in range(2, 7)],
                notes=[(45, 1.2, 'blue dots: n = 2, 4, …, 128, just before a copy (under 2)'), (45, 0.85, 'red dots: just after a copy (approaching 3)')])


def _d6_10_hash():
    s = ''; xs = 330; sh = 26
    keys = [('"BRCA1"', 0), ('"TP53"', 3), ('"EGFR"', 3), ('"MYC"', 6)]
    for i in range(8):
        y = 14 + i * sh
        s += Bx(xs, y, 40, sh - 2, str(i), 'b', 'm')
    for k, (key, slot) in enumerate(keys):
        y = 26 + k * 52
        s += Bx(10, y - 14, 80, 28, key, 'a' if k == 2 else 'b', 't')
        s += T(150, y + 4, f'hash mod 8 = {slot}', 'm')
        s += Ln(92, y, 102, y, 'ln')
        s += Ln(200, y, xs - 4, 14 + slot * sh + 12, 'w' if k == 2 else 'ln', 'm')
    # slot contents
    s += Bx(xs + 60, 14 + 3 * sh, 80, sh - 2, '"TP53"', 'b', 't') + Ln(xs + 140, 14 + 3 * sh + 12, xs + 156, 14 + 3 * sh + 12, 'ln', 'm') + Bx(xs + 158, 14 + 3 * sh, 80, sh - 2, '"EGFR"', 'a', 't')
    s += Bx(xs + 60, 14 + 6 * sh, 80, sh - 2, '"MYC"', 'b', 't') + Bx(xs + 60, 14 + 0 * sh, 80, sh - 2, '"BRCA1"', 'b', 't')
    for slot in (0, 3, 6):
        s += Ln(xs + 40, 14 + slot * sh + 12, xs + 58, 14 + slot * sh + 12, 'ln')
    s += T(xs + 160, 14 + 3 * sh - 6, 'collision: chained', 'm', 'start')
    s += T(xs + 20, 232, 'table of m = 8 slots, load factor α = 4/8', 'm')
    return raw(s, 640, 240, 'A hash table. The key itself decides its slot, so a lookup goes straight to one place. Two keys sharing a slot (a collision) cost one extra comparison; keeping the table under about two-thirds full keeps such chains short.')


def _d6_10_heap():
    s = ''; vals = [1, 3, 2, 7, 4, 5, 9]
    P = [(200, 26), (110, 86), (290, 86), (65, 146), (155, 146), (245, 146), (335, 146)]
    for i in range(1, 7):
        p = (i - 1) // 2
        s += Ln(*P[p], *P[i], 'ln')
    for i, (x, y) in enumerate(P):
        s += f'<circle cx="{x}" cy="{y}" r="17" class="{"a" if i == 0 else "b"}"/>' + T(x, y + 5, str(vals[i]), 't h')
        s += T(x + 21, y - 10, f'[{i}]', 'm', 'start')
    s += T(200, 186, 'every parent ≤ its children; minimum at the root', 'm')
    x0 = 420; w = 30
    s += T(x0, 24, 'the same heap as a plain array', 'm', 'start')
    for i, v in enumerate(vals):
        s += Bx(x0 + i * w, 52, w, 30, str(v), 'a' if i == 0 else 'b', 't') + T(x0 + i * w + w / 2, 46, str(i), 'm')
    s += f'<path d="M {x0 + 1.5 * w},84 C {x0 + 1.5 * w},118 {x0 + 3.5 * w},118 {x0 + 3.5 * w},86" class="al" style="fill:none" marker-end="AARROW"/>'
    s += f'<path d="M {x0 + 1.5 * w},84 C {x0 + 1.5 * w},132 {x0 + 4.5 * w},132 {x0 + 4.5 * w},86" class="al" style="fill:none" marker-end="AARROW"/>'
    s += T(x0, 152, 'children of position i are at', 'm', 'start') + T(x0, 168, '2i + 1 and 2i + 2 (here 1 → 3, 4)', 'm', 'start')
    return raw(s, 640, 196, 'A binary min-heap drawn as a tree and stored as an array. Its height is log₂ n, so sifting a new or replaced item up or down takes O(log n) swaps.')


F['d6-10'] = [_d6_10_array(), _d6_10_amort(), _d6_10_hash(), _d6_10_heap()]


# ---- d6-11: counting steps, merge-sort recursion tree, Fibonacci call tree
_d6_11_steps = plot([(lambda n: n * (n - 1) / 2000, 'compare every pair: n(n − 1)/2', 'w', 70), (lambda n: n / 1000, 'sum a list: n', 'a', 85)],
                    'Counting steps instead of seconds. Summing n numbers takes n additions; comparing every pair takes n(n − 1)/2. At n = 100 that is 100 against 4950, and the gap keeps widening because one grows like n and the other like n².',
                    (0, 100), (0, 5), 'input size n', 'basic steps (thousands)', pts=[(100, 0.1, 'a', '100'), (100, 4.95, 'w', '4950')])


def _d6_11_merge():
    s = ''; W0 = 440; x0 = 20; lh = 44
    levels = [1, 2, 4, 8]
    for d, k in enumerate(levels):
        y = 12 + d * lh; w = W0 / k
        for i in range(k):
            s += R(x0 + i * w + 2, y, w - 4, 28, 'a' if d == 0 else 'b', 4)
            lab = 'n' if k == 1 else f'n/{k}'
            s += T(x0 + i * w + w / 2, y + 19, lab, 't' if k < 8 else 'm')
        s += T(x0 + W0 + 16, y + 19, f'{k} merge{"s" if k > 1 else ""} × {"n" if k == 1 else "n/" + str(k)} = n', 't', 'start')
    y = 12 + 4 * lh
    s += T(x0 + W0 / 2, y + 14, '⋮   halving down to single items', 'm')
    s += Ln(x0 + W0 + 8, 12, x0 + W0 + 8, y - 8, 'ln') + T(x0 + W0 + 16, y + 14, 'log₂ n levels', 't h', 'start')
    s += T(x0 + W0 + 16, y + 34, 'total ≈ n log₂ n', 't h', 'start')
    return raw(s, 640, y + 44, 'Merge sort as a recursion tree. Every level merges n items in total, and there are log₂ n levels, so the whole sort costs about n log₂ n steps.')


def _d6_11_fib():
    s = ''
    # F(5) call tree
    nodes = []
    def build(n, x, y, span):
        nodes.append((n, x, y))
        if n < 2: return
        for c, dx in ((n - 1, -span), (n - 2, span)):
            s_ = (x, y, x + dx, y + 46)
            edges.append(s_)
            build(c, x + dx, y + 46, span / 2)
    edges = []
    build(5, 320, 22, 160)
    for x1, y1, x2, y2 in edges:
        s += Ln(x1, y1 + 13, x2, y2 - 13, 'ln')
    for n, x, y in nodes:
        w = 48 if y < 150 else 34
        s += R(x - w / 2, y - 13, w, 26, 'a' if n == 3 else 'b', 13)
        if n == 2: s += R(x - w / 2, y - 13, w, 26, 'w', 13)
        s += T(x, y + 4, f'F({n})', 't' if y < 150 else 'm')
    s += T(320, 244, 'F(3) is computed 2 times (blue) and F(2) 3 times (red outline): the calls grow like 1.6ⁿ', 'm')
    return raw(s, 640, 254, 'The call tree of naive recursive Fibonacci for F(5). The same subproblems are solved again and again; memoisation computes each F(k) once, so only n distinct calls remain.')


F['d6-11'] = [_d6_11_steps, _d6_11_merge(), _d6_11_fib()]


# ---- d6-12: class vs instances, inheritance vs composition
def _d6_12_class():
    s = ''
    s += R(20, 30, 220, 110, 'a', 8) + T(130, 52, 'class Sample', 't h')
    s += T(36, 78, 'attributes: sid, reads', 'm', 'start') + T(36, 98, 'method: is_deep(self, threshold)', 'm', 'start')
    s += T(36, 122, 'one copy of the method code', 'm', 'start')
    for k, (sid, rd, deep) in enumerate([('"S1"', '12,500,000', 'True'), ('"S2"', '3,100,000', 'False')]):
        y = 14 + k * 92
        s += R(380, y, 230, 72, 'b', 8) + T(392, y + 20, f'object: Sample({sid}, …)', 't h', 'start')
        s += T(392, y + 40, f'sid = {sid} · reads = {rd}', 'm', 'start') + T(392, y + 58, f'is_deep() → {deep}', 'm', 'start')
        s += Ln(242, 85, 376, y + 36, 'al', 'a')
    s += T(300, 44, 'build with __init__', 'm')
    return raw(s, 640, 186, 'A class is the blueprint; each object built from it has its own attribute values but shares the method code. s.is_deep() is Sample.is_deep(s), with s passed in as self.')


def _d6_12_comp():
    s = ''
    s += T(150, 16, 'inheritance: "is a"', 't h')
    s += Bx(90, 28, 120, 32, 'Joint', 'b')
    s += Bx(20, 108, 120, 32, 'ServoJoint', 'b') + Bx(160, 108, 120, 32, 'StepperJoint', 'b')
    s += Ln(80, 106, 140, 62, 'ln', 'm') + Ln(220, 106, 160, 62, 'ln', 'm')
    s += T(150, 162, 'subclasses depend on the parent’s details', 'm')
    s += T(470, 16, 'composition: "has a"', 't h')
    s += Bx(410, 28, 120, 32, 'Robot', 'a')
    for i, n in enumerate(['Motor', 'Sensor', 'Controller']):
        s += Bx(340 + i * 92, 108, 84, 32, n, 'b', 't')
        s += Ln(470, 62, 382 + i * 92, 106, 'al', 'a')
    s += T(470, 162, 'swap a part without touching the others', 'm')
    return raw(s, 640, 172, 'Two ways to reuse code. Inheritance ties a subclass to its parent’s internals; composition builds an object from independent parts that each keep their own interface.')


X('d6-12', _d6_12_class(), _d6_12_comp())


# ---- d6-13: map/reduce split over machines, pure core with impure edges
def _d6_13_mapreduce():
    s = ''
    chunks = [([3, 8], 73), ([1, 12], 145), ([5, 2], 29)]
    cols = [40, 250, 460]
    s += T(10, 20, 'data', 'm', 'start') + T(10, 74, 'map x → x²', 'm', 'start') + T(10, 128, 'reduce (+)', 'm', 'start')
    for (xs, p), x in zip(chunks, cols):
        cx = x + 70
        s += Bx(x + 20, 26, 100, 28, str(xs).replace(' ', ' '), 'b', 't')
        s += Ln(cx, 56, cx, 76, 'ln', 'm')
        s += Bx(x + 20, 80, 100, 28, str([v * v for v in xs]), 'b', 't')
        s += Ln(cx, 110, cx, 130, 'ln', 'm')
        s += Bx(x + 30, 134, 80, 28, str(p), 'a', 't h')
        s += Ln(cx, 164, 320, 196, 'al', 'a')
        s += T(x + 130, 44, f'machine {cols.index(x) + 1}', 'm', 'start') if False else ''
    s += Bx(270, 200, 100, 30, '247', 'a')
    s += T(380, 220, '(73 + 145) + 29 = 73 + (145 + 29)', 'm', 'start')
    return raw(s, 640, 240, 'Sum of squares split across three machines. Because squaring is pure, each chunk can be mapped anywhere; because + is associative, the partial sums can be combined in any order.')


def _d6_13_edges():
    s = ''
    s += R(20, 20, 600, 150, 'b', 14)
    s += T(40, 42, 'edges: side effects', 't h', 'start')
    s += Bx(40, 74, 130, 44, 'load(path)', 'b', 't', sub='reads a file')
    s += Bx(470, 74, 130, 44, 'save_plot(…)', 'b', 't', sub='writes a file')
    s += R(200, 56, 240, 84, 'a', 10) + T(320, 76, 'pure core', 't h')
    s += Bx(214, 88, 100, 40, 'filter_quality', 'b', 'm') + Bx(326, 88, 100, 40, 'summarise', 'b', 'm')
    s += Ln(172, 96, 210, 104, 'al', 'a') + Ln(315, 108, 324, 108, 'ln', 'm') + Ln(428, 104, 466, 96, 'al', 'a')
    s += T(320, 158, 'no files, clock or randomness inside: testable with five hand-made rows', 'm')
    return raw(s, 640, 180, 'Worked example 1 as a picture: keep the analysis itself pure and push reading, writing and plotting out to the edges of the program.')


X('d6-13', _d6_13_mapreduce(), _d6_13_edges())


# ---- d6-14: reference cycle, concurrency vs parallelism, deadlock
def _d6_14_cycle():
    s = ''
    s += Bx(20, 30, 110, 34, 'variable x', 'b', 't')
    s += Bx(200, 30, 110, 40, 'object P', 'a', 't h', sub='refcount 1')
    s += Ln(132, 47, 196, 49, 'al', 'a')
    s += T(165, 92, 'reachable: kept', 'm')
    s += R(350, 12, 280, 120, 'b', 10, 'stroke-dasharray:5 4') + T(490, 30, 'nothing else refers to A or B', 'm')
    s += Bx(370, 52, 100, 40, 'object A', 'b', 't h', sub='refcount 1')
    s += Bx(510, 52, 100, 40, 'object B', 'b', 't h', sub='refcount 1')
    s += f'<path d="M 470,62 C 490,46 492,46 508,62" class="w" marker-end="ARROW"/>'
    s += f'<path d="M 510,84 C 490,100 488,100 472,84" class="w" marker-end="ARROW"/>'
    s += T(490, 120, 'unreachable, but counts never reach 0', 'm')
    s += T(320, 158, 'Python’s cycle collector periodically finds such islands and frees them.', 'm')
    return raw(s, 640, 168, 'Reference counting frees an object the moment its count drops to 0, but a cycle keeps every count at 1 even when the program can no longer reach it.')


def _d6_14_conc():
    s = ''; x0 = 140; u = 44
    def lane(y, lab, segs):
        o = T(x0 - 10, y + 15, lab, 't', 'end')
        for a, b, c in segs:
            o += R(x0 + a * u, y, (b - a) * u - 2, 20, 'a' if c == 'a' else 'b', 3) + T(x0 + (a + b) / 2 * u - 1, y + 14, {'a': 'task 1', 'wf': 'task 2', 'mf': 'task 3'}[c], 'm')
        return o
    s += T(10, 18, 'Concurrency on 1 core: tasks take turns while others wait on I/O', 't h', 'start')
    A = [(0, 1, 'a'), (3, 4, 'a'), (6, 7, 'a')]; B = [(1, 2, 'wf'), (4, 5, 'wf'), (7, 8, 'wf')]; Cc = [(2, 3, 'mf'), (5, 6, 'mf'), (8, 9, 'mf')]
    s += lane(30, 'core 1', A + B + Cc)
    s += T(10, 84, 'Parallelism on 3 cores: tasks run at the same instant', 't h', 'start')
    s += lane(96, 'core 1', [(0, 3, 'a')]) + lane(122, 'core 2', [(0, 3, 'wf')]) + lane(148, 'core 3', [(0, 3, 'mf')])
    s += Ln(x0, 180, x0 + 9 * u, 180, 'ln', 'm') + T(x0 + 9 * u + 6, 184, 'time', 'm', 'start')
    return raw(s, 640, 192, 'Concurrency is about structure (overlapping lifetimes); parallelism is about execution (simultaneous work). One core can be concurrent; it takes several cores to be parallel.')


def _d6_14_dead():
    s = ''
    s += Bx(40, 70, 120, 40, 'Thread A', 'a')
    s += Bx(480, 70, 120, 40, 'Thread B', 'a')
    s += Bx(260, 10, 120, 36, 'lock 1', 'b')
    s += Bx(260, 134, 120, 36, 'lock 2', 'b')
    s += Ln(258, 30, 160, 76, 'al', 'a') + T(196, 40, 'held by A', 'm', 'end')
    s += Ln(160, 104, 256, 150, 'w', 'm') + T(196, 146, 'A waits for', 'm', 'end')
    s += Ln(382, 150, 480, 104, 'al', 'a') + T(444, 146, 'held by B', 'm', 'start')
    s += Ln(480, 76, 382, 30, 'w', 'm') + T(444, 40, 'B waits for', 'm', 'start')
    s += T(320, 96, 'circular wait', 't h')
    s += T(320, 196, 'Fix: every thread takes locks in the same global order (lock 1 before lock 2), so no cycle can form.', 'm')
    return raw(s, 640, 206, 'A deadlock. Each thread holds one lock and waits for the other’s, so neither can ever proceed. Breaking any one of the four conditions, usually circular wait, prevents it.')


X('d6-14', _d6_14_cycle(), _d6_14_conc(), _d6_14_dead())


# ---- d6-15: patients/results schema (replaces), inner vs left join, B-tree index
def _tbl(x, y, title, cols, rows, cw, hl_rows=(), warn_rows=(), dim_rows=()):
    s = T(x, y - 8, title, 't h', 'start')
    for j, c in enumerate(cols):
        s += Bx(x + sum(cw[:j]), y, cw[j], 22, c, 'a', 'm')
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            cls = 'b'
            s += R(x + sum(cw[:j]), y + 22 + i * 22, cw[j], 22, cls, 0)
            s += T(x + sum(cw[:j]) + cw[j] / 2, y + 22 + i * 22 + 15, v, 'm' if i in dim_rows else 't')
        if i in warn_rows:
            s += R(x, y + 22 + i * 22, sum(cw), 22, 'w', 0)
    return s


def _d6_15_schema():
    s = ''
    s += _tbl(20, 30, 'patients', ['id (PK)', 'name', 'birth'], [['1', 'Ana', '1980'], ['2', 'Ben', '1975'], ['3', 'Cleo', '1991']], [70, 70, 70])
    s += _tbl(340, 30, 'results', ['id (PK)', 'patient_id (FK)', 'test', 'value'], [['10', '1', 'Hb', '13.1'], ['11', '1', 'Na', '140'], ['12', '2', 'Hb', '11.8']], [60, 110, 50, 60])
    s += f'<path d="M 455,63 C 380,40 330,40 92,56" class="al" style="fill:none" marker-end="AARROW"/>'
    s += T(240, 22, 'foreign key → primary key', 'm')
    s += T(320, 140, 'Each fact is stored once: a patient’s name lives in one row, however many results they have.', 'm')
    return raw(s, 640, 150, 'Two related tables. The results table refers to patients through a foreign key, so the database can join them back together and refuse a result for a patient who does not exist.')


def _d6_15_join():
    s = ''
    s += _tbl(10, 26, 'patients', ['id'], [['1'], ['2'], ['3']], [40])
    s += _tbl(70, 26, 'results', ['patient_id', 'test'], [['1', 'Hb'], ['1', 'Na'], ['2', 'Hb'], ['9', 'K']], [70, 46], warn_rows=(3,))
    s += _tbl(250, 26, 'inner JOIN: 3 rows', ['id', 'test'], [['1', 'Hb'], ['1', 'Na'], ['2', 'Hb']], [40, 60])
    s += _tbl(410, 26, 'LEFT JOIN: 4 rows', ['id', 'test'], [['1', 'Hb'], ['1', 'Na'], ['2', 'Hb'], ['3', 'NULL']], [40, 60], dim_rows=(3,))
    s += T(105, 152, 'patient 9 does not exist', 'm', 'start').replace('x="105.0"', 'x="70.0"')
    s += T(250, 152, 'patient 3 and the orphan result for 9 vanish', 'm', 'start')
    s += T(410, 168, 'patient 3 kept, with NULL', 'm', 'start')
    return raw(s, 640, 178, 'The lesson’s join example. An inner join keeps only matching pairs; a left join keeps every patient, filling missing results with NULL. Neither keeps the orphan result for patient 9.')


def _d6_15_btree():
    s = ''
    s += Bx(220, 14, 200, 30, 'root: 500 keys', 'a', 't')
    for i, x in enumerate([40, 250, 460]):
        s += Bx(x, 74, 140, 28, 'node: 500 keys' if i != 1 else '…', 'b', 'm')
        s += Ln(320, 46, x + 70, 72, 'ln', 'm')
    for i, x in enumerate([10, 90, 170]):
        s += Bx(x, 130, 70, 24, 'leaf', 'b', 'm')
        s += Ln(110, 104, x + 35, 128, 'ln', 'm')
    s += T(500, 142, '…', 't h')
    for k, (y, lab) in enumerate([(29, 'level 1: 500'), (88, 'level 2: 500² = 250,000'), (142, 'level 3: 500³ = 1.25 × 10⁸ rows')]):
        s += T(630, y + 4, lab, 'm', 'end')
    s += T(320, 182, 'a lookup reads one node per level: 3 or 4 reads instead of scanning every row', 't')
    return raw(s, 640, 192, 'A B-tree index. Each node holds hundreds of keys, so every level narrows the search a few hundred times: three levels already cover 125 million rows.')


F['d6-15'] = [_d6_15_schema(), _d6_15_join(), _d6_15_btree()]
