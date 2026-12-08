import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d7-29', 'Core', r'''
<p>A model is only useful when people or systems can call it reliably. Model serving and deployment cover packaging models, exposing them as services, scaling, monitoring and updating them: the engineering discipline often called MLOps.</p>
<h2>Core ideas</h2>
<h3>Deployment patterns</h3>
<ul><li><b>Batch:</b> score large datasets on a schedule (nightly risk scores).</li>
<li><b>Online/real-time:</b> an API returns predictions per request with latency targets.</li>
<li><b>Streaming:</b> score events as they arrive.</li>
<li><b>Edge/on-device:</b> run on phones, instruments or robots (privacy, no network, low latency): needs small, quantised models (ONNX, Core ML, TFLite).</li></ul>
<h3>Packaging and serving</h3>
<p>Save the model and its exact preprocessing together (pipeline objects, ONNX, TorchScript, safetensors). Wrap it in a service (FastAPI, BentoML; Triton, vLLM or TGI for GPUs and LLMs), containerise it, and deploy on Kubernetes or managed platforms. Validate inputs, version the API, set timeouts.</p>
''' + C('''
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
app = FastAPI()
model = joblib.load("model-v3.joblib")      # pipeline: preprocessing + model
class Patient(BaseModel):
    age: float; creatinine: float; sbp: float
@app.post("/v1/risk")
def risk(p: Patient):
    prob = float(model.predict_proba([[p.age, p.creatinine, p.sbp]])[0, 1])
    return {"risk": prob, "model_version": "v3"}
''') + r'''
<h3>Releasing safely</h3>
<p>Shadow mode (run alongside, don't act), canary releases (small traffic share), A/B tests, fast rollback. Model registries track versions with their training data, code commit, metrics and approvals.</p>
<h3>Monitoring</h3>
<p>Operational (latency, errors, throughput, cost) and statistical: input drift (feature distributions change), prediction drift, and actual performance when labels arrive later. Alerts and dashboards; periodic retraining with validation gates. Log inputs and outputs (respecting privacy) for debugging and audits.</p>
<h3>Training–serving skew</h3>
<p>The most common production bug: features computed differently in training and serving (different code, units, time windows). Use one feature pipeline (feature stores help) and test with real serving data.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A model's accuracy drops in production but offline evaluation looks fine. Two likely causes?</p><details><summary>Show solution</summary><p>Training–serving skew in feature computation, or data drift (population or process changed since training).</p></details></div>
<div class="prob"><p>Why include the model version in every response?</p><details><summary>Show solution</summary><p>Traceability: you can link any prediction to the exact model for debugging, audits and rollbacks.</p></details></div>
<div class="prob"><p>When would you choose batch over real-time serving?</p><details><summary>Show solution</summary><p>When predictions aren't needed instantly (e.g. daily outreach lists): simpler, cheaper, easier to monitor.</p></details></div>
</div>
''', ['d6-23', 'd6-24', 'd7-7'])

