# The pointed leakage cokernel is the pure-`a` axis

## 1. Endpoint generating function

Put

\[
 x=tw,\qquad z={w\over1+x},\qquad E=e^{tw^2}-1,
 \qquad \rho=x(2+x).
\]

The complete endpoint source column of type `(u,a,r,v)` is exactly

\[
 \boxed{G_{u,a,r,v}=T^u z^a\rho^rE^v.}                       \tag{1}
\]

Thus the three adjacent-cap arrows of Note 1121 are multiplication by

\[
 S:Tz,\qquad R:\rho,\qquad H:E/z.                            \tag{2}
\]

This form fixes the direction issue: for a target `(a,r,v)`, an `R`
preimage is `(a,r-1,v)` when `r>=1`, while an `H` preimage is
`(a+1,r,v-1)` when `v>=1`.

At the last source node `u=B-1`, the `S` arrow leaves the endpoint fibre.
Modulo the remaining `R/H` images, every target with `r+v>0` therefore
vanishes, and the only possible endpoint leakage classes are

\[
 \boxed{G_{B-1,a,0,0}=T^{B-1}z^a.}                            \tag{3}
\]

Equivalently, for every leakage column `L_q`,

\[
 \boxed{[L_q]_{\operatorname {coker}(R,H)}
 =T^{B-1}\sum_a\ell_{q,a}z^a.}                              \tag{4}
\]

The honest-cap inequalities cause no exception.  If `r>=1`, the `R`
preimage has cap one smaller; if `v>=1`, the `H` preimage has cap one
smaller.  Both are honest source types.  They need not themselves be
members of the chosen saturated-chart basis, because that basis spans the
whole honest type packet.

## 2. Exact support slope

For

\[
 \nu_m(u,a,r,v)=m-a+r+2u,
\]

each forward arrow from cap `m` to cap `m+1` satisfies

\[
 \nu_{m+1}(S\alpha)=\nu_m(\alpha)+2,
 \quad
 \nu_{m+1}(R\alpha)=\nu_m(\alpha)+2,
 \quad
 \nu_{m+1}(H\alpha)=\nu_m(\alpha)+2.                         \tag{5}
\]

Hence the reverse Koszul contraction lowers activation by exactly two.
Its common factor `x=tw` sends `(q,d)` to `(q+1,d+1)`, so it preserves
the row slope `d-q`.  The Newton and unit factors are triangular on the
successor-closed strings proved in Notes 1120--1122.  Therefore all
cross-activation leakage lands in an already completed activation prefix.
Only a same-activation border can remain, and that is the separate scalar
or `2 x 2` terminal Schur factor of Notes 1118--1119.

## 3. Relation with the factorial flag

The survivor (3) is the `A`-axis, not the Hermite `v`-spine.  Write

\[
 A_d=z^d,\qquad B_d=z^{d-2}E.
\]

The exact pairing identity of Note 1105 is

\[
 \boxed{t^{-1}B_d=A_d(1+x)^2{e^{tw^2}-1\over tw^2}.}          \tag{6}
\]

Thus eliminating the pure-`a` packet removes the finite Pascal factor
`(1+x)^2`; the remaining series is

\[
 {e^y-1\over y}=\sum_{j\ge0}{y^j\over(j+1)!},\qquad y=tw^2, \tag{7}
\]

whose Ferrers minors are the strictly sign-regular reciprocal-factorial
minors of Note 1106.  Consequently the endpoint audit separates cleanly:

* equation (13) of Note 1122 reduces to filtered elimination of the
  pure-`a`/Pascal prefix;
* terminal nonvanishing reduces, after that elimination, to the
  reciprocal-factorial flag.

Equation (6) does not by itself identify an arbitrary old-row Schur
representative with an order-ideal factorial minor.  The precise remaining
point is that inverse-system old reduction must preserve the
successor-closed pure-`a` prefix.  Notes 1121--1122 prove the required local
Koszul closure and finite-wall containment; packaging their transpose as
this filtered inverse-system statement is the last global bookkeeping
step.  No `v`-spine endpoint obstruction remains.

## 4. Finite actual-column audit

`tools/check-pointed-leakage-prefix.py` finds the first actual nonzero
nonpivot source column and expresses it in preceding `Pi_n` pivots.  Thus
the leakage is generally not literally zero; it is prefix-eliminable.
For example, at `(s,n)=(3,3)` the first such column is `(1,3,3,0)` and is
a scalar multiple of the preceding pivot `(1,3,0,0)` modulo `1000003`.

Run

```text
python tools/check-endpoint-leakage-cokernel.py --maximum 30
python tools/check-pointed-leakage-prefix.py 2:2 3:3 4:4 5:5
```

The first checker proves the finite combinatorial statements for the
displayed range (the formulas above prove them in all orders).  The second
is an actual modular audit, not an all-page proof of filtered old-image
closure.
