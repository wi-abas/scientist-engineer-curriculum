L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

add('d4-1', 'Foundation', r'''
<p>Biology is an experimental science: almost everything we know came from carefully designed experiments, and living systems are variable enough that bad design gives confident wrong answers. This lesson covers how biologists reason and design experiments; the research section of the curriculum goes deeper.</p>
<h2>Core ideas</h2>
<h3>The cycle</h3>
<p>Observe → ask a question → form a testable, falsifiable hypothesis → predict what you'd see if it were true (and if false) → design an experiment → collect data → analyse → conclude, and revise. A good hypothesis proposes a mechanism and risks being wrong: "Gene X is required for wing development, so knocking it out will prevent wings forming."</p>
<h3>Variables and controls</h3>
<ul><li><b>Independent variable:</b> what you manipulate (drug dose).</li>
<li><b>Dependent variable:</b> what you measure (tumour size).</li>
<li><b>Controlled variables:</b> everything you hold constant (strain, age, diet, time of day).</li>
<li><b>Negative control:</b> where no effect is expected (vehicle-only, non-targeting siRNA) to show the effect isn't an artefact.</li>
<li><b>Positive control:</b> where an effect is known to occur, to show the assay can detect it.</li></ul>
<h3>Replication, randomisation, blinding</h3>
<p><b>Biological replicates</b> (independent animals, cultures, patients) capture real variability; <b>technical replicates</b> (the same sample measured twice) only measure assay noise, and treating them as independent inflates confidence ("pseudoreplication"). Randomise which subjects get which treatment to spread unknown confounders evenly. Blind the experimenter (and patients) to group identity to prevent bias in handling and scoring. Decide sample sizes beforehand with a power analysis.</p>
<h3>Model systems</h3>
<p>Biologists study tractable organisms whose biology generalises: <i>E. coli</i> (molecular biology), yeast (cell cycle, gene regulation), <i>C. elegans</i> (development, ageing, neurons), <i>Drosophila</i> (genetics, development), zebrafish (vertebrate development, transparent embryos), mice (mammalian physiology and disease), <i>Arabidopsis</i> (plants), human cell lines and organoids. Each has trade-offs between ease and relevance to humans.</p>
<h3>Correlation, causation and levels of evidence</h3>
<p>Observational associations suggest hypotheses; interventions (knockouts, drugs, randomised trials) test causation. Converging evidence from independent methods (genetic, pharmacological, biochemical) is far stronger than any single experiment.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>You test whether a compound kills bacteria by adding it in DMSO. What controls do you need?</p><details><summary>Show solution</summary><p>Negative: DMSO alone (vehicle) and untreated cells. Positive: a known antibiotic. Plus a no-cell blank for the assay readout.</p></details></div>
<div class="prob"><p>A student measures one mouse's blood glucose 6 times and reports n = 6. What's wrong?</p><details><summary>Show solution</summary><p>Those are technical replicates of one biological unit: n = 1. Use 6 independent mice.</p></details></div>
<div class="prob"><p>Turn "diet affects lifespan" into a falsifiable hypothesis with a prediction.</p><details><summary>Show solution</summary><p>"30% calorie restriction extends median lifespan in C57BL/6 mice": predict longer median survival in restricted versus ad libitum groups, randomised from the same cohort.</p></details></div>
</div>
''')

