L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

def P(*items):
    out = '<h2>Practice</h2><div class="probs">'
    for q, a in items:
        out += f'<div class="prob"><p>{q}</p><details><summary>Show solution</summary><p>{a}</p></details></div>'
    return out + '</div>'

add('d10-21', 'Core', r'''
<p>Human-computer interaction (HCI) studies how people use technology and how to design it so it's usable, useful and humane. Scientific software, medical devices and AI tools all fail in practice when this is ignored, sometimes fatally.</p>
<h2>Core ideas</h2>
<h3>Design principles</h3>
<p>Norman's basics: <b>affordances</b> (what an object suggests you can do), <b>signifiers</b> (visible cues), <b>mapping</b> (controls matching their effects: stove knobs arranged like burners), <b>feedback</b> (the system tells you what happened), <b>constraints</b> (make errors impossible), and a clear <b>conceptual model</b>. Nielsen's heuristics add: visibility of system status, match with the real world, user control and freedom, consistency, error prevention, recognition over recall, flexibility, minimalist design, helpful error messages, documentation.</p>
<h3>Human capabilities</h3>
<p>Working memory holds only a few items; attention is limited and selective; <b>Fitts's law</b> says pointing time grows with distance and shrinks with target size; <b>Hick's law</b> says choice time grows with the number of options; response times under ~100 ms feel instant, ~1 s keeps flow, over ~10 s loses attention. Design for colour-blindness, low vision, motor and cognitive differences (WCAG accessibility guidelines).</p>
<h3>Process</h3>
<p>User research (interviews, contextual inquiry, task analysis) → personas and scenarios → sketches and wireframes → prototypes (paper to interactive) → <b>usability testing</b> (five participants thinking aloud find most major problems) → iterate → deploy and measure. Measure effectiveness, efficiency and satisfaction (SUS questionnaire), and task-level error rates.</p>
<h3>Errors and safety-critical interfaces</h3>
<p>Distinguish slips (right intention, wrong action) from mistakes (wrong intention). Blaming "human error" usually hides bad design. Infusion pumps with confusing number entry have caused overdoses; alarm fatigue in intensive care causes ignored alerts. Good practice: forcing functions, confirmations only for truly dangerous actions, undo, sensible defaults, clear units.</p>
<h3>Interacting with AI</h3>
<p>Communicate uncertainty, make capabilities and limits legible, support verification, avoid automation bias, keep humans meaningfully in control, and design for graceful failure.</p>
''' + P(('Why is "the user made an error" usually an inadequate conclusion?', 'Predictable errors come from design that permits or invites them; redesign (constraints, feedback, clearer mapping) prevents recurrence.'),
('By Fitts\'s law, how do you make a frequently used button faster to hit?', 'Make it bigger and place it closer to where the cursor already is (screen edges and corners are effectively infinite targets).'),
('How many users typically reveal most major usability problems in testing?', 'About five per round, with iterative rounds.')), ['d9-2'])

