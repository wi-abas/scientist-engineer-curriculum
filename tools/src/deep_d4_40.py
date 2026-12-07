L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-40', 'Core', r'''
<p>A man makes on the order of 100 million new sperm every day from puberty into old age. A woman makes no new eggs at all after birth: a female fetus at 20 weeks of development has about 6 to 7 million egg cells, a newborn girl 1 to 2 million, and at puberty about 400,000 remain, of which only about 400 to 500 will ever be released. Why such opposite strategies, and what do they mean for fertility and for the risk of chromosome errors as people age? <b>Reproductive biology</b> covers how eggs and sperm form, how fertilisation and pregnancy happen, and how hormones regulate it all. It is the basis of fertility medicine, contraception, prenatal care and the study of inherited disease.</p>

<h2>Core ideas</h2>

<h3>1. Making gametes</h3>
<p><b>Gametes</b> (sperm and eggs) are made by <b>meiosis</b>, the cell division that halves the chromosome number from 46 to 23, so that fertilisation restores 46. Each month of a reproductive life, hormones from the brain drive the ovaries through a cycle of growth, egg release and preparation of the uterus, shown below.</p>
<p><b>Spermatogenesis</b> runs continuously in the testes from puberty. Stem cells divide by ordinary mitosis to renew themselves, while some of their daughters enter meiosis; the whole process from stem cell to mature sperm takes about 70 days. Because the stem cells keep dividing throughout life, sperm from older men have passed through more DNA copying, and new point mutations in children rise with the father's age.</p>
<p><b>Oogenesis</b> is different. All egg cells (oocytes) are formed before birth, start meiosis and then pause partway through the first meiotic division, held there for anything from about 12 to 50 years. Each cycle, a small group of follicles (an oocyte with its supporting cells) starts to grow, usually one is released at ovulation, and the rest die. The first meiotic division finishes just before ovulation, and the second only if a sperm enters. Because the stock is fixed and steadily used up, fertility falls with age, gradually from the early thirties and faster after about 35. Quality falls too: the protein "glue" (cohesin) that holds paired chromosomes together during the long pause is not renewed, so after decades the pairs separate wrongly more often (<b>nondisjunction</b>), which is why the risk of trisomies such as Down syndrome rises with maternal age.</p>

<h3>2. The menstrual cycle: a switch from negative to positive feedback</h3>
<p>Reproduction is run by the <b>hypothalamic–pituitary–gonadal axis</b>: the hypothalamus releases GnRH in pulses, which makes the pituitary release <b>LH</b> (luteinising hormone) and <b>FSH</b> (follicle-stimulating hormone), which act on the ovaries or testes to make sex steroids and gametes. The steroids feed back on the hypothalamus and pituitary.</p>
<p>A typical cycle lasts about 28 days. In the <b>follicular phase</b>, FSH makes follicles grow, and the leading follicle produces rising amounts of <b>oestrogen</b>. At moderate levels, oestrogen exerts the usual negative feedback, holding FSH down so that only the leading follicle survives. But when oestrogen stays high for about two days, the feedback switches sign: the pituitary releases a large <b>LH surge</b>, which triggers ovulation about 36 hours later, around day 14. This is one of the body's few positive-feedback loops, a deliberate trigger that fires once per cycle. In the <b>luteal phase</b>, the empty follicle becomes the <b>corpus luteum</b>, which makes <b>progesterone</b> to thicken and stabilise the lining of the uterus (endometrium) for an embryo. If no pregnancy occurs, the corpus luteum dies after about 14 days, progesterone falls, the lining is shed (menstruation) and FSH rises to start the next cycle.</p>
<p>Combined hormonal contraceptives use this logic: steady doses of synthetic oestrogen and progestogen keep feedback negative, so the LH surge never happens and no egg is released. Progestogens also thicken cervical mucus, which blocks sperm.</p>

<h3>3. Fertilisation, implantation and the placenta</h3>
<p>Fertilisation usually happens in the fallopian tube. The fertilised egg (<b>zygote</b>) divides as it travels to the uterus, forming a hollow ball called a <b>blastocyst</b> that implants in the uterine lining around 6 to 10 days after fertilisation. Its outer layer, the <b>trophoblast</b>, becomes the placenta and immediately begins making <b>hCG</b> (human chorionic gonadotropin). hCG mimics LH and keeps the corpus luteum alive, so progesterone stays high and the lining is not shed. hCG is what pregnancy tests detect; in early pregnancy its level roughly doubles every two to three days.</p>
<p>The <b>placenta</b> brings maternal and fetal blood close together without mixing, exchanging oxygen, nutrients and wastes by diffusion and transport, and it takes over hormone production. It also poses an immunological puzzle: the fetus carries the father's genes and is partly foreign to the mother, yet is not rejected, thanks to local suppression of immune responses at the boundary.</p>

<h3>4. Pregnancy and birth</h3>
<p>Pregnancy lasts about 40 weeks counted from the first day of the last menstrual period (about 38 weeks from fertilisation). The organs form mainly in weeks 3 to 8 after fertilisation, the <b>embryonic period</b>. Because each organ is being built then, this is when the embryo is most sensitive to <b>teratogens</b>, agents that cause birth defects, such as alcohol, some medicines and infections such as rubella. Later exposures more often affect growth and function than basic structure.</p>
<p>Birth is driven by positive feedback: as the baby's head presses on the cervix, nerve signals cause release of <b>oxytocin</b>, which strengthens uterine contractions, which press harder on the cervix, until delivery ends the loop.</p>

<h3>5. Fertility and reproductive medicine</h3>
<p>Even for young, healthy couples, the chance of conceiving in any one cycle is only about 20 to 25%. Infertility, usually defined as no pregnancy after a year of trying, affects roughly 1 in 6 people at some point. Causes include problems with ovulation, blocked tubes, low sperm count or quality, and age. In <b>in vitro fertilisation</b> (IVF, Nobel Prize 2010), hormone treatment stimulates several follicles at once, eggs are collected, fertilised in the lab and grown for a few days, and an embryo is transferred to the uterus; extra embryos can be frozen. In <b>ICSI</b>, a single sperm is injected directly into an egg, overcoming severe male infertility. <b>Preimplantation genetic testing</b> examines a few cells from an embryo for a specific inherited condition or for abnormal chromosome numbers. During pregnancy, ultrasound and <b>cell-free DNA</b> screening (analysing placental DNA fragments in the mother's blood) screen for abnormalities.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: monthly chances add up</b>
<p>If the chance of conceiving is 20% per cycle, what is the chance of conceiving within 12 cycles? What if it is 8% per cycle, as might happen at an older age?</p>
<p>The chance of <i>not</i> conceiving in 12 independent cycles is $0.8^{12}\approx0.069$, so about 93% conceive within a year. At 8% per cycle, $0.92^{12}\approx0.37$, so only about 63% conceive within a year. A modest drop in the monthly chance makes a large difference over a year.</p></div>
<div class="ex"><b>Example 2: using up the egg supply</b>
<p>At puberty a woman has about 400,000 oocytes. About 450 are ovulated over her life. What fraction is ever released, and what happens to the rest?</p>
<p>$450/400{,}000\approx0.1\%$. The other 99.9% begin to grow in some cycle and then die (atresia), or die from the resting pool. Menopause comes when the pool falls to around a thousand and cycles can no longer be sustained.</p></div>
<div class="ex"><b>Example 3: reading a pregnancy hormone</b>
<p>An hCG level is 200 units/L on Monday. If it doubles every 2 days in a normal early pregnancy, what level would you expect on Friday?</p>
<p>Four days is two doublings: $200\times4=800$ units/L. A level that rises much more slowly can be a sign of a failing pregnancy or one implanted outside the uterus, which is why serial measurements are used.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Thinking women make new eggs throughout life.</b> The supply is fixed before birth and only declines.</li>
<li><b>Assuming hormones always act by negative feedback.</b> The LH surge and labour are positive-feedback events.</li>
<li><b>Counting pregnancy from fertilisation.</b> Clinicians count from the last menstrual period, about two weeks earlier.</li>
<li><b>Believing fertility is all-or-nothing.</b> It is a monthly probability, which changes with age and health.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does the risk of chromosome errors rise with maternal age but not, in the same way, with paternal age?</li>
<li>What switches oestrogen feedback from negative to positive, and what does that trigger?</li>
<li>How does hCG keep an early pregnancy going?</li>
<li>Why are weeks 3 to 8 after fertilisation the most sensitive to teratogens?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why does the risk of trisomy 21 rise with maternal age?</p><details><summary>Show solution</summary><p>Oocytes stay arrested in meiosis I for decades; the cohesion holding paired chromosomes weakens, making nondisjunction more likely when meiosis resumes.</p></details></div>
<div class="prob"><p>What hormone do pregnancy tests detect, and where does it come from?</p><details><summary>Show solution</summary><p>hCG, made by the embryo's trophoblast (later the placenta).</p></details></div>
<div class="prob"><p>Why does high oestrogen trigger the LH surge when it normally suppresses LH?</p><details><summary>Show solution</summary><p>Sustained high oestrogen switches the feedback at the hypothalamus and pituitary from negative to positive: a deliberate trigger for ovulation.</p></details></div>
<div class="prob"><p>How do combined hormonal contraceptives prevent ovulation?</p><details><summary>Show solution</summary><p>Steady synthetic oestrogen and progestogen keep feedback negative, suppressing FSH and preventing the LH surge, so no follicle matures and no egg is released.</p></details></div>
<div class="prob"><p>If the chance of conceiving is 15% per cycle, what is the chance of not conceiving in 6 cycles?</p><details><summary>Show solution</summary><p>$0.85^6\approx0.38$, so about 62% conceive within 6 cycles.</p></details></div>
<div class="prob"><p>In the luteal phase, what happens if there is no pregnancy, and why?</p><details><summary>Show solution</summary><p>Without hCG, the corpus luteum dies after about 14 days, progesterone falls, the endometrium is shed (menstruation), and released from feedback, FSH rises to start a new cycle.</p></details></div>
</div>
''', ['d4-12', 'd4-30'])
