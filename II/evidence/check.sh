#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 gaps/verify.py
python3 audit/communication.py
python3 spectrum/weighted.py
python3 audit/barrier.py
python3 audit/w4.py
python3 rank/w5.py
python3 rank/w6.py
python3 audit/crosscheck.py
