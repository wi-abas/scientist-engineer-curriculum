L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d7-21', 'Advanced', r'''
<p>A language model reads sequences of tokens, vectors standing for pieces of words. A photograph is a grid of perhaps a million coloured dots. How can one model look at a chart and explain the trend, or read a handwritten label on a sample tube? The trick is to make the image speak the same language as the text: cut it into pieces, turn each piece into a vector, and arrange things so that vectors for an image and vectors for words describing it end up related. <b>Multimodal models</b> handle more than one kind of data this way, and <b>vision-language models (VLMs)</b>, which combine images and text, are the most common. This lesson builds the two key steps, turning images into tokens and aligning them with language, and explains the characteristic ways these models fail.</p>

<h2>Core ideas</h2>
<p>Every modern multimodal system rests on one idea: convert each kind of input into a sequence of vectors in a shared space, so that one transformer can process them all with the same attention mechanism.</p>

<h3>1. Images as sequences of patches</h3>
<p>Why not feed pixels as tokens? A $224\times224$ image has 50,176 pixels, and attention compares every token with every other, so its cost grows with the square of the sequence length. A <b>vision transformer (ViT)</b> instead cuts the image into square <b>patches</b>, typically $16\times16$ pixels. That gives $14\times14=196$ patches, 256 times fewer tokens than pixels and $256^2=65{,}536$ times less attention work. Each patch ($16\times16\times3=768$ numbers) is flattened and multiplied by a learned matrix to make a patch embedding. A <b>position embedding</b> is added so the model knows where each patch came from (attention by itself ignores order), and the sequence goes through an ordinary transformer. A single patch on its own means little, but after a few layers of attention each patch vector carries information about its surroundings: this patch is part of an ear, which is part of a cat.</p>

<h3>2. Aligning images and text: contrastive learning (CLIP)</h3>
<p>Patch vectors from an image encoder and token vectors from a text encoder start out in unrelated spaces. <b>Contrastive</b> training pulls them together using the enormous supply of images with captions on the web. Take a batch of $N$ image-caption pairs. Encode every image to one vector and every caption to one vector, normalise them to length 1, and compute the $N\times N$ table of cosine similarities. The correct pairs lie on the diagonal. Training treats each row as an $N$-way classification problem ("which of these $N$ captions belongs to my image?") and each column likewise, using cross-entropy:</p>
$$\mathcal L_i=-\log\frac{e^{s_{ii}/\tau}}{\sum_{j=1}^Ne^{s_{ij}/\tau}}.$$
<p>The <b>temperature</b> $\tau$ (often learned, around 0.01) stretches similarities from the range $[-1,1]$ to roughly $[-100,100]$ so the softmax can become confident. Why does this produce meaning? The only way to pick the right caption among thousands of others in the batch is to encode what is actually in the image (a dog, on a beach, at sunset), and to put "dog" captions near dog images. Larger batches make the task harder and the learned features richer; a random guess would have loss $\ln N$, about 10.4 for $N=32{,}768$.</p>

<h3>3. Zero-shot classification</h3>
<p>The shared space gives a classifier with no extra training. To sort images into {dog, cat, car}, embed the texts "a photo of a dog", "a photo of a cat", "a photo of a car", embed the image, and pick the label whose text vector is most similar. The same space supports searching images by text and vice versa, and provides image features for other systems. Its weakness is that one vector per image summarises the overall gist; fine details such as counts, small text and exact spatial arrangements are poorly captured.</p>

<h3>4. Generative VLMs: plugging vision into a language model</h3>
<p>To get answers in sentences, connect a vision encoder to a language model. The encoder's patch vectors (say of length 1024) are passed through a small <b>projector</b>, from a single linear layer to a small network, that maps them into the language model's token-embedding space (say length 4096). The language model then sees a sequence like [image tokens][question tokens] and attends to the image tokens exactly as it attends to words. Training typically happens in stages: first only the projector learns on image-caption pairs, so images land where the language model can use them, then more of the model is trained on instruction-style conversations about images. Some models are instead trained on mixed image and text data from the start, treating both as tokens throughout. Either way, the language model brings its reasoning and knowledge; the image tokens supply the evidence.</p>

<h3>5. Resolution and the token budget</h3>
<p>Detail costs tokens. Reading a dense document or a chart's axis labels needs high resolution: an $896\times896$ image with $14\times14$ patches gives $64\times64=4096$ tokens, as many as several pages of text. Systems therefore tile large images into crops, merge neighbouring patches to cut the count, or let the model zoom in on regions. When an image is shrunk to fit a fixed budget, small details may simply not survive: text that is 10 pixels tall in a 3000-pixel-wide scan becomes about 1.5 pixels tall when the scan is resized to 448 pixels wide.</p>

<h3>6. Other modalities, same recipe</h3>
<p>Audio becomes tokens via short time windows of a spectrogram; video becomes patches over space and time; molecular structures, cell images, genomic tracks and sensor streams can all be encoded as sequences of vectors and aligned with text or each other. Generation in the other direction, from text to images or audio, uses diffusion models or language models that output discrete image tokens.</p>

<h3>7. How VLMs fail, and why</h3>
<p>The failures follow from the design. <b>Counting</b> and <b>precise spatial relations</b> are weak because patch features and training captions rarely require them. <b>Small text</b> fails when resolution is cut. <b>Hallucinated objects</b> appear because the language model's expectations ("kitchens contain sinks") can override weak visual evidence. <b>Text in the image</b> is read as content, so a sign saying "this is a cat" or a hidden instruction can sway the answer. For scientific or medical images, a general model has not been validated on the task; it may describe findings fluently and wrongly, so it needs evaluation on representative data with expert review before any real use.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: token counts</b>
<p>How many patch tokens does a $384\times384$ image with $16\times16$ patches give? What if neighbouring $2\times2$ groups of patches are merged?</p>
<p>$384/16=24$, so $24\times24=576$ tokens. Merging $2\times2$ groups gives $12\times12=144$ tokens, four times fewer, at the cost of fine detail.</p></div>

<div class="ex"><b>Example 2: zero-shot probabilities</b>
<p>An image's cosine similarities to the three label prompts are dog 0.31, cat 0.24, car 0.12, with $\tau=0.01$. What probabilities does the softmax assign?</p>
<p>Scaled scores 31, 24, 12. Relative to dog: $e^{-7}\approx0.0009$ and $e^{-19}\approx6\times10^{-9}$. So $P(\text{dog})\approx1/1.0009\approx0.999$. A modest gap in cosine similarity becomes a confident decision after dividing by a small temperature, which is why the raw probabilities should not be read as calibrated confidence.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Assuming the model sees the full-resolution image.</b> Images are often resized; small details may be gone before the model looks.</li>
<li><b>Trusting counts and positions.</b> These are known weak points; verify them.</li>
<li><b>Reading softmax outputs as calibrated probabilities</b> in zero-shot classification.</li>
<li><b>Following instructions embedded in images</b> or treating text in an image as trustworthy.</li>
<li><b>Using a general VLM for clinical or safety-critical reading</b> without task-specific validation.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a ViT use patches instead of individual pixels as tokens?</li>
<li>In CLIP training, what plays the role of the "correct class" for each image, and why does this force the encoder to learn content?</li>
<li>What does the projector in a generative VLM do?</li>
<li>Why do VLMs hallucinate objects that are not present?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A $224\times224$ image with $16\times16$ patches gives how many patch tokens?</p><details><summary>Show solution</summary><p>$14\times14=196$.</p></details></div>
<div class="prob"><p>How many numbers are in one $14\times14$ RGB patch before embedding?</p><details><summary>Show solution</summary><p>$14\times14\times3=588$.</p></details></div>
<div class="prob"><p>How does CLIP classify an image into labels it was never trained on?</p><details><summary>Show solution</summary><p>It embeds a text prompt for each candidate label and picks the label whose text embedding is most similar to the image embedding.</p></details></div>
<div class="prob"><p>A CLIP batch has 1,024 pairs. What loss would random guessing give per image?</p><details><summary>Show solution</summary><p>$\ln1024\approx6.93$.</p></details></div>
<div class="prob"><p>A projector is a single linear layer from 1024-dimensional patch vectors to a 4096-dimensional language model. How many weights does it have (ignoring biases)?</p><details><summary>Show solution</summary><p>$1024\times4096=4{,}194{,}304$, about 4.2 million: tiny next to either model, which is why training it first is cheap.</p></details></div>
<div class="prob"><p>A form is scanned at $2400\times3200$ pixels with 12-pixel-tall text, and the system resizes it to $600\times800$. How tall is the text now, and what would you do?</p><details><summary>Show solution</summary><p>The scale factor is 4, so the text is 3 pixels tall, likely unreadable. Use tiling into high-resolution crops or a model setting that keeps more resolution.</p></details></div>
<div class="prob"><p>Why is it risky to use a general VLM to read medical scans clinically?</p><details><summary>Show solution</summary><p>It has not been validated for the task, may hallucinate findings confidently, and may perform unevenly across populations and equipment. Clinical use needs evaluation on representative data, expert oversight and regulatory approval.</p></details></div>
</div>
''', ['d7-16', 'd7-13'])
