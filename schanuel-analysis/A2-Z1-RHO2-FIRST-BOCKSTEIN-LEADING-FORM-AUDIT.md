# A=2, z=1: rho-two first-Bockstein leading-form audit

Date: 2026-11-27

## 0. Result

The variable-precision problem has a substantially smaller candidate than
the full moving 133-state window.  Put `n=4d+2` and tropically normalize the
binary double-Hasse matrix `H_n` by an optimal integral dual.  Write

```text
A_d(q)=A_(d,0)+q A_(d,1)+... over F_2[[q]].
```

For every exactly scanned `4<=d<=20`, equivalently
`18<=n<=82`, the following hold:

```text
corank A_(d,0) = d;
partial_d : ker A_(d,0) -> coker A_(d,0),
partial_d([x])=[A_(d,1)x],
```

is an isomorphism.  In the explicit bases below its matrix is the `d by d`
anti-identity.  Therefore the first-Bockstein lemma proves, separately at
every scanned order,

```text
ord_q normalized(H_(4d+2))=d,
[q^d] normalized(H_(4d+2))=1.                         (0.1)
```

Thus the audited return sequence `H_(18+4j)`, `0<=j<=16`, has valuations

```text
4,5,6,...,20
```

and leading coefficients all equal to one.  No counterexample occurs in
the scan.  This is an exact finite theorem, not yet an all-`d` theorem.

## 1. First-Bockstein lemma

Let `A(q)=A_0+qA_1+...` be an `N by N` matrix over `F_2[[q]]`.  If
`rank A_0=N-d`, choose bases of its kernel and cokernel.  Row and column
operations over `F_2[[q]]` put `A(q)` into the block form

```text
[ U+O(q)   O(q)   ]
[  O(q)    qB+O(q^2) ],
```

where `U` is invertible and `B` is the induced map
`ker A_0 -> coker A_0` defined by `A_1`.  Hence

```text
B invertible  =>  ord_q det A=d and [q^d]det A=1.      (1.1)
```

This lemma separates the unbounded valuation cocycle `d` from a degree-one
finite-field test.  It is the linear-algebra version of an odd minimal-path
certificate: the anti-identity supplies one surviving first-order route per
kernel generator and rules out cancellation at the leading degree.

## 2. Explicit scanned kernel and cokernel bases

Index columns by `(m,k)` and rows by `(j,a)`.  For `0<=i<=d-2`, put

```text
K_i = e_(4i+3,0)+e_(4i+3,1)+e_(4i+3,2),
```

and put

```text
K_(d-1)=e_(4d-2,1)+e_(4d-2,2)+e_(4d-1,2)+e_(4d+1,2).
```

The left-null basis is

```text
L_0 = {(0,0),(0,1),(1,0),(1,2),(2,0),
       (3,0),(3,1),(3,2),(4,0),(5,0),(6,0)},

L_i = {(4i+3,0),(4i+3,1),(4i+3,2),
       (4i+4,0),(4i+5,0),(4i+6,0)}       (1<=i<=d-3),

L_(d-2) = {(4d-5,0),(4d-5,1),(4d-5,2)}
           union {(j,0):4d-4<=j<=4d+1},

L_(d-1) = {(j,1),(j,2):4d-2<=j<=4d+1}.
```

Exact substitution in the scanned matrices gives

```text
A_(d,0) K_i=0,       L_i^t A_(d,0)=0,
rank A_(d,0)=12d+6-d,
L_i^t A_(d,1) K_j = 1  iff i+j=d-1.                  (2.1)
```

The formula is translation-stable when `d` increases: one interior `K_i`
and one interior `L_i` are inserted, while only the two terminal vectors
move.  This is the correct candidate all-order leading-form recurrence.

## 3. Closed dual candidate

The checker also evaluates a closed period-four dual formula.  With
`E_d=8d^2+3d-2`, write `j=4s+r`, `m=4t+h`.  Away from the explicitly listed
initial and terminal corrections, its four row bases are

```text
-8s^2+(16d+3)s+1,
-8s^2+(16d-1)s+4d+1,
-8s^2+(16d-5)s+8d+1,
-8s^2+(16d-9)s+12d,
```

and its column potentials are `-E_d` plus

```text
-8t^2+(16d+3)t-3,
-8t^2+(16d-1)t+4d-4,
-8t^2+(16d-5)t+8d-5,
-8t^2+(16d-9)t+12d-7.
```

For interior types the reduced cost depends only on
`x=s+t-d`; for example its `(r,h)=(0,0)` value before Hasse-type corrections
is `x(8x-3)`.  Thus the missing all-order proof has been reduced to a finite
residue/boundary inequality table plus the rank recurrence in (2.1), rather
than an expanding determinant calculation.  The current checker verifies
the formula exactly for `4<=d<=20`; it does not promote that finite scan to
a symbolic induction.

## 4. Residual-window evidence

Independent 64-bit determinant reconstruction of the 133-state orbit gives
the first relative degrees where consecutive renormalized vectors differ:

```text
y_j=q^(-j)x_(14+4j),
ord_q(y_(j+1)-y_j), j=0,1,2,3:  5,14,14,18.           (4.1)
```

So the full renormalized vector is not stationary, but its disturbance is
pushed to higher relative degree after the first lift.  The Bockstein output
can remain rigid even while those higher coordinates change.  Equation
(4.1) is finite evidence from an expensive reconstruction and is retained as
such; the fast checker does not recompute all 133 determinants.

## 5. OddMinimalPathProvider boundary

The present certificate supplies

```text
drift d_j=4+j                                      FINITE j<=16;
canonical first-order routes (anti-identity)       FINITE j<=16;
no lower output term (corank lower bound)           FINITE j<=16;
odd leading output                                  FINITE j<=16.
```

It does not yet supply the all-return fields required by
`OddMinimalPathProvider(j)`:

```text
all-d dual feasibility and optimal zero matching;
all-d proof that the displayed K_i,L_i are complete bases;
translation proof that the Bockstein is anti-identity;
an explicit pairing involution on noncanonical minimal paths
  (or the equivalent all-d block-elimination proof);
compatibility with every newly entering external 133-state source.
```

The first three fields would already prove the rho-two leading coefficient
without enumerating the external states individually.  The last field is
needed only to identify this compressed certificate with the earlier moving-
window path model.

## 6. Status

```text
first-Bockstein leading-order lemma                         PROVED;
rho=2 n=18..82 valuation d and leading coefficient one      EXACT;
largest audited return j                                      16;
counterexample in audited range                              NONE;
explicit kernel/cokernel/Bockstein pattern              CONSTRUCTED;
all-d symbolic dual and rank recurrence                       OPEN;
rho=2 all-order leading-form nonvanishing                      OPEN;
BinaryDoubleHasseStrictness                                   OPEN;
Masullo 940-page material                    EXCLUDED_FALSE_PROOF;
Schanuel                                             NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_rho2_first_bockstein_leading_form_audit.py
```

for the exact finite reconstruction.
