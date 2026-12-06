L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

def P(*items):
    out = '<h2>Practice</h2><div class="probs">'
    for q, a in items:
        out += f'<div class="prob"><p>{q}</p><details><summary>Show solution</summary><p>{a}</p></details></div>'
    return out + '</div>'

add('d11-11', 'Core', r'''
<p>Research ethics governs how research is done: protecting participants, treating animals humanely, being honest about results, and crediting work fairly. These aren't bureaucratic obstacles; they exist because science has caused serious harm when they were absent.</p>
<h2>Core ideas</h2>
<h3>Human participants</h3>
<p>Historical abuses (Nazi experiments, the Tuskegee syphilis study, Henrietta Lacks's cells taken without consent) produced the Nuremberg Code, Declaration of Helsinki and Belmont Report. Core principles: respect for persons (informed, voluntary consent; extra protection for those with limited autonomy), beneficence (favourable risk–benefit balance), and justice (fair distribution of burdens and benefits; don't test on the vulnerable for others' benefit). Practical requirements: ethics committee (IRB) approval before starting, written consent, right to withdraw, data protection, and reporting adverse events. Research with existing samples and data still needs consent or an approved waiver.</p>
<h3>Animal research</h3>
<p>The <b>3Rs</b>: Replacement (use non-animal methods where possible: cell culture, organoids, computational models), Reduction (minimum numbers consistent with valid results, through good design and statistics), Refinement (minimise pain and distress: analgesia, humane endpoints, enrichment). Licensing, ethical review, and ARRIVE reporting guidelines.</p>
<h3>Research integrity</h3>
<p>Fabrication (inventing data), falsification (manipulating data or images: improper splicing or duplication in gels and micrographs is a common form), and plagiarism are misconduct. Questionable practices that are more common and also corrosive: p-hacking, HARKing, selective reporting, salami-slicing publications, guest and ghost authorship, and ignoring contrary data. Keep complete records, raw images, and document image processing (adjustments must apply to the whole image and be disclosed).</p>
<h3>Authorship and credit</h3>
<p>ICMJE criteria: substantial contribution, drafting or critical revision, final approval, and accountability. Agree the author order and contributions early; use CRediT taxonomy. Acknowledge technicians, funders and data providers. Declare conflicts of interest.</p>
<h3>Dual use and responsibility</h3>
<p>Some research can be misused (pathogen enhancement, some AI capabilities). Responsible conduct includes biosafety and biosecurity review, considering publication risks, and engaging with governance frameworks rather than treating them as someone else's problem.</p>
''' + P(('A collaborator asks to be an author for providing funding only. Is that acceptable?', 'No: funding alone doesn\'t meet authorship criteria. Acknowledge the contribution instead.'),
('You can answer your question with 20 mice or, with a better design and covariate adjustment, 12. Which should you use and why?', '12: Reduction under the 3Rs requires using the fewest animals consistent with valid, adequately powered results.'),
('Is it acceptable to increase the contrast of a western blot image?', 'Only if applied uniformly to the entire image, disclosed, and not obscuring or creating features; selective adjustment or splicing without clear marking is falsification.')), ['d5-24'])

add('d11-12', 'Core', r'''
<p>Peer review is how the scientific community evaluates work before (and after) publication. Knowing how it works helps you publish, review well, and read published papers with appropriate scepticism.</p>
<h2>Core ideas</h2>
<h3>The process</h3>
<p>Submit → editor triage (desk rejection is common) → reviewers invited (usually 2–4 experts) → reports and recommendation (accept, minor or major revision, reject) → author response and revision → decision. Models: single-blind (reviewers anonymous), double-blind (authors also anonymised), open review (names and reports published), and post-publication review (PubPeer, comments).</p>
<h3>What reviewers should check</h3>
<p>Is the question important and the work novel? Are the methods appropriate and described well enough to replicate? Do the data support the conclusions (not overstated)? Are the statistics correct and the sample size adequate? Are controls present, limitations acknowledged, prior work credited, ethics approvals stated, and data and code available? Write constructively: summarise the paper, list major issues (affecting conclusions) separately from minor ones, be specific, and declare conflicts. Decline reviews you aren't qualified for or can't do on time, and never use a manuscript's ideas before publication.</p>
<h3>Limitations</h3>
<p>Peer review is slow, variable between reviewers, poor at detecting fraud, susceptible to bias (prestige, nationality, gender, novelty) and conservative toward surprising results. Published does not mean correct; it means "a few experts saw no fatal flaw".</p>
<h3>Publishing landscape</h3>
<p><b>Preprints</b> (bioRxiv, medRxiv, arXiv) share work immediately and are now mainstream. <b>Open access</b> models: gold (author pays an article processing charge), green (self-archiving), diamond (no fees either side); funder mandates increasingly require it. Beware <b>predatory journals</b> that charge fees without real review (check indexing, DOAJ listing, editorial board, Think-Check-Submit). Metrics (journal impact factor, h-index) are widely criticised for distorting incentives (DORA); judge work, not venue. Registered reports, data and code availability policies, and persistent identifiers (DOI, ORCID) are improving practice.</p>
''' + P(('A reviewer asks you to cite six of their own papers of marginal relevance. What should you do?', 'Cite only what is genuinely relevant and explain politely in the response; raise it with the editor if pressure persists (coercive citation is unethical).'),
('Why post a preprint before peer review?', 'Rapid dissemination, early feedback, establishing priority, and access for those without subscriptions; it doesn\'t replace peer review.'),
('How would you check whether a journal is predatory?', 'Check DOAJ indexing, whether articles are indexed in PubMed/Scopus, the editorial board\'s reality, transparent fees, and the Think-Check-Submit checklist.')), ['d11-11'])

add('d11-13', 'Foundation', r'''
<p>Laboratories contain chemical, biological, physical and radiological hazards. Safety practice protects you, your colleagues and your experiments, and risk assessment is a skill you use before every new procedure.</p>
<h2>Core ideas</h2>
<h3>Risk assessment</h3>
<p>Identify hazards → decide who could be harmed and how → evaluate risk (severity × likelihood) → apply controls → record and review. Use the <b>hierarchy of controls</b> in order: eliminate the hazard, substitute something safer (a less toxic solvent, a non-infectious strain), engineering controls (fume hood, biosafety cabinet, interlocks, shielding), administrative controls (procedures, training, signage, limiting access), and finally personal protective equipment, which is the last line, not the first.</p>
<h3>Chemical safety</h3>
<p>Read the safety data sheet before using anything new: hazards, exposure limits, incompatibilities, first aid, spill and disposal procedures. GHS pictograms and hazard statements. Store incompatibles apart (acids from bases, oxidisers from flammables), ventilate volatile and toxic work, label everything (contents, concentration, date, owner), and plan waste disposal. Specific dangers: hydrofluoric acid (deep burns, calcium gluconate antidote), piranha and peroxide-forming solvents, pyrophorics, cryogens (asphyxiation and cold burns), compressed gases.</p>
<h3>Biological safety</h3>
<p>Biosafety levels 1–4 by agent risk; good microbiological practice; biosafety cabinets (and the difference from a fume hood: cabinets protect the sample and the user, hoods protect the user from chemicals); autoclaving and disinfection; sharps safety and avoiding needlestick injuries; vaccination where relevant; transport and shipping rules; biosecurity for dangerous pathogens and dual-use work.</p>
<h3>Physical and other hazards</h3>
<p>Lasers (eye protection matched to wavelength and class, controlled areas), radiation (time, distance, shielding, dosimeters, contamination monitoring), electricity, high pressure and vacuum (implosion), rotating machinery, lifting, ergonomics, and nanomaterials.</p>
<h3>Culture and emergencies</h3>
<p>Know where the eyewash, shower, extinguishers, spill kits and exits are; never work alone with high-risk procedures; report near-misses as well as accidents (near-misses are free lessons); don't normalise deviance ("we always do it this way" is how accidents accumulate). A 2008 laboratory fatality from a pyrophoric reagent, without a lab coat, changed safety culture in many institutions.</p>
''' + P(('Rank these controls for a volatile toxic solvent: respirator, fume hood, substituting a safer solvent.', 'Substitution first, then the fume hood (engineering), then the respirator (PPE) only if needed.'),
('Why is a biosafety cabinet not interchangeable with a chemical fume hood?', 'A fume hood exhausts chemicals but doesn\'t protect the sample from contamination; a Class II cabinet uses HEPA-filtered laminar flow to protect both user and sample, and many recirculate air, making them unsuitable for volatile chemicals.'),
('What should you do after a minor spill that was cleaned up with no injury?', 'Report it as a near-miss and review the procedure: near-misses reveal hazards before someone is hurt.')), [])

add('d11-14', 'Core', r'''
<p>Scientific visualisation turns data into images that reveal structure and communicate findings honestly. A well-made figure can carry an argument; a misleading one can carry a false argument just as effectively.</p>
<h2>Core ideas</h2>
<h3>Match the chart to the question</h3>
<p>Distribution (histogram, density, box plot with points, violin), comparison (dot plot, grouped bars with data shown), relationship (scatter, with a fitted line and its uncertainty), composition (stacked bar; avoid pie charts beyond a couple of slices), trend over time (line), uncertainty (error bars, bands, ensembles), high dimensions (small multiples, parallel coordinates, dimensionality reduction).</p>
<h3>Perceptual principles</h3>
<p>People judge position most accurately, then length, then angle, area and colour. Hence dot plots beat pie charts, and area-encoded bubbles mislead. Small multiples (a grid of the same plot across conditions) exploit this and beat cramming series into one panel. Use direct labelling instead of legends where possible, remove non-data ink, and keep a high data-to-ink ratio.</p>
<h3>Colour</h3>
<p>Sequential for ordered magnitudes (viridis: perceptually uniform and colour-blind safe), diverging for signed data centred at a meaningful midpoint, qualitative for categories (limit to ~8). Avoid rainbow/jet: it creates false boundaries and fails in greyscale. About 8% of men have colour-vision deficiency: check with simulators and use redundant encoding (shape, line type).</p>
<h3>Honesty</h3>
<p>Show the data, not just summaries (dynamite plots of mean ± SEM hide distributions and n). Don't truncate bar axes; be explicit when truncating line axes. State what error bars mean. Use log scales when spans are multiplicative, and label them clearly. Don't cherry-pick representative images: show quantification and, where possible, all replicates.</p>
<h3>Tools and craft</h3>
<p>matplotlib, seaborn and plotnine (Python); ggplot2 (R); Vega-Lite and D3 for interactive web; Inkscape or Illustrator for final touch-ups (export vector PDF/SVG, keep text as text). Scripted figures are reproducible; manual edits should be the last step and documented. Check journal requirements (size, fonts, resolution).</p>
''' + P(('A bar chart of means shows a clear difference; the underlying data are bimodal in one group. What\'s lost?', 'The distribution: two subpopulations are hidden by the mean. Plot the points or a violin/density.'),
('Why avoid rainbow colour maps for continuous data?', 'They are not perceptually uniform: equal data steps look unequal, and sharp apparent boundaries appear where none exist.'),
('When is a log axis appropriate?', 'When values span orders of magnitude or relative (multiplicative) change is the meaningful comparison, e.g. gene expression, concentrations, growth.')), ['d8-29'])

add('d11-15', 'Core', r'''
<p>Technical writing conveys complex work precisely to a specific audience. In science, the writing <em>is</em> the deliverable: unpublished or unclear work has little effect.</p>
<h2>Core ideas</h2>
<h3>Structure of a paper (IMRaD)</h3>
<ul><li><b>Title and abstract:</b> most-read parts. The abstract should state context, question, methods, key results with numbers, and the conclusion.</li>
<li><b>Introduction:</b> funnel from the broad problem to the specific gap to your question and approach. Usually three or four paragraphs.</li>
<li><b>Methods:</b> enough detail to replicate (and reagent catalogue numbers, versions, parameters). Past tense.</li>
<li><b>Results:</b> what you found, with figures doing the work; no interpretation.</li>
<li><b>Discussion:</b> what it means, how it fits with other work, limitations (stated honestly, not hidden), and what's next.</li></ul>
<p>Write the figures first, then the results, then methods, then discussion, then introduction, and the abstract and title last.</p>
<h3>Clear sentences</h3>
<p>Prefer short sentences and concrete subjects performing actions: "We measured X" rather than "Measurements of X were undertaken". Use active voice where natural; "we" is accepted in most journals. One idea per paragraph, with the point in the first sentence. Cut hedging ("it may possibly be suggested"), redundant phrases ("in order to" → "to"), and nominalisations ("performed an analysis of" → "analysed"). Define each abbreviation once and then use it consistently. Report numbers with units and appropriate significant figures, and give effect sizes with uncertainty rather than only p-values.</p>
<h3>Other documents</h3>
<p>Grant proposals (significance, innovation, approach, feasibility, with clear aims and a timeline), theses, reports, protocols, documentation, and plain-language summaries for non-specialists. Each needs a different level of background, but all need a clear statement of what matters and why.</p>
<h3>Process</h3>
<p>Outline first; draft badly and quickly; revise ruthlessly; read aloud; get feedback early from someone outside the project; use reference managers and version control (LaTeX or Word with tracked changes, Overleaf, Quarto for reproducible manuscripts). AI tools can help with phrasing and structure, but every claim, citation and number must be verified by you, and disclosure policies vary by journal.</p>
''' + P(('Rewrite: "It was observed by the authors that a significant reduction in viability was exhibited by treated cells."', '"Treated cells showed reduced viability (42% ± 6% vs 88% ± 4%, p = 0.002)."'),
('Where do limitations belong, and why not omit them?', 'In the discussion. Stating them pre-empts reviewers, shows judgement, and prevents misinterpretation of the work.'),
('Why write the abstract last?', 'It must summarise what the paper actually says, which is only settled once the paper is written.')), ['d11-14'])

add('d11-16', 'Core', r'''
<p>Presenting research is how ideas spread: lab meetings, conference talks, posters, job talks and public lectures. A talk is not a paper read aloud; it's a guided tour of one idea.</p>
<h2>Core ideas</h2>
<h3>Plan around one message</h3>
<p>Decide the single sentence the audience should remember, then build everything toward it. Classic arc: why this matters (context and gap) → what question → what you did → what you found (two or three results, not twelve) → what it means → what's next. Know your audience: what do they already know, and what will they do with this?</p>
<h3>Slides</h3>
<p>One idea per slide; a sentence-style title stating the point ("Knockdown of X halves migration" beats "Results"); large fonts (24 pt minimum); minimal text (notes aren't slides); figures big and simplified from the paper versions, with labels on the plot; build complex figures in stages; consistent colours with meaning; no dense tables; slide numbers for questions. Avoid reading slides aloud.</p>
<h3>Delivery</h3>
<p>Rehearse out loud, timed, more than once; aim to finish early. Start with the problem, not with your methods. Signpost ("three things"), pause at transitions, and look at the audience. Explain every axis of every plot ("time in hours on the x-axis, survival on the y"). Expect to be interrupted at lab meetings and in some fields during talks.</p>
<h3>Questions</h3>
<p>Repeat the question, answer briefly, and say "I don't know" when you don't ("good question, we haven't tested that; what we do know is..."). Hostile questions are usually best met with calm agreement about uncertainty.</p>
<h3>Posters</h3>
<p>A poster is a conversation starter, not a paper on a wall: a clear title readable from metres away, a brief takeaway message prominently placed, large figures, minimal text, obvious reading order, and a QR code to the preprint or data. Prepare a one-minute and a five-minute version of your pitch.</p>
<h3>Public communication</h3>
<p>Lead with relevance, avoid jargon (or define it once), use analogies, be honest about uncertainty and what the result doesn't show, and don't overclaim: press releases that exaggerate are a known source of distorted science news.</p>
''' + P(('You have 12 minutes and 40 slides. What\'s wrong?', 'Far too many: roughly one slide per minute (fewer for complex ones). Cut to the single message and supporting results.'),
('An audience member asks something you can\'t answer. What do you say?', '"I don\'t know" plus what you do know and how you\'d find out. Bluffing destroys credibility.'),
('What should a poster\'s biggest text (after the title) say?', 'The main finding, in plain words, so someone walking past gets the message in five seconds.')), ['d11-15'])

add('d11-17', 'Core', r'''
<p>Intellectual property law decides who may use an invention or creative work. For scientists and engineers, patent literacy matters for commercialising research, avoiding infringement, reading the patent literature (which contains technical information found nowhere else), and negotiating with employers and collaborators.</p>
<h2>Core ideas</h2>
<h3>Types of IP</h3>
<table><tr><th>Type</th><th>Protects</th><th>Term</th></tr>
<tr><td>Patent</td><td>inventions: new, inventive (non-obvious), industrially applicable</td><td>20 years from filing</td></tr>
<tr><td>Copyright</td><td>expression (text, code, figures), not ideas</td><td>life + 70 years (typically)</td></tr>
<tr><td>Trade secret</td><td>confidential information (a process, a recipe)</td><td>as long as it stays secret</td></tr>
<tr><td>Trademark</td><td>brand identifiers</td><td>renewable</td></tr>
<tr><td>Database and design rights</td><td>varies by jurisdiction</td><td>varies</td></tr></table>
<h3>How patents work</h3>
<p>A patent is a bargain: full public disclosure in exchange for a time-limited right to exclude others from making, using or selling the invention. It is not a right to practise your own invention (others' patents may block you). The <b>claims</b> define the legal scope: the rest of the document is context. Read claim 1 first, then dependent claims.</p>
<p>Requirements: novelty (nothing identical in the prior art <em>anywhere</em>, including your own talk, poster or preprint), inventive step, sufficient disclosure (enablement), and patentable subject matter (laws of nature, natural products as such and abstract ideas are excluded; rules on software and diagnostics differ between the US and Europe).</p>
<div class="callout warn"><p><b>Publish after filing, not before.</b> Public disclosure before filing destroys novelty in Europe and most of the world (the US has a 12-month grace period for the inventor's own disclosure). Talk to your technology transfer office before presenting work you may want to patent.</p></div>
<h3>Process and cost</h3>
<p>Priority filing → 12 months to file internationally (PCT) → national phases → examination and arguments with examiners → grant. Costs typically run into tens of thousands of euros across major jurisdictions over the life of a patent, plus renewal fees.</p>
<h3>In practice</h3>
<p>Employment contracts usually assign inventions made at work to the employer (universities share royalties). Freedom-to-operate searches check whether your product infringes others' patents. Licensing (exclusive or not) transfers rights. Patent databases (Espacenet, Google Patents, Lens) are searchable technical literature. Software is usually copyrighted and licensed (open-source licences carry obligations; see the open-source lesson), and research data may be covered by database rights or contracts rather than copyright.</p>
''' + P(('You presented a poster with full details of a device in March and want to patent it in June. Problem?', 'In Europe the poster is prior art destroying novelty; in the US the inventor\'s grace period may still allow filing within 12 months. File before disclosing next time.'),
('What part of a patent defines what is legally protected?', 'The claims.'),
('Does holding a patent guarantee you can sell your product?', 'No: it only lets you exclude others. Someone else\'s broader patent may still block you, hence freedom-to-operate analysis.')), ['d11-11'])

add('d11-18', 'Core', r'''
<p>AI systems now draft text, propose hypotheses, analyse data and even write papers. They produce fluent, confident output that can be wrong in ways that are hard to spot. Evaluating AI-generated scientific claims is a new and essential research skill.</p>
<h2>Core ideas</h2>
<h3>Characteristic failure modes</h3>
<ul><li><b>Hallucinated facts and citations:</b> plausible-looking references that don't exist, or exist but don't say what's claimed. Always open and read the source.</li>
<li><b>Outdated or misremembered knowledge</b> from training data, stated with full confidence.</li>
<li><b>Sycophancy:</b> agreeing with whatever the user suggests, including wrong premises.</li>
<li><b>Fluent but shallow reasoning:</b> correct-sounding arguments with a subtly wrong step, especially in statistics and multi-step quantitative reasoning.</li>
<li><b>Overgeneralisation</b> from a single study, and loss of caveats present in the source.</li>
<li><b>Data analysis errors:</b> wrong test for the design, ignored clustering or multiple comparisons, leakage in ML pipelines, plausible-looking code that computes the wrong thing silently.</li></ul>
<h3>How to check</h3>
<ol><li><b>Verify every citation</b> against the actual paper: does it exist, and does it support the claim?</li>
<li><b>Check numbers independently</b>: recompute, estimate orders of magnitude, test units.</li>
<li><b>Ask for the reasoning and the uncertainty</b>, then test the weakest step yourself.</li>
<li><b>Prefer grounded tools</b> (retrieval with sources, code execution with visible output) over free-form recall, and still check the retrieved sources.</li>
<li><b>Red-team</b>: ask for the strongest counterargument, or pose the same question in an opposite framing to detect sycophancy.</li>
<li><b>Treat AI output as a hypothesis or a draft</b>, never as evidence. Evidence comes from data, experiments and verifiable sources.</li></ol>
<h3>Responsible use</h3>
<p>Disclose AI use as journals and funders require. AI cannot be an author (it can't take responsibility). Don't paste confidential or patient data into tools without approved privacy terms. Beware AI-generated papers and reviews polluting the literature, and AI-generated images in figures. Use AI where verification is cheap (drafting, explaining, code you test, literature triage) and be most careful where verification is expensive.</p>
<h3>The useful side</h3>
<p>Fast literature triage, explaining unfamiliar methods, writing and debugging analysis code, generating alternative hypotheses, finding errors in your own reasoning, and automating tedious data wrangling: all with a human verifying the output.</p>
''' + P(('An AI gives you five references supporting a claim. What\'s the minimum check?', 'Confirm each exists (DOI/PubMed), then read the relevant passage to see whether it actually supports the claim.'),
('Why is AI output particularly risky in statistics?', 'Errors are subtle (wrong test, ignored dependence, leakage), the output looks authoritative, and mistakes propagate into conclusions without visible symptoms.'),
('You ask an AI to critique your hypothesis and it praises it. How should you probe?', 'Ask explicitly for the strongest reasons it is wrong, or present the opposite hypothesis as your own and see whether it praises that too.')), ['d7-27', 'd11-8'])

add('d11-19', 'Core', r'''
<p>Independent projects (a thesis, a side project, a startup prototype) succeed or fail on planning and documentation as much as on ideas. These are learnable skills, and they matter even more when nobody else is setting your deadlines.</p>
<h2>Core ideas</h2>
<h3>Scoping</h3>
<p>Write a one-page project brief: the question, why it matters, what success looks like, what you'll produce, and what's explicitly out of scope. Define a <b>minimum viable result</b>: the smallest outcome that would still be worth having, and build toward it first. Identify the riskiest assumption and test it early (a "killer experiment"). Prefer projects where negative results are still informative.</p>
<h3>Planning</h3>
<p>Break the work into milestones with deliverables and rough durations; identify dependencies and the critical path; schedule the long-lead items (ethics approval, reagent orders, equipment access, collaborator time) first. Estimates are always optimistic: add buffer (planning fallacy), and plan in short iterations with regular checkpoints rather than one long march. Keep a prioritised backlog and a weekly plan; track what you actually did against what you planned to calibrate future estimates.</p>
<h3>Documentation</h3>
<ul><li><b>Lab notebook</b> (paper or electronic): dated entries, what you did, why, parameters, raw observations, what went wrong, next steps. Written as you work, not reconstructed later. It's a legal record for patents and the backbone of reproducibility.</li>
<li><b>Code and data:</b> version control from day one, a README that explains how to run everything, environment files, scripted analyses, raw data preserved read-only.</li>
<li><b>Decision log:</b> record why you chose an approach; you'll forget, and reviewers will ask.</li>
<li><b>Running draft:</b> start the paper or report early; writing reveals gaps in the work.</li></ul>
<h3>Working habits</h3>
<p>Protect blocks of deep work; keep a research journal of ideas and dead ends; present early and often to get feedback; read regularly; maintain a "what would change my mind" note for your main hypothesis. Know when to stop: sunk cost is not a reason to continue, and a documented negative result published or shared is better than an abandoned folder.</p>
<h3>Collaboration</h3>
<p>Agree roles, authorship expectations, data ownership and timelines in writing at the start. Share updates proactively. Ask for help early; most delays come from not asking.</p>
''' + P(('Your project depends on an antibody with a 10-week lead time. When do you order it?', 'In week one, before the experiments that need it: long-lead items go first on the critical path.'),
('Why start writing the manuscript before the work is finished?', 'Writing exposes missing controls, unclear logic and gaps in data while there is still time to fix them.'),
('What belongs in a notebook entry besides results?', 'Date, aim, exact procedure and parameters, reagent lots, deviations, raw observations, what failed, and the next step.')), ['d11-10', 'd11-15'])
