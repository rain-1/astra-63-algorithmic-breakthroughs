# Where the cost of reversible checkpointing survives

Research note · 17 December 2026 · Working proofs, no priority claim

**Main conclusion.** Even for a one-bit decision with garbage allowed, a classical reversible circuit evaluating a chain of independent random tables in at most $O(n^{1+\varepsilon})$ queries needs memory of order $\varepsilon 2^{1/\varepsilon}\log_2 n$ table words in the small-$\varepsilon$ limit. The circuit can encode memory however it likes. The same order holds for long, bounded-width branching computations defined below. This is an oracle theorem. It gives no such conclusion for explicit arithmetic functions.

## 1. Why an exponential appears

Use base-two logs. Let $F(n,S)$ be minimum moves on a chain starting empty and ending with only vertex $n$, with room for $S$ pebbles. Placing and removing both require all parents. Sources have no prerequisites. [Knill's exact theorem](https://arxiv.org/pdf/math/9508218) gives the split cost
$$F(m,S)+F(n-m,S-1)+F(m,S-1)$$
minimized over interior cuts. The third term is the cost of dismantling the prefix while the result occupies a slot. The exact theorem is what makes this charge apply even to interleaved schedules.

For intuition, in the constructive recursion each extra level of repeated work doubles a time allowance. With $d$ such levels and $S$ slots one can cover $\sum_{i=0}^d\binom{S-1}{i}$ steps. At $d\approx\varepsilon\log n$, the dominant scale $(eS/d)^d\approx n$ requires $S/d\approx 2^{1/\varepsilon}$. This capacity argument is an upper construction. The separate universal lower bound from [the chain proof](proof.md) is, for every $q>0$,
$$F(n,S)\ge n^{1+1/q}(1-2^{-q})^{(S-1)/q}.$$
Taking logs, if time is at most $A n^{1+\varepsilon}$ then
$$S\ge 1+\frac{(1-q\varepsilon)\log n-q\log A}{-\log(1-2^{-q})}.$$
Define $L_\varepsilon=(\varepsilon/e)2^{1/\varepsilon}(1-e2^{-1/\varepsilon})$ and $U_\varepsilon=\varepsilon+(\varepsilon/e)2^{1/\varepsilon}$ for $0<\varepsilon<\ln 2$. Taking $q=1/\varepsilon-1/\ln 2$ yields a liminf lower bound $L_\varepsilon$ on $S/\log n$. The construction achieves limsup at most $U_\varepsilon$. Take $n$ to infinity first. These are memory coefficients at a time budget, not mandatory leading constants in time alone.

## 2. A graph sandwich

Let $G$ have $n$ vertices with unique sink $z$, a path of $h$ vertices ending there, and a topological order with at most $w$ live values after each prefix. A value is live if some child is still ahead or if it is the designated output. Write $F_G$ for the clean optimum. Then
$$F(h,S)\le F_G(S)\le F(n,\lfloor S/w\rfloor).$$

**Lower bound.** Keep just moves on the path. All its predecessor constraints still hold.

**Upper bound.** Write $B_i$ for the live set after step $i$, with $B_0=\varnothing$. Represent a set of chain checkpoints $I$ by the union of $B_i$ for $i\in I$. Toggling $i$ requires $i-1$ present (or the empty base). Since $B_i\subseteq B_{i-1}\cup\{i\}$, at most vertex $i$ changes in the union, and all its parents are in $B_{i-1}$. Skip null moves. This works even when snapshots overlap. The final set is $\{z\}$.

Thus for $h\ge c n$ with fixed $c>0$, the optimal logarithmic memory coefficient lies between $L_\varepsilon$ and $wU_\varepsilon$. An example is a chain of diamonds, each applying two different operations to the previous result and merging them. Here $n=3r+1$, $h=2r+1$, $w\le3$.

**A sharper width result.** Take $n$ layers of $w$ vertices, every possible edge between consecutive layers, and require the entire last layer as clean output. For arbitrary, even growing, $w$, the optimum satisfies
$$\sum_{j=1}^w F(n,\lfloor S/j\rfloor)\le T_{\min}(S)\le w F(n,\lfloor S/w\rfloor).$$
For threshold $j$, mark layers containing at least $j$ pebbles. A crossing requires the entire preceding layer, hence projects to a legal chain move. Each actual move crosses exactly one threshold. For the upper bound toggle whole layers. If $T\le Aw n^{1+\varepsilon}$, some threshold $j\ge(1-\delta)w$ has at most $(A/\delta)n^{1+\varepsilon}$ moves for any fixed $0<\delta<1$. Apply the chain bound then send $\delta$ to zero. The optimal coefficient of $w\log n$ lies between $L_\varepsilon$ and $U_\varepsilon$ even for schedules that split layers arbitrarily.

## 3. From arbitrary reversible memory to a graph schedule

The incompressibility idea has important precedent in [Frank and Ammer, Section 5](https://arxiv.org/pdf/1708.08480). Here is a finite counting argument for independent tables on any single-sink DAG.

For each vertex $v$ give an independent uniformly random function $f_v$ from tuples of parent words to a $b$-bit word. Sources have an empty tuple. Define $x_v=f_v((x_u)_{u\to v})$. Ask for the first bit of $x_z$. A classical reversible circuit has $s$ mutable bits, fixed initial state and $Q\ge1$ query slots. Each query XORs a table entry into a target, preserving the vertex and address. Vertex and address may depend on the state. Fixed wiring can also designate the table. Allow arbitrary table-independent permutations between queries, unlimited nonuniform design independent of the sampled tables, and arbitrary final garbage. All changing controls and query registers count. Time here counts queries alone.

**Finite theorem.** Let $D=b-\log(nQ)>0$ and choose integer $k\ge1$. If
$$nQ2^{-b}+2(Q+1)2^{s-kD}<1/6$$
and success probability is at least $2/3$, then
$$F_G(2k-1)\le 2Q-1.$$
Independent random coins fixed before computation are allowed by averaging.

**Proof.** Sample all labels independently, plus independent filler tables. Overwrite each correct parent address with its label. This gives exactly the independent random table distribution by topological exposure. Condition on the fillers for counting. Call a query a hit when it uses the correct tuple for its vertex. With probability at least $1/6$ the sink is hit, since on runs without a sink hit the output is independent of the fair sink bit (fix everything else and vary the sink label).

Stop at the first sink hit. For each vertex, its own hits divide the sequence of states into intervals, with a hit separating its before and after states. Mark the vertex throughout an interval if some child is hit in it. A child hit has both adjacent states in that interval. Also mark the sink just after its first hit. Only the queried vertex can change marking, and if it does all its parents are marked. Thus the marks form a visiting schedule provided the initial state is unmarked.

An initial mark implies a child hit before any hit to its parent $v$. Given every other label, guess the vertex and time of the first such child hit for it. Simulate from the start, treating queries involving an unknown parent as misses until that time. No hit producing the missing label is needed. Read the omitted word from the specified address. Counting descriptions bounds the probability by $nQ2^{-b}$.

At any cut, each marked nonsink has a witnessing child hit either ahead or behind in its interval. For a fixed direction, if at least $k$ such vertices exist, retain the state at the cut, omit their $k$ labels, and record each omitted vertex and its nearest witnessing time in that direction. This identifies the missing labels uniquely. Simulate forward or invert from the cut, using the self-inverse queries. At a recorded query recover all labels listed for it from the unchanged address before applying the XOR. Until recovery, no hit producing an unrecovered word can occur, by the interval definition. A query involving a still unknown parent must be a miss unless it is the recorded first encounter in that direction. Use the filler on misses. These rules also handle simultaneous recoveries and shared parents.

There are at most $2(Q+1)2^s(nQ)^k2^{(n-k)b}$ descriptions over directions and cuts (the event is empty if $k>n$). Divide by $2^{nb}$. Under the displayed condition some sink-hitting execution avoids both bad events. It has at most $2(k-1)$ nonsink marks at every cut. Keep the sink at its first placement and undo all preceding moves. The sink has no children, so this is legal and uses at most $2k-1$ slots and $2Q-1$ moves. This proves the claim.

**Consequence.** Take $b/\log n\to\infty$ and polynomial $Q$. Choose $k=1+\lfloor(s+\log(24(Q+1)))/D\rfloor$. The condition holds for large $n$. For $h\ge cn$ and $Q=O(n^{1+\varepsilon})$,
$$\liminf_{n\to\infty}\frac{s}{b\log n}\ge L_\varepsilon/2.$$
Conversely, implement the union schedule with one word per occupied slot, fixed query wiring, and XOR into a zero word on placement or its occupied word on removal. This achieves limsup at most $wU_\varepsilon$. For fixed width this pins down the order. The factor two comes from decoding in two directions. We have not shown it is necessary.

The tables are external inputs accessed by queries. Their total description can be enormous. This theorem concerns the number of dependent operations, not the bit length of the complete tables. In-place invertible steps with cheap inverses evade the obstruction, as does unrestricted erasure. No quantum or ordinary 3SUM lower bound follows.

## 4. An algebraic consequence without oracles

[De Rezende, Meir, Nordström and Robere, Theorem 3.1](https://doi.org/10.1007/s00037-021-00201-y) identify minimum Nullstellensatz refutation size at degree $S$ with one plus the shortest empty-to-empty reversible schedule visiting the sink under cap $S$, over every field, also for multilinear proofs. Use their size convention. For a chain the axioms are $1-x_1$, $x_i(1-x_{i+1})$, and $x_n$, with Boolean axioms as appropriate. They assert an impossible propagation of truth.

Write $M_G(S)$ for this minimum size. A shortest visit can be followed by its reverse. Keeping the sink instead of undoing its placement costs at most one additional slot during the return. Conversely a clean schedule followed by its reverse visits the sink. Thus
$$F(h,S+1)+2\le M_G(S)\le 2F(n,\lfloor S/w\rfloor)+1.$$
In particular on chains the optimal degree coefficient for size $O(n^{1+\varepsilon})$ is asymptotic to $(\varepsilon/e)2^{1/\varepsilon}$ as $\varepsilon\downarrow0$. This covers all certificates in that proof system, even with arbitrary cancellations. Degree is a proof resource, not hardware memory.

## What remains open in this analysis

Can coding beat the chain coefficient by any constant factor in the oracle model? Can we replace independent tables by short explicit descriptions and still force the same trade-off? The second question needs a lower bound against shortcuts exploiting the description. Long dependency paths in one chosen implementation cannot prove that.
