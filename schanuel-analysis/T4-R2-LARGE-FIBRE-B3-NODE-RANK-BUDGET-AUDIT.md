# T4-R2 large collision fibre versus translated B3 blocks

## Verdict

Let `W_N` be the whole quotient collision direction space produced by the
Taylor-box fibre, rather than a previously selected adaptive six-space.  Its
codimension bound is

\[
 \operatorname{codim}W_N\le C_N=N^{3u-d+o(1)}.
\]

There are `M=K^2` rank-two Roy nodes, and the fixed B3 packet contributes six
rows at each node.  Pure rank counting can force one full-rank node only when
the collision codimension is smaller than roughly one row per node.  More
precisely, even under the strongest possible hypothesis that all `6M` B3
rows are independent, the sufficient threshold is

\[
 C_N<M.
\]

The optimized tuple has

\[
 2k={16\over15},\qquad 3u-d={36\over15}.
\]

Thus the inequality fails by exponent `20/15=4/3`.  Exact rational models
show that this is not a weakness of the estimate: with codimension `M`, a
space can have rank exactly five at every node; with codimension `6M`, it can
be killed by every B3 block while the stacked B3 matrix has full row rank.
Both costs are far below the available `C_N`.

Full injectivity of the sampling matrix using all jets of order `<H` does not
repair the low-row problem.  An exact model has an injective full sampling
map while every low B3 block vanishes on `W`; all surviving rank is carried
by the omitted high rows.

```text
STACKED_B3_ROW_COUNT_EXPONENT: 16_OVER_15
COLLISION_CODIMENSION_EXPONENT: 36_OVER_15
FULL_ROW_RANK_B3_SUFFICIENT_THRESHOLD_C_LT_K2: PROVED
THRESHOLD_C_EQUAL_K2_RANK5_COUNTERMODEL: CONSTRUCTED
ALL_B3_BLOCKS_ZERO_COST_AT_MOST_6K2: PROVED
EXACT_CODIMENSION_CN_ALL_BLOCKS_ZERO_COUNTERMODEL: CONSTRUCTED
FULL_HIGH_JET_SAMPLING_INJECTIVITY_IMPLIES_LOW_B3_NODE: FALSE
DIMENSION_COUNT_FOR_LARGE_FIBRE_B3_TRANSVERSALITY: INSUFFICIENT
ACTUAL_ARITHMETIC_LARGE_FIBRE_B3_TRANSVERSALITY: OPEN
FIXED_B3_SAME_OWNER: OPEN
MULTIVARIATE_ROY_HALO_PROVIDER: OPEN
SCHANUEL_PROVED: FALSE
```

## 1. Block-rank lemma

Let `V` be a finite-dimensional vector space over a field, and let

\[
 E_t:V\longrightarrow F^6,\qquad 1\le t\le M,
\]

be the B3 maps at the `M` nodes.  Write

\[
 E=(E_1,\ldots,E_M):V\longrightarrow(F^6)^M.
\]

For a subspace `W` of codimension at most `C`, rank loss under restriction is
at most `C`:

\[
 \operatorname{rank}(E|_W)
 \ge \operatorname{rank}E-C.                         \tag{1.1}
\]

On the other hand,

\[
 \operatorname{rank}(E|_W)
 \le\sum_{t=1}^M\operatorname{rank}(E_t|_W).         \tag{1.2}
\]

If every node has restricted rank at most five, (1.2) is at most `5M`.
Consequently a full-rank node is forced whenever

\[
 \operatorname{rank}E-C>5M.                          \tag{1.3}
\]

Even if the stacked B3 map has maximal row rank `rank E=6M`, condition (1.3)
reduces to

\[
 C<M.                                                 \tag{1.4}
\]

This is the strongest conclusion available from row independence and
codimension alone.

## 2. Sharpness at one lost row per node

Take `V=F^(6M)` and let `E` be the identity, grouped into `M` consecutive
six-row blocks.  Define `W` by setting the first coordinate in each block to
zero.  Then

\[
 \operatorname{codim}W=M,
 \qquad \operatorname{rank}(E_t|_W)=5
 \quad(1\le t\le M).                                 \tag{2.1}
\]

The stacked map has full row rank, yet no node has rank six.  Hence the
strict threshold in (1.4) is sharp for a dimension-only theorem.

There is an even stronger common-kernel construction.  For arbitrary B3
blocks put

\[
 W_0=\bigcap_{t=1}^M\ker E_t=\ker E.
\]

Always

\[
 \operatorname{codim}W_0=\operatorname{rank}E\le6M. \tag{2.2}
\]

Thus a codimension allowance `C>=6M` is compatible with an exact-codimension
`C` subspace contained in the common B3 kernel: start from `W_0` and impose
additional independent conditions inside it.  This remains possible even
when `E` has maximal row rank.

## 3. Exact optimized exponent ledger

For

\[
 (a,b,h,k,d,u)=\left(1,{7\over15},{16\over15},
                         {8\over15},1,{17\over15}\right),
\]

the quotient ambient rank is

\[
 R=N^{2a+b+o(1)}=N^{37/15+o(1)}.                    \tag{3.1}
\]

The Taylor-fibre codimension and the number of B3 rows are

\[
 C_N=N^{3u-d+o(1)}=N^{36/15+o(1)},
 \qquad 6K^2=N^{2k+o(1)}=N^{16/15+o(1)}.            \tag{3.2}
\]

Therefore

\[
 6K^2=o(C_N)=o(R).                                   \tag{3.3}
\]

Both countermodel costs `K^2` and `6K^2` fit comfortably inside the allowed
collision codimension.  In particular, a subspace of exact codimension
`C_N` can lie in the common B3 kernel without violating the dimension lower
bound `dim W_N>=R-C_N` in a linear model.

Trying to enlarge the node grid while retaining this proof architecture is
incompatible with the analytic budget.  The necessary row-count threshold
would require

\[
 2k>3u-d,\quad\hbox{hence}\quad k>{18\over15}.       \tag{3.4}
\]

But the polydisc basis-growth condition `b+k<u` requires

\[
 k<u-b={10\over15}.                                  \tag{3.5}
\]

So node count alone cannot be tuned to cross the threshold.

## 4. Why full sampling injectivity is orthogonal

The complete packet has approximately `K^2 H^2/2` rows, with exponent

\[
 2k+2h={48\over15},                                  \tag{4.1}
\]

which exceeds both the full coefficient exponent

\[
 2a+2b={44\over15}
\]

and the quotient exponent (3.1).  It is therefore consistent, and already
proved in the surrounding audits under the per-axis capacity inequality, that
the full confluent sampling map is injective.

However, injectivity can be carried entirely by rows outside B3.  Algebraically,
take coordinates so that the low B3 stack reads the first `6M` coordinates,
let `W` lie in their common kernel, and append coordinate rows reading the
remaining coordinates.  The appended full map is the identity and hence
injective, while every low block still vanishes on `W`.

Thus

```text
full sampling injective + W near-dimensional
```

does not imply

```text
some six-row B3 node is full rank on W.
```

A valid positive theorem must use a structural coupling between high jets,
node translations, and the low B3 rows.  Ordinary injectivity supplies no
such coupling.

## 5. Field and arithmetic qualification

For the actual Roy matrix, entries are generally transcendental.  Formula
(2.2) describes a complex common kernel; it does not assert that this kernel
has an integral basis.  Conversely, the collision space is generated by
integer coefficient differences.  Therefore the rational countermodels in
this audit prove the failure of all arguments using only dimensions, row
counts, or abstract injectivity.  They do not prove that the actual
arithmetic `W_N` lies in the common kernel.

This distinction identifies the remaining possible route.  One would need a
genuinely arithmetic or differential statement showing that an integral
near-dimensional Taylor fibre cannot be positioned as in the countermodel.
Such a theorem would be stronger than sampling injectivity and is not
currently available.

## 6. Halo and same-owner ledger

The distinguished difference generators coming from the Taylor fibre have
the common uniform analytic smallness supplied by the polydisc construction
(subject to the already recorded full-provider interface).  Arbitrary large
scalar combinations in their span need not satisfy the same numerical bound.
This causes no problem for a rank argument: if `E_t|W_N` has rank six, six of
the original difference generators already have independent images.  Those
six retain the halo, and selecting the node after the fibre is known costs no
additional halo exponent.

If (1.3) were applicable, it would only prove a nonzero complex B3 minor.
It would not identify that minor with the adaptive integer quotient owner.
The determinant-line interpolation no-go still applies: all six analytic
columns are exponentially small, so the inverse comparison has critical
size.  Hence node-rank selection and same-owner attachment are independent
missing steps.

## 7. Exact remaining target

The dimension route is exhausted.  The unresolved statement is the
arithmetic, position-sensitive assertion

\[
 \exists t\in\{1,\ldots,K^2\}:\quad
 \operatorname{rank}(E_t|_{W_N})=6,                  \tag{7.1}
\]

together with a same-owner comparison for its determinant.  Proving (7.1)
requires information about the actual integral Taylor fibre beyond its
dimension and smallness.

## Reproduction

Run

```powershell
python computations/check_t4_r2_large_fibre_b3_node_rank_budget.py
```

The checker verifies the exact fractions, the sharp rank-five model, the
exact-codimension common-kernel model, coexistence with fully injective
high-row sampling, and the theorem/open contract.
