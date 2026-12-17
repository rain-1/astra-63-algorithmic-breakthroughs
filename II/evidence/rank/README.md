# Filtering grouped W powers with truncated signs

These are upper certificates for the ordinary grouped three-leg rank R(n) over C. They also hold for its symmetric rank on three legs. No claim about novelty, optimality or runtime is intended. Linear maps are free. The stricter partially symmetric model imposes a separate factorization within every grouped linear form.

**Results.** We obtain R(5) ≤ 86, R(6) ≤ 194 and

    R(n) ≤ (n/2 + O(√(n log n))) 2^(n−1).

The last bound improves the leading coefficient of the general (n+2)2^(n−1) upper benchmark from [Canino, Casarotti and Santarsiero](https://arxiv.org/abs/2512.05828) after grouping. It does not contradict an exact rank statement in a stricter format. The ratio to 2^n is still allowed to grow linearly.

## Why the sign truncation works

The cubic F_n has an ordered term x_A x_B x_C for each ordered partition of {1,…,n}, allowing empty parts. A weighted cube is a symmetric simple three-tensor by polarization. Let a=x_∅ and p=x_full. Take independent bits b₂,…,b_n, set b₁=0, σ_i=1−2b_i and h=∏σ_i. For A of size d expand

    χ_A = ∏_{i in A}(1−2b_i).

Delete all monomials of degree ≤ d−2 in b. Call the result q_A. Thus at row b of Hamming weight r, q_A vanishes whenever d>r+1. Equivalently, with u=|A∩supp(b)|, q_A is the sum of (−2)^j binom(u,j) for max(0,d−1)≤j≤d.

Set V_b(t)=Σ_A q_A x_A t^|A|. Write E for the uniform mean over b. Then

    F_n = E h [t^n] V_b(t)^3.

Indeed the untruncated expression picks exactly terms with every label from 2 to n present an odd number of times. Of n incidences, those n−1 labels require one each. They cannot occur twice, so label 1 receives the remaining incidence. Every product error caused by truncation has bit degree ≤ n−2. Its signed average vanishes because each monomial misses a bit. By the same argument E h [t^l] V_b(t)^3 = 0 for 0≤l≤n−2. Both claims remain valid with the same subset variables suppressed throughout, yielding the corresponding restriction of F_n.

## A general upper bound

Let s=ceil((n−1)/2+√(n ln n)) and m=3(s+1)−n+1. For large n, n/2<m<n and m≥2. Use on every row the *same* linear functional [t^n]+[t^(n−m)]. The second coefficient vanishes after averaging, as just proved.

For r≤s, V_b³ has degree at most 3(s+1)<n+m. The two requested coefficients are exactly those of degrees congruent to n modulo m. Averaging over the mth roots of unity with weights z^(−n) extracts them using m cubes. On the exceptional rows simply recover that same functional by 3n+1 evaluations via interpolation. By the elementary binomial tail bound Pr(r>s)≤exp(−2n ln n/(n−1))≤n^(−2). Thus the total cost is at most 2^(n−1)(m+(3n+1)n^(−2)), proving the estimate. The high rows cannot just drop the lower coefficient individually.

## Five factors

Set all variables of sizes n−1 and n aside. Their contribution is 3a²p+6a Σ_i s_i t_i with s_i=x_{i} and t_i=x_{full minus i}. In the truncated remainder write V=a+zS+z²D+z³T. For the row of weight zero the fifth coefficient vanishes. For the four rows of weight one the fifth coefficient is 3 S D². For the remaining 11 rows a five-root orbit gives [z^5]+[z^0], since the degree is at most nine. Their h sum is 3, so absorb the unwanted 3a³/16 into the initial 3a²p by replacing p with p−a/16.

For row j with only b_j=1, write S_j=S₀−2s_j, where S₀=Σ s_i. Its signed contribution −3 S_j D_j²/16 equals

    −((S_j+D_j)³ + (S_j−D_j)³)/32 + S_j³/16.

The last term can be absorbed into the polarized singles. Write Σ s_i t_i = S₀ Q₀ + Σ_{j=2}^5 S_j Q_j, with Q₀=−t₁+Σ_{j>1} t_j/2, Q_j=(t₁−t_j)/2. For j>1 use

    H(U,S,u) = ((U+uS)³−(U−uS)³)/(4u),
    H(a+Q,S,9/16) − H(a−Q,S,7/16) = 6aSQ + S³/16.

The ordinary polarization of 6a S₀ Q₀ takes four cubes and 3a²(p−a/16) takes three. Hence 11·5 + 4·2 + 5·4 + 3 = 86. Run python3 w5.py for exact verification on all 32768 ordered entries.

## Six factors

Set aside the same two top layers, costing 3+6·4=27 cubes. For the remaining variables each V has degree at most four. Weight zero contributes nothing. The five weight-one rows need one cube each (the degree-two layer cubed). On the ten weight-two rows use five roots to extract degrees six and one from a polynomial of degree at most nine. The degree-one contamination is 3a² times a linear form, absorbed by shifting p. For the remaining 16 rows use seven roots to isolate degree six through degree twelve. Total 27+5+10·5+16·7 = 194. Run python3 w6.py. It checks every root orbit and every symmetric entry exactly.

## Comparison with optimal independent recursion

The first three exact grouped ranks are 3,7,16 by [Zuiddam, Section 5](https://arxiv.org/pdf/1504.05597#page=8). The [weighted lower bound](../spectrum/README.md) gives 34 and 72 at four and five factors. Any proper independent first split requires at least the product of the two corresponding ranks. At five factors this gives min(3·34,7·16)=102. At six it gives min(3·72,7·34,16²)=216. Allowing separately optimized child calls does not evade the bound when each call computes the full smaller problem independently. The new constructions save at least 16 and 22 products respectively. Even the previous lower bounds 33 and 68 suffice for strict separations. We did not need to reach 35 at four factors. See the [four-factor compression](../audit/four.md) for the interval 34–36.
