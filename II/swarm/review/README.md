# Independent review and a stronger matrix endpoint

## Closing the earlier 153–156 interval

**Result.** Over GF(2), exactly 156 XORs are necessary and sufficient at 49 ANDs in the two-level separated 4×4 matrix multiplication model even if every node independently selects any of the 36 rank-seven decompositions. This is a family of 36⁸ ordered choices with the product order at each node fixed by the file. Use arbitrary cancellation and sharing inside the three linear circuits. Keep the resulting product list and output map fixed. No claim about all rank-49 decompositions is needed.

The 36 identities come from the [finite search](../../f2/README.md). For each input leg and the transposed output leg, write its linear forms as masks on four bits. Let U={1,2,4,8} denote the coordinate masks. There are only six distinct sets S of masks across the 108 legs. The supplied script checks the following finite facts directly. Let H={1,2,4,6,9} ∪ {8}.

1. Each S has seven distinct masks and at most three coordinate masks. If it has three, all its other masks contain the missing coordinate.
2. For every S, the intersection of S with the span of S∩H is contained in H, and S has some element outside H.

In one linear network the required outputs are u⊗v with u in the outer S and v in the corresponding child set Sᵤ. These 49 distinct masks include at most nine coordinates. Thus 40 XORs are mandatory. Suppose 40 suffice. The outer leg must have three coordinates, with missing coordinate e. Every computed gate must be a non-coordinate target, leaving no room for helpers.

Consider the first computed u⊗v with u containing e and v outside H. Such targets exist by facts 1 and 2. The sum of two nonzero binary rank-one matrices can be rank one only when their first factors agree or their second factors agree (independence in both factors gives rank two).

* If second factors agree, both equal v. At least one first factor contains e. That predecessor cannot be a raw input since v is not a coordinate, and contradicts the choice of the first target.
* If first factors agree, both equal u. Since u contains e it is not a coordinate, so neither predecessor is a raw input. Both inner labels belong to Sᵤ∩H by minimality. Fact 2 forbids their sum v.

This proves at least 41 gates on each leg. Transposing the last network adds 49−16=33 gates, so 3·41+33=156. The witness mm4-49.json attains it. Run python3 endpoint.py to check the finite facts and the polynomial identity of that circuit. For exhaustiveness of the 36 choices the archive includes the original enumeration in f2.

## The ten-gate gap also survives all 36 choices

Allow either classical multiplication or any rank-seven identity at every node. At a classical root the eight children are indexed by (i,k,j) in the binary cube. Each leg groups the children into four parallel pairs sharing one outer coordinate, one direction per leg. If t children use seven products, every pair incident to a selected vertex demands at least four distinct non-coordinate masks on that leg. Different pairs on a leg have disjoint outer coordinates. With E(t) the minimum incident-edge count, this forces 48−t+4E(t) XORs after transposition.

Checking all 256 vertex subsets gives E(t) = 0,3,5,7,8,10,11,12,12. The resulting bounds 48,59,66,73,76,83,86,89,88 all have witnesses from the earlier fixed-identity search.

At a rank-seven root with t rank-seven children, each leg contains 28+3t distinct masks with at most 12 coordinates. The total therefore costs at least 3(16+3t)+(56−t)−16 = 88+8t XORs. In particular no such circuit improves the classical-root hard-budget minima for budgets 56 through 64.

The exact cost at a 59-AND cap remains 83. A mixture of the 56- and 64-product endpoints predicts 73. The supporting line X ≥ 48+5(64−A) holds also on rank-seven roots by the preceding estimate. Thus the dual gap is exactly ten. The same argument gives ten at budget 61. We do not infer the full frontier at caps 50 through 55.

## Other checks

The independent rank-40 implementation in w4audit.py uses fractions, signs with the last coordinate fixed, and canonical subset convolution on every pair of basis vectors. The emitted rank40.json lists signed rational weights and linear forms. The tensor team's separate integer check uses signs with the first coordinate fixed. We checked the cyclic convolution hand proof including the two-by-two pencil and the transposition assumption. The direct-sum dual is structural. Its right side still involves unknown tensor ranks. No priority or formal-verification claim is made.
