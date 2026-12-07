import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-24', 'Core', r'''
<p>A reviewer asks you to rerun the analysis from a paper you published three years ago. The code is on GitHub, untouched. You install the requirements on your new laptop and run it: an import error, because a library renamed a function. You pin the old version: now it won't install on your Python version. You get it working at last, and the p-values differ in the third decimal place, because a numerical library changed a default. The code didn't change; everything <em>around</em> it did. "It works on my machine" is one of the oldest problems in computing, and in science it threatens reproducibility itself. <b>Containers</b> solve it by packaging code together with its exact environment (libraries, system tools, settings) into one unit that runs the same everywhere. <b>Virtual machines</b> go further and package an entire operating system. This lesson explains how each works and why containers are so much lighter.</p>

<h2>Core ideas</h2>

<h3>1. Virtual machines: faking the hardware</h3>
<p>A <b>virtual machine</b> (VM) is a complete computer simulated in software. A program called a <b>hypervisor</b> (KVM, VMware, Hyper-V) runs on the physical machine and presents each VM with virtual processors, memory, disks and network cards. Each VM boots its own full operating system, its <b>guest OS</b>, which believes it owns real hardware.</p>
<p>Because each VM has its own operating system kernel (the core of the OS that manages memory, processes and devices), isolation is strong: a crash or a compromise inside one VM can't easily reach another. The cost is size and speed: each VM carries a whole OS, gigabytes on disk and hundreds of megabytes of memory, and takes tens of seconds to boot. Every cloud "instance" you rent is a VM.</p>

<h3>2. Containers: faking the operating system's view</h3>
<p>Most of the time you don't need a whole separate computer; you need a process that sees its own files and libraries and can't interfere with others. A <b>container</b> does exactly this. It is an ordinary process on the host, sharing the host's kernel, but the kernel shows it a restricted, private view of the system. Two Linux features make this possible.</p>
<ul><li><b>Namespaces</b> control what a process can <em>see</em>. In its own mount namespace it sees a different root filesystem (the image's files, not the host's); in its own process namespace it sees only its own processes, and its main program is process number 1; in its own network namespace it has its own network interfaces and ports.</li>
<li><b>Control groups</b> (cgroups) control what a process can <em>use</em>: limits on CPU, memory and disk I/O, so one container can't starve the others.</li></ul>
<p>Since nothing is simulated and no second kernel boots, a container starts in well under a second, adds almost no overhead, and its image need only contain the application and its libraries: tens to hundreds of megabytes. A single server can run hundreds. The trade-off is weaker isolation than a VM: all containers share one kernel, so a kernel vulnerability can let a process escape. And a Linux container needs a Linux kernel, which is why Docker on a Mac or Windows quietly runs a small Linux VM underneath.</p>

<h3>3. Images and layers</h3>
<p>A container starts from an <b>image</b>: a read-only template holding a filesystem (the base OS libraries, your dependencies, your code) and some settings, such as which command to run. A running instance of an image is a <b>container</b>; you can start many containers from one image, as a class can produce many objects. Images are built from a recipe, the <b>Dockerfile</b>:</p>
''' + C('''
# Dockerfile
FROM python:3.12-slim                  # base image
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "pipeline.py"]
''') + r'''
<p>Each instruction produces a <b>layer</b>, a set of file changes on top of the previous layers, and each layer is identified by a hash of its instruction and its inputs. When you rebuild, Docker reuses every cached layer up to the first one whose inputs changed, and rebuilds from there on. This explains the order above. Your code changes many times a day; your requirements rarely. Because <code>requirements.txt</code> is copied and installed <em>before</em> the code is copied, editing code invalidates only the last <code>COPY</code> layer, and the slow <code>pip install</code> is reused. Reverse the order and every code edit triggers a full reinstall. Layers are also shared: ten images built on <code>python:3.12-slim</code> store that base only once.</p>
''' + C('''
docker build -t rnaseq-pipeline:1.0 .
docker run --rm -v $(pwd)/data:/app/data rnaseq-pipeline:1.0
docker push registry.example.org/rnaseq-pipeline:1.0
''') + r'''
<p>A container's own filesystem is a thin writable layer that disappears when the container is removed. Data that must survive goes in a <b>volume</b>: <code>-v host_path:container_path</code> mounts a host folder inside the container. Images are shared through <b>registries</b> (Docker Hub, GitHub Container Registry, institutional registries).</p>

<h3>4. Reproducibility: what a container does and doesn't fix</h3>
<p>An image freezes the environment at build time. Rebuilding the Dockerfile later is <em>not</em> guaranteed to give the same image: <code>python:3.12-slim</code> moves to newer patch releases, and an unpinned <code>pip install numpy</code> fetches whatever is newest. For true reproducibility, pin exact versions (a lock file with <code>numpy==1.26.4</code> and so on), refer to base images by their content digest rather than a moving tag, and, best of all, archive the built image itself and cite it with the paper.</p>

<h3>5. Orchestration, HPC and GPUs</h3>
<p><b>Docker Compose</b> runs a multi-container application on one machine from one file: say an API, a database and a cache, with their network and volumes. <b>Kubernetes</b> runs containers across a whole cluster, restarting failed ones and scaling with load; it is powerful but complex.</p>
<p>Shared HPC clusters usually don't allow Docker, because the Docker daemon runs with administrator (root) rights, and a user who controls it could gain root on a shared machine. They use <b>Apptainer</b> (formerly Singularity), which runs containers as the ordinary user and can convert Docker images. GPUs are made available inside containers by the NVIDIA Container Toolkit (<code>docker run --gpus all</code>); base images such as <code>pytorch/pytorch</code> or NVIDIA's NGC images include CUDA libraries, though the GPU driver itself comes from the host.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the cost of a bad layer order</b><p>Installing requirements takes 4 minutes; copying code takes 2 seconds. You rebuild 15 times a day after code edits. Compare the two orders.</p>
<p>Dependencies first: each rebuild reuses the install layer, about 2 s, so 30 s a day. Code first (<code>COPY . .</code> before <code>pip install</code>): every edit changes the code layer, invalidating everything after it, so each rebuild reinstalls: $15\times4=60$ minutes a day.</p></div>

<div class="ex"><b>Example 2: container or VM?</b><p>(a) Package a pipeline for collaborators. (b) Run untrusted code submitted by students. (c) Run a Windows-only instrument program on a Linux server.</p>
<p>(a) A container: light, fast, shareable via a registry. (b) A VM or a hardened sandbox (gVisor, Firecracker microVMs): a shared kernel is too large an attack surface for hostile code. (c) A VM: a container can't supply a different kernel, and Windows programs need the Windows kernel.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Copying code before installing dependencies,</b> defeating the layer cache.</p>
<p><b>Writing results inside the container</b> without a volume; they vanish when it is removed.</p>
<p><b>Using <code>latest</code> tags and unpinned packages</b> and calling it reproducible.</p>
<p><b>Baking secrets (API keys, passwords) into images.</b> Anyone who pulls the image can read every layer, including deleted files. Pass secrets at run time.</p>
<p><b>Treating containers as a strong security boundary</b> for hostile code.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>What is virtualised by a VM, and what by a container?</li>
<li>Which Linux features give a container its private view and its resource limits?</li>
<li>Why does a container start in under a second while a VM takes much longer?</li>
<li>Explain how layer caching decides what to rebuild, and how that dictates the Dockerfile order.</li>
<li>Why does rebuilding the same Dockerfile next year not guarantee the same environment?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why is <code>COPY . .</code> placed after <code>pip install</code> in the Dockerfile?</p><details><summary>Show solution</summary><p>Layer caching: code changes often, dependencies rarely. Editing code then rebuilds only the last layer instead of reinstalling everything.</p></details></div>
<div class="prob"><p>Container or VM for running an untrusted student submission?</p><details><summary>Show solution</summary><p>A VM (or a hardened sandbox like gVisor or Firecracker) gives stronger isolation, since containers share the host kernel.</p></details></div>
<div class="prob"><p>Your container writes results to <code>/app/out</code> but they vanish after it stops. Why, and how do you fix it?</p><details><summary>Show solution</summary><p>The container's writable layer is discarded with the container. Mount a volume: <code>-v $(pwd)/out:/app/out</code>.</p></details></div>
<div class="prob"><p>Inside a container, <code>ps</code> shows your program as process 1 and nothing else. Which kernel feature causes this?</p><details><summary>Show solution</summary><p>A PID (process) namespace: the container sees only its own processes, numbered from 1.</p></details></div>
<div class="prob"><p>Why can't a standard Linux container run a Windows program natively?</p><details><summary>Show solution</summary><p>Containers share the host's kernel; a Windows program needs the Windows kernel. Use a Windows host or a VM.</p></details></div>
<div class="prob"><p>Ten images all start <code>FROM python:3.12-slim</code> (about 130 MB) and add about 50 MB each. Roughly how much disk do they use?</p><details><summary>Show solution</summary><p>The shared base is stored once: $130+10\times50=630$ MB, not $10\times180=1800$ MB.</p></details></div>
<div class="prob"><p>A Dockerfile runs <code>COPY credentials.json .</code>, uses it, then <code>RUN rm credentials.json</code>. Is the secret gone from the image?</p><details><summary>Show solution</summary><p>No. The file is still in the earlier layer, and anyone with the image can extract it. Pass secrets at run time (environment variables, mounted secrets) or use build-time secret mounts.</p></details></div>
<div class="prob"><p>Why do HPC clusters use Apptainer instead of Docker?</p><details><summary>Show solution</summary><p>Docker relies on a daemon with root rights, so users who control it could gain root on a shared system. Apptainer runs containers as the ordinary user and can still run Docker images.</p></details></div>
</div>
''', ['d6-3', 'd6-4'])
