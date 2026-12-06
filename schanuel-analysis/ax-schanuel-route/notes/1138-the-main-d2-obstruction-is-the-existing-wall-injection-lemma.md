# The main `d=2` obstruction is the existing wall-injection lemma

## 1. Identification

The exact page-one cutoff identity

\[
 3C_1-6C_2-4C_3-C_4=-{(tw)^5\over(1+tw)^3}
\]

shows that the unit inverse packets of Notes 1134--1135 must be read as
finite-kernel/wall classes, not as lower-image pivots.  This is precisely
the finite phenomenon isolated earlier in Note 1089: formal Rees--Schreyer
reduction leaves a wall residue `rho`, and its descendants form

\[
 \mathbf Q[Q,P]\rho,
 \qquad \deg Q=1,\quad\deg P=2.
\]

Together with the ordinary triangular `Z,Q` chain, the candidate graded
kernel is

\[
 R(-1)\oplus A(-1),
 \qquad
 H(T)={T\over(1-T)^2}+{T\over(1-T)(1-T^2)}.
\]

Thus the new packet calculation and the older Rees calculation are not
competing routes.  The packet theorem supplies explicit local unit blocks;
the page-one relation exhibits their first cutoff residue; and the old
wall-injection lemma is exactly the statement that these formal classes
remain independent after the finite lower/old-row quotient.

## 2. Exact remaining statement

Let `X` be the complete inverse-system matrix

\[
 X_{i,k}=\pi_B(t^{B+k}G^{-1}e_i).
\]

On shell distance `n`, let `E_T` be the `n` triangular wall classes and
let `E_H` be the `ceil(n/2)` weighted residue classes

\[
 Q^{n-1-2b}P^b\rho,
 \qquad0\le b<\lceil n/2\rceil.
\]

The all-page kernel theorem needed by the `d=2` route is

\[
 \boxed{
 \operatorname {rank}
 \begin{pmatrix}E_TX\\E_HX\end{pmatrix}
 =n+\lceil n/2\rceil.}
\]

This is `WI(s,n)` from Note 1089, equivalently the combined relative
cofactor determinant in Note 1097.  Once it holds, the formal packet
normal form is an actual packet-compatible basis of the finite kernel.
The right-wall target coloop then becomes the pointed version of the same
relative determinant, rather than an unrelated new chart-minor problem.

## 3. Evidence and boundary of the result

The exact rational page-two computation proves all target coloop conditions
for `s=2`.  The natural filtered page-three computation proves the rank drop
at every level over two independent good primes, and reconstructs the base
one-dimensional quotient over `Q` with factor `-2`.  These results support
the wall-injection picture, but do not prove the displayed rank formula for
arbitrary `s,n`.

The practical next target is therefore not another evaluation minor of
`D(2)`.  It is a Gröbner/Popov proof of `WI(s,n)`, or equivalently a
factorization of the combined matrix above in which the ordinary `Z,Q`
block and the weighted `Q,P,rho` block have explicit nonzero diagonal and
old-row corrections are strictly filtration-increasing.
