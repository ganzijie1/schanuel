# The critical anchor is a local block, not a one-center Jensen contradiction

> **SCALE WARNING RESTORED (Note 1328).**  The quantity Q=2L+1+s is the
> actual row degree of this critical global page.  The all-height local
> cutoff J_s=s^2+4s+1 embeds only in the stable regime
> 2L+1 >= B_s=s^2+3s+1, not at L=Theta(s).  Consequently one critical
> page supplies only O(L) scalar order.  Quadratic order requires the
> complete global page sequence through T=Theta(L^2) and a global anchor
> theorem.

## 1. The internal endpoint order supplied by one critical block

Keep the notation of Notes 1294 and 1314.  A clean critical page has

\[
 B=2L+1,\qquad Q=B+s=2L+1+s,
\]

and the old rows in this normalized endpoint model have degree strictly
below `Q`; the current endpoint block has degree `Q`.  Thus the local
Schur calculation has internal cutoff

\[
                         T=Q+1=2L+s+2                 \tag{1.1}
\]

inside that endpoint chart.

The clean-page inequality used in Note 1294 is

\[
                         s\le 2L-2.
\]

Consequently

\[
                         \boxed{T\le4L.}              \tag{1.2}
\]

This does not identify the original radial cutoff.  Notes 1071, 1122, and
1282 give that cutoff as `J_s=s^2+4s+1`, which is quadratic at critical
width.  The former conclusion drawn here was therefore invalid.

## 2. Former one-center ledger (not applicable to the critical page)

Let

\[
 f(z)=P(z\log2,z\log3,2^z,3^z),\qquad f(0)=1,
\]

and suppose `ord_(z=1) f >= T`.  If on `|z|=R`, `R>1`,

\[
 \log\lVert f\rVert_R
 \le H+D\log(1+R)+\tau R,                         \tag{2.1}
\]

then the disk Blaschke factor for the zero at `1` gives

\[
 0=\log|f(0)|
 \le H+D\log(1+R)+\tau R-T\log R.                \tag{2.2}
\]

When `T>tau`, the exponential part is optimized at `R=T/tau` and the
possible negative contribution is

\[
 T\log(T/\tau)-T.                                 \tag{2.3}
\]

If a construction really had only `T=O(L)`, the following comparison would
apply.  It does not apply with `T=Q+1` to the clean-page construction.
In the centered log-product box, undoing the harmless Laurent shift gives
frequencies in a box of width `O(L)`, hence `tau=O(L)`; the polynomial
degree contribution is also `D=O(L)`.  By (1.2), `T/tau` is bounded as
`L` grows.  Therefore the entire one-center analytic gain in (2.2) is only

\[
                         O(L),                     \tag{2.4}
\]

or `O(L log L)` if one retains a deliberately coarse polynomial-growth
estimate.  There is no `L^2 log L` term.

## 3. Former height comparison (retracted as a global conclusion)

Note 1286 proves a corrected-lift height bound

\[
                         H=O(s^2\log s).
\]

In the critical range `s=Theta(L)`, this is

\[
                         H=O(L^2\log L).           \tag{3.1}
\]

An upper bound is not a lower bound, so (3.1) does not prove that a much
shorter primitive anchor vector cannot exist.  It does prove that the
present height theorem, combined with the one-center zero (1.1), cannot
establish a Jensen contradiction: the certified arithmetic cost is one
full power of `L` above the certified analytic gain.

This also corrects a possible reading of Note 1295.  The critical anchor
route has the correct *kind* of nonzero value, but the local critical page
alone does not have the required global zero-density scale.

## 4. Superseded proposed next theorem

The closed FACE-1/FACE-2 determinant should now be used as a diagonal
block in a multicenter construction, not treated as a completed auxiliary
function.  What is required is:

> **MULTICENTER POINTED PROPAGATION.**  For centers `1,...,N`, assemble
> the critical pointed quotient blocks into one global interpolation map
> such that the rational anchor remains a coloop after all centers are
> imposed, the resulting scalar pullback has multiplicity `T_L` at each
> center, and the normalized type satisfies `tau_L<T_L`, while the global
> coefficient height is `o(NT_L)` (or has an explicitly smaller leading
> constant).

If this theorem holds, Note 42 supplies the genuine term

\[
                         NT_L\log(T_L/\tau_L),
\]

and the number of centers can beat the local height cost.  Without it,
Note 1314 remains a substantial but local normality/anchor theorem.

The alternative is a new primitive-height theorem producing an anchor
vector of height `o(L)` from the same one-center block.  Nothing currently
proved gives such a bound, and the explicit Bernoulli/Toeplitz corrections
make it a much stronger claim than Note 1286.

## 5. Formal audit

The implication

\[
 s\le2L-2,\quad T=2L+s+2\quad\Longrightarrow\quad T\le4L
\]

is machine-checked in
`lean_checks/CriticalAnchorJensenLedgerCheck.lean`.
