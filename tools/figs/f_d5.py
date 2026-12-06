import math
from dg import *

F = {}
F['d5-1'] = flow([('cardi', 'heart'), ('-o-', 'linking vowel'), ('-megaly', 'enlargement')], 'Medical words are built from parts: cardiomegaly = enlarged heart. Learn about 100 roots, prefixes and suffixes and you can decode thousands of terms.')
F['d5-2'] = layers([('Epithelial', 'covers surfaces and lines cavities: skin, gut lining'), ('Connective', 'supports and binds: bone, cartilage, blood, fat'),
                    ('Muscle', 'contracts: skeletal, cardiac, smooth'), ('Nervous', 'conducts signals: neurons and glia')],
                   'The four basic tissue types. Histology identifies them under the microscope; every organ is built from a combination of them.')
F['d5-3'] = hub('Homeostasis', [('Temperature', '≈ 37 °C'), ('Blood glucose', '4–7 mmol/L'), ('Blood pH', '7.35–7.45'), ('Blood pressure', '≈ 120/80 mmHg'), ('Oxygen saturation', '95–100%'), ('Fluid balance', 'kidneys, ADH')],
                'Key variables the body holds within narrow ranges (typical adult values). Disease often shows up first as one of them drifting out of range.')
F['d5-4'] = flow([('Cause', 'aetiology: genes, infection, toxin…'), ('Mechanism', 'pathogenesis: how injury unfolds'), ('Structural change', 'what the pathologist sees'), ('Functional change', 'what the organ can no longer do'), ('Signs and symptoms', 'what the patient and doctor notice')],
                 'The pathology chain: from the cause of a disease to the clinical picture.')
F['d5-5'] = grid(['Liver', 'Kidney', 'Heart', 'Pancreas', 'Glucose control'], ['Common markers', 'Raised means'],
                 [['ALT, AST, bilirubin', 'liver-cell damage, impaired bile flow'], ['creatinine, urea, eGFR', 'reduced filtering (eGFR falls)'], ['troponin', 'heart-muscle injury'],
                  ['lipase, amylase', 'pancreatitis'], ['HbA1c', 'average glucose over ≈ 3 months']],
                 'Clinical biochemistry: blood markers that point to a particular organ. Results are always read against reference ranges and the clinical picture.')
F['d5-6'] = tree('Blood stem cell', [('Myeloid line', ['red blood cells: carry O₂', 'platelets: clotting', 'neutrophils, monocytes: fight infection']), ('Lymphoid line', ['B cells: antibodies', 'T cells: cell-mediated immunity', 'NK cells'])],
                 'Haematopoiesis: every blood cell descends from stem cells in the bone marrow.')
F['d5-7'] = grid(['Type I', 'Type II', 'Type III', 'Type IV'], ['Mechanism', 'Speed', 'Example'],
                 [['IgE on mast cells → histamine', 'minutes', 'hay fever, anaphylaxis'], ['antibodies against cells', 'hours–days', 'transfusion reaction'],
                  ['antigen–antibody complexes deposit', 'hours–days', 'lupus kidney disease'], ['T cells, not antibodies', '48–72 h', 'contact dermatitis, TB skin test']],
                 'The four types of hypersensitivity: the immune system causing harm.')
F['d5-8'] = cycle([('Reservoir', 'where it lives'), ('Exit', 'cough, faeces, blood'), ('Transmission', 'air, contact, vector'), ('Entry', 'mouth, wound, lungs'), ('Susceptible host', 'no immunity')],
                  'The chain of infection. Breaking any link (handwashing, vaccines, masks, clean water) stops spread.', center='break any link')
_c = lambda t, k=0.9, ka=2.0: 10 * ka / (ka - k) * (math.exp(-k * t) - math.exp(-ka * t))
F['d5-9'] = plot([(lambda t: sum(_c(t - 6 * n) for n in range(5) if t >= 6 * n), 'repeated doses', 'a', 20)],
                 'Drug concentration with a dose every 6 hours. Levels rise and fall with each dose and settle into a steady pattern. The aim is to stay between the minimum effective concentration and the toxic level.',
                 (0, 30), (0, 9), 'time (h)', 'plasma concentration', hlines=[(2.0, 'minimum effective'), (7.5, 'toxic')])
F['d5-11'] = plot([(lambda d: 100 / (1 + (10 / d) ** 3) if d > 0 else 0, 'therapeutic effect', 'a', 32), (lambda d: 100 / (1 + (60 / d) ** 3) if d > 0 else 0, 'toxic effect', 'w', 120)],
                  '"The dose makes the poison." Dose–response curves for a desired effect and a toxic one. The gap between them (here a factor of 6) is the therapeutic window; a narrow window means careful dosing.',
                  (1, 200), (0, 105), 'dose (mg)', '% responding', vlines=[(10, 'ED₅₀'), (60, 'TD₅₀')])
F['d5-12'] = compare([('Autosomal dominant', ['One copy causes disease', 'Affected parent → 50% risk per child', "Huntington's disease"]), ('Autosomal recessive', ['Two copies needed', 'Two carrier parents → 25% risk', 'Cystic fibrosis']),
                      ('X-linked recessive', ['Mostly affects males', 'Carrier mothers pass it to sons', 'Haemophilia A'])], 'The main inheritance patterns of single-gene disorders.')
F['d5-13'] = grid(['T (tumour)', 'N (nodes)', 'M (metastasis)'], ['Measures', 'Scale'], [['size and local spread', 'T1 (small) to T4 (invading)'], ['spread to lymph nodes', 'N0 (none) to N3'], ['spread to distant organs', 'M0 (no) or M1 (yes)']],
                  'TNM staging combines three measurements into stages I–IV, which guide treatment and predict outcome.')
F['d5-14'] = flow([('Right atrium', 'body blood returns'), ('Right ventricle', 'pumps to lungs'), ('Lungs', 'pick up O₂, drop CO₂'), ('Left atrium', ''), ('Left ventricle', 'pumps to body at high pressure'), ('Body', 'delivers O₂')],
                  'The path of blood through the heart. Two pumps in series: the right side serves the lungs, the left side the rest of the body.', hl=(4,))
F['d5-15'] = layers([('Cerebrum', 'thinking, senses, voluntary movement, language'), ('Cerebellum', 'coordination and balance'), ('Brainstem', 'breathing, heart rate, consciousness'),
                     ('Spinal cord', 'relays signals; reflexes'), ('Peripheral nerves', 'sensory and motor fibres to the body')],
                    'The nervous system from top to bottom. Where a symptom comes from tells a neurologist where the lesion is.')
F['d5-16'] = compare([('Type 1 diabetes', ['Autoimmune destruction of β-cells', 'No insulin made', 'Usually starts young', 'Needs insulin']), ('Type 2 diabetes', ['Cells resist insulin; secretion falls later', 'Linked to weight, inactivity, genes', 'Usually adult onset', 'Lifestyle, tablets, sometimes insulin'])],
                     'Two diseases with the same result, high blood sugar, but different causes.')
F['d5-17'] = flow([('Glomerulus', 'filters ≈ 180 L/day of plasma'), ('Proximal tubule', 'reabsorbs glucose, most salt and water'), ('Loop of Henle', 'concentrates urine'), ('Distal tubule', 'fine-tunes salt and pH'), ('Collecting duct', 'ADH sets final water: ≈ 1.5 L urine')],
                  'The nephron: filter almost everything, then take back what the body needs.')
F['d5-18'] = grid(['X-ray', 'CT', 'MRI', 'Ultrasound'], ['Uses', 'Best for', 'Radiation'],
                  [['X-rays through the body', 'bones, chest', 'low'], ['X-rays from many angles → slices', 'trauma, bleeding, cancer staging', 'moderate'], ['magnetic field + radio waves', 'soft tissue, brain, joints', 'none'], ['high-frequency sound echoes', 'pregnancy, heart, abdomen', 'none']],
                  'The four main imaging methods and the trade-offs between them.')
F['d5-19'] = scale([(-1000, 'Air', '−1000 HU'), (-100, 'Fat', '≈ −100'), (0, 'Water', '0'), (40, 'Soft tissue', '≈ 40'), (400, 'Bone', '+400 to +1000'), (1000, 'Dense bone', '+1000')],
                   'The Hounsfield scale used in CT. Each tissue has a characteristic density, which is how a radiologist tells fat from fluid from bone.', left='darker on CT', right='brighter')
F['d5-20'] = flow([('Pre-analytical', 'right test, right patient, right tube'), ('Analytical', 'run the assay with controls'), ('Post-analytical', 'report, interpret, act')],
                  'Most laboratory errors happen before the sample reaches the analyser: mislabelling, wrong tube, delayed transport.', hl=(0,))
F['d5-21'] = layers([('Systematic reviews, meta-analyses', 'combine many trials'), ('Randomised controlled trials', 'randomisation removes confounding'), ('Cohort studies', 'follow groups over time'),
                     ('Case–control studies', 'compare cases with controls'), ('Case reports, expert opinion', 'useful for ideas, weakest evidence')],
                    'The hierarchy of evidence. Higher levels are less prone to bias, though a well-done study at a lower level can beat a poor one higher up.', side='stronger evidence')
F['d5-22'] = grid(['Test positive', 'Test negative'], ['Has disease', 'No disease'], [['True positive (TP)', 'False positive (FP)'], ['False negative (FN)', 'True negative (TN)']],
                  'Sensitivity = TP / (TP + FN): how many sick people the test catches. Specificity = TN / (TN + FP): how many healthy people it clears.', hl={(0, 0), (1, 1)})
F['d5-24'] = hub('Medical ethics', [('Autonomy', 'patients decide'), ('Beneficence', 'act for their good'), ('Non-maleficence', 'do no harm'), ('Justice', 'fair distribution'), ('Confidentiality', 'protect their data'), ('Informed consent', 'understand before agreeing')],
                 'The four classic principles (autonomy, beneficence, non-maleficence, justice) plus two duties that follow from them.')
F['d5-25'] = flow([('Patient data', 'EHR, labs, imaging'), ('Algorithm', 'rules or a trained model'), ('Suggestion', 'alert, risk score, differential'), ('Clinician decides', 'accepts, adjusts or overrides')],
                  'Decision support advises; the clinician stays responsible. Too many low-value alerts cause alert fatigue, and models trained on one hospital may not transfer to another.', hl=(3,))
