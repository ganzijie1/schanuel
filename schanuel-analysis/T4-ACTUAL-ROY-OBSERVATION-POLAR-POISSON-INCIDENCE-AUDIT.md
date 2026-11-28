# Actual Roy observation body: polar and Poisson incidence audit

Date: 2026-11-28

## 0. Verdict

The actual coefficient/Roy body is an observation preimage, not an
unstructured convex body.  After choosing a saturated basis of the filtered
lattice `Lambda`, split complex observations into real rows and write

```text
K={x in Lambda_R: ||U x||_infinity<=1},              (0.1)
U=stack(e_i/H_i, a_r/epsilon_r).                     (0.2)
```

Here `e_i` are coefficient rows, `a_r` are the literal evaluation/jet rows,
`H_i` are coefficient radii, and `epsilon_r` are Roy-small analytic radii.
This structure yields two exact, same-object tools.

First, every dual width is the transpose-observation linear program

```text
omega_U(y)=min{||c||_1: U^T c=y}=h_K(y).             (0.3)
```

Thus, for shrink factor `C` and target `g mod q`,

```text
omega_U(y)/C < dist(<y,g>,q Z)                       (0.4)
```

for one `y in Lambda*` is an explicit certificate that
`(K/C) intersect (g+qLambda)` is empty.  If `y` is primitive modulo two and
`omega_U(y)<C`, all short points have `y(x)=0`; this certifies deficient
mod-2 span.  In particular, an integral analytic row with radius
`epsilon_r<1` can be a very cheap confinement certificate.  The thin
observation is not automatically an escape direction.

Second, an invertible `d`-row submatrix `B` of `U` gives a literal inner
parallelotope.  Put

```text
L_B=max_i ||u_i B^(-1)||_1,
r_B=1/(C L_B),
P_B={x: ||B x||_infinity<=r_B}.                      (0.5)
```

Then `P_B subset K/C`.  A compactly supported convolution kernel on `P_B`
gives an exact target-specific Poisson series on the **actual** dual lattice
`B^(-T)Lambda*`.  Positivity of that series proves incidence.  Absolute
Fourier-tail domination proves all-class coverage.  These are genuine
theorems, not volume heuristics.

The present Roy corpus does not supply either needed numerical input:

```text
an actual B with controlled omitted-row factor L_B and dual lattice;
or a positive target Poisson sum / subunit absolute dual tail.          (0.6)
```

The stable-sampling report defines the literal matrix but its required
growing-space least singular value is open.  Its known generic confluent
inverse loss has exponent `9/5`, larger than the analytic exponent `27/20`.
The polar report also shows that analytic vertices carry the full critical
factor `epsilon_r^(-1)=exp(N^(27/20+o(1)))`.  Bombieri--Vaaler does not
repair this: the translated-node matrix is not an integer matrix, and on an
integral subblock a short transpose combination either gives a confinement
certificate of type (0.4) or still needs the target Poisson sign.

Consequently the actual observation structure sharpens the open gate but
does not yet prove `K/(8s)` incidence, the selected mod-16 target, or
Schanuel's conjecture.

```text
ACTUAL_ROY_BODY_AS_OBSERVATION_PREIMAGE:              FORMULATED
TRANSPOSE_L1_EQUALS_POLAR_SUPPORT:                    PROVED
ACTUAL_MATRIX_DUAL_NONINCIDENCE_CERTIFICATE:          PROVED
CHEAP_INTEGRAL_ANALYTIC_ROW_CAN_CERTIFY_CONFINEMENT:  PROVED
INNER_PARALLELOTOPE_FROM_ACTUAL_ROW_BASIS:            PROVED
TARGET_POISSON_INCIDENCE_CRITERION:                   PROVED
ABSOLUTE_DUAL_TAIL_ALL_CLASS_CRITERION:               PROVED
BOMBIERI_VAALER_FORCES_TARGET_INCIDENCE:              FALSE
CURRENT_ACTUAL_B_INVERSE_OMITTED_ROW_BOUND:           OPEN
CURRENT_ACTUAL_TARGET_POISSON_POSITIVITY:             OPEN
CURRENT_K_OVER_8S_MOD16_INCIDENCE:                    OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Literal observation matrix

In the based coefficient model, the Roy constraints have the form

```text
|x_i|<=H_i,
|a_r x|<=epsilon_r.                                  (1.1)
```

With normalized rows

```text
u_i=e_i/H_i,                 u_(d+r)=a_r/epsilon_r,   (1.2)
```

they become (0.1).  On the depth-one core the unnormalized analytic entries
are the literal rows

```text
a_(m,k),(a,b)
 =exp(b m y_*) sum_(c=0)^min(k,a)
   binom(k,c)(a)_c(m y_*)^(a-c)b^(k-c).               (1.3)
```

The filtered production lattice requires composing (1.3) with its declared
integral basis matrix.  All polar, determinant, and Poisson quantities below
must use that composed matrix.  Replacing it by independent random rows or
an auxiliary Euclidean Gram changes the object.

At the active scale the dimensions recorded in the stable-sampling audit are

```text
d=N^(9/5+o(1)),
number of ray/jet rows=N^(97/50+o(1)),                (1.4)
```

so there are enough rows to choose a square submatrix.  Row count alone says
nothing about `B^(-1)`, `L_B`, or the arithmetic position of its dual lattice.

## 2. Exact polar linear program

Assume `U` has column rank `d`, so (0.1) is bounded.  The support function is

```text
h_K(y)=max{<y,x>: -1<=Ux<=1}.                         (2.1)
```

Linear-programming duality gives

```text
h_K(y)=min{sum_j |c_j|: U^T c=y}.                    (2.2)
```

This is also the gauge of `y` in

```text
K^polar=absconv{u_1,...,u_m}.                         (2.3)
```

It is basis invariant: under an integral source change `x=V xi`, the matrix
becomes `UV`, the dual coordinate becomes `V^T y`, and the feasible
transpose equation is unchanged.

If `x=g+qz` belongs to `K/C`, then for every `y in Lambda*`,

```text
dist(<y,g>,qZ)<=|<y,x>|<=h_K(y)/C=omega_U(y)/C.       (2.4)
```

The strict reverse inequality is therefore the promised explicit
nonincidence certificate.  It acts directly on the transpose of the actual
observation matrix and can be checked by a linear program with rational or
certified-real coefficients.

For mod-2 span, take primitive `y` whose reduction is nonzero.  If
`omega_U(y)<C`, then every integral `x in K/C` has integer `y(x)` of
absolute value below one, hence `y(x)=0`.  All reductions lie in one proper
parity hyperplane.

This explains a dangerous feature of the actual normalization.  If an
analytic row `a_r` belongs to the dual lattice, then

```text
U^T(e_(d+r) epsilon_r)=a_r,
omega_U(a_r)<=epsilon_r.                              (2.5)
```

When `epsilon_r<1`, (2.5) is a strong confinement certificate.  A theorem
using thinness alone has the implication in the wrong direction.

## 3. Inner parallelotope from actual observations

Choose `d` linearly independent normalized rows and let `B` be the square
matrix with those rows.  For every row `u_i`,

```text
|u_i x|=|(u_i B^(-1))(Bx)|
 <=||u_i B^(-1)||_1 ||Bx||_infinity.                 (3.1)
```

Since the selected rows have norm one in these coordinates, `L_B>=1`.
Equations (0.5) and (3.1) prove

```text
P_B subset K/C.                                      (3.2)
```

This is the correct place for a stable-sampling, restricted-invertibility,
or row-selection theorem.  A lower singular bound for `B` alone is not
enough: the omitted rows enter through `L_B`.  Conversely, a direct bound on
`L_B` is exactly the operator norm of the full normalized observation map
relative to the selected observation coordinates.

For the proposed `K/(8s)` packet, set `C=8s`.  One must prove the bound for
the same filtered basis and the same analytic radii; using an unnormalized
matrix can hide factors `epsilon_r^(-1)`.

## 4. Exact target Poisson theorem

Fix an integer `n>d/2`.  Let

```text
Q_B={x: ||Bx||_infinity<=r_B/(2n)},
phi_B=(1_QB * 1_(-QB)) convolution ... convolution
      (1_QB * 1_(-QB))       [n factors].            (4.1)
```

Then `phi_B>=0`, its support is `P_B`, and it is strictly positive in the
interior of `P_B`.  For the Fourier convention
`hat f(xi)=integral f(x)exp(-2 pi i<xi,x>)dx`,

```text
hat phi_B(xi)/hat phi_B(0)
 =product_(j=1)^d sinc(
    pi r_B (B^(-T)xi)_j/n)^(2n),                     (4.2)
sinc(t)=sin(t)/t.
```

For `g in Lambda` and modulus `q`, Poisson summation on `qLambda` gives

```text
S_g=sum_(z in Lambda) phi_B(g+qz)
   =hat phi_B(0)/(q^d covol(Lambda)) * Theta_g,       (4.3)

Theta_g=sum_(y in Lambda*)
 exp(2 pi i <y,g>/q)
 product_j sinc(
   pi r_B (B^(-T)y)_j/(nq))^(2n).                    (4.4)
```

The choice `n>d/2` makes the series absolutely convergent after a standard
lattice-counting bound.  Since `phi_B` is nonnegative and supported in
`P_B subset K/C`,

```text
Theta_g>0  ==>  (K/C) intersect (g+qLambda) nonempty. (4.5)
```

This is target-specific and retains the phases.  A stronger phase-free
criterion is

```text
sum_(0!=y in Lambda*) product_j |sinc(
 pi r_B(B^(-T)y)_j/(nq))|^(2n) < 1.                  (4.6)
```

Then `Theta_g>0` for every `g`, so all modulo-`q` classes are covered.
Equations (4.4)--(4.6) are the requested Poisson theorem on the actual
transpose observation geometry.

Boundary equality can be handled by a harmless limiting enlargement or by
using the closed support statement.  For production use, a strict positive
margin in (4.4) is preferable.

## 5. A finite certificate rather than an infinite assertion

Let

```text
Gamma_B=(r_B/(nq)) B^(-T)Lambda*.                    (5.1)
```

To certify (4.6), enumerate dual points up to radius `R` and bound the tail.
If a proved lower frame bound gives

```text
||B^(-T)y||_infinity>=alpha ||y||_2                  (5.2)
```

and the dual lattice count satisfies

```text
#{y in Lambda*: ||y||_2<=T}<=D(T),                   (5.3)
```

then `|sinc t|<=min(1,1/|t|)` turns the tail into an
explicit Stieltjes sum against `D(T)`.  This produces a finite checker record:

```text
ActualObservationPoissonCertificate:
  filtered lattice basis and dual basis;
  normalized full matrix U;
  selected row labels and invertible B;
  certified L_B and r_B;
  modulus q, target g, convolution order n>d/2;
  exact/interval partial Theta_g sum;
  rigorous absolute tail bound;
  positive remaining margin.                         (5.4)
```

For mere mod-2 rank, it is enough to produce `d` targets whose hit residues
are independent.  For the selected mod-16 edge mark, (5.4) should use its
actual filtered good class or sum `Theta_g` over the good set.  No `16^d`
pointwise height multiplier appears.

## 6. Why current named tools stop

**Stable sampling.**  The actual matrix (1.3) is defined, but the growing
space estimate for its least singular value is open.  The proved
fixed-additive-degree slice does not cover `A=N^(6/5)`.  The known generic
confluent loss has exponent `9/5>27/20`, and no bound on `L_B` follows.

**Bombieri--Vaaler.**  The translated analytic rows contain exponential
values, so the full `U` is not the integral matrix required by the theorem.
Applying it to origin/integral rows can produce a short kernel vector or a
small minor.  It does not prove (4.4).  A small integral transpose
combination may instead yield (2.4), a certificate that the target is
missed.

**Flatness/Banaszczyk.**  These can bound an ordinary dual direction or a
covering radius once its required dual minimum is known.  Formula (2.2)
shows the actual dual minimum is itself a transpose-observation optimization.
The analytic vertices contain `epsilon_r^(-1)` in coefficient height, so the
critical `N^(27/20)` cost is moved rather than removed.

**Raw volume.**  It controls neither `L_B` nor the signed series (4.4).
The polynomial shrink debit remains subcritical, but the determinant of a
good `B` and the dual-tail distribution are the missing same-object facts.

## 7. Exact stopping point

The strongest currently justified alternative is:

```text
either find y in Lambda* satisfying (0.4), proving the selected class is
absent from K/C;

or construct record (5.4), proving it is present.                     (7.1)
```

Both alternatives are decidable for a finite explicit observation matrix
with certified entries.  The asymptotic production matrices have not yet
been supplied with uniform certificates of either kind.  Therefore this
audit creates an exact matrix-level research target; it does not close the
Schanuel proof.

## 8. Reproduction

Run

```powershell
python computations/check_t4_actual_roy_observation_polar_poisson_incidence.py
```

The checker verifies the transpose-width identity on exact square models,
an actual-row confinement certificate, inner-parallelotope containment, an
exact zero-tail Poisson coverage example, the active exponent comparisons,
and all report status markers.
