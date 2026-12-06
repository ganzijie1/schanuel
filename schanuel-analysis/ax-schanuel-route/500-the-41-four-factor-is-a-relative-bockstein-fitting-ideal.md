# The 41^4 factor is a relative Bockstein Fitting ideal

## Status

`THEOREM` for `Q=5`, `p=41`, `K=48`, and the two vertical sheets.  The four
forced powers of `41` are the Fitting ideal of a canonical integral
Hasse--Bockstein comparison map; they are not obtained by dividing the
determinant after evaluation.  `QUALIFICATION`: they measure the
nonsaturation of the raw row lattice inside the Bockstein row lattice.  Full
saturation in the packet evaluation dual removes them and leaves the genuine
fixed-fibre residual `delta_41=1`.

## 1. The DVR and the packet lattice

Put

\[
 R=\mathbf Z_{41},\qquad K=\mathbf Q_{41}.                       \tag{1.1}
\]

Let `F_02(X)` be the degree-24 product of the two level-five vertical
division packets at the fixed elliptic fibre, and set

\[
 S=R[X]/(F_{02}).                                                  \tag{1.2}
\]

The reduction of `F_02` is square-free at `41`.  Hence `S` is finite etale
and free of rank 24 over `R`; its power basis is an honest saturated integral
packet-function lattice.  In particular none of the following
lengths comes from a collision in the level-five torsion packet.

For the weights `48+6i`, `0<=i<24`, let `R_i in S` be the evaluated
coefficient rows and let

\[
 C=(R_0,\ldots,R_{23})^T.                                       \tag{1.3}
\]

The Tate argument of Note 485 proves that the corresponding modular
determinant is not identically zero.  At this fixed fibre exact DVR
elimination gives

\[
 \operatorname {Smith}_{41}(C)=(0^{20},1^3,2),                  \tag{1.4}
\]

so `length_R(S/L_C)=5`, where `L_C` is the row lattice of `C`.

## 2. The global ordinary Bockstein rows

Here

\[
 t_{41}=20,\qquad 6t_{41}=120=3(41-1).                          \tag{2.1}
\]

On the ordinary Katz locus, trivialize the Hasse/unit-root line.  The
restricted-power relation for the invariant derivation gives, after three
iterations,

\[
 R_{c+20}\equiv H^3R_c\pmod {41},\qquad 0\le c<4.               \tag{2.2}
\]

Equivalently, in the Katz measure lattice these are the first divided
differences obtained by inserting
`((x^40)^3-1)/41`; this is Note 487's formula (2.4).  Therefore

\[
 \mathcal B_{c,1}=\frac{R_{c+20}-H^3R_c}{41}                    \tag{2.3}
\]

is an integral modular row on the ordinary formal locus, not a rational row
invented after specializing the determinant.

At the fixed fibre `a_41=2`, so `H^3(x)=8 mod 41`.  If an integral Hasse
lift has `H^3(x)=8+41u`, then

\[
 \mathcal B_{c,1}(x)
 =\frac{R_{c+20}(x)-8R_c(x)}{41}-uR_c(x).                        \tag{2.4}
\]

Changing `u` adds an integral `h=0` row and is unitriangular.  Thus the
fixed-fibre Bockstein lattice is independent of the lift.  We may compute it
using

\[
 B_{c,0}=R_c\quad(0\le c<20),\qquad
 B_{c,1}=\frac{R_{c+20}-8R_c}{41}\quad(0\le c<4).                \tag{2.5}
\]

This connects the global Katz--Mahler construction of Note 487 to the
level-five Tate determinant of Note 485 on the same integral source lattice.
It is global on the ordinary `41`-adic modular locus; no assertion across the
supersingular divisor is needed for this ordinary fixed point and cusp.

## 3. Exact integral factorization

Order the rows of `B` as the twenty `B_(c,0)` followed by the four
`B_(c,1)`.  Define

\[
 D=\operatorname {diag}(1^{20},41^4),                            \tag{3.1}
\]

where the notation means twenty diagonal entries `1` and four entries `41`,
and let

\[
 P=I_{24}+8\sum_{c=0}^3E_{20+c,c}.                              \tag{3.2}
\]

Then `P in GL_24(R)`, `det(P)=1`, and (2.5) gives the exact identity

\[
 \boxed{C=PDB.}                                                  \tag{3.3}
\]

No determinant has been divided in (3.3).  It is an equality of integral
maps.  Let `T_C=R^24` and `T_B=R^24` denote the abstract free raw-row and
Bockstein-row lattices, and let

\[
 j:T_C\longrightarrow T_B                                      \tag{3.4}
\]

be represented, up to the unit basis change `P`, by `D`.  Both source
lattices are free and integral, while

\[
 \operatorname {coker}(j)\simeq(R/41)^4,
 \qquad \operatorname {Fitt}_0(\operatorname {coker}j)=(41^4). \tag{3.5}
\]

This is the precise sense in which the forced `41^4` is legal: it is the
Fitting determinant of the four first-Bockstein comparison maps.  It is not
the scalar operation `det(C)/41^4` performed after the fact.

## 4. Saturation and the residual factor are different quotients

Let `L_B` be the image of the Bockstein evaluation `T_B -> S`.  Exact
Smith elimination gives

\[
 \operatorname {Smith}_{41}(B)=(0^{23},1),
 \qquad S/L_B\simeq R/41.                                       \tag{4.1}
\]

Since `P` is unimodular, (3.3) also gives

\[
 L_C\subset L_B\subset S,\qquad
 L_B/L_C\simeq(R/41)^4.                                        \tag{4.2}
\]

Thus there is an exact sequence

\[
 0\longrightarrow(R/41)^4
 \longrightarrow S/L_C
 \longrightarrow R/41\longrightarrow0.                         \tag{4.3}
\]

It is not split.  Indeed (1.4) says

\[
 S/L_C\simeq(R/41)^3\oplus R/41^2,                              \tag{4.4}
\]

not `(R/41)^5`.  One forced Bockstein class and the residual class glue into
the exponent-two elementary divisor.  Determinant lengths remain additive:

\[
 v_{41}(\det C)=4+1=5.                                          \tag{4.5}
\]

This supplies the requested distinction:

* `41^4=Fitt_0(L_B/L_C)` is the universal relative Hasse--Bockstein volume;
* `delta_41=1=length(S/L_B)` is the failure of the divided rows to span
  the fixed-fibre packet-function lattice;
* the observed exponent `2` records their nonsplit extension and must not be
  counted as a second independent residual direction.

## 5. What the word saturated permits

A full-rank proper sublattice of a free DVR lattice is never saturated in
that same generic vector space: its quotient is torsion.  Therefore `L_C`
is not saturated in `L_B`, and `L_B` is not saturated in `S`.  In fact

\[
 \operatorname {Sat}_{S}(L_C)
 =\operatorname {Sat}_{S}(L_B)=S.                               \tag{5.1}
\]

Consequently the stronger statement

> the factor `41^4` survives as an intrinsic Fitting factor after complete
> source/target saturation inside `S`

is false.  Complete saturation removes the four comparison classes and the
residual class alike.  What is canonical is the *filtered integral map*

\[
 T_C\xrightarrow{j}T_B\xrightarrow{B}S,                         \tag{5.2}
\]

whose terms are free lattices and whose first cone has length four.  Any
global determinant argument wishing to retain `41^4` must retain `j`, or its
torsion cone, as part of the determinant line.  Replacing `T_C` by the
Bockstein lattice and then forgetting `j` legitimately normalizes the raw
determinant, but leaves only `delta_41=1`.

This is exactly the saturation dichotomy of Notes 490--491 in a concrete
ordinary modular example.  The four powers are canonical relative content,
not absolute content of the fully saturated evaluation map.

## 6. Reproduction and consequence

Run

```powershell
python ax-schanuel-route\check-q5-p41-global-bockstein-lattice.py
```

The checker constructs `C` and `B` from the exact rational level-five packet,
verifies every denominator is a `41`-adic unit, proves `C=PDB` entry by entry,
and certifies

\[
\begin{array}{c|c|c}
\text{map}&\text{Smith profile}&\text{Fitting valuation}\\ \hline
j&(0^{20},1^4)&4\\
B&(0^{23},1)&1\\
C&(0^{20},1^3,2)&5.
\end{array}                                                       \tag{6.1}
\]

At `Q=5,p=41` the lattice question is therefore closed.  The `41^4` Kummer
volume is globally legalized on the ordinary Katz locus by the four divided
Hasse differences.  It is available only as the relative determinant of the
raw-to-Bockstein comparison.  The remaining fixed-fibre obstruction is the
separate one-dimensional `delta_41`, whose aggregate control remains the
target of Notes 495--496.
