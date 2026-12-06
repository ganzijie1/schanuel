# Exponential differential jets leave the period constant free

## Status

`THEOREM` over `Z`: every finite ordinary-derivative prolongation of the
differential equation `dy=y dx` is triangular, smooth, and flat over its
zero-jet base.  It
parametrizes `y=C exp(x)` with an arbitrary constant `C`; no finite or
compatible infinite family of characteristic-zero differential jets selects
`C=1`.  `CONSEQUENCE`: ordinary algebraic differential jets cannot replace
the framed period coordinate in Notes 502--504, and their flat base change
cannot create the required non-Tor-independent theta--exponential incidence.
Integral Hasse--Schmidt/divided-power coordinates at finite primes are not
identified with these coordinates and require a separate torsion audit.

## 1. Integral jet equations

Fix `D>=1` and put

\[
 A_D=\mathbf Z[x_0,\ldots,x_D,y_0,y_0^{-1},y_1,\ldots,y_D].     \tag{1.1}
\]

The variables `x_r,y_r` represent ordinary derivatives `D^r x,D^r y`.
For `0<=r<D`, prolong the equation `Dy-yDx=0`:

\[
 g_r
 =y_{r+1}-\sum_{a=0}^{r}{r\choose a}y_a x_{r-a+1}.            \tag{1.2}
\]

All coefficients are integral.  These are ordinary differential-algebra
coordinates, not divided Hasse--Schmidt coordinates.  Over characteristic
zero the two presentations are related after rescaling by factorials.  That
rescaling is not unimodular over `Z`, so no assertion about integral
divided-power torsion is being smuggled into (1.2).

Let

\[
 J_D=(g_0,\ldots,g_{D-1})\subset A_D.                           \tag{1.3}
\]

## 2. Exact triangular elimination

### Theorem 2.1

There is a canonical isomorphism

\[
 A_D/J_D
 \simeq
 \mathbf Z[x_0,\ldots,x_D,y_0,y_0^{-1}].                       \tag{2.1}
\]

In particular, `g_0,...,g_(D-1)` is a regular sequence, `J_D` is prime,
and the finite differential-jet scheme is smooth and flat over

\[
 B=\mathbf Z[x_0,y_0,y_0^{-1}].                                \tag{2.2}
\]

### Proof

Equation `g_0=0` expresses `y_1` uniquely as `y_0x_1`.  After eliminating
`y_1`, equation `g_1=0` is monic in the new variable `y_2` and expresses it
as a polynomial in `y_0,x_1,x_2`.  Inductively, `g_r=0` is monic in the
previously unused variable `y_(r+1)` and eliminates it without localization.
This gives (2.1) and an inverse by the recursion (1.2).

Successive monic polynomials in distinct variables form a regular sequence.
The right side of (2.1) is a Laurent-polynomial ring over `Z`, hence is a
domain, smooth over `B` with relative coordinates `x_1,...,x_D`, and flat
over `B`.  QED.

The same proof works for `n` coordinate pairs: the quotient is the tensor
product of `n` such polynomial rings, and remains smooth and flat over the
zero-jet base.

## 3. Integral Hasse--Schmidt jets still leave the constant free

There is a separate integral presentation for actual power-series
coefficients.  Write

\[
 x(t)=\sum_{r=0}^{D}x_{[r]}t^r,
 \qquad y(t)=\sum_{r=0}^{D}y_{[r]}t^r.
\]

The coefficient equations of `y'=yx'` are

\[
 h_r=(r+1)y_{[r+1]}
 -\sum_{a=0}^{r}(a+1)x_{[a+1]}y_{[r-a]}=0,
 \qquad0\le r<D.                                               \tag{3.1}
\]

Unlike (1.2), these equations are not monic at primes dividing `r+1`.
Their scheme can have extra vertical singularity and divided-power torsion;
no flatness claim is made for it.

Nevertheless it cannot select the exponential sheet.  Every equation
`h_r` is homogeneous of degree one in all the `y_[j]`, so the integral jet
scheme has the action

\[
 y_{[j]}\longmapsto u y_{[j]}\quad(0\le j\le D),
 \qquad u\in\mathbf G_m.                                      \tag{3.2}
\]

Moreover, setting

\[
 x_{[j]}=y_{[j]}=0\quad(j\ge1)                                \tag{3.3}
\]

satisfies all `h_r` for every freely chosen `x_[0]` and invertible `y_[0]`.
Thus the projection to the zero-jet base has a section and

\[
 (h_0,\ldots,h_{D-1})cap
 \mathbf Z[x_{[0]},y_{[0]},y_{[0]}^{-1}]=0.                    \tag{3.4}
\]

Finite-prime Hasse torsion may therefore contribute vertical multiplicity,
but it remains equivariant under the arbitrary integration constant.  It
cannot produce the zero-order equation `C-1=0`.

## 4. The missing integration constant

Over a complex analytic differential field, (1.2) says

\[
 d(y\exp(-x))=0.
\]

Hence every local solution has the form

\[
 y=C\exp(x),                                                    \tag{4.1}
\]

where `C` is constant.  At a zero jet `(x_0,y_0)`, its value is

\[
 C=y_0\exp(-x_0).                                               \tag{4.2}
\]

The algebraic zero-jet base (2.2) leaves `x_0` and `y_0` independent.  For
every complex pair with `y_0!=0`, there is exactly one analytic constant
`C` making (4.1) pass through that pair.  Therefore the image of every
finite jet scheme in its zero-jet base is all of
`A^1 times G_m`, not the exponential graph.

Passing to all ordinary differential orders in characteristic zero does not
change this conclusion.  The compatible
inverse limit determines the formal solution of the differential equation
for each freely chosen `(x_0,y_0)`, but still carries the arbitrary first
integral (4.2).  Infinite compatibility removes fake finite jets such as
those in Note 503; it does not impose the missing initial condition `C=1`.

Thus the implication

\[
 D^r(Dy-yDx)=0\ \text{for every }r
 \quad\Longrightarrow\quad y=\exp(x)                            \tag{4.3}
\]

is false without one zero-order analytic period condition.

## 5. Flatness rules out a hidden theta extension

Let `T` be any perfect theta/Katz complex defined over the algebraic
zero-jet base `B`, or over an algebraic circuit ring mapping to `B`.  By
Theorem 2.1, adjoining the ordinary differential prolongation is flat base
change:

\[
 T_D=T\otimes_B A_D/J_D.                                       \tag{5.1}
\]

Consequently

\[
 \operatorname {Tor}^{B}_{i}(T,A_D/J_D)=0\qquad(i>0),          \tag{5.2}
\]

and the Fitting ideals of `T` merely extend to the jet ring.  No new higher
differential or nonsplit incidence class is created by the equations
`g_r`.  This is the ring-level explanation of the triangular complete-jet
calculation in Note 474.

The ordinary equations can still pull back an already existing theta degeneracy
divisor, but Notes 495 and 498 identify that contribution as horizontal
intersection.  They cannot put the missing condition `C=1` into the
nonsplit quotient of Note 504.

The integral Hasse equations may have vertical Tor at small primes, so
(5.2) is not asserted for them.  Equations (3.2)--(3.4) show the stronger
relevant limitation: any such Tor remains invariant under the free constant
scaling and contains no class cutting out `C=1`.  It can be another
Bockstein factor, but not the exponential insertion by itself.

## 6. Relation with the cofactor one-forms

On the circuit, the algebraic one-forms

\[
 \omega_i=d\log y_i-dx_i                                      \tag{6.1}
\]

are exactly the first differential equations above.  Note 430 uses their
closedness plus the known value `y_i exp(-x_i)=1` at the selected complex
point: on a Frobenius leaf the ratio is constant, and its value at that point
forces the constant to be one.  This is valid complex local geometry.

For the adelic determinant argument, however, the value

\[
 F_i=y_i\exp(-x_i)-1                                           \tag{6.2}
\]

is precisely the framed comparison-period coordinate which is absent from
the algebraic jet ring.  The differential equations remember that `F_i` is
constant along a leaf, but they do not supply `F_i`, its integral lattice,
or its finite-place valuations.

## 7. Refined incidence target

The period-torsor construction of Note 504 is therefore not replaceable by
a sufficiently high ordinary differential prolongation.  Over `C`, the same
conclusion applies to Hasse--Schmidt arcs because all factorials are units.
At finite primes, divided-power coordinates may carry extra torsion absent
from (1.2); Section 3 proves that this torsion still preserves the free
constant scaling.  It is another arithmetic lattice phenomenon to be proved
and bounded, not an identification of the missing period constant.
A successful integral incidence must
contain a zero-order coordinate `C-1` (or its PD logarithm) in addition to
the flat differential equations, and must satisfy all three conditions:

1. its complex comparison value is `y exp(-x)-1`;
2. it has canonical finite-place lattices compatible with the primitive
   theta/Katz lattice; and
3. its incidence with the theta block is genuinely non-Tor-independent,
   producing the local `p*(C-1)` transmission of Note 504.

Theorem 2.1 proves that condition 3 cannot come from differential
prolongation alone.  The only possible source is the arithmetic integral
structure of the zero-order framed period coordinate.

## 8. Consequence for the proof route

There are now three distinct levels which must not be conflated:

* algebraic differential jets provide the smooth family `y=C exp(x)`;
* the complex selected sheet supplies the analytic equality `C=1`;
* the missing adelic object must realize `C-1` integrally on the same line
  as the theta Bockstein class.

Increasing jet order can help detect a formal branch after an integral
incidence has been constructed, but it can neither select the exponential
sheet nor construct that incidence.  This removes characteristic-zero
ordinary differential prolongation, and hence characteristic-zero Hasse
arcs, as alternative sources of the missing theta--exponential cross-class;
finite-prime divided-power torsion remains a separate question.

## Reproduction

Run

```powershell
python ax-schanuel-route\check-exponential-jet-constant-torsor.py
```

The checker verifies the monic ordinary recursion through order eight and,
separately, the integral Hasse--Schmidt leading coefficients, simultaneous
`G_m` homogeneity, and arbitrary zero-jet section.
