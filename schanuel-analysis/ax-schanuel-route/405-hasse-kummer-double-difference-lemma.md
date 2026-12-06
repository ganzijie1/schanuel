# The Hasse--Kummer double-difference lemma

## Abstract determinant statement

Let \(R\) be a discrete valuation ring with uniformizer \(p\), and let
\((u_m)_{m\ge0}\subset R\).  Fix a positive integer \(t\) and \(h\in R\).  Write

\[
 \Delta u_m=u_{m+t}-h u_m.
\]

### LEMMA

Assume

\[
 \Delta^q u_m\in p^qR
 \qquad(m,q\ge0).
\]

Then

\[
 v_p\det(u_{i+j})_{0\le i,j<n}
 \ge 2\sum_{r=0}^{t-1}\binom{L_r}{2},
 \qquad
 L_r=\#\{0\le i<n:i\equiv r\pmod t\}.
\]

### Proof

Within each row residue class modulo \(t\), replace the ordered rows by their
Newton differences of orders \(0,1,\ldots,L_r-1\).  The row of order \(q\) has
entries \(\Delta^q u_{i+j}\), hence is divisible by \(p^q\).  This extracts
\(p^{\binom{L_r}{2}}\) from that residue class.

Perform the identical Newton transformation on the columns.  A row difference
and a column difference commute, and an entry of bidegree \((q,s)\) is
\(\Delta^{q+s}u_{i+j}\), divisible by \(p^{q+s}\).  The column extraction is
therefore still available after the row extraction and contributes the same
amount.  Summing over residue classes proves the assertion.

This argument also shows why a mere congruence \(u_{m+t}\equiv hu_m\pmod p\)
is insufficient: it controls only the first Newton row, not all higher ones.

## Why theta/Hasse families have the right shape

Modulo \(p\), modular forms whose weights differ by \(p-1\) are compared by
the Hasse invariant \(A_p\).  On the affine theta chart at the target point,
this gives a recurrence of the form

\[
 u_{m+t_p}\equiv h_pu_m\pmod p,
 \qquad
 h_p=A_p(-1/2)^{6t_p/(p-1)}.
\]

It is not necessary that \(h_p=1\), or even that the target be ordinary.  The
Newton operator uses \(T^{t_p}-h_p\), so a supersingular value \(h_p=0\) is
allowed.  What is necessary is an integral p-adic family for which every
iterated operator gains one further power of \(p\).

For Eisenstein series this is naturally supplied only after p-depletion.  The
Fourier coefficients become

\[
 \sigma_{k-1}^{(p)}(n)
 =\sum_{\substack{d\mid n\\p\nmid d}}d^{k-1}.
\]

Since every such \(d\) is a p-adic unit, the operator
\(T^{t_p}-\langle d\rangle^{6t_p}\) is divisible by \(p\), and its \(q\)-th
power is divisible by \(p^q\) term by term.  The constant term requires the
p-depleted Kubota--Leopoldt/Kummer congruence; this is exactly where the raw
Bernoulli normalization in Note 404 shows exceptional deficits.

## Higher congruence levels

At modulus \(p^a\), the universal weight period is

\[
 t_{p,a}=\frac{\varphi(p^a)}{\gcd(6,\varphi(p^a))}.
\]

If compatible Hasse lifts give Newton divisibility at all these periods, the
same proof, arranged as the p-ordering of the row and column indices, yields

\[
 v_p(H_n)\ge
 2\sum_{a\ge1}\sum_{r\bmod t_{p,a}}\binom{L_{r,a}}2.
\]

This is a conditional consequence of the stated local family property.  The
existence of one compatible integral family at the fixed target, including its
constant terms, remains a TARGET.

## Global bottleneck

The lemma proves that multilevel theta lifting can convert local Kummer
interpolation into a doubled Smith volume.  It does not yet compare different
local lattices.  To obtain an irrationality contradiction one must glue the
p-depleted lattices into a rational auxiliary without paying back
\(n^2\log n\) in transition height.  Equivalently, the desired adelic lattice
must have:

\[
 \text{local double-difference volume}
 -\text{global transition height}
 >3n^2\log n+O(n^2),
\]

where the right side is the checkerboard spectral cost.  This precise gluing
inequality is the next theorem to establish.
