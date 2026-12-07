# Rewrite progress

Done:
- d1-11 (derivatives)
- Stage 1: d1-2, d1-3, d1-4, d1-5, d1-6, d1-7, d1-9
- Stage 2: d6-1, d6-2, d6-3, d1-29, d1-30, d1-31, d6-10, d6-11, d6-6, d6-7
- Stage 3: d1-8, d1-10, d1-12, d1-13, d1-18, d1-19, d1-20, d1-21, d1-14, d1-15, d1-16, d1-17, d1-32
- Stage 4: d2-1, d2-2, d2-3, d2-4, d2-5, d2-6, d2-7, d2-8, d2-9, d2-10, d2-11, d2-13, d2-14, d2-15, d2-16, d2-17, d2-18
- Stage 5: d3-1, d3-2, d3-3, d3-4, d3-5, d3-6, d3-7, d3-8, d3-9, d3-10, d3-11, d3-12, d3-13, d3-15, d3-16
- Stage 6: d1-23, d1-24, d1-25, d1-26, d1-27, d1-28, d1-37, d1-34, d1-35, d11-4, d11-5, d11-14, d2-29
- Stage 7 (in progress): d3-23, d4-4

## Resume here

Next: rest of Stage 7 from d4-5 (cell and molecular biology; lesson list in REWRITE_BRIEF.md), then Stages 8–16 in order.
Remaining after d4-4: 145 deep + 64 medium = 209 lessons.
Python raw strings: never write ''' inside lesson html (e.g. f''' ); use f^{(3)}.
Find an old lesson's source file with `grep -l "add('<id>'" tools/src/*.py`.
In bio/chem lessons keep to concepts and mechanisms, no hazardous protocol detail.

## Workflow per lesson

1. `python3 tools/show.py <id>` prints the old lesson (figures shown as captions).
   `python3 tools/stat.py <ids>` shows tier, pre, minutes, viz/figure counts vs git HEAD, problem count.
2. Write `tools/src/deep_<id with _>.py` (copy the header and structure of tools/src/deep_d2_7.py):
   same tier, same `pre`, keep every `<div class="viz" data-viz=...>`; figures are injected by the build.
   Sections in order: intro hook paragraph, Core ideas (numbered h3), Worked examples (div.ex),
   Common mistakes (div.callout.warn), Check your understanding, Practice (div.probs, 8 div.prob with details).
   Deep 12–20 min, medium 8–12 min. Escape < > as &lt; &gt;, & as &amp; in matrices, no stray $.
3. Figure placement: the first figure is inserted after the first `</p>` following `<h2>Core ideas</h2>`.
   Make that paragraph end with a full sentence (not a colon before a $$ formula, list or table).
4. `python3 tools/drop.py <ids>` removes the old entries; then build (below) and expect `bad 0`.
5. Per stage: tick it off here, `git commit` + push to main (no Claude co-author line),
   publish changed `lessons/dN.json` to the artifact (slug 43405529-dccc-4628-929f-c536788f174d,
   mode patch, shared_live public, artifact_title "Scientist-Engineer Curriculum"; get the live
   base_version with get_artifact first).

## Local build

`npm install katex` somewhere, then
`NODE_PATH=<that>/node_modules python3 tools/build.py`. It reads tools/src and tools/figs and writes lessons/ in place.
