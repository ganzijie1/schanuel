# T4 six-term Hodge--Deligne integrated-Gram audit

## 0. Verdict

On the smooth modular locus, let

```text
F: P1_t x S_(A,b) -> X_1(3),
z=t^7/(1-At-bt^2)^3,
D=<F^*lambda,pr_t^*O(1)>_(P1_t x S/S).               (0.1)
```

The Deligne curvature formula realizes the previously conditional integrated
modular Gram.  On every compact regular `t`-region with positive Hodge and
`O(1)` densities it is strictly positive, since

```text
partial_A log z=3t/c,  partial_b log z=3t^2/c
```

are not proportional as functions of `t`.

This is a natural archimedean metric candidate, not the missing Schanuel
height.  The line (0.1) is a Deligne pairing with an auxiliary fixed
polarization; it is neither the Chow--Mumford (`CM`) line of a polarized
family nor a height line of the higher cycle `eta`.  Cusp regularization,
finite metrics and a same-owner comparison with `eta` are not supplied by
the curvature calculation.

On the affine coefficient plane the algebraic Hodge line of the Weierstrass
surface is the fixed line `O_P1(3)`; only its Hodge metric varies.  A natural
naive projective homogenization gives parameter class `O_P2(1)`, hence

```text
max(m log 2,n log 3)+O(1)
```

on `A=2^m,b=3^n`.  The homogenized modular map has base loci on the
parameter boundary, however, so this coefficient is not yet the degree of a
canonical modular/adelic extension.  Every fixed algebraic resolution still
has only linear logarithmic coefficient growth.  It cannot by itself supply
a strict Common--Roy gain.

## 1. Curvature calculation

Write on a regular modular chart

```text
omega_lambda=rho(z) i dz wedge dbar(z),  rho(z)>0,
omega_t=w(t) i dt wedge dbar(t),          w(t)>0.
```

The Deligne pairing formula gives

```text
c1(D)=integral_(P1_t) F^*omega_lambda wedge omega_t.  (1.1)
```

For a coefficient tangent vector `v=(alpha,beta)`, its base--base part is

```text
Q(v)=integral rho(z(t)) w(t)
      |alpha partial_A z(t)+beta partial_b z(t)|^2 dmu(t).  (1.2)
```

On a regular set where `t*c(t)` is nonzero, vanishing of the integrand is
equivalent to `alpha+beta*t=0`.  Support at two distinct values forces
`alpha=beta=0`; hence the regular integrated Gram is SPD.

Pairing `F^*lambda` with itself would not work.  Since its curvature is
pulled back from a complex curve, `(F^*omega_lambda)^2=0`.  The auxiliary
`O(1)` factor is exactly what creates (1.2).  This also explains why (0.1)
cannot silently be identified with a pre-existing canonical height line.

## 2. Cusp, adelic and CM qualifications

The map meets discriminant cusps at `t=0` and the seven `I1` points and has
additive `IV*` reduction at infinity.  Formula (1.1) on the open smooth
locus does not prove that the singular Hodge metric has an admissible
Deligne extension with no boundary correction.  The nonzero `I21`
Eisenstein winding independently prevents declaring this line to be the
height line of `eta`.

There are two different claims hidden in the word "adelic".  After choosing
integrable adelically metrized line bundles on a fixed proper arithmetic
model, their Deligne pairing is again an adelically metrized line and its
local metrics encode arithmetic intersections.  Thus an adelic enhancement
of (0.1) is possible *after choices*.  It does not identify those local
terms with the localization data of `eta`; different extensions over the
parameter divisor at infinity change the result by a boundary height.

Nor is (0.1) the standard Chow--Mumford line.  That line is a prescribed
combination of Knudsen--Mumford determinant/Deligne lines involving a
relative polarization and the relative canonical bundle.  Here
`pr_t^*O(1)` was inserted to avoid a zero curvature square.  Calling the
result a CM line would discard precisely the normalization that must be
proved.

## 3. Algebraic class and coefficient growth

### 3.1 Affine coefficient plane

Use `[T:S]` on the marked line.  The global Weierstrass coefficients are

```text
a1=S(S^2-A T S-b T^2) in H0(P1,O(3)),
a3=S^2 T^7             in H0(P1,O(9)).                (3.1)
```

Thus the fundamental/Hodge line is algebraically `O_P1(3)`, independently
of `(A,b)`.  The discriminant degree `36=12*3` gives the same result.
Consequently the underlying Deligne line (0.1) is algebraically constant on
the affine coefficient plane.  Its nonzero curvature is curvature of a
varying metric on that constant line, which is possible on a nonproper base.

### 3.2 Naive projective coefficient compactification

Put `[U:A:B]` on `P2` and set

```text
C=U S^2-A T S-B T^2,
a1=S C,
a3=U^3 S^2 T^7.                                      (3.2)
```

Formally these are sections of `L` and `L^3` for

```text
L=O_P1(3) box O_P2(1).
```

Writing `h=c1(O_P1(1))` and `H=c1(O_P2(1))`, the pairing with
`O_P1(1)` has class

```text
pi_*((3h+H)h)=H,                                     (3.3)
```

because `h^2=0` and `pi_*(h)=1`.  The naive extension is therefore
`O_P2(1)` up to a constant line.  This agrees with the parameter degree
three of `[t^7:(1-At-bt^2)^3]` and the weight-one Hodge `Q`-line versus the
weight-three coarse level-three coordinate.

This does not compute a canonical extension.  On `U=0`, (3.2) has
simultaneous-zero loci (`S=0`, `T=0`, and `AS+BT=0` in the corresponding
charts).  They reflect the additive fiber and failure of the smooth modular
map to extend without modification.  Resolving them can change the line by
a rational multiple of the boundary divisor `U=0`; its exact canonical
adelic degree and finite metrics remain open.

### 3.3 Exponential rays and the Common--Roy ledger

Any fixed algebraic extension obtained from this fixed-degree map satisfies

```text
h_D(A,b)<=C log max(1,|A|,|b|)+O(1).                  (3.4)
```

For the naive `O_P2(1)` extension with its standard adelic metric,

```text
h([1:A:b])=log max(1,|A|,|b|)
           =max(m log 2,n log 3)                     (3.5)
```

at `A=2^m,b=3^n`.  A fixed rational boundary twist only changes the fixed
coefficient of this scale.  No quadratic or product term in `(m,n)` occurs.

There is a further normalization obstruction.  Tensoring the candidate line
rescales both its curvature and height arbitrarily, while no theorem ties
that normalization to `eta`, its Smith index, or the Common--Roy return.
With the natural normalization (3.3), this is ordinary coefficient-height
scale already paid as an input cost.  Symmetric powers multiply both the
line height and the comparison cost and do not create an unpaid margin.

```text
DELIGNE_INTEGRATED_MODULAR_GRAM: NATURAL_CANDIDATE
REGULAR_ARCHIMEDEAN_GRAM: STRICTLY_POSITIVE
SELF_PAIRING_OF_HODGE_LINE: ZERO_CURVATURE_SQUARE
DELIGNE_LINE_IS_CM_LINE: FALSE
AFFINE_HODGE_LINE: O_P1(3)_CONSTANT_IN_PARAMETERS
NAIVE_PARAMETER_EXTENSION: O_P2(1)
NAIVE_EXPONENTIAL_RAY_HEIGHT: MAX(m_LOG2,n_LOG3)+O(1)
CANONICAL_BOUNDARY_DEGREE: OPEN
CUSP_ARITHMETIC_EXTENSION: OPEN
IDENTIFICATION_WITH_ETA_HEIGHT: NOT_PROVED
GLOBAL_HEIGHT_GROWTH: LOGARITHMIC_LINEAR
STRICT_COMMON_ROY_GAIN: NOT_PROVED
SCHANUEL_PROVED: FALSE
```

## 4. Primary references and reproducibility

The curvature identity used above is

```text
c1(<L0,L1>)=integral_(X/S)c1(L0)c1(L1).
```

Phong--Ross--Sturm, *Deligne pairings and the Knudsen--Mumford expansion*,
also gives the actual CM-line combination and hence supports the distinction
from (0.1): <https://arxiv.org/abs/math/0612555>.

Aldrovandi, *Hermitian-holomorphic Deligne cohomology, Deligne pairing for
singular metrics, and hyperbolic metrics*, treats good singular metrics
rather than automatically extending every smooth curvature calculation:
<https://arxiv.org/abs/math/0408118>.

Dolce, *Adelic geometry on arithmetic surfaces I*, gives an adelic
interpretation of the schematic Deligne pairing on a fixed arithmetic
model: <https://arxiv.org/abs/1812.10834>.  These sources justify the
distinction between existence after choosing a model and the missing
same-owner height theorem.

Run

```text
python computations/check_t4_sixterm_hodge_deligne_integrated_gram.py
```

The checker verifies the two-point rank certificate, a positive discrete
integrated Gram, the zero Hodge self-wedge, the fixed `O_P1(3)` line, the
bidegrees in (3.2), the naive Deligne class (3.3), and (3.5).
