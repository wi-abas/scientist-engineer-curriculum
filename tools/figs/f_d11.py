import math
from dg import *

F = {}
F['d11-1'] = compare([('Falsifiable', ['"Adding fertiliser X increases tomato yield by at least 10%"', 'A specific result could prove it wrong']), ('Not falsifiable', ['"Fertiliser X helps plants in ways we can\'t measure"', 'No observation could ever contradict it'])],
                     'A scientific hypothesis must stick its neck out: it predicts something that could turn out false.')
F['d11-2'] = compare([('Treatment group', ['Gets the intervention', 'Randomly assigned']), ('Control group', ['Identical in every other way', 'Placebo or standard treatment']), ('Protections', ['Randomise to balance unknowns', 'Blind to prevent bias', 'Replicate to estimate noise'])],
                     'A controlled experiment changes one thing and holds everything else equal, so any difference can be traced to that one change.')
F['d11-3'] = flow([('Independent variable', 'what you change · e.g. light hours'), ('Dependent variable', 'what you measure · e.g. plant height'), ('Controlled variables', 'what you hold fixed · water, soil, pot size')],
                  'The three kinds of variable in an experiment. Graphs put the independent variable on the x-axis and the dependent on the y-axis.')
F['d11-4'] = compare([('Type A uncertainty', ['From repeated measurements', 'Standard error = s / √n']), ('Type B uncertainty', ['From other information', 'Instrument resolution, calibration certificate']),
                      ('Combine', ['Independent sources add in quadrature', 'u = √(u₁² + u₂² + …)'])], 'Every measurement is a value plus an uncertainty. Report both, e.g. 9.81 ± 0.03 m/s².')
_n = lambda x: math.exp(-x * x / 2) / math.sqrt(2 * math.pi)
F['d11-5'] = plot([(_n, 'no effect (H₀)', 'm', -1.2), (lambda x: _n(x - 2.8), 'real effect', 'a', 4.2)],
                  'Power is the chance of detecting an effect that really exists: the share of the "real effect" curve beyond the cut-off (here about 80%). Bigger samples narrow both curves, pulling them apart and raising power.',
                  (-4, 7), (0, 0.45), 'test statistic', 'density', area=(lambda x: _n(x - 2.8), 1.96, 7), vlines=[(1.96, 'cut-off α = 0.05')])
F['d11-6'] = compare([('Reproducible', ['Same data + same code → same result', 'Tests the analysis']), ('Replicable', ['New data, same method → consistent result', 'Tests the finding'])],
                     'Two different checks. Share data, code and protocols so others can do both.')
F['d11-7'] = flow([('Records identified', 'database searches · n = 1,240'), ('After duplicates removed', 'n = 980'), ('Screened by title and abstract', 'n = 980 · 870 excluded'), ('Full texts assessed', 'n = 110 · 78 excluded with reasons'), ('Studies included', 'n = 32')],
                  'A PRISMA flow diagram (illustrative numbers). Systematic reviews report every filtering step so readers can judge what was left out.', hl=(4,))
F['d11-8'] = flow([('Title + abstract', 'is it relevant?'), ('Figures + captions', 'what did they actually find?'), ('Methods', 'can I trust it?'), ('Results + discussion', 'do conclusions follow?'), ('Introduction', 'context, if needed')],
                  'A practical order for reading a paper. Most papers are judged in the first two passes; read methods carefully only for the ones that matter.')
F['d11-9'] = tree('Research designs', [('Experimental', ['researcher assigns the treatment', 'RCTs, lab experiments', 'can show cause']), ('Observational', ['researcher only watches', 'cohort, case–control, cross-sectional', 'confounding is the risk']),
                                       ('Computational', ['simulation, modelling', 'only as good as its assumptions'])], 'The main research designs and what each can claim.')
F['d11-10'] = flow([('Raw data', 'read-only, never edited'), ('Cleaning script', 'every change in code'), ('Clean data', 'versioned'), ('Analysis', ''), ('Results', 'traceable back to raw')],
                   'Data provenance: you can trace every number in a figure back through code to the original data.')
F['d11-11'] = hub('Responsible conduct', ['Honest data: no fabrication or falsification', 'Credit others: no plagiarism', 'Informed consent', 'Animal welfare', 'Declare conflicts of interest', 'Share data and methods'],
                  'The core of research integrity.')
F['d11-12'] = flow([('Submit', ''), ('Editor screens', 'scope, quality'), ('Peer review', '2–3 experts'), ('Decision', 'accept, revise or reject'), ('Revise and resubmit', 'often several rounds'), ('Publish', '')],
                   'The peer-review pipeline. Preprints let authors share work before this process finishes.')
F['d11-13'] = grid(['Likely', 'Possible', 'Unlikely'], ['Minor harm', 'Moderate harm', 'Severe harm'], [['medium', 'high', 'high'], ['low', 'medium', 'high'], ['low', 'low', 'medium']],
                   'A risk matrix: risk = likelihood × severity. High-risk tasks need controls (substitution, engineering controls, procedures, protective equipment) before work starts.', hl={(0, 1), (0, 2), (1, 2)}, corner='likelihood ↓')
F['d11-14'] = compare([('Compare amounts', ['Bar chart', 'Start the axis at zero']), ('Show a trend', ['Line chart', 'Time on the x-axis']), ('Show a relationship', ['Scatter plot', 'Add a fit if meaningful']), ('Show a distribution', ['Histogram, box or violin plot', 'Show the raw points if few'])],
                      'Pick the chart from the question, not the other way round.')
F['d11-15'] = flow([('Abstract', 'the whole paper in 200 words'), ('Introduction', 'gap → question'), ('Methods', 'enough to repeat it'), ('Results', 'what you found, no interpretation'), ('Discussion', 'what it means, limits, next steps')],
                   'IMRaD: the standard structure of a scientific paper. Readers know where to look for each kind of information.')
F['d11-16'] = flow([('Hook', 'why should they care?'), ('Question', 'one clear sentence'), ('Approach', 'just enough method'), ('Key results', 'one idea per slide'), ('Take-home message', 'what to remember')],
                   'A research talk tells one story. Cut anything that does not serve the take-home message.')
F['d11-17'] = compare([('Patent', ['Inventions', '≈ 20 years, must disclose how it works']), ('Copyright', ['Creative works, including code', 'Automatic, life + 70 years']), ('Trade secret', ['Confidential know-how', 'Lasts while kept secret']), ('Trademark', ['Brand names, logos', 'Renewable indefinitely'])],
                      'The four main kinds of intellectual property. Publishing before filing can destroy patent rights in most countries.')
F['d11-18'] = flow([('Claim', 'what exactly is asserted?'), ('Sources', 'does the cited paper exist and say this?'), ('Plausibility', 'consistent with established knowledge?'), ('Numbers', 'recompute key figures'), ('Independent check', 'primary literature, an expert')],
                   'A checklist for AI-generated scientific claims. Fabricated citations and confident errors are common, so verify before you rely on anything.')
F['d11-19'] = flow([('Question', 'specific and answerable'), ('Plan', 'milestones, resources, risks'), ('Build / experiment', 'in small iterations'), ('Document as you go', 'lab notebook, README, Git'), ('Share', 'write-up, code, data')],
                   'An independent project from idea to finished result. Documenting as you go is far cheaper than reconstructing it at the end.')
