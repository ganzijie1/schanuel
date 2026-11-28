# OM-3: coherent-kernel reduction of the translated Hermite frame

## 0. Scope and status

**Subsequent resolution.**  The direct lower-frame target formulated in
Section 4 is false at the production parameters.  The explicit highest
confluent divided-difference vector in
`OM3-COHERENT-DIVIDED-DIFFERENCE-NEAR-KERNEL.md` gives loss
`AB log(A/B)` on the square packet and `AB log(A/M)` even after restoring
all node rows.  The identities in this note remain valid;
only the formerly open possibility of a full-column max-type Gram bound is
superseded.  The current relation-quotient escape is type-invalid; the
corrected Sylvester and fixed-Roy exterior objects are now emitted; their
max-type / finite-cutoff FREA bound remains open.

This note gives an exact second reduction of the open `MatrixHermiteMZ`
supplier.  It does **not** prove that supplier.  Its purpose is to expose the
positive Gram kernel on which an oversampling argument would have to act, and
to prevent fixed-order Fock/Gabor sampling theorems from being imported with
constants that are not uniform in the two growing orders.

Let

```text
G[(m,k),(a,h)]
 = 1/(a! k!) (d/dx)^a [x^k exp(m y x)] at x=h,          (0.1)
```

where `0<=m,h<=B`, `0<=k<=J`, and `0<=a<=A`.  The spectral-cardinal
matrix `H` in `OM3-MATRIX-HERMITE-MZ-SUBRAYLEIGH-REGION.md` satisfies

```text
H=(C tensor I_(J+1)) G,                                (0.2)
```

up to the harmless row-order permutation, where `C` is the coefficient
matrix of the cardinal polynomials

```text
ell_beta(z)=sum_(m=0)^B C[beta,m] z^m.
```

Thus `C` is the already isolated inverse spectral Vandermonde.  It is paid
once; the new object is `G`.

## 1. Exact coherent-kernel identity

For fixed `m,h`, the double exponential generating function of (0.1) is

```text
sum_(a,k>=0) G[(m,k),(a,h)] t^a z^k
 = exp((h+t)(z+m y)).                                  (1.1)
```

Indeed, Taylor translation changes `x` to `h+t`, and summing `(h+t)^k/k!`
against `z^k` gives `exp((h+t)z)`.  Extracting coefficients gives the useful
finite formula

```text
G[(m,k),(a,h)]
 = exp(m y h) sum_(r=0)^min(a,k)
     h^(k-r) (m y)^(a-r)
     / ((k-r)! (a-r)! r!).                             (1.2)
```

The factor `exp(t z)` in (1.1) is exactly the cross-colour/jet coupling.  If
it is removed, one obtains a false block factorisation.  Keeping it explains
the noncommutator in equations (6.5)--(6.6) of the preceding report.

## 2. Exact rectangular Gram kernel

Write `v_(a,h)` for column `(a,h)` of `G`.  Introduce formal variables
`t,s` and, for real `y`, define

```text
K_(B,J)((h,t),(h',s))
 = sum_(m=0)^B exp(m y (h+h'+t+s))
   sum_(k=0)^J ((h+t)(h'+s))^k/(k!)^2.                 (2.1)
```

Then

```text
<v_(a,h),v_(a',h')>
 = [t^a s^a'] K_(B,J)((h,t),(h',s)).                   (2.2)
```

For complex `y`, conjugate the second factor in the evident way.  Formula
(2.1) is a product of a finite geometric kernel and a truncated modified
Bessel kernel.  It uses every spectral row and every polynomial row before
forming the Gram matrix; hence it preserves precisely the rectangular
oversampling discarded by a square-minor argument.

The identity also proves monotonicity:

```text
G_(B,J+1)^* G_(B,J+1) >= G_(B,J)^* G_(B,J),            (2.3)
```

and likewise when a new spectral row is added.  This is Loewner
monotonicity only.  It does not by itself provide a quantitative lower bound
for the least eigenvalue.

## 3. Relation to existing sampling theories

The kernel presentation makes three bodies of work relevant:

1. multiple sampling in analytic and polyanalytic Fock spaces;
2. vector-valued Gabor frames with Hermite windows;
3. confluent Vandermonde--Arnoldi orthogonalisation.

They provide a vocabulary and possible preconditioners, but the currently
located theorems do not directly close `MatrixHermiteMZ`:

- Fock/Gabor density theorems are infinite-dimensional or fixed
  polyanalytic-order statements; the required constants must remain
  subcritical while `A=N^(t0+o(1))` and `B=N^(t1+o(1))` both grow.
- Arnoldi constructions produce a numerically orthogonal basis for a given
  discrete Hermite problem, but an arithmetic proof also needs the basis
  change and its inverse to have the declared height/metric cost.
- total positivity for a real exponential kernel gives rank and signs of
  minors, not the required least-eigenvalue exponent.

Consequently none of these theories may be entered as a proved supplier
without a uniform finite-section estimate in the divided-power metric.

## 4. Sharpened open target

It is enough to prove, after the once-paid spectral transform, that

```text
lambda_min(G^* G)
 >= exp(-N^(kappa+o(1)))                               (4.1)
```

for some `kappa<u=27/20`, at

```text
A=N^(6/5+o(1)), B=N^(3/5+o(1)), J=N^(32/25+o(1)).      (4.2)
```

The proof must exploit the full positive kernel (2.1), or an explicitly
controlled orthogonalisation of it.  A canonical square confluent minor,
entrywise total positivity, qualitative density, or an unpriced Arnoldi
basis is insufficient.

## 5. Constant-coefficient ODE and exponential-spline route

The transpose of `G` is the multiple-Hermite sampling operator on

```text
E_(B,J)(y)=span{x^k exp(m y x):0<=m<=B, 0<=k<=J}.      (5.1)
```

This is exactly the solution space of

```text
L_(B,J)(D) f=0,
L_(B,J)(D)=product_(m=0)^B (D-m y)^(J+1).              (5.2)
```

Its dimension, and the differential-operator order, are both
`(B+1)(J+1)`.  This identifies a possible route through exponential
B-splines and extended complete Chebyshev systems: construct a local basis
for (5.1), prove a uniform Schoenberg--Whitney collocation bound, and price
the change back to the divided-power arithmetic basis.

The located derivative-sampling theorem of Groechenig--Shafkulovska,
*Sampling theorems with derivatives in shift-invariant spaces generated by
periodic exponential B-splines* (arXiv:2311.08352), does not yet provide
that supplier.  Its sampling constants are obtained for a fixed periodic
exponential B-spline of order `m`, using invertibility and compactness of
finite collocation families.  Here the analogous order is

```text
m=(B+1)(J+1)=N^(t1+s0+o(1)),                           (5.3)
```

which grows, and the required conclusion is a specified finite-section
least-singular bound in a different coefficient metric.  No uniform
dependence on this growing order, on the repeated exponent list, or on the
arithmetic basis change is supplied by the cited theorem.

Likewise, Abreu's polyanalytic Fock-space sampling theorem
(arXiv:0901.4386) gives the correct multiple-sampling/density analogy, but
not the needed finite-section constant when the polyanalytic order and the
spectral count grow together.  These papers justify the exponential-spline
and vector-valued-frame search direction; they do not close (4.1).

## 6. Status

```text
SPECTRAL_CARDINAL_TO_EXPONENTIAL_ROW_CHANGE = PROVED
COHERENT_DOUBLE_GENERATING_IDENTITY          = PROVED
FINITE_COEFFICIENT_FORMULA                   = PROVED
RECTANGULAR_GRAM_KERNEL                      = PROVED
ROW_OVERSAMPLING_LOEWNER_MONOTONICITY        = PROVED
CONSTANT_COEFFICIENT_ODE_IDENTIFICATION       = PROVED
FIXED_ORDER_EXPONENTIAL_SPLINE_THEOREM        = NOT UNIFORM ENOUGH
UNIFORM_FULL_COLUMN_FOCK_FRAME_BOUND          = FALSE AT PRODUCTION
CURRENT_RELATION_QUOTIENT_ESCAPE              = TYPE-INVALID
CORRECTED_CERTIFICATE_RESULTANT_ENDPOINT       = OPEN
MATRIX_HERMITE_MZ_AT_PRODUCTION              = FALSE AS STATED
RESTRICTED_OM3                               = OPEN
SCHANUEL                                     = NOT CLAIMED
```

## 7. Reproduction

Run

```powershell
python computations/check_om3_coherent_kernel_gram.py
```

The checker compares (0.1), (1.2), (1.1), and (2.2) exactly over rational
test values.
