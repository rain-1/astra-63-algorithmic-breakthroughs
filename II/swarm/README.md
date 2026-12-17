# Finite computation • Four investigations

17 December 2026 · Working proofs and executable witnesses · No priority claim

**A price can erase an optimal circuit. A multiplicative invariant can erase a finite rank obstruction.** These are different mathematical mechanisms. We exhibit both and identify how composition changes what is attainable.

## 1. The finite analogue of the spectrum

Let R be ordinary three-tensor rank under local linear restrictions. Direct sum combines independent input sets, while tensor product combines every pair of coordinates. Ordinary Strassen spectral points respect both operations. Keeping only direct-sum additivity, normalization on diagonals, and monotonicity under restriction gives the exact identity

    max_f f(T) = inf_{m≥1} R(T ⊕ … ⊕ T)/m.     (m copies)

Thus relaxing multiplicativity recovers a different operational quantity, the optimal rate for processing many independent copies jointly. The proof uses ordered-monoid separation and a reusable auxiliary tensor. The direct-sum rate cannot in general be replaced without justification by ordinary rank.

For a concrete witness choose one leg. In its matrix slice space maximize the dimension of an affine subspace plus the minimum matrix rank on it. Projection and fibers give additivity. This witness gives 3, 7, 15, 31 on the first four grouped powers of W. The direct-sum rate for W is exactly 3, whereas the asymptotic tensor-power rate is 2. The affine witness is already short by one on W³, where exact rank is 16.

To reach single-copy rank, allow f(X⊕Y) ≥ f(X)+f(Y)−δ instead of additivity. The best such normalized monotone on T is exactly the infimum of [R(m copies)+(m−1)δ]/m. The proof extends to the entire simultaneous feasible region for multiple targets. It is a characterization, with arbitrary batch ranks still on the right. [Proofs and sources](duality/finite-duality.md).

## 2. A natural unsupported Pareto point

![Cyclic convolution and the pricing gap](cyclic.png)

Compute (ax+bz, ay+bx, az+by) over GF(2) in separated bilinear circuits. The complete (AND,XOR) frontier is (4,8), (5,6), (6,3). A budget of five ANDs forces six XORs, even though a linear price would never choose this circuit. One copy of each endpoint costs 10 ANDs and 11 XORs across two jobs. Each of the 156 strictly unsupported examples in our four shape classes has gap 1/2 XOR at the unsupported point. The census also distinguishes missing intermediate budgets, where the maximum gap is 2/3. [Hand proof, census and exact model](frontiers/README.md).

## 3. Global structure saves products

For grouped W powers over the complex numbers, the 1-, 2- and 3-factor ranks are 3, 7 and 16. The exact third value is [Zuiddam’s Theorem 12](https://arxiv.org/pdf/1504.05597), sharpening the previous project’s use of 15 as a lower bound. With independent recursive calls on blocks of size at most three the 4- and 5-factor minima are 48 and 112. We supply exact constructions with 40 and 103 products respectively. The first uses rational coefficients. For the second the verification is over the fifth cyclotomic field. These are upper bounds on products, not claims of optimality or reduced addition cost.

[Derivations](tensors/README.md) · [40 products as JSON](review/rank40.json) · [Independent rational check](review/w4audit.py) · [103-product check](tensors/five.py)

## 4. Extending the matrix search

The earlier 4×4 GF(2) matrix experiment fixed one seven-product identity. Allowing all 36 at each of eight nodes had left a 153–156 XOR interval at 49 ANDs. A closure argument with rank-one binary masks now proves exactly 156 throughout this wider family. We also prove that the ten-XOR gap at 59 and 61 ANDs survives this enlargement. Arbitrary decompositions outside the two-level library remain unclassified. [Proof and assumptions](review/README.md).

## Reproduce

From this directory run `sh check.sh` with Python 3.10+ and a C++17 compiler that provides bits/stdc++.h. The verification does not require numerical solvers. Use `python3 plot.py` with Matplotlib, NumPy and Lato to regenerate the optional chart. The original matrix enumeration lives in ../f2. Run `sh ../f2/run.sh` to regenerate the 36 identities and matrix witnesses. No executable in this package formalizes the abstract duality proof.

## Next falsifiable targets

* Can one evaluate an explicit additive monotone giving 33 or more on W⁴ while preserving 3 on W? The existence proof alone cannot do this computationally.
* Is R(W⁴) at least 35? That would make 103 products beat even independent four-factor recursion at five factors.
* Can a natural sequence of separated bilinear maps have unbounded vertical gap at actual Pareto points? Distinguish this from the easier case of a gap between attainable budgets.
