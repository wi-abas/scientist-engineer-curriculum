import html as _h
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

CODE = _h.escape('''import torch.nn as nn, torchvision
m = torchvision.models.resnet50(weights="IMAGENET1K_V2")
for p in m.parameters():
    p.requires_grad = False            # freeze backbone
m.fc = nn.Linear(m.fc.in_features, 3)  # new head for 3 tissue classes
# train only m.fc first; later unfreeze layer4 with a smaller learning rate''')

add('d7-19', 'Core', r'''
<p>A pathologist trained on breast tissue can learn to read lung tissue far faster than a medical student starting from nothing. They already know what cells, nuclei and abnormal growth look like; only the specifics are new. Neural networks can do the same. A network trained on millions of everyday photos has learned to detect edges, textures and shapes, and those detectors are just as useful for microscope slides. <b>Transfer learning</b> reuses what was learned on one task to help another, and it is why a few hundred labelled medical images can be enough to build a good classifier. The previous lesson covered pretraining and fine-tuning for large language models; this one looks at the general principle, especially for images, and its practical choices.</p>

<h2>Core ideas</h2>

<h3>1. Why features transfer</h3>
<p>Look inside a trained image network layer by layer. The first layer's filters detect edges and colour blobs, and they look almost the same whatever images the network was trained on. Middle layers detect textures and simple shapes. Only the last few layers become specific to the original task ("dog breed", "car model"). So the early and middle layers are a general-purpose visual toolkit. Experiments that swap layers between networks trained on different tasks confirm it: early layers transfer almost perfectly, while late layers transfer poorly. The same holds for text (early layers learn syntax and word meaning) and for biological sequences (local motifs).</p>

<h3>2. Three strategies, by how much data you have</h3>
<ol>
<li><b>Feature extraction</b> (very little data, say under a few hundred examples per class). Freeze the whole pretrained network, remove its final layer, and use its outputs as features for a new simple classifier. Only the new head is trained, so there is little to overfit.</li>
<li><b>Fine-tuning</b> (more data). Start from the pretrained weights, replace the head, and train everything with a small learning rate. A common refinement is to unfreeze gradually: train the new head first (so its random weights do not send large, damaging gradients into the backbone), then unfreeze the later layers, then perhaps all. <b>Discriminative learning rates</b> give earlier layers smaller rates than later ones, because general features need less change.</li>
<li><b>Domain-adaptive pretraining</b> (lots of unlabelled in-domain data). Continue self-supervised pretraining on unlabelled data from your own domain (thousands of pathology slides, clinical notes), then fine-tune on the labelled set.</li>
</ol>
<pre><code>''' + CODE + r'''</code></pre>

<h3>3. When transfer helps, and when it does not</h3>
<p>Transfer helps most when your labelled data are scarce and the source and target share structure. Features from everyday photos (ImageNet) transfer surprisingly well to X-rays and microscopy, but models pretrained on in-domain data, such as histopathology or radiology collections, usually do better still. When domains differ fundamentally, transfer can even hurt (<b>negative transfer</b>). With very large labelled datasets in the target domain, the advantage of pretraining shrinks, though it usually still speeds up training.</p>

<h3>4. Related ideas</h3>
<ul>
<li><b>Domain adaptation:</b> labelled data from one setting (hospital A's scanner), only unlabelled data from another (hospital B). Methods align the feature distributions so the classifier carries over.</li>
<li><b>Multi-task learning:</b> train one network on several related tasks at once, so they share a representation and each benefits from the others' data.</li>
<li><b>Few-shot and zero-shot learning:</b> large pretrained models can tackle new tasks from a handful of examples or just a description. CLIP classifies images into categories given only their names, by comparing image and text embeddings; LLMs learn from examples in the prompt.</li>
<li><b>Knowledge distillation:</b> train a small "student" model to match a large "teacher" model's output probabilities, not just the hard labels. The teacher's soft probabilities carry extra information (this "3" looks a bit like an "8"), so the student learns more per example and ends up far more accurate than if trained alone, while being cheap enough for phones or fast serving.</li>
</ul>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: what is trained</b>
<p>ResNet-50 has about 23.5 million backbone parameters and outputs 2,048 features. You replace the head with a 3-class linear layer and freeze the backbone. How many parameters train?</p>
<p>$2{,}048\times3+3=6{,}147$, about 0.03% of the network. With 300 images, a 6,000-parameter classifier is far less likely to overfit than 23 million parameters.</p></div>
<div class="ex"><b>Example 2: distillation targets</b>
<p>A teacher outputs probabilities $(0.7,0.25,0.05)$ for classes (3, 8, 1) on an image of a 3. What does the student learn from these that it could not learn from the hard label "3"?</p>
<p>That this 3 resembles an 8 far more than a 1. Across many examples, such similarity structure teaches the student how classes relate, which is why distilled students generalise better than ones trained on hard labels alone.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Fine-tuning everything at once with a large learning rate.</b> The random head's large gradients wreck the pretrained features.</li>
<li><b>Mismatched preprocessing.</b> A pretrained model expects inputs resized and normalised exactly as in its pretraining; feeding differently scaled images degrades it badly.</li>
<li><b>Assuming any pretrained model will help.</b> Check against a baseline; in-domain pretraining often beats generic.</li>
<li><b>Leaving batch normalisation statistics to drift</b> when fine-tuning with tiny batches; consider freezing them.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why do early layers transfer between tasks better than late layers?</li>
<li>How do you choose between feature extraction and fine-tuning?</li>
<li>Why train the new head before unfreezing the backbone?</li>
<li>Why do soft teacher probabilities help a distilled student?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>You have 200 labelled microscopy images. Fine-tune all layers or extract features?</p><details><summary>Show solution</summary><p>Start with frozen features plus a simple classifier (less overfitting); then try light fine-tuning of the top layers with strong augmentation, judged by cross-validation.</p></details></div>
<div class="prob"><p>Why use a smaller learning rate when fine-tuning than when training from scratch?</p><details><summary>Show solution</summary><p>The pretrained weights are already good; large updates would destroy useful features.</p></details></div>
<div class="prob"><p>What is knowledge distillation good for in deployment?</p><details><summary>Show solution</summary><p>Producing a smaller, faster model that keeps much of a large model's accuracy, for phones, edge devices or low-latency serving.</p></details></div>
<div class="prob"><p>A frozen backbone outputs 768 features; the new head is a linear layer for 5 classes. Trainable parameters?</p><details><summary>Show solution</summary><p>$768\times5+5=3{,}845$.</p></details></div>
<div class="prob"><p>You have labelled CT scans from one hospital and many unlabelled scans from a second where the model will be used. Which approach fits?</p><details><summary>Show solution</summary><p>Domain adaptation (and/or domain-adaptive self-supervised pretraining on the second hospital's unlabelled scans), validated on a small labelled sample from the second hospital.</p></details></div>
<div class="prob"><p>A model pretrained on photos performs worse after fine-tuning on spectrograms than one trained from scratch. What is this called, and why might it happen?</p><details><summary>Show solution</summary><p>Negative transfer: the source and target domains differ so much that the pretrained features mislead, or the fine-tuning settings destroyed them.</p></details></div>
</div>
''', ['d7-18', 'd7-13'])
