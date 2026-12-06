# Rewrite progress

Done:
- d1-11 (derivatives)
- Stage 1: d1-2, d1-3, d1-4, d1-5, d1-6, d1-7, d1-9

Next: Stage 2 (programming and discrete maths): d6-1, d6-2, d6-3, d1-29, d1-30, d1-31, d6-10, d6-11 (deep); d6-6, d6-7 (medium).

Local build (no /home/claude needed): `npm install katex` somewhere, then
`NODE_PATH=<that>/node_modules python3 tools/build.py`. It reads tools/src and tools/figs and writes lessons/ in place.
After writing a replacement `tools/src/deep_<id>.py`, remove the old entry with `python3 tools/drop.py <id> ...`.
