L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-34', 'Advanced', r'''
<p>Cut an axolotl's leg off at the knee and within weeks a new leg grows back: knee, shin, ankle and toes, in the right order and the right size. Cut it at the shoulder and the whole arm returns. Cut a planarian flatworm into a dozen pieces and you get a dozen worms. Remove two thirds of a human liver and the remaining third grows back to full size within a couple of months. Yet a heart attack leaves a human heart permanently scarred, and a lost finger stays lost. Why can some tissues and animals rebuild, and others only patch? <b>Regenerative biology</b> studies how regeneration works, and regenerative medicine tries to induce it where nature does not. This lesson looks at the cellular strategies regeneration uses, why mammals so often scar instead, and the engineering problems that every attempt to build replacement tissue runs into.</p>

<h2>Core ideas</h2>

<h3>1. Where the new cells come from</h3>
<p>Rebuilding needs a source of new cells, and nature uses four.</p>
<ul><li><b>Resident stem cells.</b> Planarians carry <b>neoblasts</b>, dividing cells spread through the body, some of which are <b>pluripotent</b> (able to make every cell type). Transplanting a single neoblast into a worm whose own neoblasts were destroyed by radiation can rescue the whole animal. Human skin, gut lining and blood are renewed continuously by tissue-specific stem cells.</li>
<li><b>Dedifferentiation.</b> Mature cells step back to a less specialised, dividing state. At a salamander amputation site, cells near the wound form a <b>blastema</b>, a bud of progenitor cells that grows and rebuilds the missing structure. Lineage tracing (genetically labelling cells and following their descendants) showed that blastema cells mostly keep their origin: muscle-derived cells make muscle, cartilage-derived cells make cartilage. It is a collection of restricted progenitors, not a pool of all-purpose stem cells.</li>
<li><b>Proliferation of mature cells.</b> Liver regeneration works mainly this way: mature hepatocytes, normally quiet, re-enter the cell cycle. Zebrafish heart muscle cells also divide after injury.</li>
<li><b>Transdifferentiation.</b> One mature cell type converts directly into another, as some cells of the newt eye do when they rebuild a lost lens.</li></ul>

<h3>2. Doing the arithmetic of liver regrowth</h3>
<p>After two thirds of a liver is removed, the remaining third must triple its mass. If growth came only from hepatocyte division, every remaining cell would need to divide on average $\log_2 3\approx1.6$ times. That is a modest demand, well within what hepatocytes can do, and part of the gain also comes from cells enlarging. Compare adult human heart muscle cells, whose renewal rate has been estimated from the carbon-14 left in DNA by 1950s nuclear tests at roughly 1% per year in young adults, falling with age. A heart attack can kill around a billion of them within hours. At that renewal rate there is no realistic route to replacement, so the body fills the gap with collagen-rich scar tissue made by fibroblasts.</p>

<h3>3. Signals that control regeneration</h3>
<p>Regeneration is orchestrated by signals. Wound signals and conserved growth pathways (Wnt, FGF, BMP, retinoic acid) start and pattern regrowth. The immune system is essential: in salamanders, removing macrophages at the time of amputation blocks limb regeneration and produces a scar instead. Nerves matter: a salamander limb whose nerve supply has been cut does not regenerate. Bioelectric signals (voltage differences across cell membranes) also influence patterning. And cells carry <b>positional memory</b>: blastema cells from a wrist-level cut rebuild only a hand, while those from a shoulder-level cut rebuild an entire arm, so cells "know" where they are along the limb, a memory that retinoic acid can reset.</p>

<h3>4. Why mammals mostly scar</h3>
<p>Scarring is not a failure of effort but a trade-off. A fast scar closes a wound, restores barrier function and limits infection, which matters for a warm-blooded animal with an active immune system. Regeneration is slow and requires the wound to stay open to remodelling. Some mammalian exceptions show the capacity is not entirely lost: newborn mice regenerate their hearts during their first week of life, before heart muscle cells permanently stop dividing; mouse and human fingertips regrow if the nail bed is preserved; deer regrow antlers every year; African spiny mice heal skin wounds with hair follicles and little scarring. Each exception is a clue to what would need to change.</p>

<h3>5. Regenerative medicine strategies</h3>
<ul><li><b>Cell therapy:</b> transplanting cells grown from stem cells, such as retinal pigment epithelium for eye disease, dopamine-producing neurons for Parkinson's disease and insulin-producing islet cells for diabetes, alongside the long-established bone-marrow (haematopoietic) stem cell transplant.</li>
<li><b>Tissue engineering:</b> scaffolds (biodegradable polymers, or organs stripped of their cells, leaving the supporting matrix) seeded with cells; bioprinting; engineered skin, cartilage and bladders.</li>
<li><b>Organoids</b> (miniature, self-organising organ-like tissues grown from stem cells) and organ-on-chip devices, used for modelling disease and, eventually, for transplantation.</li>
<li><b>In vivo reprogramming:</b> converting a patient's own scar-forming fibroblasts into heart muscle cells or neurons in place; partial reprogramming to reverse molecular signatures of ageing is an active research area.</li>
<li><b>Drugs and biologics</b> that promote regeneration or block fibrosis.</li>
<li><b>Xenotransplantation:</b> gene-edited pig organs, with the first pig heart and kidney transplants into living patients since 2022.</li></ul>

<h3>6. The diffusion limit: why thick tissues are hard</h3>
<p>Engineered tissue must stay alive, and cells need oxygen, which reaches them by diffusion from the nearest blood vessel. How far can it go? Oxygen diffuses into a slab of tissue while being consumed. Balancing supply against consumption, the penetration depth is about $L=\sqrt{2DC_0/Q}$, where $D$ is oxygen's diffusion coefficient in tissue (about $2\times10^{-9}$ m²/s), $C_0$ its concentration at the vessel (about 0.1 mol/m³) and $Q$ the rate at which cells consume it (around 0.01–0.04 mol/m³ per second for active tissue). This gives $L\approx100$–$200$ µm. Cells farther than that from a vessel run out of oxygen and die. Hence the central challenge of building a kidney or a piece of heart: it needs its own network of perfusable blood vessels, connected to the patient's circulation. Other challenges follow: integrating with nerves, avoiding immune rejection, preventing tumours from leftover dividing stem cells, and scaling up manufacturing.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: liver versus heart</b>
<p>A liver missing 75% must grow fourfold, about $\log_2 4=2$ divisions per remaining hepatocyte: feasible. A heart losing 25% of its muscle cells would need the survivors to replace a quarter of the organ; with renewal around 1% per year, that would take decades even if every new cell went to the damaged region. The heart scars instead.</p></div>
<div class="ex"><b>Example 2: sizing an engineered patch</b>
<p>A team wants a 2 mm-thick engineered heart-muscle patch. With an oxygen penetration depth of about 150 µm from each surface, only the outer 0.3 mm in total would survive without internal vessels. They must either build channels every few hundred micrometres or stack thin layers that are allowed to vascularise one at a time.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Imagining the blastema as a pool of pluripotent cells.</b> In salamanders its cells are mostly lineage-restricted.</li>
<li><b>Treating scarring as a pure defect.</b> It is a fast, infection-limiting repair strategy.</li>
<li><b>Ignoring oxygen supply</b> when scaling engineered tissue.</li>
<li><b>Assuming transplanted stem cells are automatically safe.</b> Residual undifferentiated cells can form tumours.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What are the four sources of new cells in regeneration?</li>
<li>Why can the liver regrow after partial removal but the heart cannot after a heart attack?</li>
<li>What is positional memory, and how was it shown?</li>
<li>Why does oxygen diffusion limit the thickness of engineered tissue?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why can the liver regrow after partial removal but the heart cannot after a heart attack?</p><details><summary>Show solution</summary><p>Hepatocytes readily re-enter the cell cycle; adult human heart muscle cells have almost stopped dividing, so damage is replaced by fibrotic scar.</p></details></div>
<div class="prob"><p>What is a blastema?</p><details><summary>Show solution</summary><p>A mass of proliferating progenitor cells formed at an amputation site that regrows and patterns the lost structure.</p></details></div>
<div class="prob"><p>What is the main obstacle to engineering a thick organ like a kidney in the lab?</p><details><summary>Show solution</summary><p>Vascularisation: oxygen penetrates only about 100–200 µm, so cells deeper inside die without a perfusable blood-vessel network.</p></details></div>
<div class="prob"><p>If oxygen consumption $Q$ quadruples, how does the penetration depth change?</p><details><summary>Show solution</summary><p>$L\propto1/\sqrt Q$, so it halves.</p></details></div>
<div class="prob"><p>Removing macrophages before amputation blocks salamander limb regeneration. What does this tell you?</p><details><summary>Show solution</summary><p>Immune cells are required for regeneration, not just for clearing debris: they provide signals that permit blastema formation and limit scarring.</p></details></div>
<div class="prob"><p>Why might newborn but not adult mice regenerate heart tissue?</p><details><summary>Show solution</summary><p>In the first days after birth, heart muscle cells can still divide; within about a week most stop dividing (and many become multinucleated or polyploid), and repair switches to scarring.</p></details></div>
</div>
''', ['d4-22', 'd4-23'])
