# One extra product for grouped W powers

Working derivation, 17 December 2026. No claim of priority. The previous [minimum-product proof](proof.md) fixes the conventions. These arguments use complex scalars and count products of linear forms with arbitrary linear processing free.

## Result

Put $N=2^k$ and let $T$ be multiplication in the square-zero algebra $\mathbb C[x_1,\ldots,x_k]/(x_i^2)$. The coordinate $e_A$ represents $\prod_{i\in A}x_i$. Complementing the output makes this the symmetric tensor of ordered partitions, the grouped power of $W$. For
$S=\sum_{j=1}^r a_j\otimes b_j\otimes c_j$ let
$$
M=\sum_j\|a_j\|_2\|b_j\|_2\|c_j\|_2,\qquad
d(S,T)=\max_A\|S(e_A,\cdot)-T(e_A,\cdot)\|_{2\to2}.
$$
Write $m_{k,r}(\delta)$ for the infimum of $M$ at error at most $\delta$ with at most $r$ terms. An output permutation preserves both quantities. All asymptotics below take $\delta$ to zero at fixed $k$.

* With $N$ products the previous proof gives $m_{k,N}\sim \delta^{-k/2}$.
* With $N+1$ products we obtain $m_{k,N+1}=\Omega_k(\delta^{-(k-1)/3})$ for $k\ge2$, with no restrictions on the terms.
* At $k=2$ we construct $m_{2,5}\le(1+o(1))\delta^{-4/5}$. Hence $m_{2,5}/m_{2,4}=O(\delta^{1/5})$. This proves a strict improvement in the exponent. It does not prove that $4/5$ is optimal.

The distinction can be phrased without assuming a limiting exponent. For $k=2$ the liminf and limsup of $\log m_{2,5}/\log(1/\delta)$ are both in $[1/3,4/5]$, strictly below one. At $k=1$ the third product gives the exact three-term expansion of $W$.

## A five-product filter

In the symmetric coordinates label the empty set, two singleton sets, and full set by $0,1,2,3$. Write $e_{abc}=e_a\otimes e_b\otimes e_c$ and let $\operatorname{orb}$ denote the sum of the **distinct** permutations of a triple. Then the target is $\operatorname{orb}(003)+\operatorname{orb}(012)$.

Put $z=\delta^{1/5}$ and for each fifth root of unity $u$ define
$$
v_u=e_0+z^3u e_1+z u^2e_2+z^4u^3e_3 .
$$
A direct identity gives
$$
\frac{1}{5z^4}\sum_{u^5=1}u^{-3}v_u^{\otimes3}
=T+\delta\big(e_{111}+\operatorname{orb}(233)\big)
$$
in the complemented coordinates. The filter retains triples whose labels sum to $3\bmod5$. These are precisely $003,012,111,233$ up to permutation. The first two have $z$-degree four and the other two degree nine. Every first-index error slice is zero or a partial permutation times $\delta$, so the error is exactly $\delta$. The mass is
$$
\delta^{-4/5}(1+\delta^{2/5}+\delta^{6/5}+\delta^{8/5})^{3/2}.
$$

The $4/5$ is optimal **within this particular monomial filter**. Give the two singleton coordinates exponents $a,b$ of $\delta$. Equal target weights force the full-set exponent $a+b$ with empty-set exponent zero. The two errors require $2a-b\ge1$ and $a+2b\ge1$. The positive weights $1/5$ and $3/5$ give $a+b\ge4/5$. Equality holds at $(3/5,1/5)$.

## Arbitrary decompositions with one surplus dimension

Here is the reason a single extra product cannot remove all divergence. All constants implicit in $O(\cdot)$ depend only on $k$. We use $S(x)$ for the matrix $S(x,\cdot)$ and $L_x$ for exact multiplication by $x$. Write $U_i=L_{x_i}$.

### Normalize the unit slice

It suffices to consider $N+1$ nonzero terms, by the previous result for $N$. Pick an algebra element $h$ of norm one with both $|h_\varnothing|$ and all $|a_j(h)|/\|a_j\|$ bounded below by a positive constant depending only on $k$. Indeed finitely many proper hyperplanes cannot cover the unit sphere. The maximum over the sphere of the minimum of these finitely many absolute values is positive and continuous in the normalized forms, and their parameter space is compact. Thus $L_h$ and $S(h)$ have uniformly bounded inverses for small enough $\delta$, since $h$ is a unit and $\|S(x)-L_x\|\le\sqrt N\delta\|x\|$.

Define $F$ with columns $a_j(h)c_j$, $G$ with rows $b_j S(h)^{-1}$ and
$$
D_i=\operatorname{diag}_j\frac{a_j(hx_i)}{a_j(h)}.
$$
Then $FG=I$, all diagonal entries are uniformly bounded and $X_i=FD_iG=S(hx_i)S(h)^{-1}=U_i+O(\delta)$. In the basis of $\mathbb C^{N+1}$ given by the columns of $G$ and one vector spanning $\ker F$, the commuting $D_i$ take the form
$$
\widehat D_i=\begin{pmatrix}X_i&u_i\\v_i&s_i\end{pmatrix}.
$$
Here $u_i$ is a column and $v_i$ a row. The scalar $s_i$ is bounded by the trace identity. The basis may be arbitrarily ill-conditioned. All estimates below are on the indicated blocks, without assuming a bounded basis change.

### Remove the common leakage from all but one direction

If some $v_i$ is nonzero, scale the last basis vector to make $\max_i\|v_i\|=1$. Choose an index $p$ attaining this maximum and a unit vector $w$ with $v_p w=1$. Commutativity in the upper-left block gives
$$
u_i v_p-u_p v_i=-[X_i,X_p]=O(\delta).
$$
Thus for $i\ne p$, taking $\alpha_i=v_iw$, the matrices $E_i=\widehat D_i-\alpha_i\widehat D_p$ have the form
$$
E_i=\begin{pmatrix}Y_i+O(\delta)&O(\delta)\\O(1)&\sigma_i\end{pmatrix},
\qquad Y_i=U_i-\alpha_iU_p,\qquad Y_i^3=0 .
$$
The last identity follows from commuting square-zero generators. The coefficients $|\alpha_i|\le1$. If all $v_i=0$, choose $p$ arbitrarily and $\alpha_i=0$, and scale the last basis vector small enough that all $u_i$ are $O(\delta)$. The same conclusion holds. In either case the first block column of $\widehat D_p$ is bounded, although its last column need not be.

### At most one joint eigenvector is exceptional

Put $r=\delta^{1/3}$. In the simultaneous eigenbasis inherited from the original diagonal matrices, all but at most one index $j$ satisfy
$$
|\lambda_{ij}|\le C_k r\qquad(i\ne p)
$$
where $\lambda_{ij}$ is the eigenvalue of $E_i$ on index $j$. Here are details to ensure the same exceptional index works in every direction.

**A cancellation in the Schur complement.** Write $A_i=Y_i+O(\delta)$, $u'_i=u_i-\alpha_i u_p$ and $v'_i=v_i-\alpha_i v_p$ for the other three blocks of $E_i$. We need the improved estimate
$$
\|v'_i A_i^2\|=O(|\sigma_i|+\sqrt\delta).
$$
The lower-left block of the original commutation relation gives
$$
v_i U_p-v_p U_i=s_p v_i-s_i v_p+O(\delta).
$$
Right-multiplying separately by $U_i$ and $U_p$ shows that both $v_i U_i U_p$ and $v_p U_i U_p$ are $O(|s_p|+|\sigma_i|+\delta)$, since $s_i=\sigma_i+\alpha_i s_p$. If $|s_p|\le\max(\sqrt\delta,|\sigma_i|)$ this suffices. Otherwise multiply the same relation by $U_iU_p$. The left side vanishes, giving
$$
s_p v'_i U_i U_p=\sigma_i v_p U_i U_p+O(\delta).
$$
Now $v_p U_i U_p=O(|s_p|)$, so division gives the desired bound because $Y_i^2=-2\alpha_i U_iU_p$. This step prevents the extra row from introducing a fourth-root error scale.

**One exceptional eigenvalue per matrix.** On $|\lambda|=Kr$ for a sufficiently large fixed $K$, $A_i^3=O(\delta)$ and $\lambda^3 I-A_i^3$ has inverse of norm at most $2/|\lambda|^3$. In particular all eigenvalues of $A_i$ are inside the circle. Use the identity
$$
(\lambda I-A_i)^{-1}=(\lambda^2 I+\lambda A_i+A_i^2)(\lambda^3 I-A_i^3)^{-1}.
$$
On the circle this gives
$$
|v'_i(\lambda I-A_i)^{-1}u'_i|
\le C\delta\frac{|\lambda|+|\sigma_i|+\sqrt\delta}{|\lambda|^3}
\le \tfrac1{10}(|\lambda|+|\sigma_i|).
$$
Use radius $Kr$ if $|\sigma_i|\ge2Kr$ and $4Kr$ otherwise. In either case the last bound is strictly smaller than $|\lambda-\sigma_i|$. Scaling $u'_i$ continuously from zero to its actual value cannot move an eigenvalue across the circle, by the block determinant formula. There is therefore exactly one outside in the first case and none in the second. In the first case the outside eigenvalue is $\sigma_i+O_k(r)$ by taking traces, since $\operatorname{tr} A_i=O_k(\delta)$.

**The exceptions coincide whenever they matter.** For any two of these matrices,
$$
\sum_j\lambda_{ij}\lambda_{\ell j}=\operatorname{tr}(E_i E_\ell)
=\sigma_i\sigma_\ell+O_k(\delta),
$$
since the products of the $U$ matrices have trace zero and the upper-right blocks are $O(\delta)$. If their exceptional indices differ, the left side is at most $C_k(r|\sigma_i|+r|\sigma_\ell|+r^2)$ in magnitude. This is impossible if both scalar magnitudes exceed $Lr$ with $L$ sufficiently large depending only on $k$. All matrices with smaller scalar magnitudes have all eigenvalues $O_k(r)$ anyway. This proves the joint claim.

### A product which eliminates the exception

Let $\beta$ be the original eigenvalue of $D_p$ at the exceptional index, or zero if none. It is uniformly bounded. Form
$$
P=\left(\prod_{i\ne p}E_i\right)(\widehat D_p-\beta I).
$$
Every joint eigenvalue of $P$ has magnitude $O_k(r^{k-1})$. The exceptional one vanishes. Yet its upper-left block is
$$
P_{11}=\left(\prod_{i\ne p}Y_i\right)(U_p-\beta I)+O_k(\delta).
$$
Indeed all $E_i$ have bounded blocks and $O(\delta)$ upper-right blocks, and the rightmost factor contributes only its bounded first block column. Applying the leading operator to the empty-set vector, the full-set coefficient is one. Terms using $U_p$ twice vanish and the term involving $\beta$ has lower degree. Thus $\|P_{11}\|\ge1-O_k(\delta)$.

Returning to the original diagonal coordinates, $P_{11}=F\,\operatorname{diag}(\mu_j)G$ with $|\mu_j|=O_k(r^{k-1})$. The definitions of $F,G$ bound this norm by $C_k r^{k-1} M$. This proves the claimed lower bound. $\square$

## Limit of the construction

The naive extension assigning labels $1,2,4$ modulo nine to three bits and weights $7,5,1$ in powers of $z$ fails. The target weight is $13$ at label $7$. The unwanted triple of subset labels $(4,6,6)$ has label sum $16\equiv7$ and the same weight $1+6+6=13$. It survives with unit coefficient. The two-factor improvement therefore gives no general strict exponent drop by this extension. Tensoring the five-term filter with minimum-product approximations for the other factors uses $5\cdot2^{k-2}$ terms, exceeding $2^k+1$ for $k>2$.

This proof does not settle the exact five-term exponent, the best constant for general $k$, or whether one extra term strictly improves the exponent for each $k\ge3$. The checks in the accompanying script verify the finite identities, not the analytic lower bound.
