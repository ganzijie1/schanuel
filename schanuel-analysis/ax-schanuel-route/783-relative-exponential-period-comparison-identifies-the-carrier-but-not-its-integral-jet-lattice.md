# Relative exponential-period comparison identifies the carrier but not its integral jet lattice

## Status

- **THEOREM (classical):** the diagonal Padé remainder is a relative exponential period on the interval with endpoints `0,1`.
- **CONDITIONAL IMPORT:** Proposition 3.20 of the December 2026 Long--Le Blanc preprint supplies a horizontal de Rham/rapid-decay comparison for relative exponential motives.
- **BARRIER:** its comparison is over `Qbar` after tensoring with `C`; its functional-period theorem explicitly does not treat new numerical relations after specialization.
- **TARGET:** an integral formal-jet refinement on the Ax--Schanuel circuit, with bounded torsion uniformly in the Padé/Hasse level.

## 1. The Padé remainder is already a relative period

For the polynomials of Notes 781--782, put

\[
 E_n(z)=P_n(z)-e^zP_n(-z).
\]

Then

\[
 E_n(z)={(-1)^{n+1}z^{2n+1}\over n!}
 \int_{[0,1]}t^n(1-t)^n e^{tz}\,dt.             \tag{1}
\]

Take the family with fibre coordinate `t`, base coordinate `z`, potential
`-tz`, and boundary `{0,1}`.  The integrand in (1) is the period pairing
between

- the relative Betti chain `[0,1]`, and
- the twisted de Rham class `t^n(1-t)^n dt/n!`.

Thus the analytic column in Note 782 is not merely analogous to a normal
function: it is an elementary relative exponential-period column.

The two boundary values are `1` and `e^z`.  Integration by parts expresses
every polynomially weighted integral as a `Q(z)`-linear combination of
these two values.  Equivalently, the full Padé tower obeys the rank-two
difference recurrence

\[
 E_n=2(2n-1)E_{n-1}+z^2E_{n-2}.                 \tag{2}
\]

Consequently consecutive levels give a primitive frame, but levels do not
create unbounded independent cohomological rank.  Any gain from many levels
must come from a jet/Rees thickening or from tensoring several exponential
directions, not from pretending that the scalar Padé periods are independent.

## 2. What the new relative comparison theorem supplies

The Long--Le Blanc preprint constructs a relative category of exponential
Nori motives over a smooth algebraic base.  Its Proposition 3.20 gives, at a
lisse algebraic base point, a natural tensor comparison

\[
 \omega_B(N)\otimes\mathbb C
 \simeq
 \omega_{dR}(N)\otimes\mathbb C,                \tag{3}
\]

and extends it uniquely as a horizontal comparison on a simply connected
lisse analytic open.  On elementary exponential data it identifies (3)
with the usual rapid-decay integral comparison.  Applied to (1), this is the
correct categorical home for the Padé remainder and its boundary column.

This improves the formulation of the target in Note 782: the desired
comparison need not be invented objectwise.  At the rational/complex level
it should be the pullback of (3) for the relative interval exponential
motive along the additive displacement function on the circuit fibre.

## 3. Why the preprint does not close the arithmetic step

Three boundaries are explicit in the source.

1. The algebraic realization is `Qbar`-linear and the comparison (3) is
   stated only after tensoring with `C`.  It does not provide a `Z`-lattice,
   a Fitting ideal, or a uniform bound for torsion in the order-`T` jet
   thickening.
2. Its relative Nori--Ayoub theorem is functional: it controls identities on
   a dense open of the parameter space.  The paper explicitly separates
   numerical relations created by specialization and does not address them.
3. The article is a very recent, primarily AI-generated preprint and is not
   independently refereed or formally verified.  Its comparison statements
   can guide the construction, but the Schanuel route cannot use them as an
   unaudited black box.

The first two limitations match our existing obstruction exactly.  The
selected graph point gives a numerical/formal-arc specialization, and the
height argument needs the primitive integral quotient, not just a
`Qbar`-linear isomorphism.

## 4. Exact remaining integral statement

Let `R` be the local arithmetic ring of a positive-dimensional circuit
fibre, `I` the ideal of its selected formal exponential arc, and `M` the
pullback of the relative interval exponential motive with potential equal
to the additive displacement `delta x`.  The required refinement is:

> **Integral Padé--jet comparison target.**  Construct Betti and de Rham
> `R/I^T` lattices in `M` and a comparison of their Rees modules such that
> (i) the consecutive Padé Pluecker coordinate maps to
> `2(+-delta x)^(2n-1)`, (ii) the selected comparison column maps to (1),
> and (iii) the kernel and cokernel are killed by one fixed ideal independent
> of `n,T`.

Condition (iii) is the decisive strengthening.  If its annihilator grew
like `product S_i!`, the construction would merely reproduce the radial
terminal charge of Notes 271 and 319.  If it were fixed (with only the prime
`2` from Note 782), the complete determinant-one Hasse carrier of Note 779
could transport the multilevel tower without a new Vandermonde charge.

## 5. Geometric applicability test

The potential must be the **additive exponent displacement** `delta x`, not
an arbitrary cofactor ratio.  Therefore a moving cofactor coordinate helps
only after proving that, on the relevant circuit fibre, its differential has
a nonzero component in an additive `x` direction.  If every moving cofactor
is vertical with respect to all `dx_i`, the relative interval motive pulls
back constantly and its extension class is zero.

This gives a new concrete dichotomy to test on the geometry:

- nonzero additive displacement: pull back the interval exponential motive
  and seek the integral jet comparison above;
- zero additive displacement: the Padé tower is geometrically constant and
  cannot supply the missing link, so the relative-rank branch of Note 771
  must be used instead.

