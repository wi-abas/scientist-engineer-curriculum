# Rewrite progress

Done:
- d1-11 (derivatives)
- Stage 1: d1-2, d1-3, d1-4, d1-5, d1-6, d1-7, d1-9
- Stage 2: d6-1, d6-2, d6-3, d1-29, d1-30, d1-31, d6-10, d6-11, d6-6, d6-7

Next: Stage 3 (calculus and linear algebra): d1-8, d1-10, d1-12, d1-13, d1-18, d1-19, d1-20, d1-21, d1-14, d1-15, d1-16, d1-17, d1-32 (d1-11 already done).

Local build (no /home/claude needed): `npm install katex` somewhere, then
`NODE_PATH=<that>/node_modules python3 tools/build.py`. It reads tools/src and tools/figs and writes lessons/ in place.
After writing a replacement `tools/src/deep_<id>.py`, remove the old entry with `python3 tools/drop.py <id> ...`.
