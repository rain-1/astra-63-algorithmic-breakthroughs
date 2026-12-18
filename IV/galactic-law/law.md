# A general test for galactic coefficients

Working mathematics, no priority claim. Natural logarithms throughout.

## Which coefficient?

For a fixed machine and task write $C(\epsilon)=\inf_A\sup_{n\ge1} T_A(n)/n^{1+\epsilon}$. Each $A$ must solve every size. The order of the infimum and supremum matters. Every pointwise lower bound applies to all algorithms, and one uniform matching construction suffices for an upper bound. Replacing this by an eventual bound with free starting threshold makes the infimum zero whenever a strictly smaller exponent is attainable.

## A transfer theorem

Suppose $W(x)=\sum_{m\le x}a_m$ is unavoidable work, $a_m\ge0$, and a single algorithm uses at most $K W(n)$ work. Let $D(s)=\sum_m a_m m^{-s}$ and $C_W(\epsilon)=\sup_{n\ge1}W(n)n^{-1-\epsilon}$. Then $C_W\le C\le K C_W$ and for every $\delta>0$,

$$\frac{\delta}{1+\epsilon+\delta}D(1+\epsilon+\delta)
\le C_W(\epsilon)\le D(1+\epsilon).$$

The upper bound weights each summand. For the lower bound integrate $D(s)=s\int_1^\infty W(x)x^{-s-1}dx$, valid by nonnegativity. The integer envelope controls real $x$ by rounding down. If $\ln D(1+t)\sim a/t^p$ with $a,p>0$, choosing $\delta=\epsilon^2$ proves $\ln C(\epsilon)\sim a/\epsilon^p$. A polynomial factor in $1/\epsilon$ in the upper bound does not change this conclusion. A singularity of this kind is sufficient. The hard part in another application is proving that the work is mandatory.

## Example: list all unordered multiplicative partitions up to n

Print every nondecreasing tuple of integers at least two with product at most $n$, including the empty tuple for one. Write one word per factor and one terminator per tuple. All words fit in $O(\log(n+2))$ bits. The parameter is the numerical limit, equivalently an explicit range of n items, not the binary length of n. A compressed generating function is a different output. For background on the classical counting problem see [Canfield, Erdős and Pomerance](https://www.renyi.hu/~p_erdos/1983-11.pdf). The estimates below are self-contained.

Let $F(s)$ count tuples with weight product to power $-s$. Independent multiplicities give
$$F(s)=\prod_{j\ge2}(1-j^{-s})^{-1}.$$
For $s=1+t$, the term of order one in $\ln F$ is between $1/t-1$ and $1/t$ by integral comparison. All higher terms together are at most $\sum_{j\ge2}\sum_{k\ge2}j^{-k}=1$. The word count transform is
$$D(s)=F(s)\left(1+\sum_{j\ge2}\frac1{j^s-1}\right).$$
This follows by counting copies of each factor under geometric weights. The sum is at most $1/t+1$ by the same comparison. Thus the exact output coefficient obeys

$$\boxed{\frac{\epsilon^2}{1+\epsilon+\epsilon^2}\exp(1/(\epsilon+\epsilon^2)-1)
\le C_W(\epsilon)\le (2+1/\epsilon)\exp(1/\epsilon+1).}$$

All algorithms must perform these writes. On a word RAM with unit-cost division, keep the current list on a stack. At every prefix emit it, then for each integer from the last factor (initially two) through the remaining limit, recurse with that factor appended and the remaining limit divided by it, rounded down. Every loop iteration creates one output node. Total time is within a fixed factor of the words printed, using $O(\log n)$ stack words. Thus $\ln C(\epsilon)=1/\epsilon+O(\ln(1/\epsilon))$ even for total RAM time. Numerical ratios below refer to output writes alone, avoiding machine-dependent factors.

## Checking finite scale

The lower bound is not driven by small examples. The estimate on $D$ optimized at $t=1/\sqrt{\ln n}$ gives
$$W(n)/n^{1+\epsilon}\le (2+\sqrt{\ln n})\exp(1+1/\epsilon-\epsilon(\sqrt{\ln n}-1/\epsilon)^2).$$
For $n=1$ use the direct count. The supremum is attained since this bound tends to zero at infinity. Comparing with the lower bound shows that every maximizing size satisfies $\ln n\sim\epsilon^{-2}$ as $\epsilon\downarrow0$. Indeed outside any fixed relative neighborhood of $\epsilon\sqrt{\ln n}=1$ the quadratic loss dominates the logarithmic prefactor uniformly (on the unbounded side use $\ln(2+u/\epsilon)\le\ln(2+1/\epsilon)+u$ for $u\ge0$).

For a finite horizon $N$, the coefficient instead uses $1\le n\le N$. If the exponent decreases by $h$, the coefficient increases by at most $N^h$ for any fixed cost function. The same holds after taking an infimum over the same set of algorithms. Thus a $10^{30}$ increase from $h=0.0001$ requires $N\ge10^{300000}$ in any such model.

## Limit

The same generator works at every exponent. The singular coefficient here reflects the growth of necessary output. It does not demonstrate a forced switch of algorithm or a small-output computational lower bound.
