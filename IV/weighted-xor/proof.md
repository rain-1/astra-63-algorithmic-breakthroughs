# A one-output convolution with an exponential exponent–coefficient trade-off

Working proof · 18 December 2026 · No claim of priority

## 1. The task and the answer

Let $N=2^k$, $k\ge1$. Index arrays by $k$-bit strings. A flip mask $m$ has cost $w(m)=\sum_{i=1}^k i m_i$, where positions run from 1 to $k$. Let $B_k=\{m:w(m)\le k\}$ and $Q_k=|B_k|$. Given independent entries $x_a,z_c$ on the cube and $y_m$ on the allowed masks, compute the single scalar

$$P_k(x,y,z)=\sum_{m\in B_k}y_m\sum_{a}x_a z_{a\oplus m}.$$

This is a weighted sum of XOR correlations. For probability arrays it measures overlap after a random bit-flip channel. We require correctness on general nonnegative inputs. There are $2N+Q_k$ input numbers, between $2N$ and $3N$. The size parameter throughout is the dense array length $N$. The sum-of-positions rule is the logistic weight used for ordering error patterns in [Duffy, An and Médard, Ordered Reliability Bits Guessing Random Additive Noise Decoding](https://arxiv.org/abs/2202.13951). We chose the cutoff and the scalar task. This is not a lower bound for that decoder.

**Theorem.** The minimum number of binary gates, with free fanout and unrestricted sharing, is exactly

$$G_k=2NQ_k+Q_k-1$$

in either of two models:

1. Addition and multiplication with arbitrary nonnegative real constants, computing $P_k$.
2. Minimum and addition with real constants, computing $\min_{a\in\{0,1\}^k,\ m\in B_k}(x_a+y_m+z_{a\oplus m})$ on arbitrary real costs (the index $a$ ranges over the full cube).

Define the optimal all-size coefficient $C(\epsilon)=\sup_{k\ge1}G_k/2^{k(1+\epsilon)}$. Then

$$\boxed{\ln C(\epsilon)=\frac{\pi^2}{12\ln 2}\frac1\epsilon+O(\ln(1/\epsilon)).}$$

There is one explicit optimal circuit family for every size and every epsilon. The statement describes the best finite envelope, not a requirement to switch algorithms. It concerns one output, so output volume cannot explain the lower bound.

## 2. An exact gate lemma for linear tripartite hypergraphs

Write $E$ for a set of triples on three disjoint parts in which any two coordinates determine the third whenever a triple exists. Let $\tau$ be the minimum number of vertices meeting every triple. For nonempty $E$ the sum of the corresponding squarefree monomials has minimum gate counts

$$\#\times=|E|+\tau,\qquad \#{}+=|E|-1.$$

**Upper bound.** Assign each triple to one vertex of a minimum cover that it contains. For each used vertex, add the products of the other two variables and multiply the subtotal by that vertex. Sum the groups. A minimum cover has no redundant vertex.

**Lower bound.** Remove dead gates and zero products. At each remaining gate its monomial support can be multiplied by one fixed context monomial to land inside the output support. To see this, follow any path to the output and choose a monomial from each sibling at product gates. There is no cancellation. Thus each gate is homogeneous and uses one fixed subset of the three variable groups. This argument handles arbitrary circuits, including shared gates and nonnegative scaling.

Each triple needs a product gate joining two degree-one expressions. Any such useful product has its pair completed by a fixed third variable in its context. A Cartesian product of two supports contained in this slice must be a singleton, because the slice is a matching. Thus at least $|E|$ distinct pair products are necessary. Each triple also passes through a product joining a pair expression to a degree-one expression. That degree-one support is a singleton since even one pair determines the third variable. The vertices selected by these last products hit every triple, requiring at least $\tau$ such gates.

For the addition count trace backward from the output, following both children of sums, the nonconstant child of scalar products, and just the degree-two child of each degree-three nonscalar product. Stop at pair products. Every output triple reaches its unique chosen pair in at least one parse, and one pair can belong to only one triple. Hence there are at least $|E|$ distinct leaves in this connected DAG. Since only sum gates branch, edge counting requires at least $|E|-1$ of them. No formula assumption is used.

**Min-plus version.** Expand a min-plus circuit into the minimum of affine forms. Their slopes are nonnegative integer vectors. Each slope must lie in the convex hull of the target slopes, since otherwise scaling a separating direction would make that form strictly too small, regardless of its constant. The target slopes are 0/1, so the only integer points in their hull are the target slopes themselves. Each is exposed and must occur (equivalently compare the convex hulls by scaling all directions). Ignoring intercepts now gives the same support computation with union and Minkowski sum. The preceding gate argument applies with minimum as sum and ordinary addition as product. The domain of all real costs matters for this argument.

For the XOR triples $|E|=NQ_k$. Each mask vertex meets $N$ edges and each other vertex meets $Q_k\le N$. Hence $\tau\ge Q_k$, with equality by the mask cover. This proves the theorem's exact counts.

## 3. A finite transform without asymptotic partition estimates

Put $t=\epsilon\ln2$, $A=\pi^2/12$, and extend $Q_0=1$. Allowed masks correspond to partitions of an integer at most $k$ into distinct positive parts. The largest part cannot exceed $k$. Define

$$D(t)=\prod_{j\ge1}(1+e^{-tj}),\qquad M(t)=\sup_{k\ge0}Q_k e^{-tk}.$$

The decreasing function $f(u)=\ln(1+e^{-u})$ has integral $A$ on the positive half-line by expanding the logarithm and summing the alternating reciprocal squares. Integral comparison gives

$$A/t-\ln2\le\ln D(t)\le A/t.$$

Every partition of weight at most $k$ contributes at least $e^{-tk}$ to $D(t)$, so $M(t)\le D(t)$. Conversely, summing cumulative counts at $t+\delta$ gives

$$\frac{D(t+\delta)}{1-e^{-(t+\delta)}}=\sum_{k\ge0}Q_k e^{-(t+\delta)k}\le\frac{M(t)}{1-e^{-\delta}}.$$

Choose $\delta=t^2$. Whenever the lower bound on $M$ exceeds one, the maximum is away from zero. Using $2NQ_k\le G_k\le3NQ_k$ gives the explicit bracket

$$\boxed{\frac{1-e^{-t^2}}{1-e^{-t-t^2}}\exp\left(\frac{A}{t+t^2}\right)\le C(\epsilon)\le3\exp(A/t).}$$

This proves the stated law. Even the coefficient jump can be bounded with elementary inequalities. For $0<t<1$, the ratio of the two small differences is at least $t/4$. With $u=0.001\ln2$ and $t=0.0009\ln2$,

$$\ln\frac{C(0.0009)}{C(0.001)}\ge A(1/t-1/u-1)+\ln(t/12)>52\ln10.$$

The tighter bracket gives more than 53 decimal orders. See [numerics](results.txt). These are ratios of global envelopes, not runtime ratios on a fixed input.

**Where is the maximum?** The upper bound $Q_k\le\exp(2\sqrt{Ak})$ follows by optimizing $Q_k\le e^{vk}D(v)$ over $v>0$. Complete the square:

$$2\sqrt{Ak}-tk=A/t-t(\sqrt{k}-\sqrt A/t)^2.$$

Comparison with the lower bracket forces every maximizing $k$ to satisfy $k\sim A/t^2$. At $\epsilon=0.001$ the leading estimate is about 1.71 million index bits. The coefficient describes an extreme horizon. For each fixed positive epsilon the eventual normalized cost tends to zero.

## 4. The restriction is decisive

Over the reals with subtraction, pad $y$ by zeros and use the unnormalized Walsh transform $\widehat x_s=\sum_a(-1)^{s\cdot a}x_a$. Character orthogonality gives

$$P_k=N^{-1}\sum_s\widehat x_s\widehat y_s\widehat z_s.$$

Three butterfly transforms and the final scalar contraction cost at most $3Nk+3N$ binary arithmetic gates, counting subtraction and scaling. Hence the unrestricted arithmetic all-size coefficient is at most $O(1/\epsilon)$. The corresponding tensor has ordinary rank exactly $N$: the transform gives the upper bound, and the zero mask gives an identity matrix slice. Nonnegative rank equals $NQ_k$ by the singleton-box argument. This is a family with a growing weight constraint, not tensor powers of one fixed tensor.

## 5. A broader family

Replace the position price $i$ by $i^r$ for an integer $r\ge1$, keeping the same cutoff $k$. The gate lemma is unchanged. Now $\ln D_r(t)=A_r t^{-1/r}+O(1)$ by the same decreasing-function integral, with $A_r=\int_0^\infty\ln(1+e^{-u^r})du$. The cumulative generating identity is exact because no affordable position exceeds $k$. Taking $\delta=t^2$ gives

$$\ln C_r(\epsilon)=A_r(\epsilon\ln2)^{-1/r}+O(\ln(1/\epsilon)).$$

One can vary the divergence rate without changing the output dimension or the circuit model.

## 6. Verification and limits

Run [check.py](check.py) with standard Python. It compares the partition recursion with enumerated masks, checks all pair projections and the Walsh identity on integer samples through k=13, and calculates the finite logarithmic bounds. The proofs, not these checks, establish optimality. No priority or formal verification is claimed.

## 7. What the coefficient means numerically

The following are outward-rounded bounds for $\log_{10} C(\epsilon)$, using the finite bracket above. The parameter $N$ is the length of one dense array. The optimum charges binary gates.

| Target exponent | Lower | Upper |
|---:|---:|---:|
| 1.1000 | 3.64 | 5.64 |
| 1.0500 | 8.49 | 10.79 |
| 1.0100 | 49.01 | 52.01 |
| 1.0010 | 511.80 | 515.80 |
| 1.0009 | 569.01 | 573.06 |

Even subtracting the upper endpoint at 1.0010 from the lower endpoint at 1.0009 leaves 53.21 decimal orders of magnitude. Both targets use the same optimal family. The smaller exponent prices the same gate counts against a slower-growing reference curve.

## 8. Connection to the finite transform

For an optimal cost $T(n)=n^\alpha 2^{a(\log_2 n)^\beta}$, where $a>0$ and $0<\beta<1$, write $x=\log_2 n$. The base-two logarithm of the best all-size coefficient against $n^{\alpha+\epsilon}$ is the supremum of $ax^\beta-\epsilon x$. The real maximizer is $x_*=(a\beta/\epsilon)^{1/(1-\beta)}$. Rounding to the nearest integer gives an admissible power-of-two input and loses $o(1)$ by the second derivative bound near $x_*$. Hence

$$\log_2 C(\epsilon)=(1-\beta)a(a\beta/\epsilon)^{\beta/(1-\beta)}+o(1).$$

At $\beta=1/2$ the leading term is $a^2/(4\epsilon)$. This calculation assumes a pointwise optimal cost curve, achievable across sizes. If uniform programs cannot simultaneously attain the pointwise optima, that curve supplies only a lower bound on their best coefficient.

The open question is whether a comparably sharp law survives unrestricted cancellation for an explicit arithmetic problem with few outputs. The Walsh construction rules out this particular family as an example in that model.
