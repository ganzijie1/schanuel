# A general clean page has a finite transition interface

This note extracts the finite-interface argument used at the second and
third clean endpoint pages.  The result is conditional only on knowing a
finite Smith-memory bound for the local source lattice.  The proposed closed
formula for that memory is stated separately and is **not** proved here.

Fix a clean page `s >= 1` and put

\[
 D=2s+1,\qquad R=2(s+1)^2.
\]

After removing the common unit, its positive endpoint generators are

\[
 g_{a,r,v}=t^r w^{a+r}(2+tw)^r(1+tw)^{-a}
             (\exp(tw^2)-1)^v,
 \qquad 0\le r\le a,\quad a+r+2v\le D.
\]

Their function-field rank is `R`.  Choose a saturated `R`-generator chart
and write

\[
 h_d=[w^d](g_1,\ldots,g_R),\qquad
 G=(h_0^T,\ldots,h_{R-1}^T)^T.
\]

Assume that `G` is invertible over `Q((t))` and that its largest Smith
exponent over `Q[[t]]` is at most `M`.  Equivalently for the argument below,
it is enough to assume

\[
 v_t((G^{-1})_{ij})\ge-M.                 \tag{1}
\]

## The uniform pointed-tail estimate

For every source type and every `d`, one has

\[
 v_t([w^d]g_{a,r,v})\ge
 \left\lceil\frac{d-D}{2}\right\rceil.   \tag{2}
\]

Indeed, choose `alpha` powers of `tw` from `(2+tw)^r`, `beta` powers from
`(1+tw)^(-a)`, and an exponential degree `ell >= v`.  A contributing term
satisfies

\[
 d=a+r+\alpha+\beta+2\ell,
 \qquad k=r+\alpha+\beta+\ell=d-a-\ell,
\]

where `k` is its `t`-degree.  Since `alpha,beta >= 0` and
`a+r+2v <= D`, these equations give (2), after taking the integral ceiling.

The recurrence row

\[
 c_d=h_dG^{-1}
\]

therefore satisfies, entry by entry,

\[
 v_t(c_d)\ge
 \left\lceil\frac{d-D}{2}\right\rceil-M. \tag{3}
\]

There are exactly `s` old positive boundary layers before the current page,
at radial degrees

\[
 B,B+1,\ldots,B+s-1.
\]

To send even the last of these layers into the wholly old range `q < B`, it
is sufficient that every recurrence coefficient be divisible by `t^s`.
Consequently define

\[
 d_0(s,M)=D+2(M+s)-1.                     \tag{4}
\]

Then (3) is at least `s` for every `d >= d_0`.  Moreover at `d=d_0-1`
the right side of (3) is only `s-1`.  Thus (4) is the smallest cutoff
certified by this valuation bound alone; special exact recurrences may lower
it.

It follows that a rigorous finite transition interface may retain

\[
 \begin{array}{ll}
 0\le q<B:       &0\le d<d_0,\\
 B\le q<B+s:     &2\le d<d_0.
 \end{array}                                      \tag{5}
\]

Every omitted old row with `d >= d_0` is a `Q[[t]]`-combination of rows in
the first line of (5): multiplication by a coefficient in `t^s Q[[t]]`
sends `q <= B+s-1` to `q-s <= B-1`.  Notice that (5) retains the whole
intermediate band `R <= d < d_0`; the Smith bound alone does not say that
those rows are redundant at the boundary.

## The unit gauge does not enlarge the interface

It remains to justify that restoring the removed unit and changing from
`t` to the Newton coordinate do not leak constraints through the two omitted
boundary deficits.  Put `T=exp(t)-1`, and let `H_{q,d}` denote the normalized
Toeplitz row `[T^q w^d]` before restoring the unit.  After multiplying by
`(1+tw)^L`, the actual row is

\[
 A_{q,d}=\sum_{k=0}^{d}\binom Lk
          \sum_{h=k}^{q}[T^h]\log(1+T)^k\,H_{q-h,d-k}.       \tag{6}
\]

The `k=0,h=0` summand is `H_{q,d}`.  Every other summand has smaller deficit,
or smaller radial degree, so (6) is unipotent on every complete finite
transition interface.

For completeness, the apparent boundary leakage at deficits zero and one
vanishes term by term.  Among all clean-page generators,

\[
 h_0=(0,\ldots,0,1),\qquad h_1=(0,\ldots,0,1,0,\ldots,0)
\]

after a possible ordering of the chart: the only contributing types are
`(a,r,v)=(0,0,0)` at deficit zero and `(1,0,0)` at deficit one.  In
particular both rows are constant in `t`.  With honest source truncation
`u=0,...,B-1`, this gives

\[
 H_{q,0}=H_{q,1}=0\qquad(q\ge B)           \tag{7}
\]

entry by entry, not merely modulo the old row span.  In (6), a term ending
in deficit zero or one either still has radial degree at least `B` and is
zero by (7), or has radial degree below `B` and belongs to the first line of
(5).  Hence the restricted interface with boundary deficits `d >= 2` is
stable under the unit gauge.  The inverse gauge `(1+tw)^(-L)` has the same
lower-triangular property, so this is equality of row spans, not only one
inclusion.  The substitution `t=log(1+T)` is likewise unipotent in radial
degree because `log(1+T)=T+O(T^2)`.

This proves the following conditional transition theorem.

> **Finite-interface theorem.**  Given a saturated rank-`R` clean-page
> chart satisfying (1), all old positive endpoint constraints are equivalent
> to the finite interface (5), before or after the exact unit gauge and
> Newton-coordinate substitution.  No row with `d >= d_0(s,M)` can create a
> new boundary condition.

The theorem is local to one positive endpoint.  It does not prove the rank
of the current `2s` rows, does not separate the reflected endpoint in the
overlap range, and does not prove Schanuel's conjecture.

## Consequence of the proposed Smith formula

The computations for `s=1,2,3` suggest

\[
 M_s=s^2+3s+1,
\]

but no all-`s` proof is currently available.  If this formula holds, (4)
becomes

\[
 \boxed{d_0(s)=2s^2+10s+2}.               \tag{8}
\]

Thus the unconditional implication is

\[
 \text{any proved Smith bound }M
 \Longrightarrow d_0=2s+1+2(M+s)-1,
\]

whereas (8) remains conditional on the conjectural all-page Smith formula.
For the proved profiles it gives `d_0(2)=30` and `d_0(3)=50`, exactly the
safe tail thresholds used in the second- and third-page calculations.
