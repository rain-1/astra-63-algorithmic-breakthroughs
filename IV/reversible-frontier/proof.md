# An unavoidable exponential price for near-linear reversible checkpointing

Working note · 17 December 2026 · No priority claim

## Model and provenance

Positions 1 through n form a chain. Position 0 is available for free. Start empty, toggle one pebble per move, and allow either placement or removal at i only while i−1 is present. End with just n. Write T for moves and S for the peak number of simultaneous pebbles. Space is allocated capacity, so ST is a time–space product, not the sum of live occupancy. All logs are base two except ln. No uniformity, recursion or divisibility restriction is imposed on the schedules.

This models reversible execution of opaque successive steps, with their inputs needed to uncompute them. The model does not cover an implementation that can bypass the dependencies or erase intermediate results freely.

[Knill (1995), Theorems 2.1 and 2.12](https://arxiv.org/pdf/math/9508218) proves the exact optimum recurrence and the leading law $n2^{(2+o(1))\sqrt{\log n}}$ for the product. [Yokoyama (2026), Theorem 1.1](https://arxiv.org/pdf/2609.15062) uses a related spectral equation for the minimum-space regime. Below we use a simple, slightly weaker explicit inequality to derive the two coefficient laws and a multiplicative asymptotic for the product. These deductions are working mathematics. We have not established their novelty or independently formalized them.

## 1. A finite forbidden region

Let $F(n,S)$ be the minimum moves under the stated cap. Knill's exact theorem gives $F(1,S)=1$ for $S\ge1$, $F(n,1)=\infty$ for $n>1$, and otherwise
$$
F(n,S)=\min_{1\le m<n}\big[F(m,S)+F(m,S-1)+F(n-m,S-1)\big].
$$
Its lower-bound direction is essential. Merely exhibiting a recursive strategy would be insufficient.

For every real $q>0$ put $\rho=(1-2^{-q})^{-1/q}$ and $p=1+1/q$. Then
$$
\boxed{T\ge n^{1+1/q}(1-2^{-q})^{(S-1)/q}.} \tag{1}
$$
Indeed induct on chain length to show $F(n,S)\ge n^p/\rho^{S-1}$. After multiplying the recurrence by $\rho^{S-1}$ each term in the minimum is bounded below by $(1+\rho)m^p+\rho(n-m)^p$. Minimizing over real splits gives $n^p[(1+\rho)^{-q}+\rho^{-q}]^{-1/q}\ge n^p$, because $1+\rho\ge2$. The base cases are immediate. Every pair below any of these curves is impossible.

## 2. A genuine trade-off between algorithms

If a schedule family has $T(n)\le A n^{1+\varepsilon}$ eventually, (1) implies, wherever that bound holds,
$$
S(n)\ge 1+\frac{(1-q\varepsilon)\log n-q\log A}{-\log(1-2^{-q})}.
$$
An arbitrarily large fixed A disappears after dividing by $\log n$ and taking a lower limit. Choose $q=1/\varepsilon-1/\ln 2$ for $0<\varepsilon<\ln 2$. Use $-\ln(1-u)\le u/(1-u)$ to get
$$
\liminf_{n\to\infty}\frac{S(n)}{\log n}\ \ge\
\frac{\varepsilon}{e}2^{1/\varepsilon}(1-e\,2^{-1/\varepsilon}). \tag{2}
$$

For a matching strategy, with $S$ slots and integer $d\ge0$ one can cover every length up to $\sum_{j=0}^{d}\binom{S-1}{j}$ in at most $n2^d$ moves. Proof by induction on S. For one slot or d zero, length one suffices. Split into a left part of capacity $(S-1,d-1)$ and a right part of capacity $(S-1,d)$, using Pascal's identity. For any length at least two within the total, choose both lengths positive within these capacities. Compute the left checkpoint, run the right schedule with that checkpoint as its base, then undo the left schedule while holding the result. Left moves count twice and each meets the smaller budget. This proves the claim, even for incomplete final blocks.

It suffices to take
$$
S=d+\left\lceil(d!\,n)^{1/d}\right\rceil\qquad(d\ge1),
$$
since $\binom{S-1}d\ge(S-d)^d/d!$. Set $d=\lfloor\varepsilon\log n\rfloor$ for large n. This gives $T\le n^{1+\varepsilon}$ and by Stirling,
$$
\limsup S/\log n\le \varepsilon+(\varepsilon/e)2^{1/\varepsilon}.
$$
Use any valid finite-size schedules for earlier lengths. Consequently the infimum of the limsup space coefficient among all families with time $O(n^{1+\varepsilon})$ is asymptotic to $(\varepsilon/e)2^{1/\varepsilon}$ as $\varepsilon\downarrow0$. Here the limit in n is taken first. This is a constraint on actual choices of time and memory, even with arbitrary finite exceptions.

## 3. A sharp price for a single combined resource

Let $P(n)=\min ST$ over all schedules. Write $x=\log n$ and $a=\sqrt{x}$. We obtain
$$
\boxed{P(n)\sim \frac1e\,n\sqrt{\log n}\,2^{2\sqrt{\log n}}.} \tag{3}
$$
For the upper bound take $d=\lceil a\rceil$ in the preceding construction. Then $d+x/d=2a+(d-a)^2/d=2a+o(1)$ and $(d!)^{1/d}\sim d/e$. Multiplication gives the upper bound.

For the lower bound, given any actual $S\ge2$, choose the unique real $q\ge1$ with $S=q2^q$. From (1),
$$
ST/n\ge q\,2^{q+x/q}(1-2^{-q})^{2^q}.
$$
The last factor is at least $1/4$ and tends to $1/e$ as $q\to\infty$. Indeed $y\ln(1-1/y)$ increases to $-1$ for $y\ge2$. For $1\le q<a/2$ the exponential part is at least $2^{5a/2}$, more than enough. For $q\ge a/2$ the last factor tends to $1/e$ uniformly. The global minimum over $q>0$ of $q\,2^{q+x/q}$ occurs at $q_*=\sqrt{x+1/(4\ln^2 2)}-1/(2\ln 2)=a+O(1)$ by differentiation. Its value is asymptotic to $a2^{2a}$. This proves (3).

## 4. The all-size coefficient

Define $C(\varepsilon)=\sup_{n\ge1}P(n)/n^{1+\varepsilon}$. Then
$$
\boxed{C(\varepsilon)\sim\frac{2^{1/\varepsilon}}{e\varepsilon}.} \tag{4}
$$
Indeed write $a=\sqrt{\log n}$. The real function $a2^{2a-\varepsilon a^2}$ peaks at $a=(1+\sqrt{1+2\varepsilon/\ln 2})/(2\varepsilon)=1/\varepsilon+O(1)$, where $2a-\varepsilon a^2=1/\varepsilon-\varepsilon(a-1/\varepsilon)^2$. The integer $n=2^{\lfloor\varepsilon^{-2}\rfloor}$ gives the same asymptotic value. In applying (3), bound its relative error uniformly after a fixed threshold. The finitely many earlier lengths contribute a bounded amount. This is the finite Legendre–Fenchel calculation with the leading factor retained.

Unlike (2), (4) is an all-size inequality. If the guarantee need only hold after an arbitrary starting threshold, every positive coefficient works for fixed positive epsilon. The two theorems answer different questions. With unlimited memory, the optimal time alone is only $2n-1$ by placing the whole chain then removing all intermediate pebbles in descending order. The price depends on what one charges.

## 5. A finite example without asymptotic extrapolation

For $\varepsilon=1/100$ take $n=2^{10000}$. Then $C\ge q\,2^{q+10000/q-100}(1-2^{-q})^{2^q}$ for the optimizing schedule. If $q<50$ this exceeds $50\cdot 2^{148}$ since the product without the last factor decreases on $[1,50]$. Otherwise the last factor exceeds $0.36$ by $-\ln(1-u)\le u/(1-u)$. For $q\ge90$ use $q+10000/q\ge200$ to get $C>90\cdot 0.36\cdot2^{100}>4\cdot10^{31}$. For $50\le q<90$ the extra exponent $(q-100)^2/q$ exceeds one, so the same conclusion follows. This enormous chain length witnesses an inequality, not a realistic machine size.

## Checks

Run python3 check.py to compare the recurrence against direct breadth-first exploration of all reachable configurations for all 78 capacity/length pairs through length 12. The script also checks integer instances of (1) and the constructive bound and writes finite.csv. Run python3 plot.py with Matplotlib and NumPy for the diagram. These are finite checks, not formal proof verification.
