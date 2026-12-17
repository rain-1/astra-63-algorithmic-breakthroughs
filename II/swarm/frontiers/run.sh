#!/bin/sh
set -eu
cd "$(dirname "$0")"
repo=$PWD
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
c++ -std=c++17 -O3 scan.cpp -o "$d/scan"
cd "$d"
for dims in '2 2 2' '2 2 3' '2 2 4' '2 3 3'; do ./scan $dims; done
python3 "$repo/summarize.py"
