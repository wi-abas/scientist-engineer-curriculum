L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-8', 'Core', r'''
<p>In late August 1854, cholera killed more than 500 people within ten days in a few streets of Soho, London. Most doctors at the time believed diseases like cholera spread through bad air, "miasma". The physician John Snow plotted the deaths on a map and saw them cluster around a single public water pump on Broad Street. Workers at a nearby brewery, who drank beer and had their own well, were largely spared; a woman who lived miles away but had Broad Street water delivered because she liked its taste died of cholera. Snow persuaded the local council to remove the pump handle, and the outbreak, already waning, ended. He had identified the route of transmission before anyone had seen the bacterium responsible. That is the logic of this lesson: an infection is a chain of events, from a microbe in a source to a susceptible person and through the person's body, and breaking any link stops it. This lesson connects the biology of microbes (covered in microbiology and virology) to how infections cause illness, spread through populations, are diagnosed and are treated.</p>

<h2>Core ideas</h2>

<h3>1. The chain of infection</h3>
<p>For an infection to spread, six links must hold: a <b>pathogen</b> (a disease-causing microbe); a <b>reservoir</b> where it lives (people, animals, water, soil); a <b>way out</b> of the reservoir (coughing, faeces, blood); a <b>mode of transmission</b>; a <b>way in</b> to a new host (airway, mouth, broken skin); and a <b>susceptible host</b>. Public health works by cutting links, and each intervention targets a specific one.</p>
<p>Clean water and sewers cut the faecal–oral route that carries cholera, typhoid and norovirus. Handwashing breaks contact transmission. Masks and ventilation reduce respiratory spread. Insecticide-treated bed nets block mosquitoes that carry malaria. Screening donated blood blocks hepatitis and HIV transmission by transfusion. Vaccination removes susceptible hosts. Treating infected people quickly shortens the time the reservoir is infectious.</p>

<h3>2. How microbes cause disease, and how the host contributes</h3>
<p>Whether exposure leads to illness depends on the microbe's <b>virulence factors</b> (tools for sticking to cells, invading tissue, making toxins and evading immunity), on the <b>dose</b>, on the <b>route</b>, and on the host's defences. Doses vary enormously: as few as 10 to 100 <i>Shigella</i> bacteria can cause dysentery, because they survive stomach acid well, while cholera usually needs millions, because most are killed by acid. Location matters too. <i>E. coli</i> is a normal, harmless resident of the gut, but the same species in the urinary tract is the commonest cause of bladder infections. Pathogens include bacteria, viruses, <b>fungi</b> (yeasts and moulds, a particular danger to people with weak immunity) and <b>parasites</b> (single-celled ones such as the malaria parasite <i>Plasmodium</i>, and worms).</p>
<p>A great deal of the damage in infection comes from the host's own response. In <b>sepsis</b>, the body's response to an infection becomes dysregulated: inflammatory signals spread through the circulation, blood vessels widen and leak, blood pressure falls and organs fail for lack of blood flow, even after the microbes are being killed. Sepsis is a leading cause of death in hospitals, and every hour of delay in effective antibiotics in septic shock is associated with higher mortality. That is why it is treated as an emergency: rapid recognition, blood cultures, antibiotics within the first hour, and fluids and drugs to support blood pressure.</p>

<h3>3. Routes of transmission</h3>
<ul>
<li><b>Contact</b>: direct (touching) or indirect via contaminated surfaces and hands (many hospital infections).</li>
<li><b>Droplets</b>: larger respiratory droplets that fall within a metre or two (many respiratory viruses at close range).</li>
<li><b>Airborne</b>: tiny particles that stay suspended and travel across rooms (measles, tuberculosis, and much SARS-CoV-2 spread).</li>
<li><b>Faecal–oral</b>: contaminated water or food (cholera, typhoid, norovirus, hepatitis A).</li>
<li><b>Vector-borne</b>: carried by insects or ticks (malaria and dengue by mosquitoes, Lyme disease by ticks).</li>
<li><b>Blood and sexual contact</b> (HIV, hepatitis B and C), and <b>vertical</b>, from mother to child.</li>
<li><b>Zoonotic</b>: from animals, the source of most new human infections.</li>
</ul>

<h3>4. $R_0$ and herd immunity, derived</h3>
<p>The <b>basic reproduction number</b> $R_0$ is the average number of people one infected person infects in a population where everyone is susceptible. It combines how many contacts a person has, how likely each contact is to transmit, and how long the person stays infectious. Measles has $R_0$ around 12 to 18, among the highest known; seasonal influenza around 1.3; the original strain of SARS-CoV-2 around 2.5 to 3.</p>
<p>If only a fraction $s$ of the population is susceptible, each case infects on average $R=R_0\,s$ people (the <b>effective reproduction number</b>). An outbreak grows if $R&gt;1$ and shrinks if $R&lt;1$. So spread stops when $R_0s&lt;1$, that is when $s&lt;1/R_0$. The fraction that must be immune is therefore</p>
$$\text{herd immunity threshold}=1-\frac1{R_0}.$$
<p>For $R_0=4$, 75% must be immune; for measles at $R_0=15$, about 93%. That is why measles returns as soon as vaccine coverage slips a few percent. If a vaccine protects only a fraction $e$ of those vaccinated, the coverage needed is $(1-1/R_0)/e$; for measles with two doses about 97% effective, that is $0.933/0.97\approx96\%$. Herd immunity protects people who cannot be vaccinated, such as newborns and people with weak immune systems, because the infection cannot reach them through a mostly immune population.</p>
<p>The growth of an outbreak follows from $R$ and the <b>generation time</b> $T_g$, the average delay between one infection and the next. Cases multiply by $R$ each generation, so after time $t$ the number is multiplied by $R^{t/T_g}$. With $R=2.5$ and a 5-day generation time, cases grow about 6-fold in 10 days and about 100-fold in 25 days. Early action matters because each delay of one generation multiplies the eventual size.</p>

<h3>5. Major syndromes and their usual causes</h3>
<p>Clinicians reason from a syndrome to its likely causes, because treatment often has to start before the microbe is identified.</p>
<table><tr><th>Syndrome</th><th>Common pathogens</th></tr>
<tr><td>Pneumonia acquired in the community</td><td><i>Streptococcus pneumoniae</i>, respiratory viruses, <i>Mycoplasma</i></td></tr>
<tr><td>Urinary tract infection</td><td><i>E. coli</i></td></tr>
<tr><td>Skin and soft-tissue infection</td><td><i>Staphylococcus aureus</i>, group A streptococcus</td></tr>
<tr><td>Meningitis</td><td>meningococcus, pneumococcus, enteroviruses</td></tr>
<tr><td>Gastroenteritis</td><td>norovirus, rotavirus, <i>Campylobacter</i>, <i>Salmonella</i></td></tr>
<tr><td>Sepsis</td><td>any; often Gram-negative bacteria, staphylococci, streptococci</td></tr></table>
<p>Globally, tuberculosis, HIV and malaria still kill well over two million people a year between them; lower respiratory infections and diarrhoeal disease remain leading killers of young children, mostly in low-income countries; and antimicrobial resistance is rising. So-called neglected tropical diseases, such as schistosomiasis and hookworm, affect over a billion people.</p>

<h3>6. Diagnosis: finding the microbe and reading the response</h3>
<p><b>Culture</b>, growing the organism from blood, urine or other samples, remains essential because it allows testing which antibiotics work (<b>sensitivity testing</b>). A Gram stain gives a rapid first clue. Because antibiotics can kill the organisms in a sample, cultures should be taken before the first dose whenever this does not dangerously delay treatment.</p>
<p>The <b>polymerase chain reaction</b> (PCR) detects a microbe's DNA or RNA by copying a short target sequence over and over. Each cycle roughly doubles the number of copies, so 30 cycles turn one copy into about $2^{30}\approx10^9$, enough to detect. Real-time PCR reports the <b>cycle threshold</b> (Ct), the cycle at which the signal first becomes detectable. Since each cycle doubles the amount, a sample with 10 times more target crosses the threshold $\log_2 10\approx3.3$ cycles earlier: lower Ct means more genetic material. PCR can also detect fragments of dead organisms, so a positive result does not always mean live infection. Multiplex panels test for many pathogens at once; <b>antigen tests</b> detect microbial proteins (like rapid COVID-19 tests); and sequencing identifies unknown pathogens and traces outbreaks.</p>
<p><b>Serology</b> measures the patient's antibodies rather than the microbe. IgM appears first, within about a week, and fades within months; IgG appears later and often lasts for years. So IgM suggests a recent or current infection, while IgG alone suggests past infection or vaccination. A fourfold rise in IgG between two samples taken two to three weeks apart also signals a recent infection.</p>

<h3>7. Treatment and stewardship</h3>
<p>Treatment usually begins <b>empirically</b>: choosing an antimicrobial that covers the likely organisms for that syndrome, given local resistance patterns, and then narrowing it once culture results arrive. Narrowing matters because broad-spectrum drugs select resistance among the body's own bacteria and can allow overgrowth of organisms such as <i>Clostridioides difficile</i>, which causes severe diarrhoea. This disciplined use is called <b>antimicrobial stewardship</b>. <b>Source control</b> is often as important as drugs: an abscess must be drained, and an infected catheter or implant removed, because antibiotics penetrate pus and biofilms poorly.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: herd immunity with an imperfect vaccine</b>
<p>A disease has $R_0=5$. A vaccine prevents infection in 90% of recipients. What coverage gives herd immunity?</p>
<p>Threshold immunity: $1-1/5=0.8$. Each vaccinated person is immune with probability 0.9, so coverage must be $0.8/0.9\approx89\%$. With a 75% effective vaccine it would be $0.8/0.75&gt;1$: impossible by vaccination alone, and other measures would be needed too.</p></div>
<div class="ex"><b>Example 2: outbreak growth</b>
<p>An outbreak has $R=2$ and a generation time of 4 days. Starting with 10 cases, roughly how many new cases arise in the generation 20 days later? If measures bring $R$ to 0.8, what happens instead?</p>
<p>20 days is 5 generations: $10\times2^5=320$ new cases in that generation. With $R=0.8$: $10\times0.8^5\approx3$ cases, and the outbreak fades.</p></div>
<div class="ex"><b>Example 3: reading Ct values</b>
<p>Two PCR samples give Ct values of 20 and 30. How do their amounts of viral RNA compare?</p>
<p>10 cycles apart, so a factor of $2^{10}\approx1{,}000$: the Ct 20 sample has about a thousand times more target. (Assuming roughly 100% efficiency; real efficiencies are a little lower.)</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Assuming a microbe found means a microbe causing disease.</b> Many organisms colonise harmlessly; PCR may detect dead fragments.</li>
<li><b>Thinking herd immunity needs 100% coverage.</b> It needs $1-1/R_0$ immune, which can be far below 100% for low $R_0$ but is very high for measles.</li>
<li><b>Starting antibiotics before cultures without reason</b>, losing the chance to identify the organism.</li>
<li><b>Ignoring the host response.</b> In sepsis, much of the organ damage comes from the body's own inflammation.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Name the six links in the chain of infection and an intervention for each.</li>
<li>Derive the herd immunity threshold from $R=R_0s$.</li>
<li>Why does a Ct value 3.3 cycles lower mean ten times more target?</li>
<li>What does an IgM-positive, IgG-negative result suggest, and why?</li>
<li>Why are antibiotics narrowed once culture results arrive?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A disease has $R_0=4$. What vaccine coverage, with a fully protective vaccine, gives herd immunity?</p><details><summary>Show solution</summary><p>$1-1/4=75\%$.</p></details></div>
<div class="prob"><p>Why take blood cultures before starting antibiotics in suspected sepsis?</p><details><summary>Show solution</summary><p>Antibiotics can sterilise cultures, losing the chance to identify the organism and its sensitivities for targeted treatment. (If drawing cultures would delay antibiotics substantially, antibiotics come first.)</p></details></div>
<div class="prob"><p>Serology shows IgM against a virus. Interpretation?</p><details><summary>Show solution</summary><p>Suggests recent or current infection, since IgM appears early and fades; IgG alone suggests past infection or vaccination.</p></details></div>
<div class="prob"><p>Measles has $R_0=15$. What fraction must be immune for herd immunity?</p><details><summary>Show solution</summary><p>$1-1/15\approx93\%$.</p></details></div>
<div class="prob"><p>In a population where 60% are immune, a disease with $R_0=3$ is introduced. Will it spread?</p><details><summary>Show solution</summary><p>$R=3\times0.4=1.2&gt;1$, so yes, though more slowly than in a fully susceptible population.</p></details></div>
<div class="prob"><p>Snow found that brewery workers in Soho rarely got cholera. Which link of the chain was broken for them?</p><details><summary>Show solution</summary><p>The mode of transmission: they drank beer and water from the brewery's own well rather than contaminated Broad Street pump water.</p></details></div>
<div class="prob"><p>A patient has a large abscess and has been on appropriate antibiotics for days without improvement. What is the likely missing step?</p><details><summary>Show solution</summary><p>Source control: drainage of the abscess. Antibiotics penetrate pus poorly and many bacteria inside are not growing.</p></details></div>
<div class="prob"><p>A PCR sample has Ct 25. Another from the same patient a week later has Ct 35. Roughly how has the amount of viral RNA changed?</p><details><summary>Show solution</summary><p>10 cycles later means about $2^{10}\approx1{,}000$ times less RNA: the infection is clearing (residual RNA may persist after live virus is gone).</p></details></div>
</div>
''', ['d4-25', 'd4-26', 'd4-27'])
