#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
echo 'PART I'
sh I/check.sh
echo 'PART II / initial investigations'
sh II/swarm/check.sh
echo 'PART II / refinements'
sh II/evidence/check.sh
echo 'PART III / gate bounds'
python3 III/w-unrestricted/check.py
echo 'PART III / minimum products'
python3 III/w-geometry/check.py
echo 'PART III / one surplus product'
python3 III/w-geometry/check_surplus.py
python3 I/exponent-overhead/block_gap.py
sh IV/check.sh
echo 'Completed all finite checks.'
