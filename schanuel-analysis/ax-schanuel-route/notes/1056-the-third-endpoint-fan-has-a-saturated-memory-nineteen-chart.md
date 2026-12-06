# The third endpoint fan has a saturated memory-nineteen chart

This note isolates the local algebra needed at the third clean endpoint.  It
proves a finite-state reduction for the forty source families.  It does **not**
claim that the six new positive endpoint rows are independent; that is a
separate boundary-minor problem.

Put (t=xy, w=1/y), remove the common unit, and use

\[
 g_{a,r,v}=t^r w^{a+r}(2+tw)^r(1+tw)^{-a}
             (\exp(tw^2)-1)^v .
\]

At page (s=3), the source types are

\[
 0\le r\le a,\qquad a+r+2v\le7.
\]

There are forty types, but their function-field rank is thirty-two.  For
fixed (v), put (p=1+tw).  After removing the common exponential factor,
the canonical Laurent interval has length (2(7-2v)).  The four block ranks
are therefore (14,10,6,2).

## An actual saturated 32-family chart

A function-field basis is not enough: an arbitrary basis may lose powers of
(t) and inflate the local Smith defect.  The checker selects a maximum-(a)
linear-matroid basis in every (v)-block.  In compact form it keeps

\[
\begin{array}{c|l}
v& (a,r)\\ \hline
0&(7,0),(6,0),(6,1),(5,0),(5,1),(5,2),(4,0),(4,2),(4,3),
   (3,0),(3,3),(2,0),(1,0),(0,0)\\
1&(5,0),(4,0),(4,1),(3,0),(3,1),(3,2),(2,0),(2,2),(1,0),(0,0)\\
2&(3,0),(2,0),(2,1),(1,0),(1,1),(0,0)\\
3&(1,0),(0,0).
\end{array}
\]

To certify saturation, write each generator in the canonical (p)-polynomial
basis.  A type ((a,r,v)) carries the scalar (t^{-a}).  If its polynomial
column has coordinate (c) on a selected type ((a_b,r_b,v)), its coordinate
in the (g)-basis is (c,t^{a_b-a}).  The exact checker expands all eight
omitted columns and verifies (a_b-a\ge0) for every nonzero coordinate.
Thus every omitted generator is a \(\mathbf Q[t]\)-combination of the displayed
ones.  The chart spans exactly the full \(\mathbf Q[[t]]\) source lattice.

## Intrinsic Smith profile and memory

Because the chart is saturated, it has the same local cokernel as the full
forty-column rectangular presentation.  Exact ranks modulo (t^k) give

\[
\begin{split}
(e_i)={}&0^8,2^2,3,4,5^2,6,7^2,8,9^2,10^2,11,12^2,13,14,\\
        &15^2,17^2,19.
\end{split}
\]

Hence

\[
 \sum_i e_i=232,\qquad \max_i e_i=19.
\]

The third fan therefore has intrinsic (t)-memory nineteen.  In the clean
staircase (B=2L+1), the stable radial state applies once (B\ge19), i.e. for
(L\ge9).  Since the third clean page starts at (L=3), the remaining small
degrees are exactly (3\le L\le8).

## Pointed high-(w) tail

For every third-fan generator, direct coefficient counting gives

\[
 v_t([w^d]g_{a,r,v})\ge
 \left\lceil\frac{d-7}{2}\right\rceil .
\]

Indeed, if $alpha,beta,ell$ record the choices from $(2+tw)^r$,
((1+tw)^{-a}), and the exponential factor, then
(d=a+r+\alpha+\beta+2\ell) and the (t)-degree is
(r+\alpha+\beta+\ell=d-a-\ell); the constraints
(a+r+2v\le7) give the displayed lower bound.

Let (G) be the first thirty-two (w)-rows of the saturated chart.  Its
largest Smith exponent is nineteen, so every entry of (G^{-1}) has
(t)-valuation at least (-19).  Consequently the recurrence row
(c_d=[w^d]g\,G^{-1}) satisfies

\[
 v_t(c_d)\ge \left\lceil\frac{d-7}{2}\right\rceil-19.
\]

For (d\ge50) this is at least three.  The intermediate rows
(32\le d\le49) are **not** thereby proved redundant.  The rigorous finite
interface keeps all deficits (0\le d\le49) in every lower radial degree
(q<B), and keeps the old boundary deficits (2\le d\le49) at
(q=B,B+1,B+2).  Every omitted row (d\ge50) has recurrence coefficients
divisible by (t^3), so even the last boundary layer (B+2) falls into
(q\le B-1), the wholly old radial range.  Thus memory nineteen plus this explicit
finite transition band gives a uniform finite-state closure for (B\ge19).
It makes no assertion that rows 32 through 49 leave the 32-row state
unchanged; their constraints are included in the state by definition.  The
weaker (t^2) threshold at (d=48) is deliberately not used: at the last
boundary layer it would only fall from (B+2) to (B).

No boundary increment is inferred here.  The next task is to impose all old
endpoint chains on this state and prove that the six current depths
(2,\ldots,7) add rank six (then handle reflection and (L=3,\ldots,8)).

Run:

```text
python tools/check-third-endpoint-transpose-smith.py
```
