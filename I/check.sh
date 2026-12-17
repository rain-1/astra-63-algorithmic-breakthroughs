#!/bin/sh
set -eu
cd "$(dirname "$0")"
log=$(mktemp)
trap 'rm -f "$log"' EXIT
sh f2/run.sh > "$log"
cat "$log"
python3 - "$log" <<'PY'
import re,sys
from pathlib import Path
record=Path(sys.argv[1]).read_text()
observed={int(a):int(x) for a,x in re.findall(r'^(\d+) (\d+) \d+ \[',record,re.M)}
claimed={int(a):int(x) for a,x in re.findall(r'^\|(\d+)\|\d+\|(\d+)\|[CW] ',Path('f2/README.md').read_text(),re.M)}
assert observed==claimed and len(observed)==16
print("All 16 regenerated counts agree with the duality input.")
PY
cd exponent-overhead
for script in duality thresholds w_gates check_interpolation; do
    python3 "$script.py"
done
