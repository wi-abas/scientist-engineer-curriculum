L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

add('d4-39', 'Core', r'''
<p>Plants feed almost every ecosystem, and ecology studies how organisms interact with each other and their environment. Together they underpin agriculture, conservation, climate science and the management of disease and pests.</p>
<h2>Core ideas</h2>
<h3>Plant structure and function</h3>
<p>Roots (anchor, absorb water and minerals, often with fungal partners: mycorrhizae), stems (support, transport), leaves (photosynthesis; stomata regulate gas exchange and water loss). Vascular tissue: <b>xylem</b> carries water upward, pulled by evaporation from leaves (transpiration, cohesion–tension); <b>phloem</b> carries sugars from sources to sinks by pressure flow. Plant cells have walls (cellulose), large vacuoles and chloroplasts, and grow from meristems throughout life.</p>
<h3>Plant hormones and responses</h3>
<p>Auxin (growth toward light, apical dominance), gibberellins (stem elongation, germination; the Green Revolution's dwarf wheat), cytokinins (division), abscisic acid (drought stress, stomatal closure), ethylene (fruit ripening). Photoreceptors (phytochromes, cryptochromes) time flowering by day length. Plants defend with chemicals (many drugs come from them: aspirin, morphine, paclitaxel, artemisinin) and an innate immune system.</p>
<h3>Ecology: levels</h3>
<p>Individuals → populations → communities → ecosystems.</p>
<ul><li><b>Population ecology:</b> exponential growth $dN/dt=rN$ until limited; logistic growth $dN/dt=rN(1-N/K)$ toward carrying capacity $K$.</li>
<li><b>Interactions:</b> competition, predation (Lotka–Volterra oscillations), parasitism, mutualism (pollination, mycorrhizae).</li>
<li><b>Communities:</b> niches, keystone species (sea otters controlling urchins and kelp forests), succession after disturbance, biodiversity.</li>
<li><b>Ecosystems:</b> energy flows through food webs (only ~10% passes each trophic level, so food chains are short); nutrients cycle (carbon, nitrogen, phosphorus, water).</li></ul>
<h3>Global change</h3>
<p>Climate change, habitat loss, invasive species, pollution and overexploitation drive biodiversity decline. Ecology informs conservation (protected areas, minimum viable populations), fisheries and agriculture, and disease ecology (One Health: most emerging infections come from animals).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A population grows logistically with $K=1000$. At what size is growth fastest?</p><details><summary>Show solution</summary><p>At $N=K/2=500$.</p></details></div>
<div class="prob"><p>Producers fix 10,000 kJ of energy. Roughly how much reaches tertiary consumers?</p><details><summary>Show solution</summary><p>10,000 → 1,000 → 100 → 10 kJ.</p></details></div>
<div class="prob"><p>Why do plants close stomata in drought, and what's the cost?</p><details><summary>Show solution</summary><p>To save water (signalled by abscisic acid). The cost is less CO₂ uptake, so photosynthesis slows.</p></details></div>
</div>
''', ['d4-7', 'd4-24'])

add('d4-40', 'Core', r'''
<p>Reproductive biology covers how gametes form, how fertilisation and pregnancy happen, and how reproduction is regulated by hormones. It's the basis of fertility medicine, contraception, prenatal care and the study of inherited disease.</p>
<h2>Core ideas</h2>
<h3>Gametogenesis</h3>
<p>Gametes form by meiosis. <b>Spermatogenesis</b> in the testes is continuous from puberty, producing millions of sperm daily over ~70 days per cycle. <b>Oogenesis</b> begins before birth: oocytes arrest in meiosis I until ovulation, and meiosis II completes only at fertilisation. A woman is born with all her oocytes (~1–2 million), declining to ~400,000 at puberty; the decline in quantity and quality with age explains falling fertility and rising aneuploidy risk after the mid-thirties.</p>
<h3>Hormonal control</h3>
<p>The hypothalamic–pituitary–gonadal axis: GnRH → LH and FSH → sex steroids, with feedback. The menstrual cycle (~28 days): follicular phase (FSH grows follicles, oestrogen rises), an LH surge triggers ovulation (positive feedback by high oestrogen), luteal phase (the corpus luteum makes progesterone to prepare the endometrium). If no pregnancy, progesterone falls and menstruation follows. Hormonal contraceptives work mainly by suppressing the LH surge via negative feedback.</p>
<h3>Fertilisation and early pregnancy</h3>
<p>Fertilisation usually occurs in the fallopian tube. The zygote divides into a blastocyst that implants in the uterus around day 6–10. The embryo's trophoblast forms the placenta and secretes hCG (detected by pregnancy tests), which sustains the corpus luteum. The placenta exchanges gases, nutrients and wastes and makes hormones; it's also an immunological puzzle, tolerating a genetically different fetus.</p>
<h3>Pregnancy and birth</h3>
<p>About 40 weeks from the last menstrual period; organs form mainly in weeks 3–8 (the period most sensitive to teratogens like alcohol, some drugs and infections such as rubella). Birth is driven by a positive-feedback loop of oxytocin and uterine contractions.</p>
<h3>Reproductive medicine</h3>
<p>Infertility affects roughly 1 in 6 people. Assisted reproduction: ovarian stimulation, IVF (Nobel 2010), ICSI (injecting a single sperm), embryo culture and freezing. Preimplantation genetic testing screens embryos for specific inherited conditions or aneuploidy. Prenatal screening includes ultrasound and cell-free fetal DNA in maternal blood.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why does the risk of trisomy 21 rise with maternal age?</p><details><summary>Show solution</summary><p>Oocytes stay arrested in meiosis I for decades; cohesion between chromosomes weakens, making non-disjunction more likely.</p></details></div>
<div class="prob"><p>What hormone do pregnancy tests detect, and where does it come from?</p><details><summary>Show solution</summary><p>hCG, made by the embryo's trophoblast (later the placenta).</p></details></div>
<div class="prob"><p>Why does high oestrogen trigger the LH surge when it normally suppresses LH?</p><details><summary>Show solution</summary><p>Sustained high oestrogen switches the feedback from negative to positive at the hypothalamus and pituitary, a deliberate positive-feedback trigger for ovulation.</p></details></div>
</div>
''', ['d4-12', 'd4-30'])
