# What the convex envelope misses
Second research round · 17 December 2026 · Working mathematics, no priority or peer-review claim

## Results

**Unbounded nonconvexity for circuits.** One group consists of two six-input prefix tasks with two extra outputs each and one five-input prefix task. On m groups the minimum total size at depth caps 3, 4 and 5 is 21m, 20m and 18m. The middle point is feasible and Pareto optimal. No linear price selects it. The gap is m/2 gates. The proof allows all binary Boolean gates, cross-group encodings and nonlinear helpers. This settles an absolute gate-count gap at fixed depths with many outputs. A growing gap in AND versus XOR count remains a separate question. [Proof](gaps/README.md)

**Relative gap approaching one.** An exact communication problem asks for the bits of a database incident to a specified label. Even arbitrary deterministic interaction gives the same frontier as a single query and reply. With suitable group size, the fractional underestimate (actual cost minus convex prediction, divided by actual cost) tends to one at genuine Pareto points. Both resources are actual bits. [Proof](audit/communication.md)

![Two exact frontiers](frontiers.png)

**Finite tensor witnesses.** The three-subspace certificate S is computable for algebraic inputs over the complex numbers, normalized, monotone and superadditive. It lower-bounds the cost of any direct-sum batch. A single additive monotone dominating S exists by separation. Efficient evaluation and an explicit additive formula remain open here. The proof gives concrete lower bounds without needing that extension. [Definition, proof and formulas](spectrum/README.md)

**Grouped W powers.** Count products of linear forms over the complex numbers. The lower bounds permit arbitrary grouped decompositions. The independent baseline assumes a proper split into two smaller positive powers, with no global recompression. The minimum product count for any such split is at least min R(i)R(n−i). For the first three factors use the known ranks 3,7,16, see [Zuiddam, Theorem 12 and surrounding discussion](https://arxiv.org/pdf/1504.05597). Arithmetic gates for the linear networks are uncharged.

| Power | Input entries | Lower certificate | Joint construction | Independent split needs at least | Saving at least |
|---|---:|---:|---:|---:|---:|
| 4 | 16 | 34 | 36 | 48 | 12 |
| 5 | 32 | 72 | 86 | 102 | 16 |
| 6 | 64 | 146 | 194 | 216 | 22 |

At four factors we did not reach the requested lower bound of 35. The upper bound of 36 is rational. We show why the exhibited monomial downset version of the three-subspace test cannot exceed 34 here. At five and six factors a shorter joint decomposition establishes the intended strict comparison without the 35 target.

* [Four-factor construction and limitation of the lower-bound method](audit/four.md) · [Explicit signed weights and forms](audit/w4.json)
* [Five and six factors, and a general sign-filter bound](rank/README.md). The latter gives at most (n/4 + O(√(n log n)))2ⁿ products. Compare the grouped application of [Canino, Casarotti and Santarsiero](https://arxiv.org/abs/2512.05828). This is a comparison with one benchmark. It does not settle the optimal growth of normalized rank.
* [Prior finite duality note](../swarm/duality/finite-duality.md) · [Prior four-factor sign identity](../swarm/tensors/README.md). The earlier intervals describe what was certified at the time.

## Reproduction

Use Python 3.10 or later with assertions enabled. Run `sh check.sh` from this directory. The main checks use only the standard library. The last script regenerates audit/w4.json and independently evaluates the three formulas by exact reduction of the coefficients, using the original coefficient generators. It checks all symmetric triples rather than relying on root-orbit grouping. These computations test finite identities. They are not formal verifications of the proofs for unbounded families. See [checks.txt](checks.txt). To redraw the optional figure use plot.py with NumPy, Matplotlib and Lato installed.

## Next experiments

1. Search for a nonmonomial three-subspace certificate at four factors. A score of 35 would leave only 35 and 36 as possible ranks.
2. Decide whether S is itself additive. A proof or explicit strict superadditivity example would clarify the gap between computational witnesses and additive duality.
3. Seek an unbounded gap with two additive gate resources. Depth is a maximum, so the parallel replication proof requires a new idea in that model.
