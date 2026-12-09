import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-10', 'Core', r'''
<p>A sequencing run produces a million read IDs, and you need to know which of them appear in a list of 100,000 IDs of interest. You write <code>if read_id in wanted:</code> inside a loop. If <code>wanted</code> is a Python list, the job takes a quarter of an hour or more. Change one line so that <code>wanted</code> is a set, and it takes under a second. Same data, same question, same loop. The difference is how the data is <em>organised</em>: a list must be searched item by item, while a set can jump straight to where the answer would be. A <b>data structure</b> is a way of laying out data in memory so that the operations you need are fast. Choosing the right one is often the biggest optimisation available, and this lesson explains how each common structure works inside, so you can see <em>why</em> its costs are what they are.</p>

<h2>Core ideas</h2>

<h3>1. The question to ask first</h3>
<p>No structure is fastest at everything; each one trades some operations for others. So first list what your program will do most: look up by position? test membership? insert in the middle? always fetch the smallest item? keep things sorted? Then pick the structure whose fast operations match. We measure cost with big-O notation: $O(1)$ means the time doesn't grow with the number of items $n$; $O(\log n)$ grows very slowly (20 steps for a million items); $O(n)$ means touching every item.</p>

<h3>2. Arrays: address arithmetic</h3>
<p>An <b>array</b> stores items of equal size side by side in one block of memory. If the block starts at address $A$ and each item takes $s$ bytes, item $i$ is at address $A+i\cdot s$. One multiplication and one addition find any item, however long the array: <b>access by index is $O(1)$</b>. Arrays are also cache-friendly, because neighbouring items share cache lines (see the computer architecture lesson).</p>
<p>The cost comes when you insert or delete in the middle: to open a gap at position $i$, every item after it must shift one place. On average that moves half the array: $O(n)$. Searching for a value in an unsorted array also means checking items one by one: $O(n)$. That is exactly why <code>x in some_list</code> was slow in the opening puzzle.</p>

<h3>3. Growing arrays: why append is "amortised $O(1)$"</h3>
<p>A Python list is a <b>dynamic array</b>: an array with spare room at the end. Appending usually just fills the next empty slot, $O(1)$. When it's full, the list allocates a new block about twice as big and copies everything across, which costs $O(n)$ for that one append. Is appending therefore slow? Add up the copying over $n$ appends starting from size 1: copies happen at sizes $1,2,4,\dots,n/2$, moving $1+2+4+\cdots+\frac n2&lt;n$ items in total. So $n$ appends cost less than $n$ (the writes) plus $n$ (the copies): under $2n$ operations, an average of under 2 per append. The rare expensive step is paid for by the many cheap ones. This is <b>amortised</b> $O(1)$. It works only because the array <em>doubles</em>; growing by a fixed 10 slots each time would make the total copying grow like $n^2$.</p>
<!--fig-->

<h3>4. Linked lists, stacks and queues</h3>
<p>A <b>linked list</b> stores each item in its own small block with a pointer to the next. Inserting or deleting next to a node you already hold just rewires two pointers, $O(1)$, with no shifting. But reaching item $i$ means following $i$ pointers, $O(n)$, and scattered nodes cause cache misses. In practice arrays win most of the time.</p>
<p>A <b>stack</b> allows only "push on top" and "pop from top": last in, first out (LIFO), like a pile of plates. Both are $O(1)$ on an array. Stacks track nested structure: undo history, matching brackets, and the computer's own record of which function called which (the call stack).</p>
<p>A <b>queue</b> is first in, first out (FIFO), like a checkout line. Removing from the front of an array would shift everything, so queues use a <b>circular buffer</b> or a double-ended queue (<code>collections.deque</code>), both $O(1)$ at either end. Queues hold tasks waiting to be processed and drive breadth-first search.</p>

<h3>5. Hash tables: jumping straight to the answer</h3>
<p>How can a set test membership in $O(1)$? The idea: compute <em>where</em> an item should be stored from the item itself. A <b>hash function</b> turns a key (a string, a number, a tuple) into a large integer, scrambling it so that similar keys give very different numbers. Take that integer modulo the table size $m$ to get a slot index. To insert "TP53", compute its slot and put it there. To look it up later, compute the same slot and look in that one place. No searching.</p>
<p>Two different keys sometimes land in the same slot: a <b>collision</b>. One fix (<em>chaining</em>) is to keep a short list in each slot; another (<em>open addressing</em>, used by Python) is to try other slots in a fixed sequence. Either way, a lookup costs about the number of items sharing a slot. With $n$ items in $m$ slots, the <b>load factor</b> is $\alpha=\frac nm$, and a good hash spreads items evenly, so a slot holds about $\alpha$ items on average. Keep $\alpha$ below a constant (Python resizes at about $\frac23$ full, doubling the table and re-inserting everything, amortised just like a dynamic array), and lookups, inserts and deletes are $O(1)$ on average.</p>
<!--fig-->
<p>Two consequences. First, hash tables have <b>no order</b>: items sit wherever their hashes send them, so "give me the smallest key" or "all keys between 10 and 20" means scanning everything. Second, <b>keys must not change</b>. If you could mutate a key after inserting it, its hash would change and you'd look in the wrong slot forever. That is why a tuple can be a dict key and a list cannot. In the worst case (all keys colliding) a hash table degrades to $O(n)$; good hash functions make this vanishingly unlikely for normal data.</p>

<h3>6. Binary search trees: keeping things sorted</h3>
<p>When order matters, use a tree. In a <b>binary search tree</b> each node holds a key and has up to two children, arranged so that everything in the left subtree is smaller and everything in the right is larger. To find a key, start at the root and go left or right at each node: each step discards one subtree. If the tree is <b>balanced</b>, each step roughly halves the remaining items, so a tree of $n$ items has height about $\log_2n$ and lookup, insert and delete are all $O(\log n)$. A million items: about 20 steps. The tree also gives sorted order (visit left, node, right) and range queries.</p>
<p>The danger is imbalance. Insert 1, 2, 3, 4, ... in order and each new key goes to the right of the last: the "tree" is a linked list of height $n$, and every operation is $O(n)$. Self-balancing trees (red–black, AVL) restructure themselves after inserts to keep the height $O(\log n)$. Databases and file systems use <b>B-trees</b>, which hold hundreds of keys per node so that the tree is only 3 or 4 levels deep: each level is one slow disk read.</p>

<h3>7. Heaps: always knowing the smallest</h3>
<p>Many tasks only ever need the <em>smallest</em> (or largest) item: the next event in a simulation, the closest unvisited node in Dijkstra's algorithm. A full sort is overkill. A <b>binary heap</b> keeps a weaker order: every parent is no larger than its children. The minimum is therefore at the root, readable in $O(1)$.</p>
<p>Heaps are stored in a plain array with no pointers: the children of position $i$ are at $2i+1$ and $2i+2$. To <b>insert</b>, put the item at the end and "sift up": swap it with its parent while it is smaller. To <b>remove the minimum</b>, move the last item to the root and "sift down": swap it with its smaller child while it is larger. The tree has height $\log_2n$, so both are $O(\log n)$. Python's <code>heapq</code> module implements this on a list. A heap is the standard <b>priority queue</b>.</p>
<!--fig-->

<h3>8. Other structures worth knowing</h3>
<ul>
<li><b>Graphs</b> as adjacency lists: each vertex stores its neighbours (a dict of lists).</li>
<li><b>Tries</b>: trees keyed by characters, for prefix search (autocomplete, k-mer indexes).</li>
<li><b>Interval trees</b>: which genomic regions overlap a query region?</li>
<li><b>k-d trees and ball trees</b>: nearest neighbours in space.</li>
<li><b>Suffix arrays and the FM-index</b>: find any pattern in a 3-billion-letter genome in milliseconds; used by read aligners.</li>
<li><b>Bloom filters</b>: "definitely not present / probably present" set membership in a fraction of the memory, at the cost of rare false positives.</li>
<li><b>Sparse matrices</b>: store only nonzero entries; single-cell data are over 90% zeros.</li>
</ul>

<table><tr><th>Need</th><th>Use</th><th>Cost</th></tr>
<tr><td>Access by position</td><td>array / list</td><td>$O(1)$</td></tr>
<tr><td>Membership, lookup by key</td><td>hash set / dict</td><td>$O(1)$ average</td></tr>
<tr><td>Sorted order, range queries</td><td>balanced tree (or sorted array + binary search)</td><td>$O(\log n)$</td></tr>
<tr><td>Repeatedly take the min or max</td><td>heap</td><td>$O(\log n)$ per insert/remove</td></tr>
<tr><td>Add/remove at both ends</td><td>deque</td><td>$O(1)$</td></tr>
<tr><td>Last in, first out</td><td>stack (list)</td><td>$O(1)$</td></tr>
</table>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the opening puzzle, in numbers</b><p>One million lookups against 100,000 IDs. Compare a list and a set.</p>
<p><b>List:</b> each lookup scans on average half the list (if found) or all of it (if not): around $10^5$ comparisons. Total $10^6\times10^5=10^{11}$ comparisons. At roughly $10^8$ simple Python operations per second, that is about $10^3$ s: 15 minutes or more.</p>
<p><b>Set:</b> building it costs $10^5$ inserts; each lookup is a hash and a slot check. Total around $10^6$ operations: well under a second. A factor of about $10^5$, from one line of code.</p></div>

<div class="ex"><b>Example 2: balanced brackets with a stack</b><p>Check whether <code>{[()()]}</code> and <code>([)]</code> are balanced.</p>
''' + C('''
def balanced(s):
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []
    for ch in s:
        if ch in '([{':
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack
''') + r'''
<p>For <code>{[()()]}</code>: push <code>{</code>, <code>[</code>, <code>(</code>; <code>)</code> pops <code>(</code> ✓; push <code>(</code>; <code>)</code> pops it ✓; <code>]</code> pops <code>[</code> ✓; <code>}</code> pops <code>{</code> ✓; the stack ends empty: balanced. For <code>([)]</code>: push <code>(</code>, <code>[</code>; then <code>)</code> pops <code>[</code>, a mismatch: not balanced. The stack works because the most recently opened bracket must be the first closed.</p></div>

<div class="ex"><b>Example 3: the top 10 of a billion</b><p>Find the 10 largest values in a stream of $10^9$ numbers without storing them all.</p>
<p>Keep a <em>min</em>-heap of size 10 holding the best 10 so far. For each new value: if it's larger than the heap's minimum (the weakest of the current top 10), replace the minimum and sift down. Each step is $O(\log10)$, a handful of comparisons, and memory is just 10 numbers. Total $O(n\log k)$ time with $k=10$, versus $O(n\log n)$ time and $O(n)$ memory to sort everything.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Membership tests on lists</b> inside loops. If you check <code>in</code> repeatedly, convert to a set first.</p>
<p><b><code>list.pop(0)</code> as a queue.</b> It shifts every remaining item: $O(n)$ each time. Use <code>collections.deque</code> and <code>popleft()</code>.</p>
<p><b>Relying on dict or set order</b> for anything except insertion order (Python dicts keep insertion order; sets don't).</p>
<p><b>Mutable keys.</b> Lists, sets and dicts can't be dict keys or set members; use tuples or frozensets.</p>
<p><b>Building an unbalanced tree</b> by inserting sorted data into a plain BST. Use a library structure or sort and binary-search an array.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why is reading item $i$ of an array $O(1)$, while reading item $i$ of a linked list is $O(n)$?</li>
<li>Explain why doubling makes appending amortised $O(1)$, and why adding a fixed amount would not.</li>
<li>Why must dictionary keys be immutable?</li>
<li>Where is the smallest item in a min-heap, and why does inserting cost $O(\log n)$?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>You need to check whether each of a million read IDs appears in a list of 100,000 IDs. Which structure, and roughly how many operations?</p><details><summary>Show solution</summary><p>A set of the 100,000 IDs: about $10^5$ to build and $10^6$ lookups at $O(1)$ each, so around $10^6$ operations, versus about $10^{11}$ with a list.</p></details></div>
<div class="prob"><p>Which structure checks bracket balance, and why that one?</p><details><summary>Show solution</summary><p>A stack: the last bracket opened must be the first closed, which is exactly last in, first out.</p></details></div>
<div class="prob"><p>Find the 10 largest values in a stream of $10^9$ numbers with little memory.</p><details><summary>Show solution</summary><p>A min-heap of size 10: push each value and pop the smallest whenever the size exceeds 10. $O(n\log10)$ time, $O(10)$ memory.</p></details></div>
<div class="prob"><p>Why can't a Python list be a dict key, while a tuple can?</p><details><summary>Show solution</summary><p>A list is mutable: if it changed after insertion its hash would change and the dict would look in the wrong slot. A tuple of immutable items can't change, so its hash is stable.</p></details></div>
<div class="prob"><p>A dynamic array starts with capacity 1 and doubles when full. How many element copies happen during 1000 appends?</p><details><summary>Show solution</summary><p>Resizes occur when size reaches 1, 2, 4, ..., 512, copying $1+2+\cdots+512=1023$ elements. That is about 1 copy per append on average.</p></details></div>
<div class="prob"><p>In an array-stored heap, what are the children of position 4 and the parent of position 9?</p><details><summary>Show solution</summary><p>Children of 4: positions 9 and 10. Parent of $i$ is $\lfloor(i-1)/2\rfloor$, so the parent of 9 is 4.</p></details></div>
<div class="prob"><p>You insert 1, 2, ..., 1000 in order into a plain (non-balancing) binary search tree. What is its height, and how long does a lookup take?</p><details><summary>Show solution</summary><p>Each key goes to the right of the previous one, so the tree is a chain of height 1000 and lookup is $O(n)$, up to 1000 steps. A balanced tree would have height about 10.</p></details></div>
<div class="prob"><p>You need to repeatedly find all genes whose positions fall between two coordinates. Hash table or sorted structure? Why?</p><details><summary>Show solution</summary><p>A sorted structure (sorted array with binary search, or a balanced tree / interval tree). Range queries need order; a hash table scatters keys and would require scanning everything.</p></details></div>
</div>
''', ['d6-7'])
