# The cost of approaching the W tensor

Working proof · 17 December 2026 · Complex scalars · All powers group corresponding legs

**Question.** Can pricing all three legs of subset convolution improve the $N\sqrt{\log N}$ lower bound for arithmetic gates? We get an obstruction to a broad class of proofs, and a sharp lower bound on a different resource. The latter measures how large the summands of an optimal-product approximation must be. These are working deductions, with no claim of priority.

## 1. The limit that a closed test must accept

Let $k\ge1$, $N=2^k$ and $W=e_{100}+e_{010}+e_{001}$. Complement the output index of $W^{\otimes k}$ to identify it with multiplication in
$\mathbb C[x_1,\ldots,x_k]/(x_1^2,\ldots,x_k^2)$.
With the standard orthonormal subset basis this is the bilinear map $T$ satisfying
$$
T(e_A,e_B)={\bf1}_{A\cap B=\varnothing}e_{A\cup B}.
$$
For $0<t<1$ replace $x_i^2=0$ by $x_i^2=t$. This gives
$$
T_t(e_A,e_B)=t^{|A\cap B|} e_{A\triangle B}.
$$
If $D_z e_A=z^{|A|}e_A$ and $z=\sqrt t$, then
$$
T_t(f,g)=D_z^{-1}\big((D_z f)*_{\rm XOR}(D_z g)\big).
$$
This is an identity for **both** variable inputs simultaneously. It follows from $|A|+|B|-|A\triangle B|=2|A\cap B|$.

Thus $T$ is in the closure of a single diagonal scaling orbit of XOR convolution. For any fixed Euclidean placement of the three legs, the prices of $T_t$ equal those of XOR convolution by invertible local maps. By [OpenAI, Euclidean geometry in the asymptotic spectrum of tensors, Lemma 2.1](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf), the price of $T$ cannot exceed this value. With distinct sites $S$ the latter price is $\delta(S)\log_2 N$, since the Walsh transform takes XOR convolution to the diagonal tensor. In the plane $\delta(S)$ is half the convex hull perimeter. The inequality persists if each index is copied to several sites in its subset basis, since each diagonal factor can be placed on just one copy. The diagonal-tensor evaluation itself need not hold after copying.

### A precise gate obstruction

Count binary weighted additions and products with free fan-out and output scalings. Let $B_k$ be the least size for which $T$ lies in the coefficientwise closure of circuits of that size computing bilinear maps. Three Walsh transforms and $N$ products compute $T_t$, with scalings absorbed into the maps. By [OpenAI, The logarithmic exponent of finite Fourier transforms, Theorem 1.1](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/paper.pdf),
$$
B_k\le O_\eta(N k^{1/2+\eta})\qquad(\eta>0).
$$
For the converse, fix the second input to all ones and linearize in the first input at zero in each approaching circuit. Propagating differentials uses at most one weighted linear gate per original gate. The resulting matrices $M$ approach subset zeta $Z$. With $P$ the subset complement permutation, $PZP=Z^\top$. The matrices $M\,{\rm diag}((-2)^{|S|})PMP$ therefore approach Walsh, by the one-bit factorization $U\,{\rm diag}(1,-2)U^\top=H_2$ for the lower triangular all-ones zeta matrix $U$. The robust lower bound in the same Fourier paper (§1, with both correction budgets zero) applies to the closure of these linear circuits, so $2B_k=\Omega(N\sqrt k)$. This uses [Zhao's zeta reduction, Proposition 5.2](https://doi.org/10.5281/zenodo.24544731) in the limit.

Consequently **the border gate exponent in $k$ is exactly $1/2$**. Any necessary condition on the target tensor for size $s$ whose acceptance set is closed also accepts every border-size-$s$ target. Such conditions alone cannot prove an exact gate lower bound $\Omega(Nk^{1/2+c})$ for any fixed $c>0$. The argument does not exclude a subpower improvement or the use of Euclidean prices inside a proof with an additional nonclosed step. It does not assert that the approximants give cheap exact algorithms.

## 2. The cost that diverges along the orbit

Write $L_A=T(e_A,\cdot)$ and measure error by the maximum slice operator norm
$$
d(S,T)=\max_{A\subseteq[k]}\|S(e_A,\cdot)-L_A\|_{2\to2}.
$$
For a rank-one expansion $S=\sum_{j=1}^N a_j\otimes b_j\otimes c_j$, interpret $a_j,b_j$ as linear forms and $c_j$ as an output vector. Define its mass
$$
M=\sum_j\|a_j\|_2\|b_j\|_2\|c_j\|_2 .
$$
This is the sum of the Frobenius norms of the rank-one tensors, invariant under redistribution of a term's scalar among its three factors. Fix the standard subset coordinates. Let $m_k(\delta)$ be the infimum of $M$ over expansions using at most $N$ terms with $d(S,T)\le\delta$. The unit slice is within $\delta<1$ of the identity, so fewer than $N$ terms are impossible.

**Theorem.** For $0<\delta<1$, set $q=(1+\delta)/(1-\delta)$ and $[x]_+=\max(x,0)$. Then
$$
(1-\delta)[2-q^k]_+(1-\sqrt\delta)^k
\ \le\ \delta^{k/2}m_k(\delta)\
\le\ (1+\delta)^{3k/2}.
$$
In particular $\lim_{\delta\downarrow0}\delta^{k/2}m_k(\delta)=1$ for every fixed $k$. Both bounds also converge to one when $k\sqrt\delta\to0$.

### Proof of the lower bound

Write $S_A=S(e_A,\cdot)$, $S_0=S_\varnothing$, and $a_{j,A}=a_j(e_A)$. Put $C=[c_1\ \cdots\ c_N]$ and let the rows of $B$ be $b_j$. Then $S_0=C\,{\rm diag}(a_{j,0})B$ is invertible. In particular both square matrices are invertible and every $a_{j,0}$ is nonzero. For singleton slices define
$$
X_i=S_{\{i\}}S_0^{-1}=C\,{\rm diag}(\lambda_{ij})C^{-1},\qquad
\lambda_{ij}=a_{j,\{i\}}/a_{j,0}.
$$
The same eigenbasis works for all generators, regardless of the structure of the expansion.

**Small eigenvalues.** Write $U_i=L_{\{i\}}$. We have $U_i^2=0$ and $\|U_i\|=1$. For an eigenvalue $\lambda$ of $X_i$ take a unit vector $v$ with $S_{\{i\}}v=\lambda S_0v$. Then
$\|(U_i-\lambda I)v\|\le\delta(1+|\lambda|)$.
Multiply by $U_i+\lambda I$ to obtain
$$
|\lambda|^2\le\delta(1+|\lambda|)^2,\qquad
|\lambda|\le\rho=\sqrt\delta/(1-\sqrt\delta).
$$

**Large joint product.** We have $\|X_i\|\le q$ and $\|X_i-U_i\|\le2\delta/(1-\delta)=q-1$. Telescoping bounds the distance between $X_1\cdots X_k$ and $U_1\cdots U_k$ by $q^k-1$. The latter product takes the unit vector of the empty set to the full-set vector and has norm one. Hence
$$
\|(X_1\cdots X_k)S_0\|\ge(1-\delta)[2-q^k]_+ .
$$
On the other hand the same matrix is
$$
\sum_j\bigg(\prod_i\lambda_{ij}\bigg)a_{j,0}c_j b_j .
$$
Its norm is at most $\rho^k M$. Combining the two estimates proves the claim. Only the empty and singleton slices were used. In particular we did not assume that the approximant is associative, symmetric, a tensor product, or obtained from any particular deformation.

### Matching construction

Use $T_t$ with $t=\delta$. For each fixed $A$, the output index $A\triangle B$ is a permutation of $B$. The error slice is a weighted permutation with largest absolute weight at most $\delta$, attained for a singleton intersection. Thus $d(T_\delta,T)=\delta$ exactly.

Walsh inversion gives one term for each sign vector $\sigma\in\{-1,1\}^k$. Its two input forms have coordinates $z^{|A|}\sigma_A$ with $\sigma_A=\prod_{i\in A}\sigma_i$, and its output vector has coordinates $N^{-1}z^{-|A|}\sigma_A$, where $z=\sqrt\delta$. The sum of the norms of these $N$ terms is
$$
(1+\delta)^k(1+\delta^{-1})^{k/2}
=\delta^{-k/2}(1+\delta)^{3k/2}.
$$
This proves the upper bound. $\square$

## 3. An exact algebraic consequence

Suppose $N$ products with polynomial factors in a parameter $z$ obey
$$
\sum_{j=1}^N a_j(z)\otimes b_j(z)\otimes c_j(z)
=z^d\big(T+O(z^\ell)\big)
$$
coefficientwise, for integers $\ell\ge1$, $d\ge0$. Then **$d\ge k\lceil\ell/2\rceil$**, and this is sharp. In particular the minimum approximation degree for a polynomial degeneration from the size-$N$ diagonal tensor is exactly $k$.

Indeed normalize by $z^{-d}$, absorbing this scalar on the output leg. The previous eigenvalue ratios are rational functions of $z$ and are $O(|z|^{\ell/2})$ by the square-zero estimate. Their orders of vanishing are integers, hence at least $\lceil\ell/2\rceil$ (or infinite if zero). The normalized mass is $O(|z|^{-d})$ because the polynomial factors are bounded near zero. The joint product times the unit slice tends to a nonzero matrix. Its expansion above forces $k\lceil\ell/2\rceil-d\le0$. Conversely set $m=\lceil\ell/2\rceil$, use Walsh inversion with $t=z^{2m}$ and multiply the output forms by $z^{km}$ to remove all negative powers. This attains the bound with error of order at least $\ell$.

This conclusion measures the leading order in a polynomial degeneration. It does not imply a minimum count of interpolation samples, a gate lower bound for exact circuits, or a precision requirement for every implementation.

## 4. Example and open issue

For $k=20$, $N=1,048,576$ and $\delta=2^{-40}$, the optimal mass is between $0.99998\,2^{400}$ and $1.00001\,2^{400}$. The target has Frobenius norm $3^{10}=59,049$. The disparity involves substantial cancellation in these coordinates. It is not a claim that one must spend $2^{400}$ gates or store 400 precision bits.

The key open step is surplus products. At $N+r$ terms, $C$ and $B$ are rectangular. Forming $S_i S_0^{-1}$ need no longer give a common diagonalization. Even the bound for $N$ terms cannot be transferred to exact circuits merely by taking a limit. A concrete next question is to characterize how much the mass exponent drops when a growing number of additional terms is allowed. This would quantify a finite trade-off invisible to closed prices.
