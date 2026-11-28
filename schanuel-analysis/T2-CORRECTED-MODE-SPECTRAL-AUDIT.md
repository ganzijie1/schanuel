# Corrected T2 mode pencil: exact spectrum, cone obstruction, and inverse height

Date: 2026-11-25

## 1. Source-of-truth calibration

Let

```text
A_j(m)=[U_j(m);L_j(m)],
H_j(m)=L_j(m)U_j(m)^(-1),
Delta_(j,r)=H_j(r+1)-H_j(r).
```

For the raw local equation on the triple `(e-2,e-1,e)`, elimination of the
middle mode gives

```text
v_(e-2)=Delta_(j,e-2)^(-1) Delta_(j,e-1) v_e.
```

After removing the proved color and mode diagonal gauges, the true mode
operator is therefore

```text
M_e=S_(e-2)^(-1) Delta_(e-2)^(-1) Delta_(e-1) S_e.       (1)
```

The new checker first compares (1), in exact rational arithmetic, with the
left ten coefficients obtained from the raw `20 x 20` solve at

```text
(j,e)=(2,6),(3,8),(5,12).
```

All three comparisons are exact identities.  Only after these assertions
does the checker form a spectral pencil.  Thus none of the results below is
inherited from the invalid shifted operator

```text
S_(e-2)^(-1) Delta_e^(-1) Delta_(e+1) S_e.
```

## 2. Exact generalized pencil

Put

```text
A_e=Delta_(e-2)S_(e-2),
B_e=Delta_(e-1)S_e.
```

Then `M_e=A_e^(-1)B_e`, so its eigenvalues are the zeros of

```text
det(x A_e-B_e).
```

Direct exact elimination, without forming a generic symbolic inverse, gives

```text
det(x A_e-B_e)=f_0 f_1 f_2 f_3 f_4 / 1492992,           (2)
```

where

```text
f_0 = x^2+10x+1,

f_1 = (e-2)^2(2e^2-6e+5)x^2
      -2(2e^4-8e^3+7e^2+2e-2)x
      +e^2(2e^2-2e+1),

f_2 = (2e-3)(e^2-3e+3)x^2
      -2(e-1)(2e^2-4e-1)x
      +(2e-1)(e^2-e+1),

f_3 = (e-2)(2e-3)(3e^2-9e+8)x^2
      -4e(e-2)(3e^2-6e+2)x
      +e(2e-1)(3e^2-3e+2),

f_4 = (6e^2-18e+13)x^2
      +2(12e^2-24e+11)x
      +(6e^2-6e+1).
```

This is again a five-quadratic factorization, but `f_1,...,f_4` are not the
four factors of the old misindexed calculation.

The exact determinant is

```text
det M_e =
 e^3(2e-1)^2(e^2-e+1)(2e^2-2e+1)
    (3e^2-3e+2)(6e^2-6e+1)
 ------------------------------------------------------------ .             (3)
 (e-2)^3(2e-3)^2(e^2-3e+3)(2e^2-6e+5)
    (3e^2-9e+8)(6e^2-18e+13)
```

In particular, it is positive and nonzero for every real `e>=6`.

## 3. Exact spectral-radius obstruction

The five discriminants, in the order above, are

```text
96,
-16(e-1)^2(3e^4-12e^3+12e^2-1),
-4(15e^4-60e^3+84e^2-48e+8),
-12e(e-2)(e-1)^2(21e^2-42e+16),
432(e-1)^4.                                           (4)
```

After the shift `e=t+6`, every coefficient in the three unsigned
polynomials occurring in the middle three lines is nonnegative and at least
one is positive.  Hence `f_1,f_2,f_3` have nonreal conjugate roots for
`e>=6`.  If `a_i x^2+b_i x+c_i=f_i`, exact shifted-coefficient checks give

```text
16a_i-c_i>0,       i=1,2,3.
```

Their two roots therefore have common modulus `sqrt(c_i/a_i)<4`.

For `f_4`, one has `a_4,b_4,c_4>0` and positive discriminant.  Its roots are
negative.  The identities checked after `e=t+6` are

```text
12a_4-b_4>0,
36a_4-6b_4+c_4>0.
```

Applied to `a_4 y^2-b_4 y+c_4`, these put both positive `y`-roots below
`6`; equivalently both roots of `f_4` have modulus below `6`.

Finally, `f_0` has roots

```text
-5-2sqrt(6),  -5+2sqrt(6).
```

Since `5+2sqrt(6)>6`, it follows that

> For every real `e>=6`, `-5-2sqrt(6)` is the unique eigenvalue of `M_e`
> whose modulus equals the spectral radius.

In fact (4) and the coefficient signs show that `M_e` has no positive real
eigenvalue at all.  If a real linear map preserves a nonzero closed pointed
convex cone, restrict it to the linear span of that cone.  The cone is solid
in its span, and the finite-dimensional Perron--Frobenius theorem forces the
restriction to have a nonnegative spectral-radius eigenvalue.  Since `M_e`
is invertible, that eigenvalue is positive.  This is impossible here.
Equivalently, for a full proper cone the contradiction is already visible
from the unique negative spectral-radius eigenvalue.  Therefore:

> **Corrected one-step cone obstruction.**  For every real `e>=6`, the
> true transfer `M_e` preserves no nonzero closed pointed convex cone.

This is an obstruction only to a one-step invariant-cone proof.  It does
not rule out a cone for a longer nonautonomous product, a varying cone field,
or a singular-value/exterior-power estimate.

## 4. Polynomial inverse height

The same calculation supplies an inverse-height theorem without computing
the full symbolic inverse.  Each entry of `A_e` and `B_e` is a polynomial of
degree at most three with rational coefficients.  More precisely,

```text
A'_e=12A_e,  B'_e=12B_e
```

belong to `Mat_10(Z[e])`; the largest coefficient `l1` norms of an entry are

```text
L_A=2286,  L_B=2274.                                  (5)
```

Moreover

```text
det B'_e = 41472 e^3(2e-1)^2(e^2-e+1)(2e^2-2e+1)
                  (3e^2-3e+2)(6e^2-6e+1),             (6)
```

a degree-13 polynomial.  Factorwise, for `e>=6`,

```text
det B'_e >= 5*41472*e^13.                              (7)
```

Since

```text
M_e^(-1)=(B'_e)^(-1)A'_e,
```

Cramer's rule shows that every entry has a common denominator of degree 13
and a numerator of degree at most

```text
9*3+3=30.                                              (8)
```

Consequently the ordinary rational height of every specialized entry at an
integer `e>=6` is at most

```text
13488181525386979704600403506804405043200 * e^30.      (9)
```

The Leibniz bound for the `9 x 9` cofactors, together with (7), also gives
the completely explicit analytic estimate

```text
max_(r,s) |(M_e^(-1))_(r,s)|
 <= 65047171708077641322339908886981120 * e^17.        (10)
```

The constants are intentionally coarse.  The useful conclusion is strict
and uniform: the corrected inverse has polynomial, not exponential, height
and size on the whole regular domain.

## 5. Boundary of the result

The proved statements concern the isolated regular mode operator `M_e` for
`e>=6`.  They do not yet estimate the full color-coupled product, the top
cap, the unique central defect, or the bottom closure.  Formula (10) is a
per-step bound and cannot by itself be multiplied over a chain without
creating an unacceptable product.  The next T2 argument must exploit
telescoping, longer packets, a varying metric, or an exterior-power
potential to amortize those steps.

## 6. Reproducer

`computations/t2_corrected_mode_spectral.py` verifies:

1. the three exact raw-solve calibrations;
2. the full factorization (2);
3. all discriminants and shifted positivity certificates;
4. the determinant (3);
5. the integral degree-three presentation (5)--(6);
6. the height and inverse-norm bounds (8)--(10).

It forms no generic symbolic `10 x 10` inverse in the spectral or height
audit and completes in bounded memory.

## 7. Conformal bilinear-form obstruction

There is also no hidden fixed orthogonal, symplectic, or unrestricted
bilinear structure behind the corrected single-step transfer.  If
`M^T J M=lambda J` with `J` nondegenerate, the characteristic polynomial
must satisfy an exact reciprocal coefficient system.  Exact calibrated
transfers at `e=6,8,12` fail that system (already at its determinant
identity after `lambda` is uniquely forced by the next coefficient).

This closes the fixed nondegenerate conformal-form route, but not varying
metrics, degenerate quotient pairings, or longer-product invariants.  The
certificate and checker are in `T2-CONFORMAL-BILINEAR-NOGO.md` and
`computations/t2_conformal_bilinear_nogo.py`.

## 8. Fixed quotient behind the fixed factor

The factor `x^2+10x+1` has now been identified geometrically.  There is a
fixed rank-two rational quotient `Q` and a constant matrix `C` satisfying

```text
Q M_e = C Q,             det(xI-C)=x^2+10x+1
```

symbolically for every legal parameter.  The associated right primary
subspaces vary and are pairwise transverse at the calibrated samples, so
this is a fixed quotient, not a fixed splitting subspace.  The exact map,
proof, and resulting eight-dimensional kernel target are recorded in
`T2-FIXED-QUOTIENT-DECOMPOSITION.md`.
