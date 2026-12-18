# The price of a gate · theorem index

Working proofs, 17–18 December 2026. Pages count from the start of the [combined PDF](the-price-of-a-gate.pdf). Each part retains its own printed page numbers. Earlier drafts document how the bounds changed. Use the refinements below where they supersede earlier results.

## Exponents and overhead

| Pages | Result and scope |
|---|---|
| 1–4 | [Prescribed gate curves, uniform program length and generated solvers](I/exponent-overhead/unrestricted.md). Constructed functions. |
| 11–19 | [Direct sums, prices and relaxations](II/swarm/duality/finite-duality.md). [Part II](II/finite-II.pdf) gives the finite Legendre–Fenchel coefficient law and Fourier application. |
| 29–32 | [Weighted XOR and fractional powers of log size](IV/weighted-xor/proof.md). Exact linear tripartite hypergraph gate lemma, min-plus extension, coefficient bounds, nonnegative rank, Walsh construction and general position weights. Subtraction changes the result. |
| 33–34 | [Positive-series transfer](IV/galactic-law/law.md). Dirichlet bounds, multiplicative partitions, maximizing size and finite-horizon limit. The enumeration lower bound charges output words. |
| 50–52 | [3SUM construction](IV/3sum-frontier/README.md). Retuned intermediate budgets and a fallback comparison. No 3SUM lower bound or new Lean verification. |

## Gates, composition and finite tensor witnesses

| Location | Result and scope |
|---|---|
| [Binary matrix multiplication](I/f2/README.md) | For separated 2×2 circuits the AND/XOR optima are (8,4) and (7,15). The [4×4 refinement](II/swarm/review/README.md) proves 156 XORs at 49 ANDs across the specified recursive choices. |
| 11–14 | [Finite census](II/swarm/frontiers/README.md), [arbitrarily large size gaps at fixed depths](II/evidence/gaps/README.md) and [relative gaps approaching one for communication](II/evidence/audit/communication.md). |
| 15–17 | [Three-subspace witness](II/evidence/spectrum/README.md). The explicit witness is superadditive. An additive dominator exists by separation. |
| [Block recursion](I/exponent-overhead/block-gap.md) | [Later certificates](II/evidence/README.md) place grouped W ranks in [34,36], [72,86] and [146,194] for powers four through six. Joint constructions beat independent proper splits in this model. |
| 5–10, 20–22 | [Early W bounds](I/exponent-overhead/W-proof.md) and [later gate and Fourier estimates](III/w-unrestricted/proof.md). Distinguish products, linear gates and coefficient restrictions. |
| 22–23 | [Euclidean mass and approximation degree](III/w-geometry/proof.md) with the minimum product count. |
| 24–27 | [One surplus product](III/w-geometry/surplus.md). For two factors the fifth product improves the achievable exponent to 4/5. The optimum remains between 1/3 and 4/5. |

## Storage, recovery and reversible computation

| Pages | Result and scope |
|---|---|
| 35–37 | [Chain schedules](IV/reversible-frontier/proof.md). Finite exclusion region, memory coefficient, sharp time–space product and its all-size coefficient using Knill’s recurrence. |
| 38–41 | [Branches, layers and coded state](IV/reversible-frontier/generalization.md). Graph sandwich, threshold projection, reversible random-table decision theorem and Nullstellensatz consequence. |
| 42–45 | [Pointer following and information recovery](IV/reversible-frontier/explicit.md). One-bit answer, reversible reads, cubic array size relative to traversal length. |
| 46–49 | [Stronger online filter bounds](IV/reversible-frontier/coded-frontier.md). Read-only archive, capped persistent state. Fixed-mask equivalence, exact small optima and [16-input certificate](IV/reversible-frontier/sixteen.py). |

## Open questions

* Does a natural small-output arithmetic problem force an inverse-exponential coefficient with unrestricted cancellation? What happens with a limited cancellation budget?
* Is there a fixed tensor with matching square-root excess in its log rank? Can the explicit finite witness be made additive?
* Are there unbounded nonconvex gaps with two additive gate counts?
* Does one surplus product improve cancellation for three or more W factors? Can the factor of two for arbitrary reversible encodings be closed?
* Can the filter attain exactly S rereads at n = 4S for every power-of-two S? The cases S = 1, 2, 4 are settled here.

No priority, independent peer review or formal certification of the collection is claimed.
