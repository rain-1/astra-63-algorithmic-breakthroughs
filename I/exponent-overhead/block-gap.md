# When independent recursion must lose

Working note • 17 December 2026 • All logarithms base two

**Question.** Fix a library of building blocks for subset convolution. Even if it contains every possible exact decomposition up to a given size, when can we prove that the library loses to a joint algorithm?

## Model

Use grouped powers of the three-leg W tensor over the complex numbers. A problem with n factors has 2ⁿ entries in each input array. Count products of linear forms. A recursion chooses j factors at a node, with 1 ≤ j ≤ min(m,n), and implements any exact bilinear decomposition on these factors. Each resulting product calls a separate solver on the remaining n−j factors. Choices may vary from branch to branch. At zero factors the cost is one product. Linear work is free. Product sharing, pruning by cross-branch identities and global recompression are outside this model.

Let R(j) denote the exact grouped rank. The optimum restricted cost satisfies Dₘ(0)=1 and

    Dₘ(n) = min over j of R(j) Dₘ(n−j).

Indeed each branch pays at least the optimum for that remaining size, and repeating a minimizing subsolver attains equality. Allowing branches to make different choices cannot evade the bound.

## A finite certificate

Use the radical lower bound L(j) in [our W note](W-proof.md), from [Zuiddam, Theorem 4](https://arxiv.org/pdf/1504.05597), and the upper bound U(n) = (n+2)2ⁿ⁻¹ from [Canino, Casarotti and Santarsiero](https://arxiv.org/abs/2512.05828). Grouping legs of the latter decomposition leaves each summand rank one.

Replace R by L in the recurrence, obtaining dₘ ≤ Dₘ by induction. Whenever dₘ(n) > U(n), the separate branches provably lose. For m=3 the lower bounds are 3, 7 and 15. The successive values of d₃ starting at zero factors are

    1, 3, 7, 15, 45, 105, 225, 675.

At seven factors the joint upper bound is 9 × 64 = 576. This saves at least 99 scalar products on two arrays of length 128. No assertion about total gates or elapsed time follows.

| Maximum factors per block m | First n certified by this test | Lower / upper, rounded |
|---:|---:|---:|
| 1 | 2 | 1.125 |
| 2 | 3 | 1.050 |
| 3 | 7 | 1.172 |
| 4 | 9 | 1.160 |
| 8 | 20 | 1.033 |
| 16 | 49 | 1.138 |
| 32 | 101 | 1.001 |
| 64 | 258 | 1.073 |
| 100 | 413 | 1.013 |

Run `python3 block_gap.py` here. [Exact outputs](block_gap.txt) list m, n, restricted lower bound, joint upper bound and their ratio.

## How far must this certificate look?

Define nₘ as the first positive n for which dₘ(n)>U(n). Then

    nₘ ~ m log(m) / log(3)     as m → infinity.

**Proof.** Write ℓ(j)=L(j)/2ʲ. The radical estimate gives 3/2 ≤ ℓ(j) ≤ 3 and ℓ(j) → 3. Let aₘ=min over 1≤j≤m of log(ℓ(j))/j. Then m aₘ → log 3. For the upper bound take j=m. For the lower bound any minimizing j must go to infinity since aₘ tends to zero and each fixed ratio is positive. Now m/j ≥ 1.

Divide the recurrence by 2ⁿ and expand over compositions of n into parts at most m. Every composition costs at least 2^(n aₘ) in these units. A composition using full blocks and one possible remainder costs at most 3^ceil(n/m). The joint benchmark is 1+n/2.

Fix 0<δ<1. At n=ceil((1+δ)m log(m)/log(3)), the lower estimate is m^(1+δ+o(1)), eventually larger than 1+n/2. For m<n≤(1−δ)m log(m)/log(3), the upper estimate is at most 3m^(1−δ), eventually below 1+n/2. For n≤m a single block gives dₘ(n)≤L(n)≤U(n). This sandwiches nₘ as claimed.

**Scope.** This is an asymptotic law for when these two inequalities first separate. Better bounds could certify a loss sooner. The true first loss, the cost of total arithmetic, and the effect of communication across branches remain open here. No novelty claim is made.
