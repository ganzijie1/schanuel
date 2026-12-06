# K2 boundary classes do not select the generic wedge zero

## Status

`EXACT SUPPORT BARRIER / COEFFICIENT-MORPHISM TARGET`.
Note 575 leaves open motivic or syntomic depth-two classes whose de Rham
degree-two realization vanishes.  The canonical examples are Milnor symbols
`{Y_i,Y_j}` on the affine cofactor curve.  Their surviving arithmetic data
are tame symbols at the deleted boundary and alternating regulator classes.

This note proves that an algebraic correspondence from those boundary data
cannot single out the `Qbar`-generic selected point `b_0`: if it contains a
pair `(d,b_0)` with `d` a boundary point, it contains the whole component
`{d} x B`.  The induced coefficient is therefore global rather than a
divisor supported at the wedge collision.  A selected path can recover a
branch period, but then it is precisely the nonarithmetic framing already
missing from the two-center problem.

## 1. The depth-two symbol and its boundary

Retain the notation

\[
 U=\overline B\setminus D,
 \qquad Y_i\in\mathcal O(U)^*.                              \tag{1.1}
\]

Every pair of units defines

\[
                         \xi_{ij}=\{Y_i,Y_j\}\in K_2(U).     \tag{1.2}
\]

At a boundary point `d in D`, its tame symbol is

\[
 \partial_d\xi_{ij}
 =(-1)^{v_d(Y_i)v_d(Y_j)}
   \left.\frac{Y_i^{v_d(Y_j)}}{Y_j^{v_d(Y_i)}}\right|_d
 \in\overline {\mathbb Q}^{,*}.                            \tag{1.3}
\]

Thus the localization boundary of `xi_ij` is a finite packet of algebraic
units indexed by `D`.  Its ordinary de Rham degree-two symbol is

\[
                         d\log Y_i\wedge d\log Y_j=0         \tag{1.4}
\]

because `U` is a curve.  Formulae (1.3)--(1.4) exhibit exactly how a class
can be arithmetically nontrivial while invisible to rational de Rham
`Ext^2`.

## 2. Generic-point support lemma

### Lemma 2.1

Let `d in D(Qbar)` and let `Z` be a closed algebraic subset of
`{d} x B` defined over `Qbar`.  If `(d,b_0) in Z` and `b_0` is
`Qbar`-generic on the irreducible curve `B`, then

\[
                              Z=\{d\}\times B.              \tag{2.1}
\]

### Proof

The Zariski closure over `Qbar` of `(d,b_0)` inside `{d} x B` is
`{d} x B`, because the first coordinate is algebraic and the second is the
generic point of `B`.  Every closed `Qbar`-subset containing the point
contains its closure.  This proves (2.1).

The same statement holds for a finite union of boundary points and for each
irreducible component of an algebraic correspondence `Z subset D x B`.

## 3. Consequence for a boundary-to-circuit correspondence

Suppose a motivic, syntomic, or coherent correspondence transports the tame
symbol packet (1.3) to a horizontal coefficient on `B`.  Its algebraic
support is contained in a correspondence

\[
                              Z\subset D\times B.             \tag{3.1}
\]

If the transported class is nonzero at `b_0`, Lemma 2.1 forces the relevant
component to dominate the whole target curve.  Locally at `b_0`, its
algebraic coefficient is therefore either a unit or identically zero.  It
cannot generate the parameter ideal `(t)` of the selected wedge collision.

Equivalently, coherent modules supported on the boundary restrict to zero
on a neighbourhood of `b_0`.  A correspondence which spreads them to the
generic point spreads them generically; it does not create support at one
transcendental analytic zero.

Multiplying the resulting generic coefficient by the residual `R=t u`
gives `(t)`, and using it repeatedly gives `(t^e)`.  Thus the direct boundary
transfer returns to the fixed-simple/Rees-power dichotomy of Note 569.

## 4. The regulator has the wrong intrinsic coefficients

On a chosen complex branch, the standard one-form representative of the
`K_2` regulator has the alternating shape

\[
 \eta_{ij}=\log Y_i\,d\log Y_j-log Y_j\,d\log Y_i.          \tag{4.1}
\]

For a vector field `delta` on the curve,

\[
 \iota_\delta\eta_{ij}
 =\log Y_i\,\delta\log Y_j-log Y_j\,\delta\log Y_i.         \tag{4.2}
\]

The primitive wedge residual is instead

\[
 R_{ij}=V_i\log Y_j-V_j\log Y_i-(V_iA_j-V_jA_i).             \tag{4.3}
\]

Hence the direct regulator supplies logarithmic-derivative coefficients,
whereas the circuit requires the independent algebraic ruling direction
`V`.  Identifying (4.2) with (4.3) would require an additional algebraic
coefficient morphism relating `delta log Y` to `V`, together with an exact
term producing `V wedge A`.  No such relation follows from the Milnor
symbol or its tame boundary.

This is a typing statement, not a claim that no specially constructed
correspondence can exist.  It identifies the extra datum that such a
construction must provide.

## 5. Why a selected path is not an arithmetic repair

One may integrate (4.1) from an algebraic base point to `b_0`.  Ordered
iterated integrals then retain branch information which the exterior
two-form (1.4) forgets.  But the endpoint is transcendental, and the chosen
path is not a closed algebraic fibre.  Its value has no common number-field
norm and changes under Kummer branch translations.

Replacing `b_0` by an algebraic endpoint restores a motivic path and its
adelic realizations, but loses the exact wedge zero.  The complete path
transport contains the same two-center distance/height cost computed in
Notes 568 and 570.  Thus the path version is the previous arithmetic
centering problem, not a boundary solution to it.

## 6. Refined realization-kernel target

A useful `K_2` or syntomic construction must do more than provide a
nonzero class in the kernel of de Rham degree two.  It must construct a
bivariant coefficient morphism which:

1. converts the alternating boundary or regulator class into the circuit
   coefficient `V wedge (log Y-A)` without a chosen transcendental path;
2. remains integral and compatible with Frobenius at a positive-density set
   of finite places;
3. has horizontal support on the actual residual ideal at `b_0`, rather
   than only on `D` or a finite prime; and
4. yields a strict cross-Fitting length beyond the simple residual length.

Lemma 2.1 proves that an ordinary algebraic correspondence supported only
on `D x B` cannot satisfy clause 3.  The correspondence must involve a new
mixed source whose support already couples boundary arithmetic to the
moving circuit geometry.

## 7. Verdict

`PROVED`: Milnor `K_2` symbols can survive through tame boundary data even
though their de Rham degree-two class vanishes.

`PROVED`: a boundary-supported algebraic correspondence cannot select the
generic wedge zero; it is zero or generically supported near `b_0`.

`PROVED`: the direct regulator has logarithmic-derivative coefficients, not
the ruling coefficients required by the primitive wedge residual.

`OPEN`: a mixed bivariant coefficient morphism coupling a realization-kernel
class to the actual horizontal circuit ideal.

