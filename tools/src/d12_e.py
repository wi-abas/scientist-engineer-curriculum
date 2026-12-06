import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

def P(*items):
    out = '<h2>Practice</h2><div class="probs">'
    for q, a in items:
        out += f'<div class="prob"><p>{q}</p><details><summary>Show solution</summary><p>{a}</p></details></div>'
    return out + '</div>'

add('d12-21', 'Core', r'''
<p>Google Colab gives free browser-based notebooks with GPUs, which is the easiest way to start deep learning without buying hardware. Beyond it lies a ladder of options: cloud GPU instances, university clusters and your own machine.</p>
<h2>Core ideas</h2>
<h3>Colab in practice</h3>
<p>A hosted Jupyter notebook with Python, PyTorch and common libraries preinstalled. Choose a GPU runtime from the menu; free tiers offer modest GPUs with usage limits and disconnections, paid tiers better ones. Key habits: mount Google Drive or use cloud storage for anything you need to keep (the virtual machine is wiped), install extras with <code>!pip install</code> at the top, save checkpoints frequently, and keep notebooks small by importing code from a repository you clone at the start.</p>
''' + C('''
!nvidia-smi                       # which GPU did you get, and how much memory
import torch; torch.cuda.get_device_name(0), torch.cuda.is_available()
!git clone -q https://github.com/lab/project.git && pip install -q -e project
from google.colab import drive; drive.mount("/content/drive")
''') + r'''
<h3>Understanding GPU memory</h3>
<p>Memory, not speed, is usually the limit. Roughly: parameters + gradients + optimiser states + activations. Training a model in mixed precision with Adam needs about 16 bytes per parameter before activations, so a 1B-parameter model needs ~16 GB just for state. Fixes when you hit out-of-memory: smaller batch size with <b>gradient accumulation</b>, mixed precision (<code>bf16</code>), gradient (activation) checkpointing, smaller models, LoRA fine-tuning instead of full fine-tuning, and 8-bit optimisers.</p>
<h3>The options ladder</h3>
<table><tr><th>Option</th><th>Good for</th></tr>
<tr><td>Colab / Kaggle notebooks</td><td>learning, small experiments, sharing demos</td></tr>
<tr><td>Cloud GPU VMs (AWS, GCP, Azure) and GPU specialists (Lambda, RunPod, Modal)</td><td>on-demand training; spot instances are far cheaper but can be interrupted (checkpoint!)</td></tr>
<tr><td>University HPC cluster (Slurm)</td><td>usually free to researchers; batch jobs, queues, shared filesystems</td></tr>
<tr><td>Local workstation GPU</td><td>constant use, data that can\'t leave, no queue</td></tr></table>
<h3>Working efficiently</h3>
<p>Develop and debug on a tiny subset on CPU, then scale up. Profile before optimising (<code>torch.profiler</code>, <code>nvidia-smi</code> utilisation): low GPU utilisation usually means the data pipeline is the bottleneck, not the model. Log experiments (Weights &amp; Biases, MLflow, TensorBoard) so runs are comparable. Always checkpoint, especially on pre-emptible instances. Watch costs: an idle GPU instance bills just like a busy one, so set budget alerts and shut machines down.</p>
''' + P(('You get "CUDA out of memory" training a model that nearly fits. Three fixes that keep the effective batch size?', 'Gradient accumulation with a smaller micro-batch, mixed precision, and gradient checkpointing.'),
('Your GPU utilisation sits at 20% during training. Likely cause?', 'Data loading is the bottleneck: increase dataloader workers, prefetch, use faster storage or pre-tokenise/cache the data.'),
('Why checkpoint every epoch on a spot instance?', 'Spot instances can be reclaimed at any time; without checkpoints the run is lost.')), ['d12-6', 'd7-30'])

add('d12-22', 'Core', r'''
<p>Experiment tracking records what you ran, with which code, data and settings, and what came out. Without it, machine learning work becomes unreproducible within weeks: a folder of <code>model_final_v3_really_final.pt</code> files nobody can explain.</p>
<h2>Core ideas</h2>
<h3>What to track for every run</h3>
<ul><li><b>Code version</b> (Git commit, and whether the working tree was dirty).</li>
<li><b>Data version</b> (dataset hash or DVC/version tag, split definitions, preprocessing).</li>
<li><b>Configuration:</b> every hyperparameter, random seeds, hardware.</li>
<li><b>Environment:</b> package versions (lock file or container digest).</li>
<li><b>Metrics</b> over time (loss, validation scores) and final evaluation on the test set.</li>
<li><b>Artifacts:</b> model weights, predictions, plots, logs.</li></ul>
<h3>Tools</h3>
<p><b>Weights &amp; Biases</b> (hosted dashboards, sweeps, artifacts, reports), <b>MLflow</b> (open source, self-hostable, with a model registry), <b>TensorBoard</b> (lightweight metric and graph visualisation), <b>Neptune</b>, <b>Comet</b>, <b>Aim</b>, plus <b>DVC</b> for data and pipeline versioning and <b>Hydra</b> for composable configuration.</p>
''' + C('''
import wandb, torch
cfg = dict(lr=3e-4, batch_size=64, arch="resnet18", seed=0, epochs=20)
run = wandb.init(project="tissue-classifier", config=cfg, tags=["baseline"])
torch.manual_seed(cfg["seed"])
for epoch in range(cfg["epochs"]):
    train_loss = train_one_epoch(...)
    val_auc = evaluate(...)
    wandb.log({"epoch": epoch, "train/loss": train_loss, "val/auc": val_auc})
wandb.log_artifact("checkpoints/best.pt", type="model")
run.finish()
''') + r'''
<h3>Hyperparameter search</h3>
<p>Random search beats grid search for the same budget (most hyperparameters barely matter, and random sampling covers the important ones better). Bayesian optimisation and bandit methods (Hyperband, ASHA, as in Optuna or Ray Tune, or W&amp;B sweeps) stop bad runs early. Always keep the test set out of the search: tune on validation data, report once on test.</p>
<h3>Reporting honestly</h3>
<p>Report multiple seeds with means and spread, not your best run; state the search budget (comparing a heavily tuned new method against an untuned baseline is a common distortion); and record failed experiments, which are often the most informative part of a project. For papers, follow checklists (model cards, datasheets for datasets) describing intended use, data, metrics and limitations.</p>
''' + P(('A colleague asks how you produced a model from three months ago. What should let you answer in a minute?', 'The run record: Git commit, config, data version, environment and the stored checkpoint, all linked in the tracking tool.'),
('Why is random search usually better than grid search?', 'With a fixed budget it samples more distinct values of the few hyperparameters that actually matter, instead of wasting runs on irrelevant combinations.'),
('You tried 60 configurations and report the best validation score as your result. What is wrong?', 'Selection bias: that score is optimistic. Report performance on a held-out test set evaluated once, and state the search budget.')), ['d7-25', 'd12-21'])
