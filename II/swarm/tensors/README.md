# Forty products suffice for four grouped W factors

Over the complex numbers let R(k) be the ordinary three-leg rank of the grouped Kronecker power of W = e₁⊗e₀⊗e₀ + e₀⊗e₁⊗e₀ + e₀⊗e₀⊗e₁. Equivalently it counts products of linear forms for subset convolution on k labels. Linear arithmetic is free. The certificate below has rational coefficients.

**Result.** We have 33 ≤ R(4) ≤ 40. The upper bound beats the exact cost 48 of *every* independent recursion using blocks of at most three factors. This does not claim minimum rank 40, a reduction in all arithmetic operations, or bibliographic priority.

## The cubic

Let Z = {1,2,3,4}. Denote coordinates of a 16-vector by x_A, indexed by subsets of Z. Put a=x_∅, p=x_Z, s_i=x_{i}, t_i=x_{Z∖{i}}, d_{ij}=x_{Z∖{i,j}}. Grouping three legs gives a symmetric tensor whose entries are one on ordered partitions (including empty parts), zero elsewhere. Its diagonal cubic is

    F = 3a²p + 6a Σ_i s_i t_i
        + 6a (d₁₂d₃₄ + d₁₃d₂₄ + d₁₄d₂₃)
        + 6 Σ_{i<j} s_i s_j d_{ij}.

A rational weighted cube c ℓ³ gives the simple three-tensor c ℓ⊗ℓ⊗ℓ by polarization in characteristic zero. For subset convolution, compute one product ℓ(x)ℓ(y), and add c times this product times the coefficient of ℓ indexed by Z∖S into output S. The certificate counts products, without charging linear gates.

## The sign construction

Use the eight sign vectors σ with σ₁=1 and σ₂,σ₃,σ₄ independently ±1. Write E for their uniform average. Define

    h = σ₁σ₂σ₃σ₄,     L = Σ_i σ_i s_i,
    D = Σ_{i<j} σ_iσ_j d_{ij},     D₀ = Σ_{i<j} d_{ij},
    B = D − hD₀.

The seven characters h and σ_iσ_j are the distinct nonconstant characters of the three-bit cube. By orthogonality,

    E h = E D = E B = E hL² = 0,
    E L²B = E L²D = 2 Σ_{i<j} s_i s_j d_{ij},
    E hB² = E hD² = 2(d₁₂d₃₄ + d₁₃d₂₄ + d₁₄d₂₃).

Indeed, the last average requires a product of two pair characters equal to h, which means complementary pairs. The shift by hD₀ leaves the two relevant moments unchanged and makes B vanish at the all-positive sign.

For each sign, form three weighted cubes

    Qσ = ((B+L)³ + (B−L)³)/2 − (B−ha)³
       = 3BL² + 3haB² − 3a²B + ha³.

Thus E Qσ equals the last two terms of F. At the all-positive sign Qσ = a³. Remove this summand from the average, absorbing its contribution a³/8 into 3a²p. The resulting exact formula is

    F = 3a²(p+a/24) + 6a Σ_i s_i t_i + (1/8) Σ_{σ≠++++} Qσ.

For any z, 3a²z = ((z+a)³+(z−a)³)/2 − z³. Also 6ast = Σ_{u,v=±1} uv(a+us+vt)³/4. We obtain **3 + 4·4 + 7·3 = 40** weighted cubes. The shift avoids three entire summands compared with the unshifted sign construction.

Run `python3 certificate.py` to check all 16³ ordered entries using integers, with common denominator 384. The program exports the actual linear forms and signed weights. No numerical fitting is involved.

## Comparison with independent recursion

[Zuiddam, Theorem 12 and the preceding discussion](https://arxiv.org/pdf/1504.05597#page=8) gives R(1)=3, R(2)=7, R(3)=16. The cube upper bound is due to [Chen, Chitambar, Duan, Ji and Winter, Theorem 4](https://arxiv.org/pdf/1003.3059#page=3). For k=4, Zuiddam's Theorem 4 with m=2 gives 16−5+2·11=33 by radical dimensions. [Canino, Casarotti and Santarsiero](https://arxiv.org/abs/2512.05828) provide the general upper bound (k+2)2^(k−1), giving 48 at k=4. Their per-factor partially symmetric format imposes extra constraints. A linear form in this note may mix all 16 coordinates arbitrarily.

With separate child calls, block sizes at most three and no cross-branch pruning or sharing, the exact minimum D(n) obeys D(0)=1 and D(n)=min_j R(j)D(n−j) over available sizes j. Each child separately requires at least D(n−j) products, and optimal children attain it. Thus D(4)=min(3·16,7²)=48, whereas R(4)≤40. This is the earliest possible strict separation for that library. At seven factors the exact baseline is 768, while the cited upper bound is 576.

For all n=3q+r, 0≤r<3, D(n)=16^q times 1,3,7 respectively. Indeed two ones can be replaced by a two, a one and two by a three, and two twos by a three and one, all at lower cost. These exchanges leave at most one block smaller than three. The four-factor construction gives R(4m)≤40^m, improving the repeated-block exponent from log₂(16)/3 to log₂(40)/4. This is a comparison with the specific restricted library, not an improvement on optimal asymptotic rank.

## Audit of the earlier certificate

The previous lower-bound recurrence using 15 for R(3) is sound but weaker. Its first certificate at n=7 for a three-factor library was a statement about those bounds only. The asymptotic sandwich for that certificate remains valid, including after the finite replacements R(3)=16 and U(4)=40. Changing a finite number of lower estimates leaves their positive log excess and limiting ratio intact. The joint benchmark (n+2)2^(n−1) is unchanged for large n.

## Five factors by a different filter

**R(5) ≤ 103 over C.** Take Z = {1,2,3,4,5} and use the corresponding a,p,s_i,t_i. Split the partition cubic into 3a²p + 6a Σ_i s_i t_i (3+20 cubes by the same polarization) and the ordered partitions with all parts of size at most three.

For the latter terms, take a primitive fifth root ζ. Average the following 80 weighted cubes over j = 0,...,4 and over the 16 sign vectors σ with σ₁ = 1. Write χ_A = ∏_{i∈A} σ_i.

    χ_Z (Σ_{|A|≤3} ζ^(j|A|) χ_A x_A)³.

For a triple (A,B,C), the j-average imposes 0 or 5 on the sum of the three subset sizes since their sum is at most 9. The sign average requires labels 2,3,4,5 to occur an odd number of times each, excluding 0. With five incidences, those four labels must each occur once and label 1 must occur once. Conversely every allowed partition survives with coefficient one per ordered triple. This proves 23+80=103.

Run `python3 five.py`. It checks all 32³ ordered entries over the fifth cyclotomic field by reducing exponents modulo five and testing equality modulo 1+ζ+ζ²+ζ³+ζ⁴. The coefficient denominator is 1920. The grouped symmetric format permits arbitrary linear forms on 32 coordinates.

The exact independent three-factor-library cost at five is 7·16=112. With independent blocks up to four the optimum is min(112,3R(4)), lying in [99,112]. The bound 103 alone beats the latter if R(4)≥35. At present the 33 lower bound does not decide that question. Again no priority claim is made.
