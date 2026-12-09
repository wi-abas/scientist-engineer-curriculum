import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-12', 'Core', r'''
<p>A lab's inventory script keeps each freezer as a dictionary: <code>{"id": "F3", "capacity": 80, "items": [...]}</code>. Twelve different functions, written by four people over two years, add and remove items. One of them forgets to check the capacity, and freezer F3 now "holds" 93 boxes in a space for 80. Which function did it? All twelve can change <code>items</code> directly, so you must read all twelve to find out, and the next person to write a thirteenth can make the same mistake. The rule "never exceed capacity" lives nowhere in particular; it is scattered across the code, and every piece must remember it. <b>Object-oriented programming</b> (OOP) attacks this problem by bundling the data and the only operations allowed to change it into one unit, so a rule like this lives in exactly one place.</p>

<h2>Core ideas</h2>

<h3>1. Classes and objects</h3>
<p>A <b>class</b> is a blueprint describing what data a kind of thing holds (its <b>attributes</b>) and what it can do (its <b>methods</b>, functions defined inside the class). An <b>object</b>, or <b>instance</b>, is one concrete thing built from the blueprint, with its own values. In Python, the special method <code>__init__</code> runs when an object is created and sets up its attributes; every method receives the object itself as its first argument, by convention called <code>self</code>.</p>
''' + C('''
class Sample:
    def __init__(self, sid: str, reads: int):
        self.sid = sid
        self.reads = reads

    def is_deep(self, threshold: int = 10_000_000) -> bool:
        return self.reads >= threshold

s = Sample("S1", 12_500_000)
s.is_deep()      # True; Python calls Sample.is_deep(s)
''') + r'''
<p>The call <code>s.is_deep()</code> is just shorthand for <code>Sample.is_deep(s)</code>: that is all <code>self</code> is. Two samples share the method code but each has its own <code>sid</code> and <code>reads</code>.</p>
<!--fig-->

<h3>2. Encapsulation: one guardian per rule</h3>
<p>Now the freezer. Instead of letting any code edit its list of items, the class offers a method <code>add</code> that checks capacity, and everyone uses that.</p>
''' + C('''
class Freezer:
    def __init__(self, fid: str, capacity: int):
        self.fid = fid
        self.capacity = capacity
        self._items = []          # leading underscore: "internal, don't touch"

    def add(self, item):
        if len(self._items) >= self.capacity:
            raise ValueError(f"{self.fid} is full")
        self._items.append(item)

    def __len__(self):
        return len(self._items)
''') + r'''
<p>The rule "never exceed capacity" is an <b>invariant</b>: a condition that must always be true of the object. <b>Encapsulation</b> means keeping the internal state private behind methods, so the only way to change it goes through code that preserves the invariant. Why does this work? If the invariant holds when the object is created, and every method that changes the state preserves it, then by induction it holds forever. To check the rule you now read one method, not twelve functions. (Python doesn't enforce privacy; the underscore is a convention. Languages such as Java enforce it with <code>private</code>.)</p>

<h3>3. Abstraction and polymorphism</h3>
<p><b>Abstraction</b> means exposing <em>what</em> an object does while hiding <em>how</em>. Code that calls <code>freezer.add(box)</code> doesn't know or care whether items are stored in a list, a database, or sent to an inventory server.</p>
<p>That opens the door to <b>polymorphism</b> ("many forms"): different classes offering the same methods, so the same code works with any of them. A temperature sensor, a pH probe and a camera might each have a <code>read()</code> method that does completely different things inside. A monitoring loop can then be written once:</p>
''' + C('''
for sensor in sensors:      # any mix of sensor types
    log(sensor.name, sensor.read())
''') + r'''
<p>When you add a new sensor type, the loop doesn't change. Python decides which <code>read</code> to run by looking at the actual object's class at the moment of the call.</p>

<h3>4. Inheritance, and why to prefer composition</h3>
<p><b>Inheritance</b> lets a class (the <b>subclass</b>) reuse and extend another (the <b>parent</b>): <code>class ServoJoint(Joint)</code> gets all of <code>Joint</code>'s methods and can override some of them. It expresses an "is-a" relationship: a servo joint <em>is a</em> joint.</p>
<p>Inheritance is a strong commitment. A subclass depends on the details of its parent, so a change to the parent can break subclasses written by people you have never met, and a hierarchy five levels deep becomes hard to follow. The safer default is <b>composition</b>, an object holding other objects as parts ("has-a"): a <code>Robot</code> <em>has</em> motors and sensors, rather than <em>being</em> a special kind of motor. Parts can be swapped (a simulated motor for testing, a real one in the lab) without touching the robot's code.</p>
<!--fig-->
<p>When you do inherit, obey the <b>Liskov substitution principle</b>: a subclass object must work correctly anywhere the parent is expected. The classic violation is a <code>Square</code> inheriting from <code>Rectangle</code>. Code that sets a rectangle's width to 5 and height to 4 expects area 20; for a square, setting the height also changes the width, and the area comes out 16. A square is a rectangle in geometry but not in behaviour, so it shouldn't inherit.</p>

<h3>5. Python conveniences</h3>
<p><code>@dataclass</code> writes <code>__init__</code>, a readable <code>__repr__</code> and equality for you from a list of typed fields; <code>frozen=True</code> makes instances immutable. <code>@property</code> turns a method into a computed attribute. <b>Dunder</b> ("double underscore") methods connect your objects to Python's built-in syntax: <code>__len__</code> makes <code>len(obj)</code> work, <code>__iter__</code> makes it loopable, <code>__add__</code> defines <code>+</code>.</p>
''' + C('''
from dataclasses import dataclass

@dataclass(frozen=True)
class Vec2:
    x: float
    y: float
    def __add__(self, o: "Vec2") -> "Vec2":
        return Vec2(self.x + o.x, self.y + o.y)
    @property
    def norm(self) -> float:
        return (self.x**2 + self.y**2) ** 0.5

Vec2(3, 4).norm            # 5.0
Vec2(1, 2) + Vec2(3, 4)    # Vec2(x=4, y=6)
''') + r'''

<h3>6. SOLID, briefly</h3>
<p>Five widely quoted guidelines: <b>S</b>ingle responsibility (a class has one reason to change); <b>O</b>pen for extension, closed for modification (add behaviour with new classes, not by editing old ones); <b>L</b>iskov substitution (above); <b>I</b>nterface segregation (several small interfaces beat one huge one); <b>D</b>ependency inversion (depend on abstractions, such as "something with a <code>read</code> method", not on concrete classes, which makes testing with fake objects easy).</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a lab inventory</b><p>Design classes for reagents with expiry dates stored in freezers with capacities.</p>
<p><code>Reagent(name, lot, expiry)</code> as a frozen dataclass with <code>is_expired(today)</code>. <code>Freezer(fid, capacity)</code> holding a private list of reagents, with <code>add()</code> enforcing capacity and <code>expired(today)</code> returning the expired reagents. Composition: a freezer <em>has</em> reagents. The capacity invariant lives only in <code>Freezer.add</code>.</p></div>

<div class="ex"><b>Example 2: catching the Liskov violation</b><p>Run this check on a <code>Square(Rectangle)</code> whose setters keep the sides equal.</p>
''' + C('''
def check(r: Rectangle):
    r.set_width(5); r.set_height(4)
    assert r.area() == 20
''') + r'''
<p>For a <code>Rectangle</code>, area 20: passes. For a <code>Square</code>, <code>set_height(4)</code> also sets the width to 4, area 16: fails. Code written for the parent breaks on the child, so the inheritance is wrong. Make <code>Square</code> and <code>Rectangle</code> separate classes (or immutable, so there are no setters).</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Deep inheritance trees</b> for code reuse. Use composition or plain functions.</p>
<p><b>Classes with no behaviour</b> (only getters and setters) or one method. A dataclass or a function may be enough.</p>
<p><b>Changing internal state from outside</b> (<code>freezer._items.append(x)</code>), bypassing the invariant.</p>
<p><b>Mutable default arguments</b> such as <code>def __init__(self, items=[])</code>: the same list is shared by every instance. Use <code>None</code> and create the list inside.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>What is the difference between a class and an object?</li>
<li>Explain why an invariant enforced in every method that changes state stays true forever.</li>
<li>How does polymorphism let a loop work with sensor types that didn't exist when it was written?</li>
<li>Why is a mutable <code>Square</code> a bad subclass of a mutable <code>Rectangle</code>?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Design classes for a lab inventory: reagents with expiry dates, stored in freezers with capacities.</p><details><summary>Show solution</summary><p><code>Reagent(name, lot, expiry)</code> with <code>is_expired(today)</code>; <code>Freezer(id, capacity, items)</code> with <code>add()</code> enforcing capacity and <code>expired()</code>. Composition: freezers contain reagents.</p></details></div>
<div class="prob"><p>Is <code>Square(Rectangle)</code> with independent <code>set_width</code>/<code>set_height</code> a good subclass?</p><details><summary>Show solution</summary><p>No: code expecting a rectangle where setting the width leaves the height unchanged breaks. A classic Liskov violation.</p></details></div>
<div class="prob"><p>Make the <code>Vec2</code> class support <code>len(v)</code> returning 2 and unpacking <code>x, y = v</code>.</p><details><summary>Show solution</summary><p>Add <code>def __len__(self): return 2</code> and <code>def __iter__(self): yield self.x; yield self.y</code>.</p></details></div>
<div class="prob"><p>Why does <code>s.is_deep()</code> work although <code>is_deep</code> was defined with a parameter <code>self</code>?</p><details><summary>Show solution</summary><p>Python translates <code>s.is_deep()</code> into <code>Sample.is_deep(s)</code>, passing the object as the first argument.</p></details></div>
<div class="prob"><p>Add a method <code>remove(item)</code> to <code>Freezer</code>. Which invariant could it break, and what should it do if the item is absent?</p><details><summary>Show solution</summary><p>Removing can't exceed capacity, so that invariant is safe. If the item is absent it should raise an error (e.g. <code>ValueError</code>) rather than silently doing nothing, so callers notice bugs.</p></details></div>
<div class="prob"><p>A robot class inherits from <code>Motor</code> so it can call <code>spin()</code>. What is wrong and what is better?</p><details><summary>Show solution</summary><p>A robot is not a motor, and it may need several motors. Use composition: <code>self.left = Motor(); self.right = Motor()</code>, and call <code>self.left.spin()</code>.</p></details></div>
<div class="prob"><p>Two instances created with <code>class Box: def __init__(self, items=[]): self.items = items</code> each append one item. What does each contain?</p><details><summary>Show solution</summary><p>Both contain both items: the default list is created once and shared. Use <code>items=None</code> and <code>self.items = items if items is not None else []</code>.</p></details></div>
<div class="prob"><p>Write a frozen dataclass <code>Interval(start, end)</code> with a property <code>length</code> and a method <code>overlaps(other)</code>.</p><details><summary>Show solution</summary><p><code>@dataclass(frozen=True) class Interval: start: int; end: int</code>; <code>length</code> returns <code>self.end - self.start</code>; <code>overlaps</code> returns <code>self.start &lt; other.end and other.start &lt; self.end</code>.</p></details></div>
</div>
''', ['d6-7'])
