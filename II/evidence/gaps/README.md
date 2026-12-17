# An unbounded gap at a real Pareto point, even with every binary gate

## Statement

Use finite acyclic circuits with arbitrary two-input Boolean truth tables, free constants, wires and fan-out. Count each gate once. Primary inputs and constants have depth zero. Gates have depth one plus the greater depth of their arguments. Outputs are designated wires. There is no restriction on cancellation, nonlinear intermediates, mixing unrelated inputs, or sharing between output groups.

Write 123 for the OR of bits 1,2,3. In a second version replace every OR by parity. The following theorem holds in both versions, even though all 16 gate types remain available.

* **A**, a six-bit prefix task with two extra outputs, asks for 12, 123, 1234, 12345, 123456, 36, 1236.
* **B**, the ordinary five-bit prefix task, asks for 12, 123, 1234, 12345.

For positive integers p and q take p independent copies of A and q of B on disjoint input coordinates. The circuit is free to mix all the inputs. Let F(d) be the minimum total gate count with depth at most d. The complete frontier is

| Depth cap | Minimum gates |
|---|---:|
| 0, 1, 2 | impossible |
| 3 | 8p + 5q |
| 4 | 8p + 4q |
| 5 and above | 7p + 4q |

For p>q the point at depth four is strictly Pareto-optimal and does not minimize gates + w × depth for **any** nonnegative w. To beat or tie depth three requires w≤q. To beat or tie depth five requires w≥p. The line between the endpoints predicts (15p+9q)/2 at depth four, leaving a vertical gap of (p−q)/2.

In particular p=2m, q=m gives exactly (3,21m), (4,20m), (5,18m), missing m/2 gates at the middle point. Every extra input is real, every gate costs one, and all three depths have actual optimal designs. With q=1 and p growing, the relative gap in the middle tends to 1/16. This is a family with a fixed maximum depth and growing width. It does not show a growing fractional gap or a lower bound for a fixed-output primitive. Only gate count and depth are at issue.

## Upper bounds

For A, compute all prefixes serially and compute 36 and then 1236 = 12 ⋆ 36 separately. This uses seven gates and depth five. Add one helper 45. Compute the prefixes through 1234 serially, and use

    12345 = 123 ⋆ 45
    123456 = 1236 ⋆ 45.

This costs eight gates and depth three. For B, the serial circuit has four gates and depth four. One extra helper 45 lets the last output use 123 ⋆ 45 at depth three. All displayed unions are disjoint, so ⋆ may be either OR or XOR. Run the constructions in parallel. Depth below three is impossible since a depth-two wire depends on at most four input bits.

## Lower bounds

Every required output is distinct and depends on at least two variables. Choose one physical gate delivering each required output, for a total of 7p+4q designated gates. Call *every* remaining gate a helper, even if it produces a copy or complement of some designated output.

### Local obstruction

Suppose none of a copy's designated output gates directly takes a helper as input. A new local target then needs two distinct, nonconstant signals local to that copy. A foreign operand cannot help: fixing the foreign inputs reduces the result to a unary function of the other operand, and no target is a unary function of a different nonconstant local target or raw input. Constant operands and duplicate operands fail for the same reason.

For OR, a new target can therefore only be the union of its two supports. To see this, evaluate the gate on zero and on unit inputs. With incomparable operand supports, one can separately activate either exclusive part. Monotonicity on the input cube forces the both-active value to be one for any nonzero result, leaving a projection, a constant, or OR. With nested supports the attainable pairs form a chain; a monotone output is a projection or a constant. For parity, distinct nonempty masks over GF(2) are independent. If a target parity factors through the pair it lies in their linear span, by the kernel criterion. The only new nonzero possibility is their symmetric difference.

Starting from the singletons, the new designated targets available at each round without helpers are exactly the following, for both operations.

| Round | A | B |
|---|---|---|
| 1 | 12, 36 | 12 |
| 2 | 123, 1236 | 123 |
| 3 | 1234 | 1234 |
| 4 | 12345 | 12345 |
| 5 | 123456 | — |

Thus every A copy at depth three or four, and every B copy at depth three, must have at least one designated output gate directly reading a helper. The same helper might conceivably serve several copies. We must still exclude that saving.

### Why encoding across copies cannot reduce the bound

Call the copies requiring help deficient. In each deficient copy i choose one designated gate reading a helper and let its output be Tᵢ. Each such gate has at most one remaining argument that is neither a constant nor a helper. This argument is a raw bit or a designated output. Fix inputs of the non-deficient copies. Draw an arrow i→j when the remaining argument comes from deficient copy j, and record the particular bit it probes.

The graph has outdegree at most one. Its cycles are vertex-disjoint. Every cycle contains an edge i→j whose probed bit differs as a function from Tⱼ. Otherwise, the selected physical gates themselves would form a directed cycle in the circuit. This includes loops. Choose one such edge per cycle.

In copy j at the head of each chosen edge, choose two local inputs with the same probed bit but opposite Tⱼ values. This is possible because distinct nonempty ORs, or distinct nonempty parities, cannot determine one another. The disjoint cycles cause no conflicting requirements. For all remaining deficient copies choose any two local inputs giving different selected outputs. Take the Cartesian product of these pairs of inputs.

On this restricted set of inputs, the entire vector of selected outputs can be recovered from the vector of helper values. Indeed, delete the chosen edges, whose probed bits are now constants. The remaining graph is acyclic. Process its sinks first. A selected gate with known helper values and a fixed second input gives its own selected output. This identifies its chosen local input, hence all raw and designated bits on that copy. Every remaining dependency can now be resolved in reverse topological order.

If there are s deficient copies, all 2^s selected-output vectors occur. With h helpers their values have at most 2^h possibilities. Hence h≥s. Adding the designated gates gives exactly the three claimed counts.

## How general is the counting argument?

The argument uses a separate pair of test assignments per deficient copy and at most one unresolved operand per chosen output gate. It applies whenever the local targets are nonconstant and pairwise incomparable under unary functional dependence, including comparison to local input bits. It proves one helper per deficient copy. It does not imply additivity for arbitrary circuit size or for larger local helper deficits.

A common depth cap is a maximum over copies. Mixing depth-three and depth-five designs in parallel still has depth five. The convex combination would describe an averaged deadline, a different constraint. This is why independent replication can convexify a pooled additive AND budget yet preserve and amplify this gap under a hard depth cap.

## Checks

Run `python3 verify.py`. This enumerates all truth tables of every possible binary gate on legal local source pairs, checks both explicit designs on every input, verifies the side-bit condition and the two- and three-copy layer closures, and tests the numerical frontier identities. The proof above, not bounded testing, handles arbitrarily many copies and arbitrary helper gates.

No claim of priority is made.
