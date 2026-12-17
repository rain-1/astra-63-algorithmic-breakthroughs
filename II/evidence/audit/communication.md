# Almost all the cost can disappear under linear pricing

**The task.** A database contains one independent bit per k-subset of m labelled people. A user asks for all the bits for groups containing their own label. Equivalently, the database is a labelled k-uniform hypergraph, and a query retrieves a vertex's incident edge indicators. There is no privacy requirement. Both parties have unlimited local computation.

**Model.** Consider every exact deterministic binary communication protocol tree, with any number of rounds. The next speaker is determined by the past transcript, and leaves terminate. The user outputs the answer. Let a and b be worst-case bits sent by user and server, respectively. No timing channel, free side information about the database, or setup shared with the user. Inputs are arbitrary, with no distributional promise.

## Exact frontier

Let m = 2^d ≥ 8 and 2 ≤ k ≤ m/4. Put D = binom(m,k). At each integer user budget 0 ≤ a ≤ d the minimum server budget is

    F(a) = g(m/2^a),     g(s) = D − binom(m−s,k).

The binomial is zero when m−s < k. Every one of these points is Pareto optimal. Beyond d the answer size alone requires g(1) bits.

**Upper bound.** Partition labels into equal groups. Send the a-bit group index. The server sends every bit incident to this group in canonical order.

**Lower bound including interactive protocols.** Each reachable leaf is a rectangle S × X of queries and databases, because every message conditions just one party's possible inputs. Put r=|S|. All databases in X must agree on every bit needed by any query in S. Thus |X| ≤ 2^(D−g(r)). With a+b bits there are at most 2^(a+b) leaves. For a fixed database at most 2^a leaves are possible, since the server's choices are determined and only the user branches. Summing over reachable leaves therefore gives

    Σ |X| 2^g(r) ≤ 2^(a+b+D),     Σ |X| ≤ 2^(a+D),     Σ r |X| = m 2^D.

The last equality counts all input pairs exactly once. Write s=m/2^a.

For 1 ≤ a ≤ d the function 2^g(r) has a supporting line at s:

    2^g(r) ≥ (1+r−s) 2^g(s)       for every integer 0 ≤ r ≤ m.

For r<s the right side is nonpositive. Until saturation, each extra label adds at least one bit, and 2^j ≥ 1+j. Once saturated, g(r)−g(s)=binom(m−s,k) ≥ m/2 ≥ log₂(1+m), since 2≤k≤m/4 and s≤m/2. Multiply the supporting inequality by |X| and sum. Since 1−s≤0, the sum on the left is at least 2^g(s) times [m 2^D + (1−s) 2^(a+D)] = 2^(g(s)+a+D). Comparing with the upper bound proves b ≥ g(s). At a=0 the server must distinguish all databases. Strict decrease follows from the formula, including the step away from zero.


## Two kinds of divergence

Write F** for the lower convex envelope in the original bit units. In both constructions the tested budget itself is Pareto optimal. A chord upper-bounds F**, so a strict chord gap certifies that no linear price supports the point.

**Simple fixed arity.** For k=3 and m a multiple of four, F(0), F(1), F(2) divided by D converge to 1, 7/8, 37/64. At budget one the chord gap is at least (11/128−o(1)) D. No records are duplicated or charged artificial weights.

**Vanishing fraction recovered.** For d=2^t, t≥3, choose m=2^d, k=m/d and a=d−2t. The query class has d² labels. The fraction of disjoint k-subsets is at most (1−k/m)^(d²) ≤ exp(−d). Thus F(a) ≥ D(1−exp(−d)). In contrast the chord from zero to d gives

    F**(a) ≤ D [2t/d + (1−2t/d)/d] ≤ D(2t+1)/d.

Consequently (F−F**)/F → 1. The ratio F/F** diverges. The chord is attainable as an average across independent jobs with pooled budgets, using endpoint frequencies 2t/d and 1−2t/d. No claim is made about the true cost of a jointly encoded batch. The protocol proof counts communication, not gates.

**Background.** Rectangle arguments in asymmetric communication complexity have a substantial literature, e.g. [Miltersen, Nisan, Safra and Wigderson](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/MILTERSEN/JOURNAL/final.pdf). The task and derivation here are given directly. No priority claim is made.
