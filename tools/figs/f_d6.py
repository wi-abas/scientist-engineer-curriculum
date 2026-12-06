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
