# How much can coding save in a power-of-two delay filter?

Working note · 17 December 2026 · No priority claim

A one-line online problem admits two different results. First, the leading term of the read cost is unavoidable for arbitrary algorithms. Second, a structured schedule can exploit XOR coding to save a linear number of reads. We characterize exactly which savings are possible for a specified class of schedules.

## Model

At time $t=0,\ldots,n-1$ receive a fresh $b$-bit word $x_t$, then emit

$$y_t=\bigoplus_{d\in\{1,2,4,\ldots\},\ d\le t} x_{t-d}.$$

Only $Sb$ bits of data-dependent state persist between rounds. The time index and input-independent program are free. Within a round computation and scratch space are free. Past inputs are in a read-only archive, with each addressed retrieval costing one word. Outputs cannot be read back. The objective is exact computation. Uniform independent input words give a lower bound on worst-case cost. All logs are base two.

The filter and information-transfer technique come from [Clifford and Jalsenius, §2.3.2](https://arxiv.org/pdf/1101.0768). Our archive model differs from their cell-probe model. See [the earlier note](explicit.md) for the basic adjacent-block argument. The deductions below have not been formally verified or checked for priority.

## 1. A sharper bound against every algorithm in the model

Take $n,S$ powers of two, $1\le S\le n/2$. The rolling buffer costs

$$B=\sum_{L=2S,4S,\ldots,n/2}(n-L)=n(\log(n/S)-2)+2S.$$

An empty range contributes zero. For each listed delay choose $k_{2S}=2S$ and $k_L=L/2$ thereafter. Then every algorithm, including adaptive and nonlinear ones, satisfies

$$\boxed{\mathbb E R\ge D:=\sum_L (n-L)(1-S/k_L)\ge B-3n/2.}$$

**Proof.** At delay $L$ partition the output times $[L,n)$ into aligned blocks $[a,a+k)$ of length $k=k_L$. Pair each with $[a-L,a-L+k)$. The source precedes the output block. With every other input known, the matrix from these source words to these answers has entries $[L+i-j\text{ is a power of two}]$. It is upper triangular with diagonal one because $k\le L$. Thus all $k$ independent words can be recovered.

The state just before the output block and the replies to probes into the paired source block suffice to simulate these answers. Given all outside inputs and the state, the sequence of such replies is prefix-free because the simulation determines when it stops. The entropy bound gives at least $k-S$ expected reads in this rectangle. This works for adaptive addresses and variable reply lengths. One can fix independent coins for zero-error algorithms.

**Why the rectangles do not overlap.** Fix a request time $t$ in a larger delay's block starting at $a$. For any smaller charged delay $L'$, its block length divides $k$, so its output block starts at or after $a$. Its source starts at or after $a-L'\ge a-L/2$. The larger source ends, exclusively, at $a-L+k=a-L/2$. Thus no read is charged twice. Summing proves the first inequality. The loss from $B$ is bounded by $n(1/2+1/2+1/4+1/8+\cdots)=3n/2$.

In particular, as $n/S\to\infty$,

$$R_{\rm opt}=n\log(n/S)+O(n),\qquad R_{\rm opt}/B\to1.$$

This holds both for optimal expected cost under uniform inputs and for optimal worst-case cost. It sharpens the earlier factor-two bound. Inverting, a budget of $rn$ reads forces $S\ge n2^{-r-7/2}$ for these dyadic sizes. With $S$ rounded up to the next power of two the analogous general-capacity bound loses at most another factor two. This is an exponential memory–bandwidth relationship, not a singularity in a runtime exponent.

## 2. Exact characterization of a class of coded schedules

Here $n\ge2S$ need not be a power of two, and $S$ is a power of two. At delays $4S,8S,\ldots$ read each due word at its output time. At delay $2S$, fix a set $A\subseteq\{0,\ldots,n-2S-1\}$ of source indices for which the read will be omitted. Read all remaining delay-$2S$ words at their due times. No other rereads are allowed. The internal encoding is arbitrary.

**Theorem.** Such a schedule is feasible exactly when no two elements of $A$ differ by a power of two at most $S$.

The matrix behind both directions is
$$M_{rc}=[S+r-c\text{ is a power of two}],\qquad 0\le r,c<S.$$
Write $M=I+N$. Every nonzero entry of $N$ is at least $S/2$ places above the diagonal, so $N^2=0$. Over XOR this gives $M^{-1}=M$. For $S=1$ simply use $M=I$.

### Necessity, even for nonlinear encodings

Suppose $i<j$ are saved indices and $d=j-i$ is a power of two at most $S$. Cut just before round $t=j+S$. Reveal every input except $x_i$ and the $S$ words $X=(x_j,\ldots,x_{j+S-1})$. During rounds $t$ through $t+S$ inclusive, no scheduled reread reveals any of these unknowns. Indeed delay $2S$ reaches at most index $j$, with $i,j$ skipped, and larger delays reach strictly before $i$.

Subtract known contributions. The first $S$ answers are $MX+e_{S-d}x_i$. The next answer is $x_j$ because its short delays reach only indices at least $t$. Multiplication by $M^{-1}$ recovers $X$ except for a known vector times $x_i$. Its first coordinate is $x_j\oplus x_i$ since $M_{0,S-d}=1$. Thus the answers recover all $S+1$ unknown words. The state had room for only $S$. This is impossible by counting.

### Sufficiency by storing partial answers

At the start of round $t$ store $S$ words $P_0,\ldots,P_{S-1}$ for output times $t,\ldots,t+S-1$. They contain contributions from all past inputs at delays at most $S$, plus the saved delay-$2S$ contributions whose due times lie in the window. Use zero for negative input indices.

Output $P_0$ XOR the scheduled reads. To advance the window we need a saved contribution to the newly entering last slot precisely if $i=t-S\in A$. In this case compute

$$z=P_0\oplus\bigoplus_{d=1,2,4,\ldots<S}P_{S-d}.$$

This is row zero of $M^{-1}$ applied to the partial answers. The short-delay part yields $x_i$. An older saved contribution could contaminate the selected entries only from indices $i-S$ or $i-d$ for powers $d<S$. The conflict condition excludes all of them. So $z=x_i$. In all other cases set $z=0$.

Shift left, append $z$, then XOR the new input $x_t$ into slots $d-1$ for all power-of-two delays $d\le S$. This restores the invariant. The only persistence is the $S$ partial answers.

### Exact best fixed mask

For $S\ge2$, differences one and two are forbidden. At most one of any three consecutive indices can be saved. Multiples of three attain the bound since no power of two is divisible by three. For $S=1$, take even indices. Thus the optimum within this class is

$$\boxed{B-\left\lceil\frac{n-2S}{3}\right\rceil\quad(S\ge2),\qquad B-\left\lceil\frac{n-2}{2}\right\rceil\quad(S=1),}$$

where for general $n$ use $B=\sum_{S<L<n,\ L\text{ a power of two}}(n-L)$.

**Example.** At $n=8,S=2$ save indices 0 and 3, reading only $x_1$ at time 5 and $x_2$ at time 6. The general lower bound is two, so this point is globally exact. Before round 2 the state is $(x_0\oplus x_1,x_1)$. XORing these slots recovers $x_0$ just in time to add it to the forthcoming answer at time 4.

## 3. Moving reads beats the best fixed mask

| n | S | Universal lower bound | Best construction here | Rolling buffer |
|---:|---:|---:|---:|---:|
| 4 | 1 | 1 | 1 | 2 |
| 8 | 2 | 2 | 2 | 4 |
| 16 | 4 | 4 | 4 | 8 |
| 32 | 4 | 20 | 32 | 40 |
| 1,048,576 | 1,024 | 6,839,296 | 8,041,813 | 8,390,656 |


[Implementation](coded.py) uses basis vectors to check every bit pattern by linearity for 66 dyadic parameter pairs through length 2,048. [Mask checks](check_masks.py) compare the conflict criterion with cut ranks of the effective matrix after subtracting scheduled reads, for 40,955 cases. These are finite sanity checks, not a proof for nonlinear encodings.

At $n=16,S=4$ the best fixed mask costs five. The following schedule attains the universal lower bound of four. Index both inputs and rounds from zero.

| Round | Read input | Ordinary delay-eight deadline | Correction mask (hex) |
|---:|---:|---:|---:|
| 9 | 0 | 8 | 1600 |
| 10 | 3 | 11 | 5c00 |
| 11 | 7 | 15 | 9800 |
| 12 | 5 | 13 | 7000 |

**Certificate.** Represent each input word by a 16-bit column whose bit $t$ says whether the word contributes to answer $t$. The desired column $C_i$ has bits at $i+1,i+2,i+4,i+8$ within range. On original arrival use $C_i$ XOR its correction mask (zero for inputs outside the table). When reread, inject the correction mask times that word. Each mask is zero before its injection time. The contributions therefore sum to exactly the desired answers, including answers already emitted.

After round $t$, delete coordinates through $t$ of all columns injected so far. Their binary ranks for $t=0,\ldots,15$ are

    1 2 3 4 4 4 4 4 4 4 4 4 3 2 1 0

Why does this suffice? The vector of future contributions from all injections to date belongs to the span of the remaining columns, separately for each bit of a word. Store its coordinates in a predetermined basis. At the next arrival expand it in temporary memory, add the injections, emit the current answer, and recompress the suffix. Basis choices depend only on the schedule. Thus four persistent words suffice. [Executable certificate](sixteen.py) checks every rank and output coefficient.

The schedule uses a late reread of $x_0$ even though its last required output was at time 8. The reread cancels contributions to later answers, allowing the earlier state to have lower rank. This is why restricting reads to their apparent deadlines loses a full read here.

**Open direction.** Can $n=4S$ always be done in exactly $S$ reads for dyadic $S$? The cases $S=1,2,4$ attain it. Beyond this line, the leading term is settled in the large-ratio regime, but the optimal additive linear term remains undetermined by these arguments.
