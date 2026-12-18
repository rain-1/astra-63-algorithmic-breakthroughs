# When an algorithm must remember or reread

Working proofs · 17 December 2026 · All logarithms base two unless marked ln. No priority claim.

## 1. An explicit filter with a finite memory–rereading frontier

A stream of $n=2^m$ words of $b$ bits arrives one word at a time. Before the next word arrives, output

$$y_t=\bigoplus_{j\ge0:\ 2^j\le t} x_{t-2^j},\qquad 0\le t<n.$$

This is online convolution with a sparse, fixed impulse response. Its entire specification is “XOR the samples delayed by powers of two.” No random function or supplied coefficient table is needed. Even $b=1$ works.

**Model.** The original stream remains in a read-only archive. Each reread returns one addressed past word. Only $s$ bits can persist between arrivals, including any data-dependent control, clocks, or indices. The round number and program are free. Within a round arbitrary computation and temporary storage are free. Outputs are write-only. Let $S=s/b$ and let $R$ count total rereads. This is a model of retained information and access to raw data. Writable external summaries would define another model.

**Theorem.** For every exact algorithm, on independent uniform input words,

$$\boxed{\mathbb E R\ \ge\ \sum_{L=1,2,4,\ldots,n/2}\frac{n}{2L}(L-S)_+.}$$

For every input, a buffer of the latest $\lfloor S\rfloor$ words achieves

$$R\ \le\ \sum_{L=1,2,4,\ldots,n/2:\ L>S}(n-L).$$

The lower bound also applies to zero-error randomized algorithms by fixing their coins. No assumption is made that the internal representation is linear, reversible, or a collection of input words.

### Proof

Consider two consecutive blocks of length $L$, a power of two. Reveal all inputs outside the first block to a decoder. The unknown first block contributes to the next block's answers through the matrix

$$M_{ij}=[L+i-j\text{ is a power of two}],\qquad 0\le i,j<L.$$

Every diagonal entry is one. Below the diagonal the lag is strictly between $L$ and $2L$, so the entry vanishes. Thus the matrix is invertible over the binary field. For four words it is

$$
\begin{pmatrix}
1&0&1&1\\
0&1&0&1\\
0&0&1&0\\
0&0&0&1
\end{pmatrix}.
$$

The decoder can reconstruct the entire first block by back-substitution. Its conditional entropy before seeing any state or rereads is $bL$ bits.

Give the decoder the state at the boundary and, in order, just the replies to rereads from the first block during the second. It can simulate every step. It knows which addresses are requested, since it has the state, all outside inputs and previous replies. For fixed state and outside inputs the valid reply strings are prefix-free because the simulation determines when the block ends. Hence if $r$ such reads occur, the state and replies convey at most $s+b\mathbb E r$ bits on average. Equivalently apply the prefix-code bound to the fixed-width state followed by the replies. Therefore $\mathbb E r\ge (L-S)_+$.

Split the whole stream recursively into equal halves. At every internal node the previous argument applies to its two children. Each reread has a source time and a later request time. Their lowest common ancestor in the splitting tree is the unique node to which this reread is charged. There is no double counting. Summing proves the claim. The upper bound follows by reading every missing lag directly.

**Errors.** If each output word has error probability at most $p\le1/2$ on the chosen distribution, give the decoder the coins as well. By the per-word Fano bound and subadditivity the same proof replaces $L-S$ by $L[1-(H_2(p)+p\log(2^b-1))/b]-S$, inside the positive part. Here $H_2$ is binary entropy. This needs no independence of the errors.

### What this prices

For $S=2^a\le n/2$ put $d=\log(n/S)$. The lower bound becomes $n(d-2)/2+S$ and the buffer uses $n(d-2)+2S$ rereads. Thus the elementary upper bound is exactly twice the lower bound whenever they are positive. In particular zero rereads require and suffice to have $n/2$ words. For arbitrary real $S\ge1$ the lower bound implies $S\ge n\,2^{-2-2\mathbb E R/n}$ when $S\le n/2$ (see the calculation below).

Indeed take $B=2^{\lfloor\log S\rfloor}$, $u=S/B\in[1,2)$. The exact lower sum is $n(\log(n/B)-1-u)/2+S$. Since $\log u\ge u-1$ on this interval, it is at least $n(\log(n/S)-2)/2+S$.

This forces a cost for information about the data. It does not require any particular named intermediate variable to be materialized. It is a bandwidth trade-off, not a singularity in the time exponent.

**Provenance.** [Clifford and Jalsenius, §2.3.2 and Lemma 11](https://arxiv.org/pdf/1101.0768) use this power-of-two kernel and information transfer for online convolution. Their recovery number counts individually isolated entries. The full triangular matrix suffices for joint recovery here. The explicit retained-state versus raw rereads formulation above is a deduction in a different model.

## 2. Preserving the exponent singularity with one ordinary array

Take $n=2^m$, $N=n^3$, $b=\log N$. The input is a read-only array of $N$ addresses in $[0,N)$. Starting from address zero follow $n$ pointers and return the low bit of the final address. This is a total function, including inputs with cycles.

Allow a classical reversible program with $s$ mutable bits, fixed initial state, and $Q$ random-access reads. A read XORs the addressed word into a target and preserves the address. Allow arbitrary input-independent permutations between reads, arbitrary garbage at the end, and coins chosen independently. Count all mutable registers. Assume at least $2/3$ success on uniformly random arrays. The result also holds with worst-case correctness. Free access to the input other than through reads is excluded. The problem has an ordinary polynomial-size input, but the read operation is still exactly the reversible lookup primitive.

Let $F(n,S)$ be the clean reversible chain optimum from [the chain proof](proof.md). For any positive integer $k$, if

$$\frac{n(n-1)}{2N}+\frac{nQ}{N}+2(Q+1)2^s\left(\frac{nQ}{N}\right)^k<1/6,$$

then $F(n,2k-1)\le2Q-1$.

**Proof.** Couple a uniform random array to independent uniform words $x_1,\ldots,x_n$, with $x_0=0$. Set $A[x_{i-1}]=x_i$ until an address repeats, then leave all unassigned locations filled by independent uniform filler. This is lazy sampling of a uniform array. Failure of distinctness among $x_0,\ldots,x_{n-1}$ costs at most the first displayed term. The final word need not be distinct. On distinct paths the chance of success without reading $x_{n-1}$ is at most $1/2$ unconditionally, because the low bit of $x_n$ is independent of everything seen before that read.

Fix the independent fillers and coins for counting. Stop at the first read of $x_{n-1}$. Call a read of $x_{i-1}$ a hit to position $i$. Between successive hits to $i$, including the initial and terminal intervals, mark $i<n$ throughout the interval if it contains a hit to $i+1$. Each hit separates the before and after states for its own position. Mark $n$ just after its first hit. Only position $i$ can change mark at a hit to $i$, and its predecessor is then marked if $i>1$.

An initial mark implies that some $x_i$ was addressed before it was produced. Omit $x_i$, specify $i$ and its first such read time, and simulate from the start until the address reveals it. This costs at most $nQ/N$ in probability.

At a cut, if $k$ marked nonsink positions have witnesses in the same direction, record that direction, the cut, the state, and $k$ pairs of omitted indices and nearest witnessing read times in that direction. Keep the other labels. Simulate in the indicated direction. Recover an omitted word from the address at its recorded time before processing the read. Until then its address cannot have been queried in that direction, and no hit producing its value can occur before recovery, by the marked interval definition. Thus the decoder can use known path entries and otherwise the filler. Distinctness makes the association unambiguous. Backward simulation works because all intervening operations are invertible and each read preserves its address. The number of descriptions divided by $N^n$ is at most the third displayed term. This counting uses the original independent labels, without conditioning them on distinctness.

Some successful sink-hitting run therefore avoids all bad events. It starts unmarked and has at most $2(k-1)$ nonsink marks at each cut. Keep the sink and undo earlier moves. This yields the asserted clean schedule. The argument adapts the incompressibility technique of [Frank and Ammer, §5](https://arxiv.org/pdf/1708.08480) and the [earlier DAG note](generalization.md).

### Consequence

Let $0<\varepsilon<\ln 2$, $Q=O(n^{1+\varepsilon})$, and put
$$L_\varepsilon=(\varepsilon/e)2^{1/\varepsilon}(1-e2^{-1/\varepsilon}),\qquad U_\varepsilon=\varepsilon+(\varepsilon/e)2^{1/\varepsilon}.$$
Choose $k=1+\lfloor(s+\log(24(Q+1)))/\log(N/(nQ))\rfloor$ for large $n$. The finite condition holds. Since $\log(N/(nQ))\ge(1-\varepsilon)\log n-O(1)$, the [chain inequality](proof.md), based on [Knill's recurrence](https://arxiv.org/pdf/math/9508218), gives

$$\boxed{\liminf\frac{s}{b\log n}\ge\frac{1-\varepsilon}{6}L_\varepsilon.}$$

Conversely the clean chain construction has limsup at most $U_\varepsilon$ in these units. Wire the scheduled checkpoint slots to the address and target registers, using one additional zero base word. Thus the optimal coefficient grows as $\Theta(\varepsilon 2^{1/\varepsilon})$ as $\varepsilon$ decreases to zero, taking the large-$n$ limit first.

In actual input words the time bound is $O(N^{(1+\varepsilon)/3})$. The cubic address space is consequential. This does not prove near-linear-time hardness measured in the full array length. Nor does it show the same exponential law for a short arithmetic recurrence. The two results address different parts of that goal.
