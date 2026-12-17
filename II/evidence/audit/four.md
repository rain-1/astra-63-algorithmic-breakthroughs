# Four grouped W factors in 36 rational products

We give a symmetric decomposition with rational coefficients. Here each product multiplies two linear forms. The gate count for computing these forms is separate. The method improves the 40 cubes in our previous [sign construction](../../swarm/tensors/README.md). No claim of optimality or bibliographic priority.

## Setup

Use variables x_A indexed by subsets of four labels. Write a=x_empty, p=x_full, s_i=x_{i}, t_i=x_{complement of i}, d_ij=x_{complement of i,j}. For each of the eight sign vectors σ with first sign positive write

    h=∏σᵢ,    S=Σσᵢsᵢ,   T=Σσᵢtᵢ/4,    D=Σ_{i<j}(σᵢσⱼ−h)dᵢⱼ.

The target cubic F is the sum x_A x_B x_C over ordered partitions of the labels. Terms with an empty part are 3a²p, 6a Σsᵢtᵢ and 6a times the sum of products of complementary d's. All other terms sum to 6 Σsᵢsⱼdᵢⱼ for i<j.

With E uniform over signs, orthogonality gives E D=E h=0, E DS²=2 Σsᵢsⱼdᵢⱼ and E hD²=2 times the sum of complementary d-products. Indeed the pair characters are distinct and orthogonal to h. Their pairwise products equal h exactly on complementary pairs. Hence putting

    Q = ((D+S)³+(D−S)³)/2 − (D−ha)³
      = 3DS² + 3haD² − 3a²D + ha³

gives F = 3a²p + 6a Σsᵢtᵢ + E Q. The all-plus row gives a³, so remove it and initialize P=p+a/24. Use the other three positive-h rows unchanged, costing nine cubes.

## Combining two layers of the cubic

The four negative-h sign vectors are orthogonal with squared length four. Consequently Σ_{h=−1} ST = Σ_i sᵢtᵢ. On each negative row we now want Q+48aST, with outside factor 1/8. Previously each row cost seven cubes. The following compression uses six.

Use these three rows of constants (c,u,v,w):

    (−1,  1/3, −1/2, 1)
    ( 1,  1,    1/2, 4/3)
    ( 2, −1/3,  0,   7)

For each, put g=6hv/5, L=uD+ga, Y=S+(20h/3)cT. Form the pair

    (w²/2) [(L+Y/w)³ + (L−Y/w)³] = w²L³ + 3LY².

To verify the sum of the three pairs, observe that Σu(1,c,c²)=(1,0,0) and Σv(1,c,c²)=(0,1,0). Thus 3ΣLY²=3DS²+48aST. Also Σw²u³=0 and Σw²u²g=h. Therefore the remaining sum Σw²L³ equals 3haD² plus terms divisible by a². The latter can be paid for by changing P, at no extra cube.

Concretely for each negative row add to P the linear form

    −D/8 + ha/24 − Σ w²(ug²D/8 + g³a/24).

The sum of the weighted pairs carries the factor 1/8. The last three cubes are 3a²P=((P+a)³+(P−a)³)/2−P³. Total: 9+4·6+3=36. Over characteristic zero a cubic determines its symmetric trilinear form. This produces a grouped decomposition over the rationals and hence over the complex numbers.

Run python3 w4.py. The returned integer weights refer to integer forms, with one common positive divisor. All 4096 ordered entries are tested against ordered partitions. To compute subset convolution, multiply each form on the two inputs, then add the products with weights times the corresponding form coefficient at the complement of the desired output, divided by the common divisor.

## Why the weighted lower bound stops at 34 in this class

Consider the [three-subspace test](../spectrum/README.md) with U,V the monomial spans outside two nonempty downward-closed families P,Q. Even allow arbitrary Z. For the coordinate complements, condition 3 implies Z injects into the dual of the monomial products of P and Q. Condition 4 forces Z to annihilate the products from the two excluded families. Hence its dimension is at most the number of distinct disjoint unions from P,Q that are not disjoint unions from both excluded families. Empty downsets cannot help since either complement is then zero.

The short exhaustive check in barrier.py tests all 167² pairs. Only 12 pass this dimension test with a putative score of at least 35. All have score 35 and require dim Z=15. Both include the empty set and all singles, and the only other allowed masks are a pair of complementary doubles, distributed across the two families. By renaming, these are 13 and 24.

For arbitrary complements we can lift those two monomials to (x₁−x₂)x₃ and (x₂−x₁)x₄ respectively and leave the other basis vectors unchanged. Both lifts are annihilated by x₁+x₂. All products of lifted bases are annihilated under full-coefficient pairing by x₁+x₂, since products of just singles and units have degree at most two. Condition 4 already forces Z into the hyperplane of forms with zero constant coefficient, because the two excluded doubles 14 and 23 multiply to the full monomial. At dimension 15 this forces Z to equal that hyperplane. In particular Z contains x₁+x₂, contradicting condition 3 for the displayed lifts. Thus **34 is the exact maximum for this test with monomial downsets on its first two legs**. This limitation applies neither to general subspaces nor to tensor rank itself.
