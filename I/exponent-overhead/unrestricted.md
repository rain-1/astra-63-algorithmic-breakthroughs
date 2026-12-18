# Three exponent trade-offs with different quantifiers

Research notes, 17 December 2026. These are elementary derivations, not claims of priority. All logs are base two. No complexity conjecture is assumed.

## 1. Actual gates, arbitrary circuits

Use all 16 two-input Boolean gates, free fanout and free constants. For n ≥ 16 put m = floor(sqrt(log n)) and s = n 2^m. Let f_n be the first n-bit Boolean function in binary-reflected Gray order of its truth table whose minimum circuit size S(n) exceeds s. For smaller n use the first projection. This family is computable by finite exhaustive enumeration.

Existence: pad to s gates, putting the output last, using a projection if needed. At most [16(n+s+2)^2]^s descriptions suffice. Their binary logarithm is at most n²(6+4 log n) < 2^n for n ≥ 16. Indeed s ≤ n², n+s+2 ≤ 2n², and the last inequality holds at 16 with the right side growing faster (the ratio of successive left sides is below 2). The Gray order starts at zero. Adjacent functions differ on one input. Given a circuit for the predecessor, AND the required literals using n−1 gates (each two-input truth table may negate its inputs internally), then XOR the point indicator with the old output. Thus

    n 2^m < S(n) ≤ n (2^m+1).

In particular every circuit, including circuits with arbitrary wiring, cancellations, and sharing, obeys the lower bound. There is no restriction to a decomposition family. The witness for the upper bound can be found by exhaustive search, with no efficient uniformity claim.

Define C(e) = sup_n S(n)/n^(1+e). This is also the infimum over all exact circuit families of the corresponding worst ratio: a minimum circuit may be selected independently at every n. For 0 < e ≤ 1/4,

    2^(1/(4e)−e/4) < C(e) ≤ 2^(1/(4e))+1.

Proof: maximize m−e m² and use n ≥ 2^(m²). For the lower bound choose m nearest to 1/(2e), n = 2^(m²). Thus log C(e) ~ 1/(4e). This is a concave-envelope calculation. The maximizing scale has log n near 1/(4e²). The finite numerical lower bound holds even for circuits allowed to change strategy with n. It is a normalized envelope, not a penalty specific to choosing a faster design. The same optimal family realizes every relaxed exponent.

## 2. Genuine algorithm choice, all deterministic programs

Fix an efficient universal deterministic multitape Turing machine U with separate read-only program and input tapes, finitely many work tapes, and standard efficient simulation of each fixed multitape machine with at most logarithmic overhead. The program tape holds a finite binary string followed by blanks. Measure steps of U. This also transfers the exponent statement to ordinary multitape descriptions by a fixed efficient compiler, with the corresponding description-length conversion.

For each integer i ≥ 1 use budget b_i = 2^i. Use canonical test strings of lengths n=2^t, t≥1. Their format is 1^i 0 1^l 0 p followed by zero padding, where p has l bits, l ≤ b_i, and 2i+2l+2 ≤ t. For fixed (i,p) there are infinitely many such tests, at most one per t. Use zero outside this format. For an eligible test, call it timely if U(p,x) gives a bit in at most floor(n^(1+1/i)) steps.

Define L to be zero except on the FIRST timely test for each pair (i,p), where it is the complement of that answer. If no timely test exists there is no exception.

Decidability: check this and all earlier eligible tests by bounded simulation, never querying a halting oracle. The clock is floor of the ith root of n^(i+1), computed with polylogarithmic bit work since i ≤ log n. U is fixed, so an ordinary multitape machine simulates its steps directly with a clock. The sum over earlier lengths is geometric. Time on level i is O(n^(1+1/i) polylog n), with uniform constants; running the decider on U costs at most another logarithmic factor. Malformed inputs take O(n polylog n).

Lower bound: a correct p with length at most b_i cannot have even one timely test at level i. The first would contradict correctness. Hence on every sufficiently large power-of-two length it takes more than n^(1+1/i) steps on its own test. Its limsup log-time exponent is at least 1+1/i.

Upper bound: fix J. There are finitely many pairs in levels i ≤ J and at most one exceptional string per pair. Hardwire the finite set of exceptions with answer one. A finite automaton can check membership in this fixed list in linear time. Use that rule on the first J levels and bounded simulation on remaining levels. This gives O_J(n^(1+1/(J+1)) polylog n) time. Existence is nonconstructive in J. The exceptions are not assumed effectively obtainable uniformly. The base decider is explicit and short. The infimum exponent is 1, unattained by any finite correct program.

For 0 < e < 1, i=ceil(1/e)−1 gives 1/i > e. Every program with limsup exponent ≤1+e has more than 2^i bits. Equivalently it requires more than 2^i bits even to achieve O(n^(1+e)) time. Programs achieving the latter do exist by taking J sufficiently large. More steeply growing budgets work if eligibility can be checked efficiently. This measures stored description, not per-call running time. If one charges one unit per program bit plus work, testing at input size one makes the same lower bound apply to the charged all-size factor. Such charging is optional and is not an ordinary runtime theorem.

The quantifier distinction is essential. For any fixed input cutoff, a conventional multitape machine with freely enlarged finite control can hardwire all answers below that cutoff and switch to a chosen fast algorithm above it. No asymptotic exponent can force that machine to be slow on one preselected finite range solely because of its exponent.

## 3. A criterion for closing the W gap

Work over C. Put R_k = R(W^⊗k) with the three legs grouped and d_k = log(R_k/2^k). Let B(e) be the smallest total gate count of a separated bilinear circuit of some power k with log(r)/k ≤ 1+e, where r counts its products. See W-proof.md for the model. The lower bound R_k ≥ 2^(k+1)−1 gives d_k ≥ log(3/2) = a > 0. Let K(e) be the first k with d_k ≤ ek. Then

    K(e) ≤ log B(e) ≤ (2+e)K(e)+O(1).

The left inequality counts products. For the right, implement the rank decomposition densely using at most 3·2^k r + r gates. Consequently log B(e) = Θ(1/e) if and only if there exist constants D ≥ 1 and M such that for all sufficiently large real x some integer k in [x,Dx] satisfies R_k ≤ M·2^k.

Forward: K(e) ≤ C/e. Set e = a/x. Then x ≤ K(e) ≤ Cx/a and d_K ≤ C. Reverse: take x = max(1,log M)/e. The supplied k has d_k ≤ ek and k=O(1/e). The lower bound is automatic. Equivalently it suffices to find bounded normalized ranks on an unbounded sequence with bounded ratios between successive indices. No uniform bound on all powers is needed.

Quantitative upper bound with an explicit fast linear implementation: specialize x_i² = t x_i for each variable and multiply multilinear polynomials at k+1 distinct nonzero t. Each output coefficient is polynomial of degree ≤k in t; interpolate its value at zero to obtain subset convolution. At each t evaluate on {0,t}^k by a weighted subset zeta transform, multiply pointwise, and invert. Each of the three transforms uses k 2^k/2 weighted binary additions. Scalar weights are free on wires. Including interpolation gives

    r = (k+1)2^k
    G ≤ 2^k [(k+1)(1+3k/2)+k].

Thus with u=log(1/e), log B(e) ≤ (u+log u+o(1))/e. For example choose k=ceil((u+log u+3 log u/u)/e) for sufficiently large u, giving log(k+1) ≤ ek. The gate factor costs only O(log k) in the logarithm. This sharpens the leading coefficient from using a dense rank implementation, but leaves the logarithmic gap open.

The same circuit directly disproves exponential normalized all-gate overhead for unrestricted size-by-size W circuits: at input length N=2^k its gate count is O(N log² N), hence sup_k G_k/N^(1+e) = O(e^−2). A large fixed recursive block and a large normalized implementation cost are distinct.

## Related primary sources

- M. Blum, Size of machines, 1967. https://www.cs.cornell.edu/courses/cs6110/2015sp/docs/Blum-Size-Theorem.pdf
- F. Hennie and R. Stearns, Two-tape simulation of multitape Turing machines, 1966. https://www.cs.toronto.edu/tss/files/papers/HennieStearns66.pdf
- J. Zuiddam, A note on the gap between rank and border rank. https://arxiv.org/abs/1504.05597
- S. Canino, A. Casarotti, P. Santarsiero, A new bound on the rank of tensor product of W-states. https://arxiv.org/abs/2512.05828
- W. Zhu and P. Nie, The exact partially symmetric rank of products of W-states, November 2026 manuscript, proof sketch at https://katewenqizhu.github.io/assets/pdf/tensor-rank/2026-11/tr29-sketch.pdf . The per-factor symmetry constraint is stronger than grouped three-leg rank.
