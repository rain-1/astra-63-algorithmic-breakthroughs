# What survives if one drops multiplicativity?

Research working note, 17 December 2026. The arguments below are self-contained except for the cited W rank estimates. No priority claim is made.

**Finding.** There are two distinct ways to amortize tensor rank. Multiplying tensor powers gives asymptotic rank. Batching independent copies by direct sum gives another rate, characterized exactly by additive monotones. For W these rates are **2 and 3**, respectively. An explicit affine-space witness sees the latter value. A tunable relaxation of superadditivity gives an exact dual interpolating from the direct-sum rate to ordinary rank, and a finite set of simultaneously feasible lower bounds.

## Setup

Over a fixed field consider finite three-tensors up to local changes of coordinates, with zero-dimensional padding ignored. Write A ≤ B if A is obtained from B by linear maps on the three legs. Write D_d for the diagonal tensor of size d, m·T for a direct sum of m copies, and T^k for a tensor power with corresponding legs grouped. Rank R(T) is the least d with T ≤ D_d. Scalar products in an exact bilinear algorithm are the unit here. No assertion is made about time or additions. Local maps compose and respect direct sums.

Ordinary spectral points preserve direct sums and products, are normalized by f(D_d)=d and are monotone for ≤. Multiplicativity forces f(T) ≤ R(T^k)^(1/k) for every k. For W this caps any such witness at 2. [Christandl, Vrana and Zuiddam](https://arxiv.org/abs/1709.07851) describe the classical setting. We will drop the product axiom and measure the effect.

## 1. A concrete finite witness

Choose a fixed first leg. Contracting it with all covectors gives a linear space S(T) of matrices. Define

    A(T) = max over nonempty affine flats F in S(T) of
           dim(F) + min over X in F of matrix_rank(X).

Singletons and the whole space are allowed. Dimensions are affine dimensions. The maximum is attained since the objective takes bounded integer values.

**Proposition.** A is monotone under restriction, normalized on D_d, and additive under direct sum. In particular A(T) ≤ R(T).

* Restriction first passes to a subspace of slices and then applies a common row and column map. Lift each affine flat in the image by a linear section on that subspace. The dimension is unchanged and matrix ranks cannot decrease in the lift.
* In the diagonal slice space, any affine flat of dimension b has b coordinates with full projection. Set those coordinates equal to zero to get rank at most d−b. Taking the whole space attains d.
* The slice space of a direct sum consists of pairs of blocks, with ranks adding. Products of two optimal flats prove the lower inequality. For the upper inequality project any affine flat to the first block. Choose a matrix of least rank in the projection and then a matrix of least rank in its fiber. Projection and fiber dimensions sum to the original dimension. Their two witness bounds therefore bound the full flat.

The witness is related to matrix-slice substitution lower bounds, e.g. [Alexeev, Forbes and Tsimerman](https://arxiv.org/abs/1102.0072). Taking a maximum over three possible legs need not preserve additivity. Keep the leg fixed.

**Computing A on W powers.** Up to permutations on output coordinates, W^k represents multiplication in the algebra of square-free polynomials with x_i²=0, of dimension N=2^k. Take the first input leg. Multiplication by an element with constant coefficient one is invertible since the other terms are nilpotent. These matrices form an affine flat of dimension N−1. This gives 2N−1. Conversely a proper flat has dimension at most N−1 and minimum rank at most N, while the full space contains zero. Thus

    A(W^k) = 2^(k+1)−1.

| Object | A | Tensor rank | Asymptotic rank |
|---|---:|---:|---:|
| D_d | d | d | d |
| W | 3 | 3 | 2 |
| W² | 7 | 7 | 4 |
| W³ | 15 | 16 by [Zuiddam, Theorem 12](https://arxiv.org/pdf/1504.05597) | 8 |
| W⁴ | 31 | 33 to 40, see [construction](../tensors/README.md) | 16 |

The numerical table is over the complex numbers. For W² use the following seven-product construction over the complex numbers. Change variables to u=x+y, v=x−y, w=xy in C[x,y]/(x²,y²). Then u²=2w, v²=−2w, uv=uw=vw=w²=0. For inputs a+bu+cv+dw and e+fu+gv+hw use ae, bf, cg, (a+b)(e+f), (a+c)(e+g), ah, de. These recover ae, af+be, ag+ce, ah+de+2bf−2cg.

For every i,j≥1, the product defect on these powers is exactly

    A(W^i) A(W^j) − A(W^(i+j)) = 2(2^i−1)(2^j−1).

Thus additivity plus monotonicity retains information excluded by exact multiplicativity. This specific witness saturates at 2N−1. In particular optimizing affine slices alone cannot prove R(W⁴) ≥ 33. The latter follows from [Zuiddam, Theorem 4](https://arxiv.org/pdf/1504.05597) with m=2 and N=16.

## 2. Which quantity do all additive witnesses recover?

Define R_plus(T)=inf_{m≥1} R(m·T)/m. This is a limit by subadditivity. It permits common linear operations across independent inputs to the batched problem. Let F be all real, normalized, additive, restriction-monotone witnesses, with no product axiom.

**Theorem.** R_plus(T) = max_{f in F} f(T).

This is an application of ordered-monoid regularization, in the spirit of [Fritz, Theorem 8.24](https://arxiv.org/abs/1504.03661). The proof below is included to make catalyst accounting explicit.

*Upper bound.* m f(T) ≤ R(m·T).

*Lower bound.* Seek values x_A satisfying additivity, monotonicity, x_0=0, x_{D_1}=1 and x_T≥q for any rational q<R_plus(T). Put all variables in [0,R(A)] since the interval conditions already follow from the other constraints. Product compactness reduces feasibility to any finite set. Replace any interval conditions, including the upper bound, by their finite derivations from 0≤A≤D_{R(A)}, and express diagonal values through D_1. A feasible normalized assignment without x_T≥q is a flattening rank.

If a finite system cannot reach q, finite linear programming duality, with rational data, gives a rational bound b<q and represents b[D_1]−[T] as a nonnegative rational combination of restriction differences [B]−[A] (A≤B), modulo additivity relations. Indeed the primal maximizes x_T with homogeneous constraints except x_{D_1}=1. Clear denominators. In the group completion of the direct-sum monoid this reads

    n[D_1] − m[T] = [B] − [A],    A≤B,   n/m=b,   m>0.

Group completion means D_n ⊕ A ⊕ Z is isomorphic to m·T ⊕ B ⊕ Z for some Z. Hence m·T ⊕ C ≤ D_n ⊕ C with C=A⊕Z. Reusing C gives t m·T ⊕ C ≤ D_(tn) ⊕ C for every t. Discard the final catalyst for R(tm·T) ≤ tn+R(C). Dividing by tm and taking t to infinity contradicts b<R_plus(T). Thus each q is feasible and compactness gives the endpoint. Zero T is immediate.

**A strict gain over A.** The direct sum of m multiplication tensors is the multiplication tensor of the product algebra. The dimensions of all radical powers scale by m. Hence the same Bläser lower bound L_k used in the parent W note scales to mL_k for R(m·W^k). Therefore R_plus(W⁴)≥33 and some additive witness beats A(W⁴)=31. More generally R_plus(W^k)≥(3−o(1))2^k. This existence argument need not produce one witness optimizing every k.

## 3. A tunable rank dual and the exact joint lower-bound region

Fix δ≥0. Consider all real monotones normalized on D_d that satisfy

    f(X⊕Y) ≥ f(X)+f(Y)−δ.

We impose no opposite inequality and no product axiom. Call this class F_δ. Let T_1,…,T_s be nonzero targets. A vector v is simultaneously certified if one f in F_δ satisfies f(T_i)≥v_i for every i.

**Theorem.** The certified region is exactly the intersection of the following half-spaces, one per nonempty multiset of targets with multiplicities m_i, total count m.

    sum_i m_i v_i ≤ R(⊕_i m_i·T_i) + (m−1)δ.

*Necessity* follows by combining the m targets and applying the rank bound.

*Diagonal lemma.* R(X⊕D_d)=R(X)+d. For d=1 take a shortest decomposition with products a_i⊗b_i⊗c_i. Choose one term whose first factor has nonzero new coordinate. Send the new first-leg basis vector to a vector of the old space so as to kill that factor, fixing the entire old space. Project away the extra coordinates on the other two legs. This leaves X with at least one term removed. Induct, using the trivial separate upper bound.

*Sufficiency.* For every X define f(X) as the largest score

    d + sum_i m_i v_i − max(m−1,0)δ

among packs D_d ⊕ (⊕_i m_i·T_i) ≤ X. The empty pack is allowed. All multiplicities and d are bounded by a flattening rank of X, since every target is nonzero. The displayed half-spaces and diagonal lemma ensure every pack scores at most R(X). Thus f(D_d)=d by packing that diagonal alone. Monotonicity follows by composition. Combining optimal packs loses at most δ, so f is in F_δ, and one target alone certifies each v_i. This completes the proof.

**Single-target consequence.**

    max_{f in F_δ} f(T) = inf_{m≥1} (R(m·T)+(m−1)δ)/m.

The right side is a nondecreasing concave function of δ. At zero it equals R_plus(T). At δ≥R(T) every numerator is at least R(T)+(m−1)R(T)=mR(T) since m·T restricts to one copy, and m=1 gives equality. The smallest δ attaining one-shot rank is exactly

    sup_{m≥2} (mR(T)−R(m·T))/(m−1).

For W and W² it is zero, by the affine witness. For general targets this dual is structural, not an algorithm for computing ranks. In particular plugging unknown ranks into the right side would be circular as a numerical lower-bound method.

## 4. A finite, independently checkable obstruction to multiplicativity

Global supermultiplicativity f(X⊗Y)≥f(X)f(Y) already forces f(W)≤2 by iteration, even without additivity. If only powers through K≥1 are used, the explicit decomposition of [Canino, Casarotti and Santarsiero](https://arxiv.org/abs/2512.05828) instead gives

    f(W) ≤ min_{1≤k≤K} [2^(k−1)(k+2)]^(1/k).

If supermultiplicativity is relaxed by a constant divisor D≥1 per product, then f(W)^k ≤ D^(k−1)R(W^k), forcing D≥3/2 for a witness with f(W)=3. The affine witness has ratio A(W^i)A(W^j)/A(W^(i+j)) approaching 2 when both grow. This distinguishes one-step finite defects from asymptotic tensor rank. No uniform defect bound on all tensors is asserted here.

## 5. One witness can see W and W⁴ at once

Here is a short argument exploiting the special shape of W. For every X, R(X⊕W)=R(X)+3. Start from a rank decomposition and label the new basis on each leg by e₀,e₁. Pick a term with nonzero e₁ coefficient on its first leg. A distinct term with nonzero e₁ coefficient on its second leg must exist. Otherwise contracting the first two legs with their e₁ coordinate covectors would leave exactly one nonzero term, whereas the result must be zero. A third term distinct from these two has a nonzero projection on the new third-leg space, since projecting all three legs to the new spaces gives W of rank three.

Fix all old spaces. On the first two legs send e₀ to zero and choose the image of e₁ in the old space so as to kill the corresponding chosen factor. This kills W since every summand contains e₀ on at least one of the first two legs. On the third leg choose a map to the old space killing the third selected factor while fixing the old coordinates. Together these maps preserve X while removing three terms. The reverse inequality is immediate.

Consequently R_plus(W⊕T)=3+R_plus(T) for any T. Maximize on W⊕T in Section 2. The resulting additive monotone simultaneously has f(W)=3 and f(T)=R_plus(T). In particular one such witness has f(W⁴)≥33. Finding an explicit computable formula for this simultaneous witness remains open here.
