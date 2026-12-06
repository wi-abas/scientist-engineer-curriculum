import math, random
from dg import *

F = {}
random.seed(7)
_pts = [(x, 0.8 * x + 1 + random.gauss(0, 0.9)) for x in [random.uniform(0, 10) for _ in range(22)]]
F['d7-1'] = [plot([(lambda x: 0.8 * x + 1, 'best-fit line ŷ = 0.8x + 1', 'a', 8)], 'Linear regression picks the line that minimises the sum of squared vertical distances (residuals) from the points to the line.',
                  (0, 10), (-1, 11), 'x', 'y', pts=[(x, y, 'm') for x, y in _pts]),
             plot([(lambda z: 1 / (1 + math.exp(-z)), 'σ(z) = 1 / (1 + e⁻ᶻ)', 'a', 3.5)], 'Logistic regression squashes the linear score z into a probability between 0 and 1 with the sigmoid. Predict class 1 when the probability passes 0.5, i.e. when z > 0.',
                  (-8, 8), (0, 1), 'linear score z = w·x + b', 'P(class 1)', hlines=[(0.5, 'decision threshold')])]
F['d7-2'] = compare([('Supervised', 'labelled data', ['Learn input → output', 'Classification, regression', 'Spam filter, price prediction']), ('Unsupervised', 'no labels', ['Find structure', 'Clustering, dimensionality reduction', 'Customer segments, PCA']),
                     ('Self-supervised', 'labels from the data itself', ['Predict hidden parts', 'Next word, masked patches', 'How large language models pretrain'])], 'The main learning paradigms differ in where the training signal comes from.')
F['d7-3'] = compare([('Classification', ['Output: a category', 'Spam or not; which digit', 'Loss: cross-entropy', 'Metrics: accuracy, precision, recall, F1']), ('Regression', ['Output: a number', 'House price; temperature', 'Loss: mean squared error', 'Metrics: MAE, RMSE, R²'])],
                    'Same supervised machinery, different kind of output.')
F['d7-5'] = [tree('Income > 50k?', [('yes → Owns home?', ['yes → APPROVE', 'no → check debt ratio']), ('no → Employed > 2 yr?', ['yes → REVIEW', 'no → DECLINE'])],
                  'A decision tree asks one yes/no question at a time, choosing at each split the question that best separates the classes.'),
             compare([('Bagging (random forest)', ['Train many deep trees on random resamples', 'Each split sees a random subset of features', 'Average the votes → lower variance']),
                      ('Boosting (XGBoost, LightGBM)', ['Train shallow trees one after another', 'Each new tree fixes the previous errors', 'Sum them → lower bias'])], 'Two ways to combine many weak trees into one strong model.')]
F['d7-6'] = plot([(lambda x: x, 'decision boundary', 'a', 9.3), (lambda x: x + 1.5, 'margin', 'i', 5.2), (lambda x: x - 1.5, 'margin', 'i', 9.3)],
                 'A support vector machine picks the boundary with the widest margin between classes. Only the points touching the margin (support vectors, ringed) decide where it goes.',
                 (0, 10), (0, 10), 'feature 1', 'feature 2',
                 pts=[(2, 6, 'w'), (3, 8, 'w'), (1.5, 4, 'w'), (4, 7, 'w'), (5, 8.5, 'w'), (3.5, 5, 'w'), (6, 9, 'w'), (5, 3.5, 'a'), (7, 5.5, 'a'), (6, 3, 'a'), (8, 5, 'a'), (7.5, 3, 'a'), (9, 6, 'a')],
                 rings=[(3.5, 5), (5, 3.5), (7, 5.5)])
F['d7-7'] = grid(['fold 1', 'fold 2', 'fold 3', 'fold 4', 'fold 5'], ['round 1', 'round 2', 'round 3', 'round 4', 'round 5'],
                 [['TEST' if i == j else 'train' for j in range(5)] for i in range(5)],
                 '5-fold cross-validation. Each fold is the test set exactly once; averaging the five scores gives a more reliable estimate than a single train/test split.', hl={(i, i) for i in range(5)})
F['d7-8'] = flow([('Clean', 'fix types, missing values, duplicates'), ('Encode', 'categories → one-hot or embeddings'), ('Scale', 'standardise numeric features'), ('Create features', 'ratios, dates → weekday, domain knowledge'), ('Select', 'drop leaky or useless ones')],
                 'A typical preprocessing pipeline. Fit every step on the training data only, then apply it to the test data, to avoid leakage.')
F['d7-9'] = raw(''.join(
    [f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="gr"/>' for (x1, ys1), (x2, ys2) in [((90, [60, 130, 200]), (270, [40, 100, 160, 220])), ((270, [40, 100, 160, 220]), (450, [70, 130, 190])), ((450, [70, 130, 190]), (580, [130]))]
     for y1 in ys1 for y2 in ys2] +
    [f'<circle cx="{x}" cy="{y}" r="16" class="{c}"/>' for x, ys, c in [(90, [60, 130, 200], 'b'), (270, [40, 100, 160, 220], 'a'), (450, [70, 130, 190], 'a'), (580, [130], 'b')] for y in ys] +
    ['<text x="90" y="260" class="t h" text-anchor="middle">input</text><text x="360" y="260" class="t h" text-anchor="middle">hidden layers</text><text x="580" y="260" class="t h" text-anchor="middle">output</text>',
     '<text x="360" y="282" class="m" text-anchor="middle">each neuron: output = activation(Σ weights × inputs + bias)</text>']),
    640, 290, 'A small fully connected neural network. Training adjusts every weight (line) by backpropagation so the output gets closer to the target.')
F['d7-13'] = flow([('Image', '224×224×3'), ('Convolution + ReLU', 'learned filters find edges'), ('Pooling', 'shrink, keep strongest'), ('More conv layers', 'edges → textures → parts → objects'), ('Fully connected', 'class scores')],
                  'A convolutional network. Early layers detect simple patterns; deeper layers combine them into whole objects.')
F['d7-14'] = flow([('x₁ → h₁', 'read word 1'), ('x₂, h₁ → h₂', 'mix in word 2'), ('x₃, h₂ → h₃', 'mix in word 3'), ('… → hₜ', 'summary of the sequence')],
                  'A recurrent network reuses the same weights at every step and carries a hidden state forward. Long sequences make gradients vanish, which LSTMs and GRUs ease and transformers avoid.')
F['d7-15'] = grid(['The', 'cat', 'sat', 'down'], ['The', 'cat', 'sat', 'down'], [['0.70', '0.20', '0.05', '0.05'], ['0.15', '0.60', '0.20', '0.05'], ['0.05', '0.55', '0.30', '0.10'], ['0.05', '0.10', '0.50', '0.35']],
                  'Attention weights: each row shows how much one word (query) draws on every word (keys). "sat" attends most to "cat", its subject. Weights in a row sum to 1 (softmax of q·k / √d).',
                  hl={(0, 0), (1, 1), (2, 1), (3, 2)}, corner='query ↓')
F['d7-17'] = flow([('"unbelievable"', 'text'), ('Tokens', '"un" "believ" "able"'), ('Token IDs', '[403, 12177, 481]'), ('Embeddings', 'each ID → a vector of ≈ 1000s of numbers')],
                  'Tokenisation and embedding: how text becomes numbers a model can process. Similar meanings end up as nearby vectors.')
F['d7-18'] = flow([('Pretraining', 'huge unlabelled corpus · predict the next token'), ('Supervised fine-tuning', 'curated examples of good answers'), ('Preference tuning', 'RLHF or similar · learn which answers people prefer'), ('Deployed model', '')],
                  'How a modern language model is trained: broad knowledge first, then behaviour.', hl=(0,))
F['d7-19'] = compare([('Feature extraction', ['Freeze the pretrained model', 'Train only a new head', 'Little data, fast']), ('Fine-tuning', ['Unfreeze some or all layers', 'Small learning rate', 'More data, better fit']), ('Parameter-efficient (LoRA)', ['Add small trainable matrices', 'Base weights stay frozen', 'Cheap to store many variants'])],
                     'Ways to reuse a pretrained model for a new task.')
F['d7-20'] = flow([('Question', ''), ('Embed + search', 'find the most similar chunks in a vector index'), ('Augment prompt', 'question + retrieved passages'), ('Generate', 'model answers, citing sources')],
                  'Retrieval-augmented generation. The model answers from fetched documents rather than memory alone, which keeps answers current and checkable.', hl=(1,))
F['d7-21'] = flow([('Image', ''), ('Vision encoder', 'image → patch embeddings'), ('Projection', 'map into the language model\'s token space'), ('Language model', 'reads image tokens + text tokens together'), ('Text answer', '')],
                  'A typical vision–language model: images are turned into "tokens" the language model can attend to like words.')
F['d7-22'] = flow([('Clean image x₀', ''), ('Add noise step by step', 'x₁ … x_T, until pure noise'), ('Train a network', 'predict the noise that was added'), ('Generate', 'start from noise, remove predicted noise step by step')],
                  'Diffusion models learn to reverse a gradual noising process. Text prompts guide each denoising step.', hl=(3,))
F['d7-23'] = cycle([('Agent', 'chooses action aₜ'), ('Environment', 'changes state'), ('Reward rₜ₊₁', 'and new state sₜ₊₁')],
                   'The reinforcement-learning loop. The agent learns a policy that maximises total future reward, balancing exploring new actions with exploiting known good ones.', center='maximise Σ γᵗ rₜ')
F['d7-24'] = cycle([('Think', 'plan the next step'), ('Act', 'call a tool: search, code, API'), ('Observe', 'read the tool result'), ('Decide', 'done, or loop again')],
                   'The agent loop. A language model alternates reasoning with tool calls until the task is finished. Guardrails limit which actions it may take.', center='goal')
F['d7-25'] = compare([('Benchmarks', ['Fixed test sets, comparable scores', 'Risk: contamination, saturation']), ('Human evaluation', ['Judges real outputs', 'Slow, costly, subjective']), ('Task-specific evals', ['Your data, your success criteria', 'Most predictive of real use'])],
                     'Ways to evaluate a model. A high benchmark score is a starting point, not proof it works for your problem.')
F['d7-26'] = compare([('Global', ['How the model behaves overall', 'Feature importance, partial dependence']), ('Local', ['Why this one prediction', 'SHAP values, LIME, saliency maps']), ('Mechanistic', ['What the internal circuits compute', 'Probing, activation patching'])],
                     'Three levels of interpretability, from "which inputs matter" to "what the weights actually do".')
F['d7-27'] = flow([('Clean input', 'classified "panda", 58%'), ('+ tiny crafted noise', 'invisible to humans'), ('Adversarial input', 'classified "gibbon", 99%')],
                  'An adversarial example: a small, deliberate perturbation flips a model\'s prediction. Red-teaming and adversarial training probe and harden models against such failures.', hl=(2,))
F['d7-28'] = bars([('FP32', 32), ('FP16 / BF16', 16), ('INT8', 8), ('INT4', 4)],
                  'Bits per weight. Quantising a 7-billion-parameter model from 16 to 4 bits cuts its memory from about 14 GB to about 3.5 GB, usually with a small accuracy loss.', unit=' bits')
F['d7-29'] = flow([('Request', ''), ('Batching', 'group requests to fill the GPU'), ('Model server', 'KV cache, quantised weights'), ('Stream tokens', 'first token fast'), ('Monitor', 'latency, cost, errors, drift')],
                  'Serving a model in production is about latency, throughput and cost, not only accuracy.')
F['d7-30'] = compare([('Data parallel', ['Copy the model to every GPU', 'Each gets different data', 'Average the gradients']), ('Tensor parallel', ['Split each layer\'s matrices across GPUs', 'Needs fast links (NVLink)']), ('Pipeline parallel', ['Different layers on different GPUs', 'Micro-batches keep all busy'])],
                     'Three ways to spread training across many GPUs; large models combine all three.')
