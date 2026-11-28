# T4 weight-three toric Kummer `P1 x P2` audit

## 0. Result

There is a canonical geometric realization of the required four-step rank
vector.  The even cohomology ring of `P1 x P2` is

```text
A_Z = Z[x,y]/(x^2,y^3),  deg(x)=deg(y)=1,
```

with graded ranks `(1,2,2,1)` and top class `x y^2`.  Replacing the two
degree-one parameters by Kummer logarithms gives the mixed-Tate tensor model

```text
K(2) tensor Sym^2 K(3),
```

whose unipotent period is `exp(log(2) x+log(3) y)`.  Unlike an abstract
rank completion, this model has two attached degree-two directions `xy,y^2`
and an integral Poincare-duality lattice.

The standard intersection Lefschetz form is not positive on the full label
plane.  For an ample class `L=A x+B y`, its matrix on `<x,y>` is

```text
Q_L = [[0,B],[B,A]],   det(Q_L)=-B^2.
```

The Hodge--Riemann sign correction gives a positive Hodge metric, but it does
not yield a free arithmetic surplus.  In the integral bases `<x,y>` and
`<xy,y^2>`, multiplication by `L` is

```text
M_L = [[B,A],[0,B]].
```

For primitive `(A,B)`, its Smith factors are `(1,B^2)`.  Meanwhile the Hodge
metric is

```text
G_L = diag(B^2/(2A), A).
```

Its determinant-volume gain is `B/sqrt(2)`, whereas the integral Lefschetz
return index is `B^2`; their ratio is `1/(sqrt(2) B)<1`.  When the return is
unimodular (`B=1`), the least metric eigenvalue is at most `1/2`.  Thus the
obvious polarization/return ledger does not pass the strict terminal gate.

This is nevertheless a stronger supplier than the formal apolar model: it
constructs the correct typed object and identifies exactly where its current
normalization is lost.

The adelic refinement does not repair that loss canonically.  For the moment
polytope

```text
Delta(A,B) = [0,A] x { (u,v): u,v >= 0, u+v <= B },
```

translation by the rational torus point `(2^r,3^s)` changes the local roof
function by an affine function.  With the standard absolute values, its three
nonzero valuation vectors are

```text
u_infinity = ( r log(2),  s log(3)),
u_2        = (-r log(2),          0),
u_3        = (         0, -s log(3)).
```

Their sum is zero coordinatewise.  Hence the global roof perturbation is zero
pointwise, not merely after integration.  The resulting height Hessian on the
`(r,s)` label plane is the zero matrix.

There is a different construction: choose nonconstant toric model potentials
at 2 and 3 and use minus the arithmetic Hodge-index pairing.  Independent
potentials at distinct places do give an SPD energy.  But their profile and
integer amplitude are extra choices; scaling the two potentials by `(k2,k3)`
scales the diagonal energies by `(k2^2,k3^2)`.  Thus this construction is a
genuine adelic SPD supplier only after adding noncanonical metric data.  It is
not a canonically normalized Kummer-label pairing and it does not supply the
missing integral return/Theta--Roy attachment.

## 1. Period and attachment

In the cohomology ring,

```text
exp(a x+b y)
 = 1
 + (a x+b y)
 + (a b xy + b^2 y^2/2)
 + a b^2 xy^2/2.
```

The degree-one derivative with respect to `(a,b)` is the basis `(x,y)`, so
the label attachment has rank two.  The degree-two packet contains two
independent directions and the top coefficient couples both labels.

Over `Q`, this is exactly the tensor of a two-step Kummer object with a
three-step symmetric-square logarithmic object.  Over `Z`, the factors
`1/2` require either a symmetrizer denominator or the divided-power basis;
that integral comparison must be charged and cannot improve the displayed
Smith ledger.

## 2. Lefschetz and Hodge--Riemann forms

Cup product with `L=A x+B y` sends

```text
x -> B xy,
y -> A xy+B y^2,
```

which gives `M_L`.  Its determinant is `B^2`; if `gcd(A,B)=1`, the gcd of
all entries is one and its Smith form is `(1,B^2)`.

The raw Lefschetz form is `int alpha beta L`.  Since `x^2=y^3=0` and
`int x y^2=1`, its matrix is `Q_L` and has signature `(1,1)`.

For completeness, put

```text
P = y-(2A/B)x.
```

Then `P L^2=0`, so `P` is primitive.  The Hodge star has opposite signs on
the `L` and primitive lines.  In the integral label basis the resulting
positive metric simplifies to `G_L` above.  Its positivity is genuine, but
its scale is controlled by the same ample class whose integral cup-product
map has index `B^2`.

## 3. Remaining possibility

This calculation rules out only the direct constant toric polarization with
its natural Lefschetz return.  A viable refinement would need a different
arithmetic intersection or height on the same Kummer-toric object whose
finite-place comparison is not the map `M_L`, together with a canonical
scale and a strict least-eigenvalue estimate.  No such refinement is
constructed here.

## 4. Adelic toric-height audit

### 4.1 Exact full-place cancellation for rational translations

For `L=O(A,B)`, the lattice polytope has the exact moments

```text
vol(Delta)   = A B^2/2,
int_Delta x  = A^2 B^2/4,
int_Delta u  = int_Delta v = A B^3/6.
```

The local toric height is `(n+1)!` times the integral of the roof function
when all four metrized bundles agree (`n=3`).  Consequently the affine
translation contributions at infinity, 2 and 3 are respectively

```text
 24 ( r log(2) int x + s log(3) int u),
-24 ( r log(2) int x),
-24 ( s log(3) int u).
```

They add to zero.  This is the product formula for `2` and `3` expressed in
the toric roof dictionary.  It applies to every `(r,s)` and every positive
integral `(A,B)`, so changing the polarization cannot create a hidden second
variation.  Constant metric changes coming from the rational functions `2`
and `3` are pullbacks from `Spec(Q)` and cancel for the same reason.

This statement concerns translation of the full toric variety and pullback of
its metric.  The height of a proper translated subtorus in a projective
ambient space need not vanish.  Its BPS roof is an upper envelope of finitely
many affine functions, however, so its dependence on logarithmic translation
parameters is piecewise linear.  Along a fixed ray it scales like `|t|`, not
`t^2`; it therefore does not define the required globally bilinear SPD form.

### 4.2 What the arithmetic Hodge index actually supplies

Let `X=P1 x P2`, `dim(X)=3`, and let `Lbar` be ample.  For an integrable adelic
line bundle `Mbar` with numerically trivial underlying bundle, the arithmetic
Hodge index theorem gives

```text
Mbar^2 . Lbar^2 <= 0.
```

After quotienting by pullbacks from the base, the negative of this pairing is
positive definite under the theorem's ampleness and boundedness hypotheses.
It follows that two independent nonconstant toric metric perturbations can
indeed span an SPD plane.  For example, take a fixed integral piecewise-linear
tent profile on the `P1` tropical coordinate, use it only at 2 for the first
class and only at 3 for the second.  In a standard unit-slope normalization,
the formal local energy ledger has the shape

```text
E(k2,k3) = 2 B^2 diag(k2^2 log(2), k3^2 log(3)).
```

The factor `B^2` is the degree of `O(B)` squared on the `P2` factor; the
factor 2 is the Dirichlet energy of the unit tent.  This displayed model is an
explicit normalization example, not a canonical invariant of the Kummer
object.  Replacing the tent, moving its breakpoints, or changing `k2,k3`
changes the matrix.  In particular:

1. The finite places are not free: the entries visibly carry `log(2)` and
   `log(3)`.
2. The Kummer translation classes themselves lie in the Hodge-index null
   space (the base/pincipal part), so the theorem does not make them positive.
3. Nonconstant potentials leave that null space, but the Kummer labels do not
   select their profiles or amplitudes.
4. The construction has no integral morphism replacing `M_L`; therefore it
   avoids the Smith index only by changing the typed problem, not by proving
   that the original return cost disappeared.

Thus there is a genuine existence result for chosen adelic metric energy, but
no canonical, all-place-normalized arithmetic polarization attached solely to
`K(2) tensor Sym^2 K(3)` and the labels `log(2),log(3)`.

### 4.3 Deligne pairing and constant geometric heights do not add an escape

The Deligne pairing packages the same arithmetic intersection number as a
metrized line over the arithmetic base.  Replacing a rational trivialization
by `2` or `3` changes its local log norm by the corresponding local logarithms;
their adelic sum is zero.  Hence passing from intersection notation to Deligne
pairing notation preserves both the principal/base null space and the
nonconstant-metric energy.  It does not turn a principal Kummer translation
into a positive class.

Likewise, Fubini--Study or other noncanonical smooth metrics can give a
positive height to the underlying polarized toric geometry.  That number is a
constant geometry owner: the full toric variety is preserved by its torus
action, and changing the parameterization by `(2^r,3^s,1)` does not give two
new height directions.  A useful Schanuel supplier would instead need a
functorial rule producing two nonconstant adelic metric classes from the two
Kummer extensions, with no arbitrary profile or amplitude.  None of the cited
toric height, Deligne pairing, or arithmetic Hodge-index theorems supplies such
a rule.

## 5. Machine-readable status

```text
TORIC_COHOMOLOGY_HILBERT_VECTOR: (1,2,2,1)
KUMMER_LABEL_ATTACHMENT_RANK: 2
DEGREE_TWO_ATTACHED_RANK: 2
RAW_LEFSCHETZ_FORM_SIGNATURE: (1,1)
PRIMITIVE_AMPLE_LEFSCHETZ_SMITH: (1,B^2)
HODGE_METRIC: diag(B^2/(2A),A)
HODGE_METRIC_POSITIVE_DEFINITE: TRUE
HODGE_VOLUME_TO_RETURN_RATIO: 1/(sqrt(2)*B)
HODGE_VOLUME_TO_RETURN_RATIO_LT_ONE: TRUE
UNIMODULAR_RETURN_MIN_EIGENVALUE_LE_HALF: TRUE
TORIC_KUMMER_STRICT_TERMINAL: FALSE_IN_NATURAL_LEFSCHETZ_LEDGER
ADELIC_RATIONAL_TRANSLATION_GLOBAL_ROOF: ZERO_BY_PRODUCT_FORMULA
ADELIC_RATIONAL_TRANSLATION_LABEL_HESSIAN: ZERO
CHOSEN_NONCONSTANT_TORIC_METRICS_CAN_GIVE_SPD: TRUE
CHOSEN_METRIC_SPD_CANONICAL_FROM_KUMMER_LABELS: FALSE
FINITE_PLACE_COSTS_EXPLICIT: (log(2),log(3))
DELIGNE_PAIRING_REMOVES_PRINCIPAL_NULL_SPACE: FALSE
POSITIVE_FUBINI_STUDY_HEIGHT_LABEL_DEPENDENT: FALSE_FOR_FULL_TORIC_X
ARITHMETIC_HODGE_INDEX_BYPASSES_SMITH_IN_SAME_TYPED_LEDGER: FALSE
CANONICAL_TORIC_ADELIC_STRICT_TERMINAL: FALSE
SCHANUEL_PROVED: FALSE
```

## 6. Sources

- T. Maeno and J. Watanabe, *Lefschetz Elements of Artinian Gorenstein
  Algebras and Hessians of Homogeneous Polynomials*, arXiv:0903.3581, for
  the algebraic Lefschetz/Hessian framework.
- M. Marcolli, *Feynman Motives*, for Kummer logarithmic motives and their
  rational symmetric powers:
  https://www.claymath.org/library/proceedings/cmip011c.pdf
- J. I. Burgos Gil, P. Philippon and M. Sombra, *Arithmetic geometry of toric
  varieties. Metrics, measures and heights*, especially Theorems 28.3 and
  29.4 and Corollary 29.5, for local/global roof integrals and translated
  toric varieties: https://arxiv.org/abs/1105.5584
- X. Yuan and S.-W. Zhang, *The arithmetic Hodge index theorem for adelic line
  bundles I: number fields*, Theorem 1.3 and its signature interpretation, for
  negative definiteness modulo base pullbacks:
  https://arxiv.org/abs/1304.3538
- The integral cohomology, Poincare pairing and Hard Lefschetz theorem for
  `P1 x P2` are used in their standard form.

## 7. Reproduction

Run

```text
python computations/check_t4_weight3_toric_kummer_p1xp2.py
```

The checker verifies the truncated exponential, cup-product matrices, Smith
factors, primitive decomposition, Hodge metric, normalization inequality,
exact polytope moments, place-by-place product-formula cancellation, zero
translation Hessian, and the scale dependence of a chosen adelic SPD model.
