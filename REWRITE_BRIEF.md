# Rewrite brief: from "what it is" to "why it works"

Site: static single-page curriculum (348 topics). Problem: many lessons describe *what things are* instead of *building the idea up* so the reader could re-derive it. Goal: rewrite the lessons that need depth, in study-path order, in the style of the sample **d1-11 (derivatives)**: `tools/src/deep_d1_11.py`. Read it first and copy its shape.

## Setup (once per session)
```
sh tools/setup.sh        # copies tools/* to /home/claude, links site, installs katex
python3 /home/claude/build.py   # should print ok / bad 0
```
Paths in build.py are hard-coded to /home/claude. **Edit the copies in /home/claude/src, then copy changed files back to tools/src before committing** (`cp /home/claude/src/*.py tools/src/`).

## Style rules (deep lessons)
1. Open with a concrete puzzle or question the reader can feel, not a definition.
2. Build from specific numbers first, then generalise. Derive each rule or formula step by step; never just state it ("because" must be answered).
3. Explain mechanisms: what physically/logically happens, and why each step follows.
4. Sections, in order: `<h2>Core ideas</h2>` (numbered `<h3>`s), `<h2>Worked examples</h2>` (about 3, in `<div class="ex">`), `<h2>Common mistakes</h2>` (`<div class="callout warn">`), `<h2>Check your understanding</h2>`, `<h2>Practice</h2>` (about 8 problems, each `<div class="prob"><p>..</p><details><summary>Show solution</summary>..</details></div>` inside `<div class="probs">`).
5. Target roughly 12-20 minutes of reading for deep lessons (build computes minutes = max(3, round(words/130))). Medium lessons: add the missing "why" and one derivation or worked example, about 8-12 min. Light lessons: leave alone.
6. High-school starting level. Define every term the first time. Keep prerequisites (`pre`) accurate.
7. **Keep the existing static figure** (injected from tools/figs/f_<disc>.py by id) and any `<div class="viz" data-viz="...">` block; do not duplicate them in the text.

## File format
Each lesson: `add('d1-11', 'Core', r'''<html>''', ['d1-10'])` with `L=[]` and `def add(id,tier,html,pre=None)` header (see deep_d1_11.py). **Keep the lesson's existing tier and pre list.** To rewrite a lesson: add a new `tools/src/deep_<id>.py` (or a stage-level file) and **delete the old `add(...)` for that id from its original src file**; build asserts on duplicate ids.
Conventions: HTML `<p> <h2> <h3>`; maths with `$...$` and `$$...$$` (KaTeX); escape `<` and `>` as `&lt;` `&gt;` in text; code in `<pre><code>` with html.escape; no stray `$` signs (write "USD" or `\$`); build validates ids, raw `<`, balanced `$`, and KaTeX parse.

## Workflow per session
1. Pick the next unfinished lessons from the list below (a stage or two per session; keep the chat short, long chats burn usage).
2. Read the old lesson text (`/home/claude/site/lessons/dN.json`, key = id) so nothing correct is lost.
3. Write, `python3 /home/claude/build.py`, fix errors. Spot-check one lesson in a browser if possible (`python3 -m http.server 8765` in /home/claude/site).
4. Copy src back to tools/src, commit, push to `main`.
5. Publish to the artifact (slug 43405529-dccc-4628-929f-c536788f174d, mode patch, only changed files: lessons/dN.json, lessons/index.json), if the session has the artifact tools; otherwise the user publishes.
6. Tick the lessons off in `REWRITE_PROGRESS.md`.

## Model suggestion
Sonnet for medium and most deep lessons. Opus (or an Opus review) for the hardest: stage 10 (advanced physics and chemistry), advanced maths (measure theory, functional analysis, differential geometry), quantum computing, general relativity.

## Known issues
- Four lessons were never written because the generator was blocked on them: d4-38 (synthetic biology), d8-24 (drug-target interaction modelling), d8-25 (computational drug discovery), d10-10 (AI-driven drug discovery). If retrying, keep to high-level, educational framing.
- d10-12/13/14 have no diagram.
- Do not write long lists of dangerous-protocol detail in bio/chem lessons; keep to concepts and mechanisms.

## Lessons to rewrite, in study-path order
Done so far: **d1-11**. Full classification is in `tools/path/depth.json`; the path is `tools/path/path.json`. "Light" (59) are not listed because they stay as is.

### Stage 1: Foundations of maths and scientific thinking  (deep 4, medium 3, light 6)
- deep: d1-3, d1-6, d1-7, d1-9
- medium: d1-2, d1-4, d1-5

### Stage 2: Programming and discrete maths  (deep 8, medium 2, light 4)
- deep: d6-1, d6-2, d6-3, d1-29, d1-30, d1-31, d6-10, d6-11
- medium: d6-6, d6-7

### Stage 3: Calculus and linear algebra  (deep 14, medium 0, light 0)
- deep: d1-8, d1-10, d1-11, d1-12, d1-13, d1-18, d1-19, d1-20, d1-21, d1-14, d1-15, d1-16, d1-17, d1-32
- medium: -

### Stage 4: Classical physics  (deep 16, medium 1, light 0)
- deep: d2-2, d2-3, d2-4, d2-5, d2-6, d2-7, d2-8, d2-9, d2-10, d2-11, d2-13, d2-14, d2-15, d2-16, d2-17, d2-18
- medium: d2-1

### Stage 5: General and organic chemistry  (deep 12, medium 3, light 1)
- deep: d3-1, d3-2, d3-3, d3-7, d3-8, d3-9, d3-10, d3-11, d3-12, d3-13, d3-15, d3-16
- medium: d3-4, d3-5, d3-6

### Stage 6: Probability, statistics and scientific computing  (deep 11, medium 2, light 4)
- deep: d1-23, d1-24, d1-25, d1-26, d1-27, d1-28, d1-37, d1-34, d1-35, d11-4, d11-5
- medium: d11-14, d2-29

### Stage 7: Cell and molecular biology  (deep 20, medium 4, light 1)
- deep: d3-23, d4-4, d4-5, d4-6, d4-7, d4-8, d4-9, d4-10, d4-11, d4-12, d4-13, d4-14, d4-15, d4-17, d4-18, d4-19, d4-20, d4-21, d4-23, d4-24
- medium: d4-2, d4-3, d4-16, d4-22

### Stage 8: Software engineering  (deep 7, medium 9, light 9)
- deep: d6-5, d6-14, d6-15, d6-17, d6-22, d6-25, d6-26
- medium: d6-8, d6-12, d6-13, d6-9, d6-16, d6-19, d6-20, d6-21, d6-24

### Stage 9: Machine learning and deep learning  (deep 17, medium 6, light 1)
- deep: d1-22, d1-36, d7-1, d7-4, d7-5, d7-6, d7-7, d7-9, d7-10, d7-11, d7-12, d7-13, d7-14, d7-15, d7-16, d7-17, d7-18
- medium: d7-2, d7-3, d7-8, d12-6, d7-19, d7-25

### Stage 10: Advanced physics and chemistry  (deep 23, medium 5, light 0)
- deep: d1-39, d1-33, d1-38, d1-41, d1-40, d1-43, d2-12, d2-19, d2-20, d2-21, d2-22, d2-23, d2-24, d2-25, d2-26, d2-28, d2-30, d3-17, d3-19, d3-20, d3-21, d3-25, d3-26
- medium: d2-27, d3-18, d3-22, d3-27, d3-28

### Stage 11: The human body and medicine  (deep 21, medium 11, light 6)
- deep: d4-25, d4-26, d4-27, d4-29, d4-30, d4-31, d4-33, d4-39, d5-5, d5-6, d5-7, d5-8, d5-9, d5-10, d5-12, d5-14, d5-17, d5-18, d5-21, d5-22, d5-23
- medium: d4-40, d5-2, d5-3, d5-4, d3-24, d5-11, d5-13, d5-15, d5-16, d5-19, d5-25

### Stage 12: Bioinformatics and computational biology  (deep 25, medium 6, light 6)
- deep: d4-35, d4-36, d4-37, d8-3, d8-4, d8-5, d8-6, d8-7, d8-8, d8-9, d8-10, d8-11, d8-12, d8-13, d8-15, d8-16, d8-17, d8-18, d8-19, d8-20, d8-21, d8-22, d8-23, d8-27, d8-28
- medium: d4-32, d4-34, d12-10, d12-9, d8-14, d8-26

### Stage 13: Engineering: mechanics, electronics and control  (deep 18, medium 5, light 10)
- deep: d9-5, d9-6, d9-7, d9-9, d9-10, d9-11, d9-13, d9-14, d9-15, d9-16, d9-19, d9-20, d9-21, d9-22, d9-23, d9-24, d9-28, d9-29
- medium: d9-1, d9-8, d9-12, d9-17, d9-27

### Stage 14: Frontier AI  (deep 4, medium 6, light 3)
- deep: d1-42, d7-22, d7-23, d7-30
- medium: d7-20, d7-21, d7-24, d7-26, d7-27, d7-28

### Stage 15: Interdisciplinary frontiers  (deep 12, medium 11, light 1)
- deep: d10-2, d10-4, d10-7, d10-8, d10-9, d10-11, d10-15, d10-16, d10-18, d10-20, d10-22, d10-25
- medium: d10-1, d10-3, d10-5, d10-6, d10-12, d10-13, d10-14, d10-17, d10-19, d10-23, d10-24

### Stage 16: Research practice and your own project  (deep 0, medium 1, light 7)
- deep: -
- medium: d11-9
