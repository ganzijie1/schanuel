# A=2, z=1: precision-five anchor, output, and return audit

Date: 2026-11-27

## 0. Result

Let `R=F_2[q]/(q^5)` and let `S` be the proved 133-state coefficient-closed
family.  This audit constructs the missing objects

```text
x_r^(5) in R^133,
ell_rho in Hom_R(R^133,R),
ell_rho T_rho^j x_r^(5).
```

The exact return identity is now closed.  It does **not** yield uniform
nonvanishing: residue two gives a sharp counterexample at the first return.
Thus fixed precision five cannot prove `BinaryDoubleHasseStrictness`.

## 1. Anchor vectors

For a generalized corner `s=(E,H)`, let `G_r(s)` be its `3r by 3r`
determinant and `a_r(s)` its assignment optimum.  Define

```text
x_r^(5)[s] = q^(-a_r(s)) det G_r(s) mod q^5.          (1.1)
```

At the certified anchors, the valuation histograms (degrees `0,...,4`,
then zero) are

```text
rho  r    histogram
 0  16    (37,10,25,15, 6,40)
 1  17    (65,19,10, 4,12,23)
 2  14    ( 0, 2,60,21,12,38)
 3  15    ( 0,85, 4, 6,10,28).
```

Direct determinant elimination and sparse operator multiplication agree:

```text
T_rho x_r^(5) = x_(r+4)^(5).                          (1.2)
```

## 2. The output is genuinely 133-state

Put `n=r+4`, let `beta_n` be the assignment optimum of `H_n`, and let
`C_r(s)` be the twelve columns complementary to `G_r(s)` inside all columns
of `H_(r+4)`.  If `B_r(s)` is the last-four-row minor on `C_r(s)`, define

```text
ell_rho[s]
 = q^(ord_ass B_r(s)+a_r(s)-beta_(r+4))
   q^(-ord_ass B_r(s)) det B_r(s) mod q^5.            (2.1)
```

Laplace expansion in the last twelve rows gives the exact identity

```text
q^(-beta_(r+4)) H_(r+4) = ell_rho x_r^(5) mod q^5.   (2.2)
```

The earlier 84 standard states are insufficient at this precision.  At
core order `r=8`, their output is `1+q^4`, whereas the direct normalized
determinant `H_12` is `1`.  Degree-four terms with `E!=empty` supply the
missing cancellation.  This is the first strict counterexample in the
stable range starting at `r=7`.

For the full family, the numbers of nonzero output coordinates and their
canonical hashes are

```text
rho  terms  SHA-256
 0    16    b28153aa09746e79afaa1eb5bdca7a52568116733b5504a74df75179a43c7daf
 1    10    2d095997852421e8256d87247e0992e5cf3cc91380dc6153372ab3b1459d4042
 2     6    a35219ab6b9b8beb98ea11f84ca9c7a084b48404bc1b30718e1b61a5d208b5c8
 3    37    84302f0e2e4af0702192722fc124a57bf4ac0b90735ab324d0c588cc306f2dd5
```

## 3. All-order return identity

For fixed residue, `C_r(s)=({0,1,2}xK minus E) union H` is independent of
`r`.  Shifting its four row blocks by four preserves binary support and
multiplies every determinant term by the same monomial
`q^(4 sum_(m,k in C_r(s)) m)`.  The normalized boundary series is therefore
periodic.  Adding this boundary-base increment to the certified support-age
increment for `a_r(s)` removes the state-dependent column sum.  The same
quantity is the assignment-base increment of `H_(r+4)`.  Hence (2.1) is
constant in each residue, not merely equal in two scanned periods.

Combining this fact with the proved all-order 133-state coefficient closure
gives, for every `j>=0`,

```text
q^(-beta_(r+4+4j)) H_(r+4+4j)
  = ell_rho T_rho^j x_r^(5) mod q^5.                  (3.1)
```

The checker verifies (2.2), the next direct determinant, and the one-step
return independently at every anchor.  It uses 64 internal residual digits
for the large determinants and exposes only the exact five-digit result.

## 4. Nonvanishing outcome

The four normalized anchor outputs are

```text
rho=0: 1,
rho=1: 1+q^4,
rho=2: q^4,
rho=3: q^2.
```

For residues zero, one, and three the full vector and output are fixed by
the return operator, proving nonvanishing in those three progressions.
For residue two,

```text
T_2 x_14^(5) = q x_14^(5) mod q^5,
ell_2 x_14^(5) = q^4,
ell_2 T_2 x_14^(5) = 0 mod q^5.                       (4.1)
```

Thus the first returned determinant, `H_22`, is already invisible through
relative degree four.  The whole 133-vector becomes zero after four returns.
This is a precision obstruction, not a claim that `H_22` or later
determinants vanish.  Precision six (or a renormalized/unbounded valuation
recurrence) is the earliest missing field for the residue-two progression.

## 5. Status

```text
133-dimensional normalized anchor vectors                 CONSTRUCTED;
output functionals recovering normalized H_n mod 2        CONSTRUCTED;
84-state precision-five output                              REFUTED;
exact return identity ell_rho T_rho^j x_r                 PROVED;
rho=0,1,3 all-order fixed-precision nonvanishing           PROVED;
rho=2 first returned output H_22 mod q^5                      ZERO;
fixed precision all-order nonvanishing                    REFUTED;
next required residue-two field                    PRECISION >=6;
BinaryDoubleHasseStrictness                                  OPEN;
Masullo 940-page material                    EXCLUDED_FALSE_PROOF;
Schanuel                                             NOT CLAIMED.
```

Fast contract check:

```powershell
python computations/check_a2_z1_precision5_anchor_return_audit.py
```

Independent reconstruction (about six minutes on the current machine):

```powershell
python computations/check_a2_z1_precision5_anchor_return_audit.py --recompute
```
