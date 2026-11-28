# Canonical B/R extension-class solver

Date: 2026-11-26

## Verdict

For the canonical labelled splitting in
`T4-CANONICAL-HOMOLOGY-MATCHED-CORE.md`, write

```text
d_L = [ d_P       0 ]
      [ C_lower  d_K].
```

With the sign convention induced by the lower triangular shears, the
extension is split precisely when

```text
C_lower = d_K H1 - H0 d_P.                         (1)
```

The exact single-window results are:

| face | q | solution over Q | solution over Z | evaluation condition |
|---|---:|---:|---:|---:|
| B | 1 | yes | yes | automatic |
| B | 2 | yes | yes | automatic |
| R | 1 | yes | no | automatic |
| R | 2 | yes | no | automatic |

Thus the canonical coupling is not a rational extension obstruction.  The R
coupling is, however, a genuine integral two-primary obstruction.  B has no
such obstruction in either audited window.

## 1. Canonical integer coordinates

Let `s1,s0` be the labelled sections and `H,J0` the canonical quotient maps.
The kernel bases used here are

```text
b1=(I-s1 H){extra source labels},
b0=(I-s0 J0){extra target labels}.
```

Their submatrices on the extra labels are identity matrices.  They are
therefore integral canonical coordinates, not RREF or nullspace complements.
In these coordinates the checker verifies exactly

```text
d_L b1 = b0 d_K,
d_L s1 = s0 d_P + b0 C_lower.
```

## 2. Rational criterion

For a two-term complex, (1) has a rational solution exactly when the induced
map from `H1(P)=ker(d_P)` to `H0(K)=coker(d_K)` vanishes.  If `L_K` is a left
nullspace matrix for `d_K` and `Z_P` is a kernel matrix for `d_P`, this is

```text
L_K C_lower Z_P = 0.                               (2)
```

The checker obtains zero in all four cases.  Their projection matrix shapes
are B1 `1x2`, B2 `1x4`, R1 `4x2`, and R2 `4x4`.

## 3. Integral result and minimal obstruction

Vectorizing (1) columnwise gives

```text
[I tensor d_K  |  -d_P^T tensor I] (vec H1,vec H0) = vec C_lower.  (3)
```

For B, exact row-Hermite-normal-form lattice membership proves that the
right-hand side belongs to the integral image for q=1 and q=2.

For R, reduction of (3) modulo 2 gives:

| q | rank of coefficient matrix | rank after adjoining RHS |
|---:|---:|---:|
| 1 | 99 | 100 |
| 2 | 169 | 170 |

The rank jump is one in each case.  This is already a minimal scalar-field
witness: one mod-2 compatibility equation annihilates every possible shear
but takes value one on `C_lower`.  Hence no integral R solution exists.

## 4. Evaluation

The evaluation restriction to the canonical kernel target is identically
zero:

```text
epsilon_K = epsilon_literal b0 = 0.
```

Consequently `epsilon_K H0=0` holds for every solution; it adds no further
constraint over either Q or Z.

## 5. Naturality boundary

The coupling `C_lower` itself is already proved natural under the repaired
`q=1 -> q=2` transition.  That does **not** imply that independently chosen
solutions `(H1,H0)` can be chosen naturally.  The simultaneous affine system
for a commuting family of nullhomotopies is not certified by this lightweight
checker and remains **OPEN** over Q and Z.  In particular, the separate B
integral solutions must not yet be used as a natural windowwise cancellation.

## Checker

Run:

```text
python computations/t4_canonical_extension_class_solver.py
```

It reconstructs the canonical coordinates, checks (2), proves B integral
lattice membership, proves the R mod-2 rank obstruction, and verifies the
evaluation condition.  It emits
`T4_CANONICAL_EXTENSION_CLASS_SOLVER=PASS`.
