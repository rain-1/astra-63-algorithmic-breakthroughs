from itertools import product
from collections import deque, Counter


def terms(line):
    # Recover decoding coefficients by expressing each output in the product basis.
    ms = list(map(int, line.split()))
    outs = [
        (1 << (8 * i + j)) | (1 << (8 * i + 6 + j))
        for i, j in product(range(2), repeat=2)
    ]
    sums = [0]
    for m in ms:
        sums += [s ^ m for s in sums]
    assert len(set(sums)) == 128
    ds = [sums.index(o) for o in outs]
    return tuple(
        (
            sum(bool(m & (15 << (4 * i))) << i for i in range(4)),
            (m >> (4 * ((m & -m).bit_length() - 1 >> 2))) & 15,
            sum(((d >> k) & 1) << i for i, d in enumerate(ds)),
        )
        for k, m in enumerate(ms)
    )


def bfs():
    # A state retains all known linear forms, since fan-out is free.
    init = frozenset([1, 2, 4, 8])
    paths = {init: []}
    q = deque([init])
    while q:
        s = q.popleft()
        for a in sorted(s):
            for b in sorted(s):
                if a < b and a ^ b not in s:
                    t = s | {a ^ b}
                    if t not in paths:
                        paths[t] = paths[s] + [(a, b)]
                        q.append(t)
    return paths


paths = bfs()


def score(t):
    return tuple(
        min(len(p) for s, p in paths.items() if set(row) <= s) for row in zip(*t)
    )


from pathlib import Path
import subprocess, sys, json

tmp = Path(sys.argv[1])
decs = [terms(l) for l in (tmp / "decs").read_text().splitlines()]
assert len(decs) == len(set(map(frozenset, decs))) == 36
# The maximum number of coordinate forms on any leg gives a lower bound
# even when each node may choose a different rank-seven decomposition.
for t in decs:
    for row in zip(*t):
        assert len(set(row)) == 7 and sum(x.bit_count() == 1 for x in row) <= 3
assert all(x * y * z for t in decs for x, y, z in t)
print(Counter(sum(score(t)) + 3 for t in decs))
W = min(decs, key=lambda t: sum(score(t)))
C = tuple(
    (1 << (2 * i + k), 1 << (2 * k + j), 1 << (2 * i + j))
    for i, k, j in product(range(2), repeat=3)
)


def kron(a, b):
    return sum(b << (4 * i) for i in range(4) if a >> i & 1)


solver = subprocess.Popen(
    [tmp / "helpers"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True
)
from functools import lru_cache


@lru_cache(None)
def extras(ts):
    # For each encoder, certify the minimum number of non-target intermediates.

    print(len(ts), *ts, file=solver.stdin, flush=True)
    n, *aux = map(int, solver.stdout.readline().split())
    if n == -1:
        # Try grid witnesses before the unrestricted three-helper search.
        from itertools import combinations

        pool = [
            kron(a, b)
            for a in [1, 2, 4, 8, 10, 12, 14, 15]
            for b in [1, 2, 4, 8, 10, 12, 14, 15]
            if kron(a, b) not in ts and kron(a, b).bit_count() > 1
        ]
        for hs in combinations(pool, 3):
            if synth(16, ts + hs) != None:
                return hs
        print(-len(ts), *ts, file=solver.stdin, flush=True)
        n, *aux = map(int, solver.stdout.readline().split())
        if n == -1:
            aux = [kron(a, 8) for a in [10, 12, 14, 15]]
            assert synth(16, ts + tuple(aux)) is not None
    return tuple(aux)


def synth(n, ts):
    avail = {1 << i for i in range(n)}
    todo = set(ts) - avail
    ops = []
    while todo:
        for t in sorted(todo):
            a = next((x for x in sorted(avail) if t ^ x in avail), None)
            if a:
                break
        else:
            return None
        ops.append((a, a ^ t))
        todo.remove(t)
        avail.add(t)
    return ops


def spec(root, m):
    # One Kronecker product per leaf on each of the three tensor legs.
    legs = tuple(
        tuple(
            kron(r[j], c[j])
            for i, r in enumerate(root)
            for c in (W if m >> i & 1 else C)
        )
        for j in range(3)
    )
    return legs


def counts(legs):
    # Mandatory non-coordinate forms and the transposition correction.
    return (
        len(legs[0]),
        sum(sum(x.bit_count() > 1 for x in set(l)) for l in legs) + len(legs[0]) - 16,
    )


best = {}
for root in (C, W):
    for m in range(1 << len(root)):
        legs = spec(root, m)
        r, x = counts(legs)
        if r in best and x >= best[r][0]:
            continue
        aux = [extras(tuple(sorted(set(l)))) for l in legs]
        x += sum(map(len, aux))
        if r not in best or x < best[r][0]:
            best[r] = x, m, root, aux
assert set(best) == set(range(49, 65))
# Check the lower convex hull for every nonnegative AND price.
for r, (x, *_) in best.items():
    assert x >= 48 + 5 * (64 - r) and 7 * (x - 88) >= 68 * (56 - r)
    if r not in (49, 56, 64):
        assert x > 48 + 5 * (64 - r) and 7 * (x - 88) > 68 * (56 - r)
solver.stdin.close()
assert solver.wait() == 0
for r, (x, m, root, aux) in sorted(best.items()):
    print(r, x, m, aux)


def emit(side, legs, aux, xors, meta):
    # Convert block-major bit positions to row-major input and output pins.
    n = side**2
    pins = (
        list(range(n))
        if side == 2
        else [
            4 * (2 * (i // 2) + k // 2) + 2 * (i % 2) + k % 2
            for i, k in product(range(4), repeat=2)
        ]
    )
    gates = []

    def gate(op, a, b):
        gates.append((op, a, b))
        return 2 * n + len(gates) - 1

    encoded = []
    for j in range(2):
        wires = {1 << i: j * n + p for i, p in enumerate(pins)}
        for a, b in synth(n, legs[j] + aux[j]):
            wires[a ^ b] = gate("XOR", wires[a], wires[b])
        encoded.append([wires[x] for x in legs[j]])
    products = [gate("AND", a, b) for a, b in zip(*encoded)]
    # Reverse the third encoder and sum contributions at each wire.
    dest = {}

    def acc(t, v):
        dest[t] = gate("XOR", dest[t], v) if t in dest else v

    for t, v in zip(legs[2], products):
        acc(t, v)
    for a, b in reversed(synth(n, legs[2] + aux[2])):
        acc(a, dest[a ^ b])
        acc(b, dest[a ^ b])
    outputs = [None] * n
    for i, p in enumerate(pins):
        outputs[p] = dest[1 << i]
    assert len(gates) == xors + len(products)
    obj = dict(
        side=side, ands=len(products), xors=xors, outputs=outputs, gates=gates, **meta
    )
    Path(f"netlists/mm{side}-{len(products)}.json").write_text(json.dumps(obj) + "\n")


assert Counter(sum(score(t)) + 3 for t in decs) == {15: 8, 16: 24, 18: 4}
for t, x in [(C, 4), (W, 15)]:
    emit(2, tuple(zip(*t)), [()] * 3, x, dict(terms=t))
for r, (x, m, root, aux) in sorted(best.items()):
    emit(4, spec(root, m), aux, x, dict(root="C" if root == C else "W", mask=m))
Path("decompositions.json").write_text(
    json.dumps(
        [dict(terms=t, encoder_costs=score(t), xors=sum(score(t)) + 3) for t in decs],
        indent=1,
    )
    + "\n"
)
