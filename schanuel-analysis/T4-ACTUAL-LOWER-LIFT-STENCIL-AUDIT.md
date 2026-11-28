# T4 actual lower-order lift stencil audit

Date: 2026-11-25

## 1. Outcome

The existing relation-resolution/Spencer construction does **not** contain
an actual based one-step lift matrix for an arbitrary fixed relation prime.
Its recursive sentence says that a failure cycle has a preimage in an
acyclic localized bulk, but neither chooses that preimage nor bounds its
coordinates.  Consequently it does not by itself prove LCL from
`T2-T4-LABELLED-CONTRACTION-HEIGHT-AUDIT.md`.

There is, however, a precise class for which the missing matrix can be
emitted.  It includes the checked coordinate principal and Koszul prototypes
`(V)` and `(V,W)`.  The required extra datum is a **based polynomial
connection on the fixed resolution**.  For such a connection, the
one-step Spencer lift has a fixed finite stencil and polynomial column
`1`-norm.  Thus the height audit closes for this class, but not for an
arbitrary prime/free resolution.

## 2. The actual coefficient condition

Let

```text
... -> F_u --d_u--> F_(u-1) -> ... -> F_0 -> R/p -> 0
```

be a fixed based polynomial resolution, and let `theta` be the elementary
first-order operator occurring in one Spencer step.  A based polynomial
connection is a fixed collection of polynomial matrices `Gamma_u` such that

```text
theta(d_u)+Gamma_(u-1)d_u=d_u Gamma_u.               (2.1)
```

Here `theta(d_u)` means entrywise application.  On a based polynomial
column `m e_v` define

```text
Theta_u(m e_v)=theta(m)e_v+m Gamma_u e_v.            (2.2)
```

Equation (2.1) is exactly

```text
Theta_(u-1)d_u=d_u Theta_u.                          (2.3)
```

This emits the lift coefficients in the original bases.  It is stronger
than saying that the defect in (2.3) is a boundary.  No Smith basis and no
unspecified preimage occurs.

For a Koszul resolution on a fixed sequence `f=(f_1,...,f_s)^T`, it is
enough to give a fixed polynomial matrix `A` satisfying

```text
theta(f)=A f.                                        (2.4)
```

The connection on `Lambda^u` is the exterior derivation induced by
`e_i -> sum_j A_(i,j)e_j`.  Explicitly, each term of a column replaces at
most one exterior label.  The Koszul signs make (2.3) hold in every degree.

## 3. Finite stencil and height

Suppose the entries of every `Gamma_u`, the resolution length, and the
number of basis labels are fixed with the relation model.  Let their
monomial supports and coefficient sums be bounded by constants depending
only on `p`.  On a multiplier monomial of total degree at most `N`, a fixed
polynomial vector field of differential order one has

```text
number of output monomials = O_p(1),
absolute coefficient sum  = O_p(N+1).                (3.1)
```

Multiplication by `Gamma_u` has fixed support and `O_p(1)` column norm.  The
elementary Spencer coefficient is at most the jet order `K`.  Therefore the
actual one-step lifted arrow obtained from (2.2) obeys

```text
band width              = O_p(1),
||delta_column||_1      = O_p(K(N+1)+K)
                         = O_p((A+B+2)^2)             (3.2)
```

for the usual `N,K=O(A+B+1)` windows.  It changes additive degree by only
the finitely many displacements in the vector field and the fixed
connection matrices.  After assigning the lower-order part to the strictly
lower Rees filtration, it satisfies LCL.  Substitution in the already
proved perturbation estimate gives

```text
log(1+||H_L||_1)=O_p(A log(A+B+2)).                  (3.3)
```

The same stencil must be used when taking the forward closure of the four
faces; because its support is fixed, this enlarges each face by only a fixed
relation-dependent collar.

## 4. Classes actually covered

### 4.1 Existing coordinate prototypes

For `(V)` and `(V,W)` with `theta=E_U=U partial_U`, one has

```text
theta(V)=theta(W)=0.
```

Thus `A=0` and all connection matrices are zero.  The actual lift is simply
coefficientwise `E_U`; the stencil is diagonal and its column norm is at
most the multiplier degree.  This recovers, now in the language required by
LCL, the exact chain identities checked in the two CRC prototypes.

### 4.2 Theta-stable complete intersections

Any fixed complete intersection for which (2.4) is explicitly supplied is
covered by the Koszul formula.  This does not require coordinate
generators.  For example, for the prime `p=(V-U^2)`, the tangent vector
field

```text
theta=partial_U+2U partial_V
```

satisfies `theta(V-U^2)=0`, hence has a zero-connection lift.  Weighted
Euler fields give nonzero diagonal connection matrices, and triangular
vector fields can give off-diagonal ones.

### 4.3 General fixed resolutions with a supplied connection

The same conclusion holds for any based finite free resolution carrying
matrices `Gamma_u` satisfying (2.1), provided their literal polynomial
supports are recorded.  This is a usable sufficient interface: a checker
can enumerate every arrow and verify every chain square before the
perturbation argument is invoked.

## 5. Why this is not yet the arbitrary-prime construction

Primeness and torsion-freeness do not imply (2.1).  Already

```text
p=(V-U^2),       theta=partial_U
```

give

```text
theta(V-U^2)=-2U notin (V-U^2).                      (5.1)
```

Therefore the ambient derivative does not even descend to the prime
quotient, much less define a chain endomorphism of its principal
resolution.  The actual mixed Roy construction may repair this by a
comparison between filtered complexes, but the repair must be supplied as
literal matrices.  Abstract localized acyclicity only proves existence of
some preimages; it gives no bound on their coordinates.

The full-axis audit in `T4-ROY-ORBIT-DIFFERENTIAL-PRIME-AUDIT.md` strengthens
this observation: for the actual nonzero Schanuel relation prime, option 1
below cannot hold simultaneously for all axis derivations.  The parameter
Laurent ring is differentially simple under those derivations.  Hence the
first unresolved arbitrary-prime datum can now be stated more sharply:

1. construct fixed-support **ambient comparison** matrices for every
   elementary lower-order Roy arrow, exposing rather than suppressing the
   conormal non-tangency maps;
2. or give a based division/contraction algorithm whose output coordinates
   have a proved polynomial column bound on every window;
3. verify that the same matrices preserve the evaluation augmentation and
   close the four returned faces.

Without one of these, the arbitrary-prime LCL claim remains open.  A tangent
connection on the quotient is not an available alternative: the induced
map on `H_0` would force all axis derivations to preserve the relation prime,
which is impossible when that prime is nonzero.

### 5.1 Generic-LCI conormal correction (2026-11-26)

`T4-GENERIC-LCI-CONORMAL-HASSE-BRIDGE.md` adds a third route and supersedes
the preceding sentence as a complete list of alternatives.  For every fixed
characteristic-zero prime, one localization away from the prime makes it a
regular-sequence ideal.  On the resulting Koszul resolution the exact Cartan
identity

```text
theta d_f-d_f theta=i_(theta f)
```

does not try to lift the ambient derivation as a quotient connection.  It
retains the non-tangent term as a conormal returned face.  Exterior
anticommutation and Hasse prolongation then provide all syzygy levels and all
jet orders with fixed based formulas.  This closes the arbitrary-prime
**localized relation-side** lift and its subcritical height.

It does not emit the complete production four-face endpoint, integral
descent from the localization, `C_N`, or the weighted Gram.  Therefore the
old no-go for tangent quotient connections remains valid, while the old
statement that only a general comparison/division algorithm could advance
the arbitrary-prime case is no longer current.

## 6. Exact checker

`computations/t4_actual_lower_lift_stencil.py` verifies in exact symbolic
arithmetic:

1. the Koszul chain square for fixed polynomial connections in all exterior
   degrees on a finite monomial test family;
2. the zero connection for the existing `(V,W)` coordinate prototype;
3. a non-coordinate tangent prime and a non-diagonal two-generator
   connection, including exterior signs;
4. the explicit one-step polynomial column bound;
5. the obstruction (5.1).

The checker validates the constructive covered class.  It does not claim
that an arbitrary relation prime admits such a connection.
