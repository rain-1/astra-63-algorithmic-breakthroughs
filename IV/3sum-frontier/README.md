# How much of the 3SUM coefficient can we remove?

17 December 2026 · Working analysis of [Spinoti's proof extending Tao He](https://github.com/LSpinoti/3sum-bound/tree/ed5aa45c3e3636a1e04d7ddba72863fae1351e86). The adaptations below have not been formalized in Lean or independently reviewed.

![Two views of the intermediate cost bounds](frontier.png)

For each target $\alpha$ minimize the sufficient coefficient $C$ in the specified bound $t(n)\le C n^a$, $a<\alpha$, $n\ge1$. Here $t$ is the intermediate cost parameter of [FinishLift](https://github.com/LSpinoti/3sum-bound/blob/ed5aa45c3e3636a1e04d7ddba72863fae1351e86/Submission/Offset/FinishLift.lean#L60). The inner tensor rates are fixed. Flat segments represent the same minimum budget, not distinct Pareto points.

The [compiler](https://github.com/LSpinoti/3sum-bound/blob/ed5aa45c3e3636a1e04d7ddba72863fae1351e86/Submission/Boost/CompTime.lean#L26) uses further constants $d,k$ from a program realization. Its multiplier includes $(C+1)(1/(\delta\ln2)+2)^k+d+10$ where $\delta=(\alpha-a)/(k+1)$. These constants can change with the algorithm. No full instruction count, memory bound, or practical crossover follows. Minimizing the intermediate budget may leave very little slack for the compiler.

## 1. A repair using the existing inequalities

In [Final.lean](https://github.com/LSpinoti/3sum-bound/blob/ed5aa45c3e3636a1e04d7ddba72863fae1351e86/Submission/Joint/Final.lean#L14-L61), put $D=10^{410}$ and let $E$ be the integer in [FinalSchedule.meter](https://github.com/LSpinoti/3sum-bound/blob/ed5aa45c3e3636a1e04d7ddba72863fae1351e86/Submission/Joint/FinalSchedule.lean#L29). The source rate is $(8E+2)/(8D-8)$ and the multiplier is $2^{(8E+2)B\ell+4}$. The literal choice adds $f=(16r)!\,2^{16rb}$ to $B$, with $r=2D$ and $b=(8D-8)\kappa+10$ for magnitudes bounded by $n^\kappa$. At $\kappa=3$ this gives
$$
\log_2\log_2 C_{\rm literal}>16rb=32D(24D-14)>7.67\cdot10^{822}.
$$
This lower bound is on the selected proof witness alone.

Keep $r,b$ unchanged. Put $t=16r$ and $B=\max(10D,\lceil t(b+\lceil\log_2 t\rceil)/8\rceil)$. By Bertrand choose a prime strictly above $2^{8B}$ and at most $2^{8B+1}$. Then $f\le t^t2^{tb}\le2^{8B}$ and $4\cdot2^b<p$. Set $\ell=2^{10^{105}+20}(8\cdot10^{110}+1)^2$ directly. The private [at_size lemma](https://github.com/LSpinoti/3sum-bound/blob/ed5aa45c3e3636a1e04d7ddba72863fae1351e86/Submission/Paint/Parameters.lean#L126-L171) and Final.run need no divisibility. This yields $\log_2\log_2 C$ between $10^{105}$ and $10^{105}+5000$ by $8E+2<10^{412}$, $B<10^{823}$ and $(8\cdot10^{110}+1)^2<10^{222}$. This argument bypasses the generic threshold wrapper.

## 2. Removing the large sample threshold

Write $h=10^{105}$ and $R=8\cdot10^{110}$. The source uses $M\ge2^{h+20}(R+1)^2$ on the number of sites. See [Bills](https://github.com/LSpinoti/3sum-bound/blob/ed5aa45c3e3636a1e04d7ddba72863fae1351e86/Submission/Phase/Bills.lean#L87), [Offer](https://github.com/LSpinoti/3sum-bound/blob/ed5aa45c3e3636a1e04d7ddba72863fae1351e86/Submission/Phase/Offer.lean#L137-L150) and [Typical](https://github.com/LSpinoti/3sum-bound/blob/ed5aa45c3e3636a1e04d7ddba72863fae1351e86/Submission/Phase/Typical.lean). Replace that hypothesis throughout the chain by $M\ge(h+20)(R+1)^2$.

By [Trial](https://github.com/LSpinoti/3sum-bound/blob/ed5aa45c3e3636a1e04d7ddba72863fae1351e86/Submission/Phase/Trial.lean#L15-L38), word probabilities factor over disjoint site fibers. Summing within each fiber gives one by Fair, so the counts are independent. For pair costs take independent words under the untrimmed product laws. Each cost sums $M$ independent variables in $[0,R]$. The bits inside a site need not be independent.

Hoeffding's one-sided bound at deviation $M$ is $\exp(-2M/R^2)\le2^{-(h+20)}$. Indeed the log moment-generating function of each centered term is at most $\lambda^2 R^2/8$ by the tilted variance bound $R^2/4$ and two integrations. Multiply the moment bounds, apply Markov and choose $\lambda=4/R^2$. Negation gives the lower tail.

Each of the three trim failures has deviation at least $M$ by [Room](https://github.com/LSpinoti/3sum-bound/blob/ed5aa45c3e3636a1e04d7ddba72863fae1351e86/Submission/Phase/Budget.lean#L34-L39). Retained mass is at least $1-3\cdot2^{-(h+20)}>7/8$, as required by retainMass. The joint upper-tail event has probability at most $2^{-(h+20)}$. Trimming only deletes mass so this still suffices for prune. No independence after trimming is assumed.

In at_size the site count is a positive integer multiplier times $10^{212}\ell(\lfloor\log_2 p\rfloor+1)$. Already $D>(h+20)(R+1)^2$. Thus $\ell=1$ suffices when $p>2^D$. The source uses the large threshold only to supply hlarge in at_size.

## 3. Outer schedule

Let $P$ be position, $Y$ color and $O$ other. Then $P+O+1=D$ and $Y-P=10^{99}$. In [potential_bits](https://github.com/LSpinoti/3sum-bound/blob/ed5aa45c3e3636a1e04d7ddba72863fae1351e86/Submission/Joint/FinalParams.lean#L28-L34), cancel common terms and take the worst case $\ell s=1$. The strict inequality becomes
$$
r(8(Y-P)-1)>2Y+D+O+2.
$$
Thus $r_*=\lfloor(2Y+D+O+2)/(8(Y-P)-1)\rfloor+1\approx2.96157\cdot10^{310}$. The original $2D$ is about $6.75\cdot10^{99}$ times as large. This minimum applies to the displayed inequality only. Carry it through potential_lt, paired_safe and solver, where the other dependence on $r$ enters through the determinant condition.

For integer digit width $b\ge2\kappa+2$, choose
$$
t=16r,\quad m=\max(D,t(b+\lceil\log_2 t\rceil)),\quad
2^m<p\le2^{m+1},\quad H=(m-4)(D-1),\quad F=(m+1)E .
$$
Take a prime in this interval. The factorial estimate above gives the determinant test. For $x=\log_2 n$ use $s=1+\lfloor x/H\rfloor$. As in [Step](https://github.com/LSpinoti/3sum-bound/blob/ed5aa45c3e3636a1e04d7ddba72863fae1351e86/Submission/Joint/Step.lean), this is a short, fast function of input length. For zero length use one step.

The obligations in [Safe](https://github.com/LSpinoti/3sum-bound/blob/ed5aa45c3e3636a1e04d7ddba72863fae1351e86/Submission/Offset/FinishLift.lean#L21-L26) and the final spec hold as follows.

* $n<2^{Hs}\le p^{(D-1)s}\le p^{Es}$. The meter is positive.
* The digit dimension $d=\lfloor(\kappa(\lfloor x\rfloor+2)+2)/b\rfloor+3$ is at most $Ls$ with $L=(\kappa+2)(H+2)+3$. Since $s\le2^s$ and $16(\operatorname{bitlength}(L)+1)\le m$ (checked), $d^{16}\le p^s$.
* For isolation use $a_0=2^{(m-4)s}$. Then $n8^{Ds}a_0\le p^{Ds}$ by $H+3D+m-4\le mD$. Also $n^3<a_0^{10D}$ by $3H<10D(m-4)$. The isolation count remains $10D$.
* The digit bound gives $d\le(\kappa/b)x+4$. Thus
$$
2^d p^{Es}\le 2^{4+F} n^{a(b,r)},\qquad a(b,r)=\kappa/b+F/H .
$$

Choose the smallest $b$ with $a(b,r)<\alpha$. Exact binary search works because $F/H=(E/(D-1))(1+5/(m-4))$ decreases with $m$ and $F+4$ is nondecreasing. For all listed targets $r_*$ attains the floor $m=D$, proving optimality for this objective within these constraints. The largest digit width at that floor is about $2.11\cdot10^{98}$, enough for the exact record. The horizontal line is one design repeated across budgets.

## 4. Fallback sensitivity

The CSV separately gives sorting plus two pointers a normalized quadratic budget $2^{4+2x}$ and charges the retuned schedule $2^{4+qx+F(1+\lfloor x/H\rfloor)}$, with $q=\kappa/b_{\max}$. Compare their minimum. No instruction-level equivalence of these normalizations is assumed.

Subtract $\alpha x$ in log space. On block $j$ the lines meet at $jF/(2-q)$. The maximum occurs there if inside the block, otherwise at its left edge $(j-1)H$. The crossing is before the right edge. The intersection maxima increase with $j$ and the left-edge maxima decrease since $q+F/H<\alpha$. Only $J=\lfloor(2-q)/(2-q-F/H)\rfloor$ and $J+1$ need testing. This optimizes a continuous envelope, relaxing $\log_2 n$ to real $x$. The script checks against the first 100 blocks. The first intersection is near $\log_2 n=9.095\cdot10^{819}$. This compares budgets only.

## Reproduce

Run python3 optimize.py 3 for the primary CSV. Values 1 and 10 are included as sensitivity checks. The optimizer uses exact rational comparisons even at the record. Run python3 plot.py with Matplotlib to redraw both figures. Run python3 extract.py /path/to/checkout on the pinned source and compare stdout with inputs.json, which includes hashes of the ten files recorded.

Lowering the remaining floor by changing the inner tensor rates or proving a different bound on the field size lies outside this search. All modifications here are proposed mathematical arguments, not a new Lean verification.
