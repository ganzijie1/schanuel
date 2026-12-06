# The actual p=7 Airy return is a unit; the valid bridge is Yoneda transfer

## Status

`THEOREM` for the explicit (p=7) marked-Airy calculation; `REDUCTION` for
the local Yoneda bridge; `OPEN` for the global theta-to-exponential
identification.

## 1. The Airy-only divided-Bockstein hope is ruled out

The explicit symmetric (p=7) calculation gives, on the minimal-slope
channel,

\[
\frac{c_2}{G_{22}}\equiv \frac12\pmod \pi .
\]

Thus the first normalized Airy return is a unit.  Its first covariant
parameter jet satisfies

\[
\beta(e_2)+\rho_2'+\pi\rho_2=0,
\]

so the apparent (pi)-divisibility of (ho_2'-1/3) is cancelled by the
boundary connection.  The Hasse-jet calculation further shows that pure
parameter jets below order (p) vanish and the order-(p) divided jet is a
unit transport.  Therefore the Airy block cannot manufacture the missing
positive finite length by itself.

This is an exact obstruction, not a numerical failure of the toy model.

## 2. The surviving local interface

Let (R=\mathbb Z_p[[\mu]]), where (mu) is the selected exponential or
Kummer residual, and let (a\ge1).  After the fixed Airy filtration and
unimodular gauges, the only useful local shape is

\[
Q_{a,c}=\begin{pmatrix}p^a&c\\0&\mu\end{pmatrix},
\qquad c\in R^\times .
\]

The upper-right coefficient is the primitive Airy/Yoneda class.  Since (c)
is a unit, elementary row and column operations give

\[
Q_{a,c}\sim\operatorname{diag}(1,p^a\mu),
\qquad
\operatorname{coker}(Q_{a,c})\simeq R/(p^a\mu).
\]

Equivalently, it is the nonsplit extension

\[
0\to R/(\mu)\to R/(p^a\mu)\to R/(p^a)\to0,
\]

whose class is a unit in

\[
\operatorname{Ext}^1_R(R/(\mu),R/(p^a))
\simeq R/(p^a,\mu).
\]

The checker
`tools/check_yoneda_transmitter_symbolic.py` verifies the determinant,
primitive first minor, and the specialized Smith factors for (1\le a,b\le4).

## 3. Meaning for the Ax--Schanuel route

The Airy slopes already provide (a=T/3+O(1)) or (2T/3+O(1)).  The local
Yoneda block does not create this degree; it transfers it into the same
residual quotient that is visible at the complex exponential place.  This is
exactly what is needed to avoid scalar principalization, which Note 905
showed would repay the degree by the product formula.

The remaining global theorem is now sharply stated:

> Construct one adelic filtered complex whose finite localization contains
> (Q_{a,c}), whose complex realization has residual (mu=y e^{-x}-1),
> and whose upper-right class (c) is the same primitive class under both
> realizations and all Hermite-level transition maps.

Once this comparison is proved, the positive (T/6) quotient degree can be
fed into the two-radius exceptional-intersection estimate.  Without it, the
Airy calculation alone is only a local transversality result.

## 4. Current distance

The local obstruction and the correct replacement interface are now settled.
The unresolved work is one global comparison theorem plus the expanding-domain
exceptional-intersection estimate.  Neither has yet been proved, so this does
not prove or refute Schanuel's conjecture.
