#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'python3 -c "import shutil,sys; shutil.rmtree(sys.argv[1])" "$tmp"' EXIT
for p in enumerate helpers; do c++ -O3 -std=c++17 "$p.cpp" -o "$tmp/$p"; done
"$tmp/enumerate" > "$tmp/decs"
python3 circuits.py "$tmp"
python3 verify.py
