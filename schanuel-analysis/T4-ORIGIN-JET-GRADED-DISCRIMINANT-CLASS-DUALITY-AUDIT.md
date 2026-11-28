# Origin-jet graded discriminant-class duality audit

Date: 2026-11-28

## 0. Verdict

The affine term in `ShortGradedContentGenerators` has more arithmetic
structure than a general point of a kernel torus.  In the ordinary
coefficient lattice `E=Z^n`, put

```text
M=J_s,                 U=J_(s+1)=[M;r],
K=ker_Z M,             L=ker_Z U,
g=positive generator of r(K).
```

Choose `p in K` with `rp=g`, and let

```text
p_perp=g U^t(UU^t)^(-1)e_s,
x=p-p_perp,
P_L=I-U^t(UU^t)^(-1)U.                              (0.1)
```

Here `e_s` denotes the final coordinate vector.  Then

```text
x=P_Lp belongs L^*=P_L Z^n,
delta_s=dist(x,L).                                   (0.2)
```

Thus `delta_s` is the minimum norm of one distinguished class
`[x] in L^*/L`, not the distance of an arbitrary real point to `L`.
The class is independent of the chosen integral lift.  Its character on
the projected presentation of the dual lattice is explicit:

```text
<P_Lz,x> = -g e_s^t(UU^t)^(-1)Uz  (mod Z).           (0.3)
```

Consequently the target theta series has an exact phased-dual formula.
This gives a genuinely target-specific route to an upper bound, but it
does not itself prove one at the active scale.

The finite discriminant restriction cannot be replaced by a determinant
or primitivity argument.  There are primitive rank-one flags in `Z^2`
whose distinguished discriminant-class minimum tends to infinity.  More
importantly, the literal origin-jet matrix already has nontrivial examples:
at `(A,B,s)=(1,3,6)`, the class is a half-kernel class and

```text
delta_s^2=794.                                       (0.4)
```

This does not contradict the desired active estimate: it is a small,
near-square example, while the active rectangle has a large kernel.  It
does prove that confluence, integrality, or the divisibility chain alone
does not trivialize the affine torsor.

```text
GRADED_TORSOR_IS_DISTINGUISHED_DISCRIMINANT_CLASS:   PROVED
EXACT_GRAM_INVERSE_PHASE_FORMULA:                   PROVED
TARGET_COSET_POISSON_THETA_FORMULA:                 PROVED
DISCRIMINANT_COVERING_RADIUS_SANDWICH:              PROVED
PRIMITIVITY_AND_UNIT_CONTENT_UNIFORMLY_BOUND_DELTA:  FALSE
DISCRIMINANT_IDENTITY_CLOSES_ACTIVE_DELTA_BOUND:     FALSE
ORIGIN_JET_GRADED_TORSOR_ALWAYS_TRIVIAL:            FALSE
ACTIVE_JET_DISCRIMINANT_THETA_LOWER_BOUND:          OPEN
SHORT_GRADED_CONTENT_GENERATORS:                    OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. The affine CVP is a discriminant-class CVP

Assume `M` and `U` have full row ranks.  The real least-norm solution of

```text
My=0,       ry=g
```

is the vector `p_perp` in (0.1).  This is the same vector as
`g Pi_K r^t/kappa_s` in the rank-one extension formula.  Hence
`x=p-p_perp` lies in `L_R`, and all integral lifts of `g` are exactly
`p+L`.  Orthogonal decomposition gives

```text
min_(q in K,rq=g) ||q||^2
  =||p_perp||^2+min_(ell in L)||x+ell||^2
  =g^2/kappa_s+delta_s^2.                            (1.1)
```

Because `P_Lp=p-p_perp`, equation (0.2) follows once one identifies the
dual lattice.  The kernel `L` is primitive in `Z^n`, so every integral
functional on `L` extends to `Z^n`.  Restricting ambient coordinate
functionals and using the Euclidean metric proves

```text
L^*=P_L Z^n.                                         (1.2)
```

If `p'` is another lift, then `p'-p in L`; therefore `P_Lp'-P_Lp in L`.
The class `[x]` is canonical.

There is also an ambient-unimodular gluing interpretation.  If

```text
R=Z^n intersect row_R(U),
```

then `p_perp` lies in `R^*`, and the two discriminant classes

```text
[x] in L^*/L,             [p_perp] in R^*/R          (1.3)
```

glue to the integral vector `p`.  They correspond under the usual
anti-isometry of discriminant forms for complementary primitive lattices
inside the unimodular lattice `Z^n`.  In particular,

```text
||x||^2 = -g^2/kappa_s  (mod Z).                     (1.4)
```

Equation (1.4) is a congruence, not a norm upper bound.

## 2. Exact dual phase and theta formula

For `z in Z^n`, use `x=p-p_perp`, the integrality of `<z,p>`, and (0.1):

```text
<P_Lz,x>=<z,x>
         =-g e_s^t(UU^t)^(-1)Uz  (mod Z).            (2.1)
```

This is useful because it removes the potentially very large Bezout lift
`p` from every dual phase.  The class is determined directly by the jet
Gram matrix and the column code `UZ^n`.

Let `d=rank L=n-s-1`, and define

```text
Theta_[x](t)=sum_(ell in L) exp(-pi t||x+ell||^2).
```

Poisson summation and (2.1) give the exact identity

```text
Theta_[x](t)
 =1/(covol(L)t^(d/2))
  sum_(z mod ker(P_L)) exp(-pi||P_Lz||^2/t)
   exp(-2pi i g e_s^t(UU^t)^(-1)Uz).                 (2.2)
```

The indexing means one representative for each element of `L^*=P_LZ^n`;
it is not a sum over all `Z^n` with infinite multiplicity.  The desired
distance is recovered without loss by

```text
delta_s^2=-lim_(t to infinity)
                 log Theta_[x](t)/(pi t).            (2.3)
```

Therefore an active-scale lower bound for the phased sum in (2.2), with
the zero and nonzero dual terms treated together, would prove the needed
target-class estimate.  Taking absolute values term by term destroys the
phase information and returns only a worst-class covering bound.

## 3. Covering and determinant data: exact scope

Define the finite discriminant covering radius

```text
rho_disc(L)=max_(a in L^*/L) min_(y in a)||y||.
```

Then

```text
delta_s <=rho_disc(L)<=rho(L)
        <=d/(2 lambda_1(L^*)).                       (3.1)
```

The final inequality is the standard Euclidean transference bound.  In
the jet presentation its denominator is exactly the integral jet-code
separation

```text
lambda_1(L^*)
 =min{||P_Lz||:z in Z^n, P_Lz!=0}
 =min{dist(z,row_R U):z in Z^n minus row_R U}.       (3.2)
```

For every dual vector one also has the phase-sensitive lower bound

```text
delta_s >=
 dist(<P_Lz,x>,Z)/||P_Lz||.                          (3.3)
```

It is only a lower bound; in dimensions greater than one the supremum of
these one-dimensional phase obstructions need not equal the Euclidean
CVP distance.

The discriminant order and covolume are explicit:

```text
|L^*/L|=covol(L)^2=det(UU^t)/Delta_(s+1)(U)^2.       (3.4)
```

Primitivity and unit quotient content do not uniformly control (0.2).
The discriminant and the rank do imply coarse geometry-of-numbers bounds,
but (3.4) is only average/product data and no available estimate for its
actual jet value reaches the active target.  Formula (3.1) is usable only
after a lower bound for the actual quantity (3.2); formula (2.2) is the
sharper route because it can exploit the marked phase (2.1).

## 4. A sharp general primitive-flag obstruction

Let `m>=1` be odd and put

```text
ell=(m,m+2),
r=(m+2,-m),
p=((m+1)/2,(m+3)/2),
Q=||ell||^2=||r||^2=2m^2+4m+4.                      (4.1)
```

Then `det(ell,p)=-1` and `rp=1`.  Thus `K=Z^2`,
`L=ker_Z r=Z ell`, and both the ambient lattice and flag are primitive.
The orthogonal lift is `p_perp=r/Q`, while

```text
x=p-r/Q=((m^2+3m+3)/Q)ell.                          (4.2)
```

After subtracting the nearest copy of `ell`,

```text
delta^2=(m^2+m+1)^2/(2m^2+4m+4),                    (4.3)
```

which tends to infinity like `m^2/2`.  Hence ambient unimodularity,
saturation, quotient content `g=1`, and rank-one exactness do not give a
uniform extension bound.  The discriminant `Q` also grows in this family,
so this example does not claim that rank plus discriminant gives no coarse
bound.  It is a general-lattice counterexample, not an origin-jet
counterexample.

## 5. What the literal jet structure does and does not give

For the ordinary origin-jet columns

```text
(D^h Z^iW^j)(0,1)=(h)_i j^(h-i),
```

the phase (2.1) is a rational confluent-Christoffel phase.  It is therefore
far more structured than the family in Section 4.  Nevertheless that
structure does not force the class to vanish.  Exact computation at
`(A,B,s)=(1,3,6)` gives

```text
g_s=12,
L=Z(11,3,27,27,-27,27,-11,3),
x=-ell/2  (mod L),
delta_s^2=||ell||^2/4=794.                           (5.1)
```

At `(A,B,s)=(1,2,4)`, by contrast, the marked class is zero.  The behavior
depends on the actual discriminant phase, not just on the fact that the
matrix is confluent.

The active problem has a different aspect ratio and a much larger kernel,
so (5.1) is not an asymptotic no-go theorem.  It isolates the additional
statement that would make progress:

```text
ActiveJetDiscriminantThetaLowerBound:
  for every required plateau end s, use the explicit phase (2.1) to prove
  -lim log Theta_[x](t)/(pi t) <=exp(2N^(1+o(1))).    (5.2)
```

Equivalently one may prove the stronger dual-gap estimate from (3.1), but
that discards the marked-class advantage.  A credible theta argument must
control cancellation in the full phased sum (2.2); positivity of the
primal theta series alone does not quantify its first exponent.

## 6. Reproduction

Run

```powershell
python schanuel-analysis/computations/check_t4_origin_jet_graded_discriminant_class_duality.py
```

The checker verifies the projector, dual-lattice phase and norm-congruence
identities on literal jet matrices; the unbounded primitive-flag family;
and the exact zero versus half-class origin-jet examples.
