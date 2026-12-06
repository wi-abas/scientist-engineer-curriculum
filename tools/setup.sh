#!/bin/sh
# Recreate the /home/claude working layout that build.py expects.
# Run from the repo root:  sh tools/setup.sh
set -e
R=$(pwd)
mkdir -p /home/claude
[ "$R" = /home/claude/site ] || ln -sfn "$R" /home/claude/site
for d in src figs path; do rm -rf /home/claude/$d; cp -r tools/$d /home/claude/$d; done
cp tools/build.py tools/parse.py tools/curr.json /home/claude/
cp tools/chk.js /tmp/chk.js
# KaTeX is needed by /tmp/chk.js
cd /tmp && [ -d node_modules/katex ] || npm install katex
echo ready
