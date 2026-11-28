# T4 Roy sparse `W`-mode and block-exterior audit

## 0. Scope and verdict

This audit specializes the multivector Waldschmidt block construction and
the transverse-block conservation law to the current Roy tuple

\[
 (t_0,t_1,s_0,s_1,u)
 =\left(\frac65,\frac35,\frac{32}{25},
         \frac{33}{50},\frac{27}{20}\right).
\]

It asks whether the usual wide-spectrum auxiliary polynomial can be replaced
by either

1. one polynomial supported on `O(1)` `W`-modes, or
2. many individually sparse block polynomials whose direct sum or exterior
   packet retains the full coefficient dimension and Roy node box.

The answer for the existing Waldschmidt/Roy constraints is **no**.

* A constant-width block has too few variables even to guarantee one vector
  with the original `N^u` smallness.
* Repeating constant-width blocks repeats the constraint loss as well as the
  coefficient dimension; it does not change the sign of the deficit.
* A viable independently small block must have width `N^(1/2+epsilon)`.
  Such a block cannot be reduced to two modes by the available short-space
  dimension or transverse jets.
* In a top exterior power, gains and all determinant/index/height costs both
  add over blocks.  There is no norm in the current adelic determinant
  record for which gains add while costs take only their maximum.

This is a no-go for the proposed blockwise direct-sum/exterior bypass, not a
claim that an accidental sparse auxiliary polynomial can never exist.  Such
an accident is not supplied uniformly by the auxiliary selection theorem.

## 1. One wide polynomial and its entropy loss

Write

\[
 A=N^{t_0+o(1)},\qquad B=N^{t_1+o(1)},\qquad
 \Delta=N^{1+o(1)},\qquad U=N^{u+o(1)}.
\]

The full coefficient box has

\[
 L=(A+1)(B+1)=N^{t_0+t_1+o(1)}=N^{9/5+o(1)}.        \tag{1.1}
\]

The affine-dimension version of Waldschmidt's box lemma leaves an exceptional
codimension

\[
 C_{\rm box}=N^{2u-1+o(1)}=N^{17/10+o(1)}.           \tag{1.2}
\]

Thus the full box has an asymptotically full short space:

\[
 \dim S_{\rm short}\geq
 N^{9/5+o(1)}-O(N^{17/10+o(1)}).                     \tag{1.3}
\]

The strict margin `9/5-17/10=1/10` is exactly the available block/transverse
entropy slack.

## 2. Constant spectral support fails before any selector

Restrict a polynomial to `S` fixed `W`-degrees.  If `S=O(1)`, its coefficient
dimension is

\[
 L_S=(A+1)S=N^{t_0+o(1)}=N^{6/5+o(1)}.              \tag{2.1}
\]

The box construction requires, at exponent level,

\[
 \Delta L_S\gg U^2,
 \quad\text{equivalently}\quad
 1+t_0>2u.                                          \tag{2.2}
\]

But

\[
 1+t_0-2u=\frac{11}{5}-\frac{27}{10}=-\frac12.      \tag{2.3}
\]

Equivalently `L_S` is smaller than the loss (1.2):

\[
 t_0=\frac65<\frac{17}{10}=2u-1.                    \tag{2.4}
\]

Hence the existing theorem cannot guarantee even one nonzero auxiliary
polynomial on one or two fixed modes with the original smallness on the
whole Roy node/derivative packet.

This also gives the exact coordinate-intersection obstruction.  Let `E_S`
be any two-mode coordinate subspace and let `S_short` be a short space known
only to have codimension at most `C_box`.  Grassmann's inequality gives only

\[
 \dim(S_{\rm short}\cap E_S)
 \geq\max\{0,\dim E_S-C_{\rm box}\}=0,               \tag{2.5}
\]

because `dim E_S=N^(6/5+o(1))` and
`C_box=N^(17/10+o(1))`.  Having many short vectors in the full box therefore
does not imply that any of them, or any linear combination of them, is
supported on two prescribed modes.

## 3. Exact minimum block width

For a consecutive spectral block of width

\[
 J_{\rm block}=N^{b+o(1)},
\]

the variable dimension is `N^(t0+b+o(1))`.  Original `N^u` smallness in
each block requires

\[
 t_0+b>2u-1,
 \qquad\text{hence}\qquad b>\frac12.                \tag{3.1}
\]

The full spectrum then contains only

\[
 R_{\rm block}=N^{c+o(1)},
 \qquad c<t_1-b<\frac1{10}                           \tag{3.2}
\]

independently small blocks.  Each block has

\[
 \dim S_b\geq
 N^{t_0+b+o(1)}-O(N^{2u-1+o(1)}).                    \tag{3.3}
\]

Partitioning the whole spectrum with `b+c=t1` retains total coefficient
dimension `N^(t0+t1)`, but it produces fewer than `N^(1/10)` very wide
blocks, not `N^(3/5)` two-mode blocks.

Nor can the large internal space (3.3) be used to cancel all but two modes.
Such a cancellation would require

\[
 \dim S_b>\dim E_b-\dim E_{\rm two},
\]

which reduces again to

\[
 \dim E_{\rm two}>C_{\rm box}.
\]

This is precisely the false inequality (2.4).

## 4. Copying sparse blocks does not repair the deficit

Take `R` disjoint constant-width coordinate blocks `E_1,...,E_R`.  If every
block polynomial must satisfy the same complete Roy smallness constraints,
the product selection problem has

\[
 \text{variables}=R L_S,
 \qquad\text{constraint loss}=R C_{\rm box}.          \tag{4.1}
\]

The factor `R` cancels.  Since `L_S-C_box<0` at exponent level, no number of
independent repetitions changes the capacity inequality.

One may instead impose the constraints only on sums of components in
`E_1 direct-sum ... direct-sum E_R`.  Then the loss `C_box` is paid only
once, but the resulting short vectors mix all blocks.  Their intersection
with an individual `E_i` is still governed by (2.5), so this is just the
original wide-spectrum construction in block notation.

Distributing different subsets of nodes or jets among columns also does not
give the required exterior estimate.  A determinant expansion uses every
row permutation.  Spectral disjointness does not make off-block evaluations
zero, since `W^j` is nonzero at every Roy torus node.  Without an additional
block-triangular zero theorem, uncontrolled entries occur in determinant
terms and Hadamard supplies no sum of the partial smallness gains.

## 5. Relaxing individual smallness still fails on the full node box

There is a tempting gain-splitting calculation.  If `R=N^c` sparse columns
were each small only at scale `exp(-N^v)`, their exterior product would have
negative logarithm `N^(v+c)`.  Ignoring evaluation growth, a constant-width
block permits at best

\[
 v<\frac{1+t_0}{2}=\frac{11}{10}.                    \tag{5.1}
\]

Using all `B=N^(3/5)` modes would then formally give `v+c<17/10`.

This does not preserve the Roy node box.  For a mode as large as
`j=N^(t1+o(1))` and a node horizon `m,n<=N^(s1+o(1))`, the factor `W^j`
has logarithmic size

\[
 N^{s_1+t_1+o(1)}=N^{63/50+o(1)}.                    \tag{5.2}
\]

Already

\[
 \frac{63}{50}>\frac{11}{10},                        \tag{5.3}
\]

so the largest sparse modes consume more than the maximum smallness that a
constant-width coefficient block can produce.  Even after lowering the
desired final gain, a block at the top of the spectrum needs width

\[
 b>2(s_1+t_1)-1-t_0=\frac8{25}.                      \tag{5.4}
\]

Merely retaining the original `N^u` target strengthens (5.4) to the sharp
`b>1/2` condition (3.1).  Thus gain splitting does not yield individually
sparse full-box columns.

## 6. Transverse selectors obey the same conservation law

A spectral projector from a block of `N^b` distinct `J=W partial_W`
eigenvalues to one or two eigenmodes requires transverse polynomial degree,
and hence controlled `J`-orders, of order `N^b` in the generic block.

If `N^h` transverse orders are imposed simultaneously, the Waldschmidt loss
becomes

\[
 N^{h+2u-1+o(1)}.
\]

Consequently

\[
 b>h+\frac12,
 \qquad c<\frac1{10}-h,
 \qquad h+c<\frac1{10}.                              \tag{6.1}
\]

In particular `h<1/10`, whereas a projector across any viable independently
small block would require `h>=b>1/2`.  The transverse operator cannot turn
the viable wide blocks into two-mode blocks.

## 7. Exterior products add costs; they do not take maxima

Suppose, despite the preceding obstruction, that `R` block sections `s_i`
were available.  For every determinant norm used in the adelic endpoint,

\[
 \det\left(\bigoplus_{i=1}^R E_i\right)
 \simeq\bigotimes_{i=1}^R\det(E_i).                  \tag{7.1}
\]

Therefore

\[
 \log\|s_1\wedge\cdots\wedge s_R\|
 =\sum_{i=1}^R\log\|s_i\|                            \tag{7.2}
\]

for product determinant norms, with the usual inequality in the same
additive direction for Hadamard norms.  Likewise:

* coefficient heights multiply, so their logarithms add;
* denominators and finite-place lattice indices multiply;
* block determinants and Smith contents multiply;
* factorial, Vandermonde, and selector costs add when applied independently.

For `R=N^c`, a per-block coefficient-height cost `N` becomes

\[
 R N=N^{1+c+o(1)},                                   \tag{7.3}
\]

not `N`.  A per-block comparison cost `N^kappa` becomes
`N^(kappa+c)`, while `N^u` smallness per block becomes a total gain
`N^(u+c)`.  The common factor `N^c` cancels from the sign comparison:

\[
 \kappa+c<u+c\quad\Longleftrightarrow\quad\kappa<u. \tag{7.4}
\]

The Banach operator identity

\[
 \|\bigoplus T_i\|=\max_i\|T_i\|
\]

does not help.  It controls a direct-sum vector norm, not the top exterior
line.  If one uses this maximum norm, the smallness gain is also a maximum,
not the sum in (7.2), and there is no nonzero determinant/product-formula
section carrying `R` gains.

Hence a construction with “gain equals sum, cost equals maximum” is
incompatible with the determinant-line and adelic product structures now in
use.  It would require a new shared-cost identity before taking exterior
powers, not merely a different norm convention.

## 8. Exact boundary

The block construction remains useful: widths `b>1/2` give genuine disjoint
short spaces and up to `N^(1/10-o(1))` transverse block labels.  What it does
not give is a local two-mode solver or a cheap affine certificate.  Closing
that gap would require a new theorem proving structured incoherence of the
bad quotient direction across wide blocks, or a global interpolation whose
denominator is genuinely shared before determinant formation.

```text
FULL_COEFFICIENT_DIMENSION_EXPONENT:              9/5
WALDSCHMIDT_LOSS_EXPONENT:                        17/10
CONSTANT_WMODE_BLOCK_DIMENSION_EXPONENT:          6/5
CONSTANT_WMODE_ORIGINAL_SMALLNESS_CAPACITY:       FAILS
MINIMUM_INDEPENDENT_BLOCK_WIDTH_EXPONENT:         >1/2
MAXIMUM_BLOCK_COUNT_EXPONENT:                     <1/10
TWO_MODE_INTERSECTION_FROM_CODIMENSION_ONLY:      NOT_GUARANTEED
TRANSVERSE_PLUS_BLOCK_LABEL_EXPONENT:             <1/10
GAIN_SUM_WITH_COST_MAXIMUM:                       FALSE
BLOCKWISE_EXTERIOR_BYPASS:                        NO-GO IN CURRENT TOOLCHAIN
ACCIDENTAL_SPECIAL_SPARSE_POLYNOMIAL:             NOT EXCLUDED / NOT SUPPLIED
SCHANUEL_PROVED:                                  FALSE
```

The checker verifies all exact exponent identities, the dimension
inequalities, the relaxed high-mode obstruction, and finite-dimensional
direct-sum determinant/product-norm identities.

