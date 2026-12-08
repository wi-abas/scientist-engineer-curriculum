L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

def P(*items):
    out = '<h2>Practice</h2><div class="probs">'
    for q, a in items:
        out += f'<div class="prob"><p>{q}</p><details><summary>Show solution</summary><p>{a}</p></details></div>'
    return out + '</div>'

add('d9-18', 'Core', r'''
<p>A printed circuit board (PCB) mechanically supports and electrically connects components with copper traces. Designing your own boards turns breadboard prototypes into reliable, compact, manufacturable devices.</p>
<h2>Core ideas</h2>
<h3>The workflow</h3>
<ol><li><b>Schematic capture:</b> draw the circuit with symbols; assign footprints; run electrical rules checks.</li>
<li><b>Board layout:</b> define board outline and layer stack (2 or 4 layers typical), place components, route traces, add copper pours (ground planes), vias, silkscreen labels.</li>
<li><b>Design rule check:</b> clearances, trace widths, drill sizes per the manufacturer's capabilities.</li>
<li><b>Outputs:</b> Gerber files (copper, mask, silkscreen layers), drill files, bill of materials (BOM), pick-and-place file.</li>
<li><b>Fabrication and assembly:</b> online fabs make boards in days; assembly by hand, reflow oven, or service.</li>
<li><b>Bring-up:</b> inspect, power with current limit, test section by section.</li></ol>
<p>Tools: KiCad (free, professional), Altium, Eagle/Fusion electronics.</p>
<h3>Layout guidelines</h3>
<ul><li>Place first (group by function, short critical paths), route second.</li>
<li><b>Ground plane:</b> a solid ground layer gives low-impedance return paths and reduces noise; don't cut it under signals.</li>
<li><b>Decoupling capacitors</b> as close as possible to each IC power pin.</li>
<li>Trace width for current (a few A needs wide traces; use calculators based on IPC-2221) and keep high-current loops small.</li>
<li>Separate noisy (switching regulators, motors) from sensitive analog sections.</li>
<li>Controlled impedance and length matching for high-speed signals (USB, Ethernet).</li>
<li>Thermal reliefs and copper area for heat dissipation.</li>
<li>Add test points, mounting holes, labels and polarity markings; design for assembly (component orientation, spacing).</li></ul>
<h3>Components and packages</h3>
<p>Through-hole (easy to solder by hand) vs surface-mount (smaller, cheaper to assemble; 0603/0805 passives, SOIC, QFN). Check footprints against datasheets: a wrong footprint is the classic expensive mistake. Prefer parts with good availability.</p>
''' + P(('Why place a decoupling capacitor right next to a chip\'s power pin rather than at the board edge?', 'Long traces add inductance, so the capacitor can\'t supply fast current spikes; close placement keeps the loop small.'),
('What files do you send a PCB manufacturer?', 'Gerbers for each layer, drill files, plus BOM and pick-and-place files if they also assemble.'),
('Why not run a sensitive analog trace across a split in the ground plane?', 'The return current has to detour around the split, creating a large loop that picks up and radiates noise.')), ['d9-14'])

