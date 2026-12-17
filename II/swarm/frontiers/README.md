# An unsupported optimal circuit for cyclic convolution

## Model and result

Work over GF(2). Inputs, outputs and all internal forms are bits. In a separated bilinear circuit, XOR networks encode the two operands independently. Each AND combines one encoded bit from each operand. A third XOR network decodes the products. Two-input gates cost one each, with free zero, fan-out and wire permutation. Sharing and cancellations within each linear network are unrestricted. An unsupported Pareto point is efficient under a hard AND cap yet loses to another design for every nonnegative linear AND price when an XOR costs one.

Multiply (a + bt) by (x + yt + zt²) modulo t³−1. The output is

    (ax + bz, ay + bx, az + by).

The complete (AND, XOR) frontier in this model is **(4,8), (5,6), (6,3)**.

* Four products: p=a(x+y), q=b(x+z), s=(a+b)x, u=(a+b)(x+y+z). Return (q+s, p+s, p+q+u). Reuse x+y and a+b. Four encoding XORs and four decoding XORs suffice.
* Five products: ax, ay, bx, bz, v=(a+b)(y+z). Return (ax+bz, ay+bx, ay+bz+v). Two encoding XORs and four decoding XORs suffice.
* Six products: the displayed formula needs three decoding XORs.

At AND price w the middle point could win only if w≤2 and w≥3 simultaneously. With two independent jobs and a pooled budget of ten ANDs, the two endpoint designs use eleven XORs. This saves one XOR compared with two separate five-AND designs. The convex envelope proves optimality for independent designs at this pooled budget. Joint cross-job circuits are a different model.

## Hand proof of optimality

All products can be assumed used, with nonzero factors and nonzero output coefficient vectors, since otherwise deletion improves the design. Label a product by its three nonzero masks (A,B,C), on the first input, second input and outputs, respectively.

**Transposition.** Let h be the minimum XOR count to generate the three banks of masks independently from the corresponding coordinate inputs, summed over banks. For a fixed list of r terms and q nonzero outputs the minimum forward XOR cost is

    h + r − q.

Indeed a pruned XOR map with m used inputs, n nonzero outputs and s gates has 2s+n wire uses, counting output ports. Reversing edges and summing contributions at each of the m+s sources of these uses costs (2s+n)−(m+s) gates. Transposing back gives equality. Repeated wire outputs are allowed. Apply this to the map from q input coordinates to the r C masks. In the convolution example q=3.

**Three products are impossible.** Let X, Y, Z denote the sums of the outer products C Bᵀ in the groups with A=a, b, a+b. Then X+Z=I, Y+Z=P where P is the cyclic shift. Hence X+Y=I+P. These matrices have ranks 3,3,2. Each term counts in two equations, forcing 2r≥8. With four products, the group sizes are exactly 1,1,2. With five products, A=a+b still must occur since I and P would otherwise require six products.

**Four products require eight XORs.** Write X=uvᵀ and Y=u'v'ᵀ. The column and row spaces of I+P are the even-parity plane. Its rank is two, so u,u' are distinct nonzero even vectors and v,v' are as well. Both B and C therefore need at least two non-coordinate forms.

In fact each needs a third. Since Z=I+uvᵀ has rank at most two, vᵀu=1 (otherwise I+uvᵀ is invertible), and Z has rank two. Thus Zu=0 and Yu=Pu≠0, giving v'ᵀu=1. The two B masks for Z must span the row space of Z, which is u-perpendicular. Neither v nor v' lies in that plane and just one coordinate vector lies there since u has weight two. One more non-coordinate B form is therefore necessary. Transposing the argument gives the identical claim for C. The A bank needs a+b. Thus h≥1+3+3, and transposition gives at least 7+4−3=8 XORs.

**Five products require six XORs.** Each of B and C must contain a non-coordinate form, since slicing at any coordinate on either leg gives rank two, and three separate coordinate slices would require six products. If h≤3, A needs one gate, so B and C would each have exactly one XOR. Each bank then contains only coordinates and one pair sum. Partition each of the two three-dimensional legs into that pair and its singleton. Every outer product stays inside one of the four resulting rectangles.

The matrix aI+bP has six nonzero entries forming a bipartite six-cycle, alternating a and b. Inside any such rectangle the product count is at least its number of occupied cells. For one cell this is immediate. Two cells in the same row or column have independent labels, and two disjoint cells have independent row supports. The only remaining case is a 2×2 rectangle with three edges. After row/column permutations and interchanging a,b it reads [[a,b],[0,a]]. Its matrix pencil spans I and the single off-diagonal matrix E. Among I, E, I+E only E has rank one. Two products would require two independent rank-one matrices spanning this pencil, which is impossible. There is no four-edge rectangle in a six-cycle. Summing across the rectangles forces six products, a contradiction. Hence h≥4, giving at least 4+5−3=6 XORs.

**Six or more products require at least three XORs.** The three output bilinear forms are distinct and each has matrix rank two. Each needs its own XOR output node. This finishes the proof.

## Exhaustive finite census

Dimensions a,b→c label the two input lengths and output length. Counts are for all labelled tensors, including zero or repeated outputs. Permuting output bits is free, but all 2^(abc) truth tensors are counted independently. No quotient by basis change was taken.

| Dimensions | Maps | One Pareto point | Two | Three | Strictly unsupported interior point |
|---|---:|---:|---:|---:|---:|
| 2,2→2 | 256 | 218 | 38 | 0 | 0 |
| 2,2→3 | 4,096 | 2,914 | 1,182 | 0 | 0 |
| 2,2→4 | 65,536 | 48,014 | 17,522 | 0 | 0 |
| 2,3→3 | 262,144 | 156,790 | 103,410 | 1,944 | 156 |

For 2,3→3 the 156 examples have exactly two frontier shapes. Twelve have (4,8),(5,6),(6,3) and 144 have (4,7),(5,6),(6,4). The absolute gap at the middle point is 1/2 XOR, the fractional gap is 1/12, and an independent batch of two attains every Pareto point's convexified cost at integer budgets. The remaining three-point designs have collinear points, so at least one price supports each middle point. These scores concern Pareto points. Interpolating over integer budgets that are not Pareto points can produce additional gaps.

### Exhaustion method

1. For each leg independently, enumerate all signal banks reachable by starting with the coordinate vectors and repeatedly adjoining the XOR of any two available masks. The number of added masks equals the gate count, since a redundant zero or repeated signal can be deleted with free fan-out. This procedure permits cancellations. For dimensions 2, 3 and 4 it produces 2, 15 and 1,857 banks.
2. For each triple of banks, allow every rank-one generator A⊗B⊗C formed by selecting one available mask from each. The tensor bit for (i,j,k) has index (i b+j)c+k. Use min-plus dynamic programming to find the shortest XOR of generators for every tensor. For each generator g, every pair M,M⊕g is relaxed in both directions at cost one. Updating in place is exact because the second traversal of the same edge costs two and cannot improve an entry. Coordinates guarantee that distances never exceed abc.
3. Retain the candidate with r products and cost h+r−q for each tensor, using the total bank cost h and its number q of nonzero output maps. The transposition argument applies even to linearly dependent products. For a fixed bank a longer representation cannot improve either count. Unused bank entries can overestimate the required cost, but trimming the banks restores an enumerated smaller bank. Conversely, a Pareto-optimal circuit with its actual banks cannot be beaten by a shorter decomposition using those banks. Thus the Pareto census is exact. A tensor with zero output ports can simply add those ports for free.
4. Take the lower convex hull using integer slopes. Compare costs to the hull via exact rational arithmetic. Mask 43169 describes the cyclic example up to output permutation.

Run `sh run.sh` here with a C++17 compiler and Python 3.10+. It generates temporary binary arrays containing candidate costs before Pareto pruning. The arrays are not exact fixed-rank cost tables for dominated ranks. The hand proof is independent of the census. No priority claim is made.

### Counting holes between attainable budgets

When we score *all* integer budgets, a missing intermediate design can be worse than a strict unsupported point. The scores below take maxima over maps at each shape. The relative score divides the vertical gap by the true XOR minimum where positive.

| Dimensions | Largest gap | Largest relative gap | Largest minimum common batch |
|---|---:|---:|---:|
| 2,2→2 | 0 | 0 | 1 |
| 2,2→3 | 1/2 | 1/8 | 2 |
| 2,2→4 | 2/3 | 1/6 | 3 |
| 2,3→3 | 2/3 | 2/15 | 3 |

For example, mask 13673 at 2,2→4 has points (3,4),(6,3). A 5-AND budget still needs 4 XORs, versus 10/3 interpolated. As a separate diagnostic, strict unsupportedness measures actual Pareto choices erased by pricing. Each maximal lower face in these scans either has both endpoints and no further supported points, or has supported designs at every integer. In the first case, the budget one step from an endpoint needs a multiple of the face width in independent jobs. In the second, one job suffices. Thus taking the least common multiple over consecutive supported-point spacings is exact for these data. It need not be exact for arbitrary configurations of collinear points.
