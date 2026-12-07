import html as _h
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

CODE = _h.escape('''import torch.nn as nn
model = nn.Sequential(
    nn.Conv2d(1, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),   # 28x28 -> 14x14
    nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),  # -> 7x7
    nn.Flatten(), nn.Linear(64 * 7 * 7, 128), nn.ReLU(), nn.Linear(128, 10))''')

add('d7-13', 'Core', r'''
<p>A modest photo is 1000 × 1000 pixels with 3 colours: 3 million numbers. Feed it to an ordinary fully connected layer with just 1,000 hidden units and that one layer has 3 billion weights. Worse, it would have to learn separately that a cat in the top-left corner and a cat in the bottom-right are both cats. But we know two things about images that a general network does not: a pixel is mostly related to its neighbours, and a pattern means the same thing wherever it appears. Build those two facts into the network and you get the <b>convolutional neural network</b> (CNN): thousands of times fewer weights, and it learns from far less data. CNNs launched the deep learning boom in 2012 and are still everywhere in medical imaging, microscopy, and even DNA analysis.</p>

<h2>Core ideas</h2>

<h3>1. Convolution: one small detector, slid everywhere</h3>
<p>Take a small grid of weights, a <b>filter</b> (or kernel), typically 3 × 3. Place it over a 3 × 3 patch of the image, multiply each weight by the pixel under it, and add up: one number, measuring how much that patch looks like the filter's pattern. Slide the filter one pixel along and repeat, over every position. The result is a new image, a <b>feature map</b>, that is bright wherever the pattern occurs. The formula below writes this out.</p>
$$(I*K)(i,j)=\sum_{m}\sum_{n}I(i+m,\,j+n)\,K(m,n).$$
<p>(Strictly, this is cross-correlation; true convolution flips the filter first. Since the filter is learned anyway, deep learning ignores the difference.)</p>
<p>Example: the filter with rows $(-1,0,1)$ repeated three times responds to brightness rising from left to right: zero on flat regions, large on a vertical edge. Nobody designs such filters in a CNN; they are learned by backpropagation like any other weights. But the first layer of a trained image network ends up with filters very like these: edge and colour-blob detectors at various angles.</p>

<h3>2. The two built-in assumptions</h3>
<ul>
<li><b>Locality:</b> each output depends only on a small neighbourhood (its <b>receptive field</b>), because nearby pixels are what matter for local patterns.</li>
<li><b>Weight sharing:</b> the same filter is used at every position, because an edge is an edge anywhere.</li>
</ul>
<p>Together they slash parameters. A 3 × 3 filter reading 64 input channels has $64\times9=576$ weights plus a bias, whatever the image size. And they give <b>translation equivariance</b>: shift the input and the feature map shifts the same way. These assumptions are an <b>inductive bias</b>: when they match the data, the network needs far fewer examples to learn.</p>

<h3>3. Channels, stride, padding and pooling</h3>
<p>A colour image has 3 input <b>channels</b>. A convolutional layer applies many filters (say 64), each spanning all input channels, producing 64 output channels, each a map of one learned feature. A layer with $C_{\text{in}}$ input channels and $C_{\text{out}}$ filters of size $k\times k$ has $C_{\text{out}}(C_{\text{in}}k^2+1)$ parameters.</p>
<p>The output size follows from counting positions. An $n$-pixel-wide input, padded with $p$ zeros on each side, has width $n+2p$; a filter of width $k$ fits at $n+2p-k+1$ positions; moving in steps (<b>stride</b>) of $s$ visits</p>
$$\text{out}=\left\lfloor\frac{n+2p-k}{s}\right\rfloor+1$$
<p>of them. With $k=3$, $p=1$, $s=1$, the size is preserved ("same" padding). <b>Pooling</b> shrinks feature maps: max pooling over 2 × 2 blocks keeps the strongest response in each, halving width and height. It makes the output a little insensitive to exact positions and cheapens the following layers.</p>

<h3>4. Depth builds a hierarchy</h3>
<p>Stack convolutions and each layer sees a larger area of the original image. Two 3 × 3 layers give a 5 × 5 receptive field; three give 7 × 7, with fewer weights than one 7 × 7 filter ($3\times9=27$ versus 49 per channel pair) and more nonlinearities. Pooling doubles the reach of every later layer. So early layers detect edges and textures, middle layers combine them into parts (an eye, a wheel, a cell nucleus), and late layers into whole objects. A classification network ends by averaging each channel over the whole image (<b>global pooling</b>) and feeding the result to a linear layer with softmax.</p>
<pre><code>''' + CODE + r'''</code></pre>

<h3>5. Residual connections: making depth trainable</h3>
<p>In principle deeper is better, yet before 2015 networks beyond about 20 layers trained <em>worse</em>, even on training data. The problem was optimisation, not overfitting: gradients faded through long chains of layers, and even learning to leave a signal unchanged was hard. <b>ResNet</b> changed each block to compute</p>
$$\mathbf y=\mathbf x+F(\mathbf x).$$
<p>The block learns only a correction $F$ to its input. If a layer is not needed, setting $F\approx0$ is easy. And in the backward pass, the derivative of $\mathbf y$ with respect to $\mathbf x$ is $I+\frac{\partial F}{\partial\mathbf x}$: the identity gives gradients a direct path to early layers. ResNets with 50 to 150 layers trained easily, and residual connections are now in almost every deep architecture, transformers included.</p>

<h3>6. Landmarks and U-Net</h3>
<ul>
<li><b>LeNet</b> (1998) read handwritten digits on cheques. <b>AlexNet</b> (2012) won the ImageNet challenge by a huge margin using GPUs, ReLU and dropout, starting the deep learning era. <b>VGG</b> showed deep stacks of 3 × 3 filters work.</li>
<li><b>ResNet</b> (2015): residual connections, very deep networks.</li>
<li><b>U-Net</b> (2015): for <b>segmentation</b>, labelling every pixel (this pixel is tumour, that one is not). An encoder downsamples to capture context ("what is here"); a decoder upsamples back to full resolution. Downsampling loses fine detail, so <b>skip connections</b> pass high-resolution feature maps from each encoder level straight to the matching decoder level, letting boundaries be placed precisely. U-Net remains the standard for cell, organ and tumour segmentation.</li>
<li><b>EfficientNet</b> and <b>ConvNeXt</b> refined the design. <b>Vision transformers</b> now match or beat CNNs when data are plentiful, and hybrids are common; CNNs remain strong when data are limited, thanks to their built-in assumptions.</li>
</ul>

<h3>7. Beyond photographs</h3>
<p>Any data with a grid and local structure suits convolutions. <b>1D</b> convolutions slide along sequences: DNA (a filter over one-hot-encoded bases acts as a learned motif detector, as in DeepBind and Basenji), ECGs, audio, sensor signals. <b>3D</b> convolutions handle CT and MRI volumes and video. <b>Graph convolutions</b> generalise "neighbourhood" to molecules and networks, where each node combines information from the nodes it is bonded or linked to.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: convolving by hand</b>
<p>Input row patch (3 × 3) with columns 0, 0, 9 in every row (a vertical edge), filter with rows $(-1,0,1)$. Output at this position? And on a flat patch of all 5s?</p>
<p>Each row contributes $-1(0)+0(0)+1(9)=9$; three rows give 27. Flat patch: each row $-5+0+5=0$. The filter fires on the edge and ignores uniform areas.</p></div>
<div class="ex"><b>Example 2: sizes and parameters</b>
<p>Input 28 × 28 × 1. Layer 1: 32 filters 3 × 3, padding 1, then 2 × 2 max pool. Layer 2: 64 filters 3 × 3, padding 1, then pool. Sizes and conv parameters?</p>
<p>Layer 1 keeps 28 × 28 (same padding), pool to 14 × 14 × 32; parameters $32(1\cdot9+1)=320$. Layer 2: 14 × 14 × 64, pool to 7 × 7 × 64; parameters $64(32\cdot9+1)=18{,}496$. Flattened: $7\cdot7\cdot64=3{,}136$ features for the classifier.</p></div>
<div class="ex"><b>Example 3: fully connected versus convolutional</b>
<p>Map a 100 × 100 single-channel image to 100 × 100 outputs.</p>
<p>Fully connected: $10^4\times10^4=10^8$ weights. One 3 × 3 convolution: 9 weights and a bias. The convolution is 10 million times smaller because it assumes locality and sharing.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Expecting rotation or scale invariance for free.</b> Convolutions are translation-equivariant only; rotations and scale changes must be learned from data or augmentation.</li>
<li><b>Ignoring the receptive field.</b> If the deepest layer sees only a 30-pixel window, the network cannot use context larger than that.</li>
<li><b>Training from scratch on a few hundred images.</b> Start from a pretrained network and fine-tune.</li>
<li><b>Feeding a medical image network images of a different size or intensity scale</b> than it was trained on, without matching the preprocessing.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What two assumptions does a convolution build in, and why do they cut parameters?</li>
<li>Derive the output-size formula.</li>
<li>Why do stacked 3 × 3 layers see larger regions, and why is that better than one large filter?</li>
<li>How does a residual connection help gradients reach early layers?</li>
<li>Why does U-Net need skip connections?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Parameters in a conv layer with 64 input channels and 128 filters of 3 × 3 (with bias)?</p><details><summary>Show solution</summary><p>$128\times(64\times9+1)=73{,}856$.</p></details></div>
<div class="prob"><p>Output size: 224 × 224 input, 7 × 7 kernel, stride 2, padding 3?</p><details><summary>Show solution</summary><p>$\lfloor(224+6-7)/2\rfloor+1=112$.</p></details></div>
<div class="prob"><p>Why is U-Net's skip connection important for segmentation?</p><details><summary>Show solution</summary><p>Downsampling loses fine spatial detail; skips pass high-resolution features to the decoder so boundaries can be placed precisely.</p></details></div>
<div class="prob"><p>A 32 × 32 input goes through a 5 × 5 conv with no padding and stride 1. Output size?</p><details><summary>Show solution</summary><p>$32-5+1=28$.</p></details></div>
<div class="prob"><p>What is the receptive field after four 3 × 3 convolutions (stride 1, no pooling)?</p><details><summary>Show solution</summary><p>Each adds 2: $3,5,7,9$, so 9 × 9.</p></details></div>
<div class="prob"><p>Apply 2 × 2 max pooling to the 4 × 4 map with rows (1,3,2,0), (4,2,1,1), (0,1,5,6), (2,2,7,1).</p><details><summary>Show solution</summary><p>Blocks give 4, 2, 2, 7: output rows (4,2) and (2,7).</p></details></div>
<div class="prob"><p>A 1D convolution with a filter of width 8 scans one-hot DNA (4 channels). How many weights per filter, and what does it learn?</p><details><summary>Show solution</summary><p>$4\times8=32$ weights plus a bias. It acts as a position weight matrix for an 8-base motif, such as a transcription-factor binding site.</p></details></div>
<div class="prob"><p>Why does $\mathbf y=\mathbf x+F(\mathbf x)$ make it easy for a block to do nothing?</p><details><summary>Show solution</summary><p>Setting $F$'s weights near zero gives $\mathbf y\approx\mathbf x$. Without the shortcut, the layers would have to learn an exact identity mapping through nonlinearities, which is hard.</p></details></div>
</div>
''', ['d7-10', 'd1-37'])
