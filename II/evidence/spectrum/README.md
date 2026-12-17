# A finite three-subspace witness for grouped W powers

Research note • 17 December 2026 • Preliminary deductions, no priority claim

**Result.** The ordinary three-leg rank of the fourth grouped W power is at least **34**, strengthening the 33 obtained from the single radical-power inequality used previously. We also get **72** for the fifth and **146** for the sixth. The lower bounds add across arbitrary batches even if algorithms mix jobs. A computable superadditive monotone gives the certificates. One exactly additive restriction-monotone functional dominates them all, by a separate existence proof. We do not give an effective formula for that extension.

## 1. The finite test

Let T be a trilinear form on A × B × C. A restriction precomposes T with three linear maps. Work over a fixed field. A certificate consists of subspaces U ⊂ A, V ⊂ B, Z ⊂ C satisfying four conditions.

1. No nonzero u in U annihilates B × C.
2. For every complement A′ of U, no nonzero v in V annihilates A′ × C.
3. For every pair of complements A′ of U and B′ of V, no nonzero z in Z annihilates A′ × B′.
4. T vanishes on U × V × Z.

A vector annihilates a pair when the resulting bilinear form vanishes identically there. Let S(T) maximize dim U + dim V + dim Z over certificates. The leg order is fixed.

**Rank bound.** In any decomposition into products of three linear forms, the first-leg forms on U span U* by condition 1. Select dim U independent ones. Their common kernel is a complement A′, and restriction to A′ kills all those terms. By condition 2 the remaining second-leg forms on V span V*. Choose dim V more terms and restrict to their common kernel B′. Condition 3 forces the remaining third-leg forms on Z to span Z*. Thus R(T) ≥ S(T). This is sequential substitution. Condition 4 is unnecessary for this step.

**Normalization and monotonicity.** The size-d diagonal has S=d by the rank bound and U=A, V=Z=0. To pass from a restricted tensor to the parent, send the certified subspaces through the restriction maps. Each map is injective there by conditions 1–3. The preimage of a complement of the image of U is a complement of U by the direct-sum decomposition in the target and injectivity on U. Likewise for V. Test on images of these preimages to prove conditions 1–3 in the parent. Condition 4 passes directly.

**Superadditivity, including oblique complements.** Sum two certificates. For any global complement of U₁⊕U₂, take its vectors whose classes modulo U₁⊕U₂ are supported in the ith summand. Project those vectors back to that summand. This gives a complement of Uᵢ, with discarded coordinates in the other U. Test v using a third-leg vector supported on the chosen summand. Condition 2 follows. For condition 3 do the same for both complements. On a pair of lifted vectors the foreign coordinates lie in the other U and V. Their contraction with the foreign z vanishes by condition 4. Hence each zᵢ vanishes separately by condition 3 in its summand. Conditions 1 and 4 are immediate. Thus S(T⊕T′) ≥ S(T)+S(T′).

This is finite enumeration over finite fields. For complex tensors with algebraic coefficients it is decidable by quantifier elimination in algebraically closed fields, enumerating dimension triples and writing the conditions on bases as field formulas. Neither algorithm is asserted to be cheap.

## 2. Weighted subset certificates

Use the algebra on square-free monomials x_I indexed by subsets of [k], with x_i²=0. The form T(f,g,h) extracts the coefficient of the full monomial in fgh. This is W^k with the three legs grouped. Pairing via the full monomial is nondegenerate, pairing each subset with its complement.

Give variables positive integer weights, extended additively to subsets. Fix thresholds a,b>0. Let P,Q consist of subsets of weight respectively below a and below b. Let H be the family of all disjoint unions I∪J with I in P and J in Q. Use

    U = span of x_I for I outside P
    V = span of x_J for J outside Q
    Z = span of x_([k] minus S) for S in H.

Then S(W^k) ≥ 2·2^k − |P| − |Q| + |H|.

Condition 1 follows from the pairing and the unit. Every complement A′ contains a lift 1+u of the unit with u nilpotent. Multiplication by this lift is invertible, proving condition 2. For condition 3 choose one decomposition I∪J for each S in H. Lift x_I,x_J through arbitrary complements. Their product equals x_S plus terms of strictly greater weight, since each correction uses a strictly heavier monomial. On the H coordinates the products form a unit triangular matrix in weight order, with zero off-diagonal entries at equal weights. This proves condition 3. For condition 4 a disjoint union from the two excluded families has weight at least a+b, whereas every member of H has weight below a+b. All four properties are field independent.

**Fourth power by hand.** Give x₁,x₂ weight one and x₃,x₄ weight three. Take a=3 and b=4. P consists of four light subsets. Q adds the two singleton heavy subsets. H consists of the twelve subsets with at most one heavy element. The dimensions are 12,10,12, giving 34. For k=3 weights (1,2,2) and thresholds (2,3) give 6+4+6=16, recovering the [known exact rank over C, Zuiddam Theorem 12](https://arxiv.org/pdf/1504.05597) with its upper bound.

**A closed family.** Let B(k,r) count subsets of size ≤r. For r≥1 and k≥2r+1, give r special variables weight r+2 and the rest weight r+1. Take a=(r+1)², b=a+1. Since r(r+2)=a−1, P consists of all subsets of size ≤r. Q adds precisely the size-(r+1) subsets of ordinary variables. H is all subsets of size ≤2r+1. Subsets of size ≤2r split into parts of size ≤r, and every size-(2r+1) subset contains at least r+1 ordinary variables. Therefore

    S(W^k) ≥ 2·2^k − 2 B(k,r) − binomial(k−r,r+1) + B(k,2r+1).

Equal weights one and a=b=r+1 give 2·2^k − 2 B(k,r) + B(k,2r), the earlier [Bläser radical bound in Zuiddam, Theorem 4](https://arxiv.org/pdf/1504.05597). We improve that particular bound, without claiming to improve every result in the literature.

| k | Best equal-cut radical bound | Best named certificate |
|---:|---:|---:|
| 1 | 3 | 3 |
| 2 | 7 | 7 |
| 3 | 15 | 16 |
| 4 | 33 | 34 |
| 5 | 68 | 72 |
| 6 | 141 | 146 |
| 7 | 297 | 308 |
| 8 | 601 | 637 |
| 9 | 1,230 | 1,279 |
| 10 | 2,544 | 2,629 |

Run `python3 weighted.py` for values to k=30 and direct subset checks for k≤9. These are lower bounds, not a maximization over all subspaces.

## 3. An additive extension exists

There is a single normalized, exactly direct-sum additive, restriction-monotone functional f with f(T) ≥ S(T) for all T. Here is a separation proof adapting the ordered-monoid method in [Fritz, Theorem 8.24](https://arxiv.org/abs/1504.03661).

Seek such values in the compact product of intervals [0,R(T)] indexed by tensors. Each constraint is closed. If infeasible, some finite subsystem is infeasible. The interval bounds follow from 0 ≤ T ≤ D_R(T), additivity and f(D₁)=1, so include their finite derivations. Introduce one variable per tensor, with formal bracket [T]. Rational Farkas duality gives a nonnegative combination of restriction differences [B]−[A] for A≤B, plus nonnegative multiples of [T] with lower bounds S(T), equal to n[D₁] modulo additivity, with the combined lower bounds strictly above n. Clear denominators. Combining terms in the Grothendieck group of direct sum gives

    n[D₁] = [B]−[A]+[V],   A≤B,   S(V)>n,

where V is a sum of targets and superadditivity gives the strict inequality. The integer n is nonnegative by applying a flattening rank. Group completion supplies a tensor Z so D_n⊕A⊕Z is isomorphic to V⊕B⊕Z. Thus V⊕C ≤ D_n⊕C with C=A⊕Z. Reuse C to get m·V⊕C ≤ D_(mn)⊕C for every m. Then mS(V) ≤ R(m·V) ≤ mn+R(C), impossible for large m. This proves the assertion.

In particular over C one additive monotone has f(W)=3, f(W²)=7, f(W³)=16 and f(W⁴)≥34 simultaneously. The explicit superadditive witness gives all the rank certificates without this extension. Whether S itself is additive in general remains unresolved here.
