# Finite theta lifts do not yet define fixed-prime Hensel branches

## Status

`THEOREM / CORRECTION / TARGET`.  Multilevel theta lifting and the
interpolation determinant do interact nontrivially at one fixed prime: the
finite weight towers contain genuine `p^3` Smith blocks.  However the
polynomial obtained by interpolating one value on each residue class is not
the local Katz analytic determinant.  A direct same-disc test shows that the
raw recurrence basis changes modulo `p` under `s -> s+p`.  Consequently the
previously reported derivatives `11,39` and digits `53,47` are finite-field
interpolation data only and are withdrawn as Hensel data.  The continuity
failure excludes every integral analytic invertible gauge.  The comparison
must be reconstructed in the Katz--Mahler lattice or made by a noninvertible
elementary modification retaining its torsion cone.

## 1. What the fixed-prime calculation proves

Round 29 gives the following exact Smith profiles.

At `Q=5,p=41`, along `K=8+40j`, `0<=j<=40`, the ordinary raw profile is

\[
 (0^{20},1^3,2),
\]

while at `j=15`, namely `K=608`, it is

\[
 (0^{20},1^3,3).                                               \tag{1.1}
\]

At `Q=7,p=59`, along the two branches `K=4+58j` and `K=32+58j`,
`0<=j<=58`, the ordinary raw profile is

\[
 (0^{29},1^{18},2),
\]

and it becomes

\[
 (0^{29},1^{18},3)                                             \tag{1.2}
\]

at `K=3194` and `K=3048`, respectively.  After removing the forced Hasse
page, (1.1)--(1.2) say that the primitive residual block has lifted from
`p` to `p^2`.  Thus multilevel theta lifting can deepen a nonsplit block; it
is not merely repeating the same mod-`p` rank defect.

No `p^4` block occurs in these finite scans.  This is neither evidence for
a bound nor proof of an unbounded tower.

## 2. What finite-field interpolation actually measures

On a fixed branch put

\[
 F(j)=\det B_j/p\pmod p,                                      \tag{2.1}
\]

where `B_j` is the integral divided Bockstein matrix in the normalization
used by the checker.  Interpolating its values at every `j in F_p` gives

\[
\begin{array}{c|c|c|c}
(Q,p;K_0)&j_0&F'(j_0)&\det(B_{j_0})/p^2\\ \hline
(5,41;8)&15&0&20\\
(7,59;4)&55&11&7\\
(7,59;32)&52&39&55.
\end{array}                                                    \tag{2.2}
\]

The `Q=5` interpolating polynomial has a singular root.  The two `Q=7`
interpolating polynomials have simple roots, and formally solving their
linear equations gives

\[
 j=55+59\cdot53,
 \qquad
 j=52+59\cdot47.                                               \tag{2.3}
\]

These are exact statements about the unique degree-less-than-`p`
polynomials representing the sampled functions on `F_p`.  They do **not**
give derivatives on a `p`-adic residue disc.  In general a function may be
divisible by `p` at every integer residue while its quotient by `p` is not
represented by one integral analytic series on the whole disc; `T^p-T` is
the elementary warning.

The required necessary test fails in the current recurrence gauge.  On the
branch starting at `K=4`, the matrices at `s=0` and `s=59` differ modulo 59
in 1223 of 2304 entries; on the branch starting at `K=32`, 1226 entries
differ.  Thus the current matrices do not satisfy

\[
 B(s+59)\equiv B(s)\pmod {59},                                \tag{2.4}
\]

which every integral analytic matrix in the coordinate `s` must satisfy.
At the two exceptional residue classes, direct raw computations give

\[
\begin{array}{c|c|c|c}
(K_0,s_0)&v_{59}\det B(s_0)&
(\det B(s_0+59)-\det B(s_0))/59^2&\text{formal digit}\\ \hline
(4,55)&2&31&15\\
(32,52)&2&34&14.
\end{array}                                                    \tag{2.5}
\]

The numbers `15,14` also are not canonical Hensel digits, because the raw
matrix itself fails (2.4).  They are useful diagnostics: they prove directly
that the former `53,47` came from crossing residue discs rather than from a
fixed-disc derivative.

The multiplier `-64` is not the source of this failure.  Since the fixed
Hasse value is `-4 mod 59`, it is the correct lift of `H^3`.  Replacing it by
`-64+59u` changes every high divided row by `-u` times the corresponding low
row, hence acts by a determinant-one lower unitriangular transformation.
The fixed-fibre row lattice and residual block are independent of this lift.

## 3. The normalization theorem still required

Note 495 constructs an abstract analytic Katz--Mahler determinant on each
fixed Teichmuller weight disc.  The missing step cannot be an integral
invertible gauge of the concrete recurrence matrices.  Indeed, if
`B_raw=U B_Katz V` with `U,V` analytic and invertible, then every factor at
`s+59` is congruent modulo 59 to its value at `s`, contradicting (2.4).
One must reconstruct the comparison directly in the analytic lattice or use
a noninvertible elementary modification and retain its torsion cone.

### Target 3.1 (integral theta line on the weight disc)

Construct over a `p`-adic weight disc:

1. a finite integral comparison complex whose specialization is the
   divided Hasse--Bockstein matrix of Round 29;
2. a primitive rank-one residual subquotient `L_theta`, preserved by an
   integral Hasse lift and a fixed Gauss--Manin/Cartier gauge; and
3. either a direct Katz--Mahler/Eisenstein--Iwasawa construction of the
   divided matrix, or explicit noninvertible comparison maps from it to the
   recurrence fibres, with uniformly controlled torsion cones and with the
   divided Hasse comparison filtration preserved; and
4. an analytic section `D_theta` whose specializations equal the resulting
   normalized residual determinants up to that declared unit.

Only after this construction may one recompute the derivatives in (2.2).
If either derivative is then a unit, Hensel's lemma gives a unique
`59`-adic weight branch.  The present finite-field derivatives do not decide
that conditional.

The qualifier "up to one fixed unit" is essential after the analytic object
has been constructed.  It cannot rescue the current raw matrices: analytic
unit gauges preserve the failed congruence (2.4).  A change of lattice can
also change the divided determinant after the first Bockstein page, so its
torsion cone must be included rather than discarded after taking a
determinant.

## 4. Why an infinite fixed-prime branch is not yet the Ax bridge

Suppose Target 3.1 is proved.  It avoids the cross-prime PD obstruction of
Notes 510--513 because every stage lies over one `Z_p` weight disc.  It also
provides a coherent theta vector, removing the `GL(J_Q)` ambiguity of Note
515.  Nevertheless it varies the modular weight.  It does not make one
fixed characteristic-zero exponential residual divisible by all powers of
`p`.

Moreover determinant lines and localized Chern classes cannot perform this
transport.  By Note 514 they identify the split module
`A/(p) direct-sum A/(mu)` and the primitive extension `A/(p mu)` in `K_0`;
the Yoneda filtration that distinguishes them has been forgotten.

At the minimal exponential circuit, Note 516 gives an even sharper test:
over the characteristic-zero analytic local ring the circuit Koszul complex
splits exactly.  Any arithmetic nonsplitting must therefore be carried into
the maximal-Jacobian-minor discriminant and must vanish when that ideal is
inverted.

## 5. The combined bridge theorem

The two methods reduce the remaining problem to one precise statement.

### Target 5.1 (theta-to-circuit regulator)

Construct a morphism of filtered integral comparison objects

\[
 (C_{\theta},L_{\theta})
 \longrightarrow
 (K(f_1,\ldots,f_{d+1}),L_{\rm circ})                         \tag{5.1}
\]

with the following properties:

1. it sends the primitive fixed-prime Yoneda class to the circuit excess
   line rather than only to its determinant;
2. its nonsplit part is supported on the maximal-Jacobian-minor ideal;
3. all Hensel levels map to one and the same section of a fixed finite
   circuit lattice, and the denominators of (5.1) are uniformly bounded;
4. the complex realization of the image is the framed coefficient
   `y exp(-x)-1`, not merely an algebraic Kummer coordinate.

Under Target 3.1, a genuine simple Hensel root, and Target 5.1, arbitrarily
deep theta lifts make one
element of a fixed separated finite lattice lie in `p^N` for every `N`.
It is therefore zero.  Its complex realization then gives a nontrivial
exponential-circuit relation, contradicting the isolated simple-circuit
calculation of Notes 430 and 516.  This is a valid conditional exit to the
current Ax--Schanuel route.

The present work proves the local input to that exit, but neither target.
In particular it does not prove Schanuel's conjecture, the irrationality of
`pi+e`, or the irrationality of `log(2)log(3)`.

## 6. Verdict on the proposed combination

The combination is useful and should be continued at fixed `p`, not by
mixing the pairwise coprime packet levels `Q=5,7,11`.

- Multilevel theta lifting supplies the filtered nonsplit class.
- Finite-field interpolation locates the observed higher lifts but does not
  test a fixed-disc Hensel derivative without the missing gauge.
- The `Q=7,p=59` raw matrices fail the necessary same-disc congruence test,
  so the earlier Hensel-branch claim is withdrawn.
- The remaining obstruction is categorical rather than numerical: construct
  the integral weight-disc theta line and the theta-to-circuit regulator
  while retaining the Yoneda filtration.
