# Theta lifting and interpolation pass only through an irregular coefficient bridge

## Status

`SYNTHESIS / THREE-GATE REDUCTION / OPEN IRREGULAR TARGET`.  Notes 548--550
audit, respectively, the coefficient bridge, the fixed-place slope, and the
available cofactor geometry in the combined theta-lifting/interpolation
proposal.  Their conclusions do not prove that every possible combination is
impossible.  They do show that the proposal can work only after three
independent gates have been passed.

The safe geometric carrier is a curve on which the circuit cofactor map moves.
Neither rotundity nor finite circuit projections license a full
`(n-1)`-variable theta determinant.  On that curve, the only presently visible
coefficient object which remembers the mixed form

\[
 \omega_i=d\log y_i-dx_i
\]

is an irregular exponential connection.  Ordinary cohomology of the
underlying variety forgets the exact additive term, while standard rank-one
crystalline or unit-root operations account for all apparent Frobenius growth
in the comparison factor.  A higher-rank cohomological pushforward of the
irregular object is not ruled out, but the required theta correspondence and
determinant identity are open.

## 1. The three gates

Let `M_I` be the nonzero maximal logarithmic minor fixed in Note 547, and let
`C subset W` be a smooth algebraic curve on which the cofactor map is
nonconstant.  A combined construction must pass all three gates below.

### Gate T: typed coefficient transport

The circuit cofactor line and the theta lattice must be objects over a common
base.  This requires one of:

1. a morphism from `C` to a modular or Igusa base and a primitive coefficient
   pairing;
2. a correspondence with an integral kernel and trace pairing; or
3. a common realization category together with an explicit invariant
   morphism.

A product base and an external tensor product do not pass Gate T.  Nor does
the assertion that both objects belong to some Tannakian category: the needed
invariant tensor still has to be exhibited.  This is the naturality no-go of
Note 548.

### Gate M: the same-minor identity

After integral row and column operations, the arithmetic determinant must
have an exact Schur complement

\[
 \Delta_{N,I}=u_{N,I}M_I.                              \tag{1.1}
\]

The minor on the right is fixed as `N` varies.  A different Cartier minor, a
changing Fitting ideal, a spectral root, or a determinant which merely has the
same numerical length does not pass Gate M.  In particular, interpolation can
organize a comparison already present in the matrix, but it cannot create the
coefficient morphism required by Gate T.

### Gate S: a strict arithmetic surplus

There are exactly two exits currently justified.

* At one fixed place, `v(u_(N,I))` is bounded while
  `v(Delta_(N,I))->\infty`.
* Globally, the distinguished-place theta lower bound exceeds the complete
  denominator, conjugate, and archimedean height bound on one polarized
  function-field arithmetic model.

In the first case valuation separatedness forces `M_I=0`.  In the second case
the polarized product formula first forces `Delta_(N,I)=0`, and (1.1) then
forces `M_I=0`.  Mere divisibility by `p^N` does not pass Gate S when the same
factor occurs in `u_(N,I)`.

There is also a mandatory factorization before Gate S can be tested.  Notes
315--316 show that on a curve the complete intrinsic evaluation determinant
has the form

\[
 \Delta_{\rm int}=\Delta_{\rm conf}\Delta_{\rm normal},        \tag{1.2}
\]

where the confluent Vandermonde factor `Delta_conf` is exactly critical at
Dirichlet exponent two: its collision gain and denominator cost are the same
quadratic energy.  Therefore a theta gain counted on the whole determinant
may merely recount this universal factor.  The strict surplus must survive on
`Delta_normal` after `Delta_conf` is removed, and the Schur complement of that
normal block must be the fixed `M_I` in (1.1).

## 2. What the three audits exclude

The exclusions are complementary rather than interchangeable.

| Proposed input | Failed gate | Exact reason |
|---|---:|---|
| external Katz lattice on a modular base | T | no map or correspondence to the circuit cofactor line |
| unframed theta receiver | T | `GL(J_theta)`-naturality forces the receiver to vanish |
| Cartier on `dlog y_i-dx_i` | M | it returns `dlog y_i` and generally changes the minor |
| unnormalized Frobenius pullback | S | its `p^(Nd)` is precisely the Tate comparison factor |
| Artin--Hasse or Dwork rank-one splitting | M/S | it is a unit frame change, or a gauge which changes the measured row |
| full-dimensional cofactor interpolation | geometric input | rotundity proves only a moving cofactor curve, not a big cofactor line |

Thus theta lifting and interpolation do not repair each other's missing
premises.  The determinant can exploit a strict theta estimate only after the
theta class has been transported to the actual circuit coefficient line; the
theta estimate is useful only if that transport has bounded integral cost.

## 3. Why the remaining carrier is irregular

On `G_a times G_m`, the algebraic form

\[
 \omega=d\log y-dx                                             \tag{3.1}
\]

is the logarithmic derivative of the analytic function `y exp(-x)`.  The
`dlog y` part is Kummer, while the `dx` part is exact in ordinary algebraic de
Rham cohomology.  Consequently an ordinary cohomology class retains only the
toric part.  The mixed coefficient is retained instead by the rank-one
connection whose horizontal analytic frame is `y exp(-x)`; after the algebraic
gauge by `y`, this is the exponential connection, irregular at infinity.

This observation does **not** evade Note 549.  The rank-one Dwork realization
of this connection has no normalized level growth in the same derivative at a
finite base point.  The only unexcluded possibility is therefore a genuinely
nonsplit higher-rank object obtained, for example, by relative cohomology,
pushforward, or Fourier--Laplace type transport of the irregular connection.
Such an object would have to acquire a positive-slope quotient while retaining
a primitive bounded comparison to the cofactor line.

Nor does higher rank by itself evade Notes 492 and 522.  Rational
overconvergent pushforward has no canonical integral lattice, and the selected
complex equality `y=exp(x)` is not a finite-place specialization supplied by
the Dwork object.  Note 488 further shows that the obvious Poincare/logarithm
length-three coupling is gauge-split.  Thus the phrase "higher-rank
pushforward" names only a possible source of slope; the integral lattice,
selected frame, and non-gauge coefficient morphism remain new theorems in
Target ICI.

This is a sharply narrower target than an unspecified appeal to exponential
motives or syntomic cohomology.  Rational realization alone is insufficient:
Gate T and Gate M are integral statements, and Gate S measures the valuation
cost of the chosen lattice.

## 4. The minimum surviving proposition

The combined method is reduced to the following open statement.

### Target ICI (irregular coefficient incidence)

For the moving cofactor curve `C`, construct an arithmetic model and an
integral overconvergent or comparable realization `P` with:

1. a coefficient morphism from the irregular circuit connection generated by
   the forms (3.1) to `P`;
2. a theta or Frobenius filtration on `P` with a genuinely nonsplit
   positive-slope quotient;
3. a primitive contraction back to the declared cofactor line;
4. an integral interpolation matrix whose Schur complement is exactly
   `u_(N,I)M_I` after removal of the critical confluent Vandermonde factor; and
5. either bounded `v(u_(N,I))` with unbounded fixed-place valuation, or a
   strict global product-formula surplus.

Items 1 and 3 pass Gate T, item 4 passes Gate M, and item 5 passes Gate S.
Item 2 prevents the growth from being only a Tate factor or a unit gauge.
Proving Target ICI would complete the arithmetic contradiction of Note 547.
No construction in the present notes proves any instance of Target ICI.

## 5. Consequence for computation

The certified `Q=7,p=59` theta packet remains a useful test object only after
an instance of Target ICI supplies its coefficient maps.  Computing further
isogeny or theta jets before that point can verify the external packet but
cannot test (1.1).

Conversely, a candidate bridge can be rejected cheaply.  It is enough to ask:

1. What is the common base or correspondence?
2. Which displayed matrix has Schur complement equal to the fixed `M_I`?
3. After normalization, where is the positive slope not absorbed by the
   comparison factor?
4. Does the construction use only the proved moving curve, or does it assume
   the open bigness of the full cofactor map?

Failure to answer any one question means that multilevel theta lifting and
the interpolation determinant have not yet been coupled to the Schanuel
circuit.

## 6. Verdict

`PROVED`: the existing theta and interpolation ingredients do not presently
combine to kill `M_I`; each of the external Katz, standard rank-one
fixed-place, and full-dimensional Gauss-map versions misses a different
necessary gate.

`NOT RULED OUT`: a one-variable interpolation determinant on a moving
cofactor curve, fed by a nonsplit positive-slope higher-rank pushforward of the
irregular exponential coefficient object.

`NEXT THEOREM`: Target ICI.  Until its coefficient morphisms and exact Schur
complement are written down, further theta divisibility is external arithmetic
evidence rather than progress on the circuit minor.
