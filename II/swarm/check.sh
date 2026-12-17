#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 tensors/certificate.py
python3 tensors/five.py
python3 review/w4audit.py
python3 review/endpoint.py
sh frontiers/run.sh
