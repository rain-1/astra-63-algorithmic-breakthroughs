"""Independent identity check using exact sets of Boolean monomials."""

import json
from pathlib import Path

files = sorted((Path(__file__).parent / "netlists").glob("*.json"))
seen = set()
for f in files:
    data = json.loads(f.read_text())
    n = data["side"]
    s = n * n
    signals = [{1 << i} for i in range(2 * s)]
    depth = [0] * (2 * s)
    counts = {"AND": 0, "XOR": 0}
    for op, a, b in data["gates"]:
        assert 0 <= a < len(signals) and 0 <= b < len(signals)
        counts[op] += 1
        u, v = signals[a], signals[b]
        z = u ^ v if op == "XOR" else set()
        if op == "AND":
            for x in u:
                for y in v:
                    z.symmetric_difference_update({x | y})
        signals.append(z)
        depth.append(1 + max(depth[a], depth[b]))
    assert counts == {"AND": data["ands"], "XOR": data["xors"]}
    assert len(data["outputs"]) == s
    for p, wire in enumerate(data["outputs"]):
        i, j = divmod(p, n)
        assert 0 <= wire < len(signals)
        assert signals[wire] == {
            (1 << (i * n + k)) | (1 << (s + k * n + j)) for k in range(n)
        }, (f, p)
    seen.add((n, data["ands"]))
    print(f.name, counts, "depth", max(depth), "OK")
assert seen == {(2, 7), (2, 8)} | {(4, i) for i in range(49, 65)}
