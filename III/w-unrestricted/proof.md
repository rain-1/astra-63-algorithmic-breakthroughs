# The price of a near-linear exponent for subset convolution

17 December 2026 · Working proof supplement to *When does a better exponent cost more?* · No priority claim

## 1. What is being priced?

Write $N=2^k$. On arrays indexed by subsets of $[k]$, the map is
$$
(f*g)(S)=\sum_{A\subseteq S}f(A)g(S\setminus A).
$$
Pair output $S$ with the complementary coordinate in a third array. The trilinear tensor is precisely the grouped power $W^{\otimes k}$, since each label belongs to exactly one of three sets.

Work over $\mathbb C$. In the main model a gate takes two available values and forms a weighted sum or a product. Constants, fan-out, permutations and output scalings are free. The lower bound even permits any binary polynomial gate, by differentiation. Circuits are exact, acyclic and nonuniform, with no bound on degree or intermediate cancellation. There is no restriction on mixing coordinates or independent jobs. This is a gate count, not elapsed time, bit complexity or a lower bound for arbitrary machines.

For $J$ independent jobs put $h=JN$. Let $G_J(k)$ be minimum total gates. Define the best all-size coefficient per job by
$$
C_J(\epsilon)=\sup_{k\ge1}\frac{G_J(k)}{J\,2^{(1+\epsilon)k}} .
$$
Every size gets its own best circuit. The same inequalities hold if one takes the infimum over positive batch sizes separately at each $k$ before the supremum.

**Result.** For every $k\ge1$ and $J\ge1$,
$$
G_J(k)\ \ge\ 2^{-18} J2^k\sqrt{k}.
$$
Consequently for $0<\epsilon\le1/4$ and each fixed $\eta>0$,
$$
\boxed{\quad\frac{2^{-19}}{\sqrt\epsilon}\ \le\ C_J(\epsilon)\
\le\ O_\eta(\epsilon^{-1-\eta}).\quad}
$$
The constants are uniform in $J$. The numerical lower constant is conservative. In particular this establishes divergence and rules out an exponential-in-$1/\epsilon$ all-size coefficient for total gates. It does not determine the sharp power of $1/\epsilon$.

**Prior work.** The asymptotic single-job lower bound and the reduction to zeta are already [Chunyin Zhao, Proposition 5.2](https://doi.org/10.5281/zenodo.24544731). The upper bound uses his Theorem 5.1, including its Fourier inputs. Below we extract a finite constant, allow mixing across batches, quantify lost outputs, and take the exponent transform. We use the spectral geometry and two lemmas of [OpenAI, The logarithmic exponent of finite Fourier transforms, §§2–3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/paper.pdf). These are substantive mathematical inputs. This note does not independently reprove their spectral theory.

## 2. Turning any joint circuit into a Fourier circuit

Set the second array in each job equal to the all-ones array. The remaining linear map is the batched subset zeta transform $Z$, with one-job matrix $U^{\otimes k}$ where $U=\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)$. Differentiate with respect to the first arrays at zero. Each binary gate contributes at most one weighted sum of the two incoming differentials. This costs at most the original number $s$ of gates, even if intermediate computations were nonlinear.

Complementing the subset labels on both sides changes $Z$ into $Z^\top$. The identity
$$
U\,\mathrm{diag}(1,-2)\,U^\top=
\begin{pmatrix}1&1\\1&-1\end{pmatrix}
$$
turns two such circuits into the batched Walsh–Hadamard transform $H$ with at most $2s$ gates. Diagonal scalings fold into the next gate weights or final readout.

More generally suppose the differentiated map $M$ differs from $Z$ by rank at most $b$. The permuted copy differs from $Z^\top$ by at most $b$ too. Subtract the two products by telescoping. The resulting transfer differs from $H$ by rank at most $2b$. For example one can omit any fixed $b$ scalar outputs across the entire batch and fill them with zero. No assumption on the omitted positions is needed. This is a rank-error guarantee, not a floating-point error guarantee.

## 3. An explicit Fourier inequality

For $k\ge 65536$ put $d=\lfloor\sqrt{k}/16\rfloor$. We show that if $H$ is a linear circuit of size $s_F$ plus a correction of rank $r_F$, then
$$
s_F+d r_F>dh/4096. \tag{1}
$$
The following calculation uses the proof of OpenAI Lemma 3.1 with modified height. The source's lemma statement alone has an unspecified threshold, so we spell out the bounds. All logs are base two.

Use the spectral list value $V$ of §3.1 of that paper for the left triangle with width-one rectangle and height $L=2.8/\sqrt{k}$. Define
$$
\delta=(L+\sqrt{1+L^2})/2,\quad \Delta=1+L,\quad
\tau=L/2+\sqrt{1/16+L^2/4},\quad p=L/\delta .
$$
Write $D=[I_N\ H_N]$ for one Walsh block with the identity adjoined. For any square $Q$ of rank $(1-u)N$ we claim
$$
V(QD)/N\ \ge\ 1.73-22u^{0.494}. \tag{2}
$$

Indeed, the Gram contraction in the proof of Lemma 3.1 gives
$$
V(D)/N\ge [2(1-2^{-a})]^{\Delta/\delta}/2,\qquad
a=\frac{7.84}{(\sqrt{1+L^2}+1)(1+L)} .
$$
The two off-diagonal Gram blocks are Walsh tables and the two diagonal blocks cost $2N$ together. The opposite triangle has value at most $2N$. These statements use the spectral plane and rectangle formula of §2 and hold at any positive height. Here $L\le0.011$, hence $a>3.87$, $\Delta/\delta>1.999$ and the right side exceeds $1.73$.

Choose $E$ so $EQ$ projects along $\ker Q$. For $P=(I-EQ)D$ the same midpoint supplier as in Lemma 3.1 gives
$$
V(P)/N\le 2^{[\tau+k(\tau+1/4-\delta)]/\delta}u^{1/(4\delta)} .
$$
A common label of size $2N$ reaches the supplier and the two corners at semiperimeter $\tau$. A wire of dimension $uN$ goes the remaining distance $1/4$ to the center. At $u=0$ the contribution is zero. Now $\delta\in[0.5,0.506]$, $\tau<0.256$ and
$$
\tau+1/4-\delta\le L^2/4+L^4/16.
$$
The last inequality uses $\sqrt{1+4z}\le1+2z$ and $\sqrt{1+z}\ge1+z/2-z^2/8$ at $z=L^2$. Thus $k(\tau+1/4-\delta)<1.961$. The prefactor is below $22$ and $1/(4\delta)>0.494$. Apply subadditivity to $D=EQD+P$ to prove (2).

Assume contrary to (1) that $s_F+dr_F\le dh/4096$. OpenAI Lemma 3.3, applied to the circuit part, puts the $d$-fold repetition in the Zariski closure of sums of a rank-at-most-$s_F$ correction and a matrix with at most $d2^{d-1}$ entries per row. The original correction costs at most $dr_F$ more rank. Transpose and adjoin identity columns as in §3.4. This gives $Jd$ copies of $D$ with total support budget $dh(1+d2^{d-1})$ in the sparse part.

Apply the row quotient of Lemma 3.2. Its proof works unchanged for this height, using $0<p<1$. There are $Jd$ maps $Q_i$ whose mean fractional rank loss is at most $1/4096$, with
$$
\frac{1}{Jd}\sum_i V(Q_i D)/N
\le (1+d2^{d-1})^p
\le 2^{7/16}<1.355 .
$$
Indeed $p\le5.6/\sqrt{k}$, $\log(1+d2^{d-1})\le d+\log d\le1.25d$ for $d\ge16$. But by (2) and concavity the mean is at least
$$
1.73-22(1/4096)^{0.494}>1.368 .
$$
This contradiction proves (1). The concavity step charges the average loss directly, even if the correction targets particular jobs.

## 4. Gate counts and the exponent transform

Substitute $s_F\le2s$ and $r_F\le2b$ in (1). For $k\ge65536$ we obtain the stronger trade-off
$$
\boxed{\quad s+d b>dh/8192 .\quad} \tag{3}
$$
In particular losing at most one output in 16,384 still forces $s>dh/16384$. For zero loss, $d\ge\sqrt{k}/32$ gives the stated bound. For smaller $k$ every full answer requires $h$ distinct nonproportional quadratic outputs, each requiring a gate. This suffices for the same full-output bound.

For $\epsilon\le1/4$ choose $k=\lceil1/(2\epsilon)\rceil$. On $[1/2,1]$ the concave function $\tfrac12\log t-t$ is at least $-1$ by its endpoints. Our choice has $t=\epsilon k\in[1/2,3/4]$. Thus $\sqrt{k}\,2^{-\epsilon k}\ge 1/(2\sqrt\epsilon)$ as required.

Zhao's upper bound is $O_\eta(J2^k k^{1+\eta})$ by running jobs independently. Maximizing $x^{1+\eta}2^{-\epsilon x}$ on the positive real line gives $((1+\eta)/(\mathrm e\,\epsilon\ln2))^{1+\eta}$. No claim about uniformity in $\eta$ is needed.

A precise consequence is that a budget of $C JN^{1+\epsilon}$ gates at every size requires $\epsilon\ge 2^{-38}/C^2$ in the stated range. At $\epsilon=10^{-20}$ the all-size coefficient exceeds 19,073. This is a necessary bound witnessed at an extraordinary input length, not a prediction about practical implementations.

## 5. What if only products count?

Let $R_k$ be grouped three-leg rank with all linear operations free. A single arbitrary decomposition is allowed. Set $C_R(\epsilon)=\sup_k (R_k/2^k)2^{-\epsilon k}$. Monotone passage to the limit gives
$$
\lim_{\epsilon\downarrow0}C_R(\epsilon)=\sup_k R_k/2^k .
$$
Thus even divergence asks for an unbounded rank-to-dimension ratio. The [Bläser radical bound as stated in Zuiddam, Theorem 4](https://arxiv.org/pdf/1504.05597) gives $(3-o(1))2^k$. It implies a limiting coefficient at least three. Our earlier three-subspace test cannot prove divergence since its score is at most the sum of the three leg dimensions, $3\cdot2^k$.

An elementary ceiling follows by expanding $(W+t\,e_{111})^{\otimes k}$. For any nonzero complex $t$, choose $z^2=t$. The one-factor tensor equals
$$
\frac{(e_0+ze_1)^{\otimes3}-(e_0-ze_1)^{\otimes3}}{2z}.
$$
Interpolate the constant term from $k+1$ nonzero points to get $R_k\le(k+1)2^k$. Hence $C_R=O(1/\epsilon)$, regardless of whether it diverges. Differentiating a circuit with free linear operations cannot charge for a zeta transform.

## 6. A sharper target

For any positive normalized cost $A_k$ with finite polynomial growth and $\limsup \log A_k/\log k=\alpha\ge0$, the envelope $C(\epsilon)=\sup_k A_k2^{-\epsilon k}$ satisfies
$$
\limsup_{\epsilon\downarrow0}\frac{\log C(\epsilon)}{\log(1/\epsilon)}=\alpha.
$$
For the upper bound majorize $A_k$ by a constant times $k^{\alpha+\eta}$ and optimize. For the lower bound take $\epsilon=1/k$ at a subsequence realizing the limsup. Thus for total gates the exponent of the price lies in $[1/2,1]$. For rank it lies in $[0,1]$. Zero would still permit subpolynomial divergence.

The next discriminator is whether the arithmetic gate exponent in $k$ can be pushed below one, or the square-root obstruction raised. Neither is resolved by (3). A still stronger statement about startup costs would require a different resource definition tying the implementations at different lengths together.
