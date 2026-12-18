# W powers under a finite gate budget

All logs are base 2. Work over the complex numbers. Inputs are indexed by subsets of a k-element set. Write N = 2^k. The outputs are h(S) = sum over A contained in S of x(A)y(S minus A). Complementing output indices gives the trilinear tensor supported on ordered partitions into three sets, the grouped kth power of W. Thus all three coordinate slice rank multisets agree. Fixing A leaves a partial permutation with 2^(k-|A|) nonzero entries.

Use two separate linear input circuits, r scalar products between their outputs and a linear decoder. Each binary weighted sum and each product costs one gate. Wiring, arbitrary scalar weights and fanout are free. Delete dead gates and unused products. No bound is imposed on cancellations. The claims concern this circuit class only.

## The finite transform

For budget B define H_B(p) = max(0, max_C (pk(C) - log r(C))) over blocks with k>=1 and G(C)<=B. This is the conjugate of minimum log product count at each affordable k, with (0,0) adjoined. R >= N, so the maximum has only finitely many possible pairs. H_B(p)>0 iff there is a block with exponent strictly below p. The first breakpoint, i.e. inf {p : H_B(p)>0}, is min_C log(r)/k, with infinity for no block. Use the breakpoint for a non-strict target. Repeating a block t times with a linear gates costs r^t + a (r^t-N^t)/(r-N), by substitution. Here r>N. Therefore the repeated circuit has that same exponent counting all gates. For fixed independent concatenations the log slopes average with weights k. This observation does not apply to joint reoptimization.

## A gate lower bound from slice ranks

Let c_k(t) be the maximum number of entries from the multiset containing binomial(k,j) copies of 2^j, j=0,...,k, whose sum is at most t. Take the cheapest entries first.

In an input encoder, each weakly connected component owns disjoint input coordinates and touches a disjoint set of product indices. Pick one coordinate in each component. The corresponding tensor slice is a sum of at most as many rank-one matrices as there are product indices in that component. This also holds for the decoder, picking one output coordinate per component, since each product has only one node in the decoder. All input and output coordinates occur. Thus each network has at most c_k(r) components. With m sources and b binary gates, a network has at least m-b components, since a gate merges at most two. The input networks cost at least N-c_k(r) each, and the decoder costs at least r-c_k(r). Adding products gives G >= 2r+2N-3c_k(r).

For t>=1, c_k(t+2)<=c_k(t)+1 because only one slice costs 1. Hence the minimum of 2r+2N-3c_k(r) over r>=L>=1 is attained at L or L+1. Checking just L would not always be valid.

Use the Bläser radical bound as presented in Zuiddam, Theorem 4, https://arxiv.org/pdf/1504.05597 . Let a(j)=sum_{i<j} binomial(k,i), saturating at N. Powers of the radical of C[x_1,...,x_k]/(x_i^2) are spanned by monomials of degree at least the power. Thus L=max_m [a(2m-1)+2(N-a(m))], 1<=m<=k+1. It is at least 2N-1 and is (3-o(1))N by choosing m near k/3. For t<=3N+1, c_k(t) <= sum_{j<k/4} binomial(k,j) + t/2^(k/4) = o(N) by binomial concentration. Consequently every block costs at least (8-o(1))N gates.

## Finite certificates

Run python w_gates.py. For epsilon=1/q, scan all k until L^q <= 2^((q+1)k) for the recursive test, or the gate lower bound to the qth power satisfies that inequality for the direct total-gate test. Earlier k are excluded. To translate the first surviving k to a gate lower bound for all larger powers, the script checks k+1 separately. From k+2 onward G >= 2r-N >= 3N-2 suffices. Neither threshold asserts attainability.

A constructive upper bound for the direct test follows from the ranked zeta transform algorithm of Björklund et al., https://arxiv.org/abs/cs/0611101 . Store k+1 rank layers, transform both inputs, multiply at each subset keeping only degrees through k, invert and take the required rank. Three transforms cost at most 3k(k+1)N/2 additions. Truncated polynomial multiplication costs (k+1)(k+2)N/2 products and k(k+1)N/2 additions. Total at most (k+1)(5k+2)N/2. This is an upper bound, not a claim of optimality.
