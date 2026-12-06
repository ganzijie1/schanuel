# The explicit `L=4` Smith filtration closes after eight lifts

Status: exact finite-field certificates at two primes for the explicit
total-degree staircase of Note 1027.  A formal Schur-complement reduction
reproduces the old full block-Toeplitz answers for `L=2,3` and makes the
complete `L=4` calculation feasible.  This remains finite-degree evidence;
it is not an all-`L` determinant theorem.

## 1. One large elimination instead of eight large Toeplitz eliminations

Write the parity-normalized central minor as in Note 1026,

```text
A(t)=A_0+t A_1+...+t^L A_L.
```

Choose pivot rows `P` and pivot columns `C` of `A_0`, and use the
complementary rows and columns to write

```text
A(t) = [ B(t)  E(t) ]
       [ C(t)  D(t) ],                              (1.1)
```

where `B(0)` is invertible.  Multiplication on the left and right by block
unitriangular matrices over `F_p[[t]]` gives

```text
A(t) ~ diag(B(t),S(t)),
S(t)=D(t)-C(t)B(t)^(-1)E(t).                       (1.2)
```

These operations are invertible over the power-series ring, so they
preserve every local Smith exponent.  The constant term of `S` is zero and
its size is the leading defect.  Put `S(t)=tR(t)`.  The positive Smith
exponents of `A` are exactly one plus the Smith exponents of `R`.

There is no numerical series inversion in the checker.  It computes
`X(t)=B(t)^(-1)E(t)` recursively:

```text
X_0 = B_0^(-1) E_0,
X_n = B_0^(-1)(E_n-sum_(1<=g<=min(L,n)) B_g X_(n-g)),
S_n = D_n-sum_(0<=g<=min(L,n)) C_g X_(n-g).       (1.3)
```

The only large inverse is `B_0`.  All subsequent Toeplitz blocks have size
the leading defect rather than the full central row count.  Lemma 2.1 of
Note 1026 applied to `R` proves that this gives precisely the same coupled
filtration as the full Toeplitz matrix, not an approximation to it.

As a regression check, (1.3) reproduces exactly

```text
L=2: d=(12,8,8,0),
L=3: d=(42,28,26,13,2,0).                         (1.4)
```

## 2. The complete `L=4` answer

The explicit graded staircase has `2012` columns.  At both primes

```text
p=1000003, 1000033
```

the coefficient ranks are

```text
rank(A_0),...,rank(A_4) = 1922,1767,1202,473,75. (2.1)
```

The full coupled residual dimensions are

```text
d_1,...,d_9 = 90,72,70,53,35,18,9,3,0.          (2.2)
```

Therefore the positive local Smith exponents have multiplicities

```text
nu=1:18, nu=2:2, nu=3:17, nu=4:18,
nu=5:17, nu=6:9, nu=7:6, nu=8:3.                (2.3)
```

In particular

```text
ord_t det A(t) = sum_m d_m = 350.               (2.4)
```

Since the residual reaches zero, the fixed `2012 x 2012` integer minor is
nonzero in each audited characteristic and hence over characteristic zero.
This extends the explicit finite certificates of Note 1027 from `L<=3` to
`L=4`.

## 3. Fixed-shell vertical jets are not the coupled filtration

Notes 1034--1036 study only the fixed `q0=1` collision shell.  For `L=4`
its first vertical jet leaves dimension `2L-3=5`, and the next vertical jet
is injective, so its fixed-shell residual becomes zero.  In contrast, the
honest central Smith filtration has

```text
d_2=72,  d_3=70.                                 (3.1)
```

Thus successive vertical jets on each shell do not compute the Smith
layers: after two vertical jets the chosen shell is zero, while seventy
coupled chains remain.  Their corrections use other leading shells,
exactly the cancellation excluded by a fixed-shell calculation.  A direct
sum of the fixed-shell complexes therefore cannot prove the determinant.

The data do not yet support a uniform recurrence.  The nonzero exponent
supports for `L=2,3,4` end at `3,5,8`, while their multiplicity lists are

```text
L=2: 4,0,8;
L=3: 14,2,13,11,2;
L=4: 18,2,17,18,17,9,6,3.                       (3.2)
```

Neither a fixed shift nor adding a bounded collection of vertical edge
strands takes one list to the next.  This does not rule out a more global
boundary-path recursion; it rules out using the fixed-shell jet pattern as
that recursion.

## 4. What remains

The calculation proves the explicit central minor for one more degree, but
the required all-degree statement is still open.  A uniform proof must
construct the Schur complement (or an equivalent boundary module) without
first inverting the `rank(A_0)` pivot block, and prove that its Toeplitz
residual eventually vanishes.  The useful new constraint is that such a
model must permit cross-shell corrections through at least eight levels at
`L=4`.

## 5. Verification

Run

```text
python tools/check-lambda-smith-fast-lifts.py 2 3 --primes 1000003 1000033
python tools/check-lambda-smith-fast-lifts.py 4 --primes 1000003 1000033
```

The first command checks agreement with the old full-Toeplitz data.  The
second constructs the same explicit staircase at both primes, performs the
formal Schur reduction (1.3), and verifies (2.1)--(2.4).
