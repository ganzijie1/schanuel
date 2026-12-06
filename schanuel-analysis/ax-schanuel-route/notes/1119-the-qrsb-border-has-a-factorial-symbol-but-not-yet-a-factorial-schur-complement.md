# The QRSB border has a factorial symbol but not yet a factorial Schur complement

Status: the formal symbols of the alternating QRSB borders are computed.
After the finite weighted-Pascal endpoint block and the common
three-channel Toeplitz factor are removed, every new half direction is a
Schur border of the reciprocal-factorial kernel.  Its sign and a closed
formula in the consecutive case follow from Note 1106.  The other new arm
is a normalized triangular unit.  Thus strict sign regularity proves the
formal border is nonzero.

This does **not** yet prove the actual relative cofactor border: the actual
old-wall Schur reduction need not preserve the Toeplitz/Ferrers order
ideal.  The first finite Pascal coordinate correction occurs at distance
four; the first correction leaving the same component diagonal is the
radial/cutoff row at distance five.  The latter is the first place where
an additional old-wall correction could enter; the displayed radial row
itself should not be mislabeled as proof of a nonzero old-wall term.

## 1. Reciprocal-factorial border ratios

For increasing nonnegative index sets `R=(r_i)` and `C=(c_j)`, put

\[
 F(R,C)=\det\left({1\over(r_i+c_j)!}\right).                  \tag{1}
\]

Note 1106 proves

\[
 \boxed{\operatorname {sgn}F(R,C)=(-1)^{h(h-1)/2},\quad h=|R|=|C|.}
                                                                    \tag{2}
\]

For nested Ferrers sets, the scalar Schur border which enlarges an
`h x h` minor to `(h+1) x (h+1)` is

\[
 \phi_h={F(R_{h+1},C_{h+1})\over F(R_h,C_h)}.                 \tag{3}
\]

Therefore

\[
 \boxed{\operatorname {sgn}\phi_h=(-1)^h.}                   \tag{4}
\]

This sign is independent of gaps in the Ferrers row and column sets.

For consecutive sets

\[
 R_h=(0,1,\ldots,h-1),\qquad
 C_h=(a,a+1,\ldots,a+h-1),quad a\ge1,
\]

one has the closed determinant

\[
 \boxed{
 F_h^{(a)}=(-1)^{h(h-1)/2}
 {\prod_{j=0}^{h-1}j!\over
  \prod_{j=0}^{h-1}(a+h-1+j)!}.}                           \tag{5}
\]

Hence the scalar border is

\[
 \boxed{
 \phi_h^{(a)}=(-1)^h
 {h!(a+h-1)!\over(a+2h-1)!(a+2h)!}.}                       \tag{6}
\]

A two-step factorial border has determinant
`F_(h+2)^(a)/F_h^(a)` and therefore negative sign.  Equations
(2)--(6) are the complete closed signs supplied by strict sign regularity.

## 2. Placement in the `Pi_n` recursion

Let `h_n=ceil(n/2)` be the half dimension.  In the intrinsic word,

\[
 \Pi_{2k+1}=[(1,k+2,0,0)]+\Pi_{2k}+[(1,0,0,k)],              \tag{7}
\]

\[
 \Pi_{2k+2}=\Pi_{2k+1}+[(1,1,0,k+1)].                       \tag{8}
\]

At an odd step the shell dimension grows by two and the half dimension
grows by one.  After triangular normalization, one border direction is a
unit triangular arm and the other is the new factorial half direction.
Consequently the **formal** two-border factor has the form

\[
 \boxed{
 \det\Sigma_{2k+1}^{formal}
 =u_{2k+1}\,{F(R_{k+1},C_{k+1})\over F(R_k,C_k)},}            \tag{9}
\]

where `u_(2k+1)` is the nonzero row/column unit from the triangular and
weighted-Pascal normalizations.  If those units are chosen positive, its
factorial sign is

\[
 \operatorname {sgn}\det\Sigma_{2k+1}^{formal}=(-1)^k.       \tag{10}
\]

At an even step the half dimension does not grow.  One previous half jet
enters the enlarged triangular prefix and a replacement tail pivot is
appended.  In the normalized formal chart the new triangular diagonal is
one, so

\[
 \boxed{\sigma_{2k+2}^{formal}=u_{2k+2},}                     \tag{11}
\]

with `u_(2k+2)=1` after unit normalization.  Thus the even scalar is not a
new factorial minor; it is the finite Pascal/triangle transport needed to
keep the half quotient in the same normal form.

The same-grade endpoint block for component `b` has determinant

\[
 \boxed{\det E^{(b)}=-2b.}                                   \tag{12}
\]

It is removed before (9).  Positive Hermite depths then have the two
channels

\[
 A(y)^{2b-1},\qquad A(y)^{2b},qquad
 A(y)={e^y-1\over y}.                                       \tag{13}
\]

Removing the common unit Toeplitz factor `A^(2b-1)` leaves `(1,A)`, whose
coefficients are `1/(j+1)!`.  This is exactly the origin of (1).

## 3. What strict sign regularity proves

Suppose the actual relative row and column sets are closed under the
Toeplitz convolution by `A^(2b-1)`, and suppose old-wall elimination is
unitriangular for the component filtration.  Then the actual border is
obtained from (9) by nonzero row and column units.  Note 1106 immediately
gives

\[
 \det\Sigma_{2k+1}\ne0,qquad \sigma_{2k+2}\ne0.              \tag{14}
\]

Without those compatibility hypotheses, (14) does not follow from strict
sign regularity.  Multiplying by a unitriangular Toeplitz matrix preserves
a full prefix determinant, but not an arbitrary non-order-ideal row/column
selection.  The actual old-row Schur complement can also add a same-grade
term before the factorial projection.  Thus Note 1106 proves the
nonvanishing **after identification**, not the identification itself.

## 4. First correction orders

The first correction has two distinct meanings.

### Distance four: finite Pascal correction

At `n=4` the old coordinate triangle misses the row

\[
 T=e_{(J-2,5)}+2e_{(J-1,6)}+e_{(J,7)},                       \tag{15}
\]

the exact `(1,2,1)` jet of `(1+x)^2`.  Eliminating it changes

\[
 A=e_{(J-4,3)}+4e_{(J-1,6)}+3e_{(J,7)}
\]

to

\[
 A-3T=e_{(J-4,3)}-3e_{(J-2,5)}-2e_{(J-1,6)}.                \tag{16}
\]

This is the first nontrivial correction to the naive even scalar
`sigma_4`.  It is shell-local, independent of the ambient page, and is
absorbed by the finite Pascal unit in (11).  It does not contradict the
factorial sign.

### Distance five: radial/cutoff correction and the first old-wall interface

At `n=5` the first extra direction leaves the same component diagonal.  In
the actual `s=5` boundary quotient it is

\[
 \boxed{e_{(41,3)}-e_{(42,5)},}                              \tag{17}
\]

and in general coordinates it is the first corrected-`Q` jet.  Formally,

\[
 \widehat Q=-F(x)(A(y)-1),qquad
 F(x)={2(1+x)\over2+x}.                                     \tag{18}
\]

For component `b`, the first odd residue has leading multiplier

\[
 -(2b-1)F(x)^{-1},                                          \tag{19}
\]
\]

and the height-`H` odd-residue transition determinant is

\[
 \boxed{\left({2b-1\over2}\right)^H.}                       \tag{20}
\]

Thus the radial correction is formally unitriangular and nonzero.  Its
first occurrence is in the odd two-border `Sigma_5`.  Passing (18)--(20)
through the actual finite old-wall quotient is precisely JNB/QRSB; strict
sign regularity of the factorial tail alone does not perform that passage.
Accordingly `n=5` is the first *interface* at which a genuine old-wall
correction must be separated, not a proof that this correction is nonzero.

## 5. Verification

Run

```text
python tools/check-qrsb-border-symbols.py --max-size 6
```

The checker verifies the closed consecutive determinant (5), the border
ratio (6), arbitrary-index signs (2), the endpoint determinant (12), and
the odd-residue determinant (20).  The actual corrections (15)--(17) are
independently reconstructed by the distance-four and corrected-`Q` tools
cited in Notes 1112 and 1116.
