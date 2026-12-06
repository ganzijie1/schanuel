# An arithmetic normal-function value would kill the generic zero

## Status

`CONDITIONAL GEOMETRIC EXIT / VALUE-VERSUS-INFINITESIMAL WARNING`.
The arithmetic endpoint gate of Note 577 has a qualitatively stronger
possible solution than two-center approximation.  If the primitive wedge
equation can be realized as the zero of an algebraically motivated normal
function defined over the field of the cofactor curve, then vanishing at the
`Qbar`-generic point forces the normal function to vanish identically.  This
contradicts the exact simple zero of Note 564.

The existing mixed-`K_2` identity does not yet meet this criterion.  It
identifies `R nu` with a branch-framed regulator **one-form**, so `R(b_0)=0`
is the vanishing of an infinitesimal coefficient, not the zero of the normal
function value.  Moreover a general higher `K_2` regulator need not arise
from a family of fiberwise algebraically trivial ordinary cycles, which is
the arithmetic descent setting of the available theorem.

## 1. Imported zero-locus results and their exact scope

Let `S` be a smooth complex algebraic variety and let

\[
                              \mathcal N:S\longrightarrow J(\mathcal H)
                                                                    \tag{1.1}
\]

be an admissible normal function.  Brosnan--Pearlstein and Schnell prove
that its zero locus is an algebraic subvariety of `S` over `C`.

Complex algebraicity alone is insufficient here.  On a curve, a single
transcendental point is a closed algebraic subset after the coefficient
field is enlarged to `C`.  It need not be defined over the number field of
the circuit.

Achter--Casalaina-Martin--Vial prove the required arithmetic strengthening
in the following setting.  Let `f:X->S` be a smooth projective family and
let an algebraic cycle `Z` on `X`, all defined over a field `F subset C`, be
fiberwise algebraically trivial.  The associated Abel--Jacobi normal
function

\[
                              \mathcal N_Z:S\longrightarrow
                              J^{2n+1}(X/S)                  \tag{1.2}
\]

is an algebraic map defined over `F`; in particular its zero locus is
defined over `F`.  Their generic-fiber argument also gives the form needed
below: if `N_Z` vanishes at one `F`-very general point, it vanishes at every
`F`-very general point and hence identically on the irreducible base.

This arithmetic conclusion is not imported for arbitrary admissible normal
functions or arbitrary higher Chow/`K_2` regulators.

## 2. Generic-zero contradiction theorem

Let `F` be a number field over which the normalized cofactor curve `B`, the
ruled data, and a proposed algebraically motivated normal function are
defined.  The selected point `b_0` is `Qbar`-generic on `B`, hence
`F`-very general.

### Theorem 2.1

Assume there is an algebraically `F`-motivated normal function `N` on a
nonempty open subset of `B` and a neighbourhood of `b_0` such that

\[
                              \mathcal N(b)=0
                              \quad\Longleftrightarrow\quad R(b)=0, \tag{2.1}
\]

and the zero is scheme-theoretically simple in at least one local
coordinate.  Then the ternary non-big counterexample branch is impossible.

### Proof

By `R(b_0)=0`, equation (2.1) gives `N(b_0)=0`.  Since `b_0` is
`F`-very general and `N` is algebraically `F`-motivated, the arithmetic
normal-function theorem forces `N` to vanish identically.  Equation (2.1)
then forces `R` to vanish identically near `b_0`.  This contradicts

\[
                              R'(b_0)\ne0                          \tag{2.2}
\]

from Note 564.  Equivalently, an algebraic section over `F` cannot have an
isolated zero at the generic point of the `F`-curve. `QED`

The equivalence in (2.1) can be weakened: it is enough that `N(b_0)=0` and
that identically vanishing `N` would force the selected wedge coordinate to
vanish identically.

## 3. Why the conditional K2 bridge is not yet a normal-function value

Under logarithmic integrability, Note 577 constructs

\[
                              D_{ij}+C_{ij}=-R_{ij}\nu.       \tag{3.1}
\]

The left side is a representative of a mixed-symbol regulator one-form plus
an algebraic correction.  Equation (3.1) implies that the infinitesimal
coefficient of this representative vanishes at `b_0`.  It does not imply
that the regulator extension itself splits there.

For a local normal-function lift `s`, the two conditions have different
types:

\[
 \mathcal N(b_0)=0
 \quad\text{is a value/splitting condition},
 \qquad
 \nabla s(b_0)=0
 \quad\text{is an infinitesimal condition}.                 \tag{3.2}
\]

A nonzero section can have a critical point.  Adding the exact term
`dF_ij/2` changes the chosen lift but does not canonically set its value to
zero.  Choosing the integration constant at `b_0` would force (3.2) by hand,
but uses the transcendental endpoint and loses arithmetic descent.

Thus the Brosnan--Pearlstein algebraicity theorem cannot be applied merely
to (3.1), and the stronger arithmetic theorem cannot be applied until a
fiberwise algebraically trivial cycle family realizing the same value has
been constructed.

## 4. Exact normal-function target NF-W

The mixed-`K_2` branch will close the ternary non-big case if one constructs:

1. a smooth projective family `X->B` over a number field `F`;
2. a cycle `Z` defined over `F` which is algebraically trivial on every
   fiber;
3. a morphism from its Abel--Jacobi target to the circuit coefficient line;
   and
4. an equality of **values**, modulo the integral period lattice,
   
   \[
                 \Phi(\mathcal N_Z(b))=0
                 \quad\Longleftrightarrow\quad
                 V(b)\wedge(\log Y(b)-A(b))=0.              \tag{4.1}
   \]

Theorem 2.1 then gives an immediate contradiction, with no height estimate,
theta density, or two-center norm.

A higher motivic normal function could also suffice if an arithmetic
field-of-definition theorem as strong as the one used in Section 2 is
proved for its zero locus.  Existing complex algebraicity alone is not
enough.

## 5. Relation to Poincare and the mixed-symbol bridge

The Poincare biextension is naturally algebraic and has a genuine normal-
function interpretation, but Note 573 proves that its direct circuit
pullback is isotropic/gauge-split and its standard return kills the desired
central layer.

The mixed symbols of Note 577 have the correct local coefficient shape,
but presently give a higher regulator with a branch-framed exact correction,
not a fiberwise algebraically trivial ordinary cycle family.  The two
constructions therefore solve complementary halves of NF-W:

```text
Poincare / algebraic-cycle normal function:
    arithmetic value and field descent, wrong circuit coefficient;

mixed K2 symbol under dlog Z = V nu:
    correct circuit coefficient, no descended value at b_0.
```

The remaining construction is a correspondence which transfers the mixed
symbol into an algebraically motivated Poincare/Abel--Jacobi value without
replacing (3.1) by a derivative or a comparison scalar.

## 6. Verdict

`PROVED CONDITIONALLY`: an algebraically `F`-motivated normal-function value
whose zero is the primitive wedge incidence rules out the non-big ternary
branch immediately.

`EXCLUDED`: applying normal-function zero-locus algebraicity directly to the
one-form identity of Note 577; it is an infinitesimal zero, not a value zero.

`OPEN`: construct NF-W, or extend arithmetic field-of-definition results to
the exact higher motivic normal function supplied by the mixed `K_2` symbol.

