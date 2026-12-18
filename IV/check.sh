#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
for file in 3sum-frontier/verify reversible-frontier/check reversible-frontier/verify_graphs reversible-frontier/check_explicit reversible-frontier/coded reversible-frontier/check_masks reversible-frontier/sixteen galactic-law/check weighted-xor/check; do
  echo "$file"
  (cd "$(dirname "$file")" && python3 "$(basename "$file").py")
done
