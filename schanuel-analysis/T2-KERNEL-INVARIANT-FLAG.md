# T2 kernel invariant flag and hyperbolic Plucker line

Date: 2026-11-25

## 1. Exact constant flag

Use the fixed eight-dimensional kernel basis from
`T2-WEIGHTED-KERNEL-BLOCK-AUDIT.md`.  The corrected kernel transfer `N_e`
contains the fixed two-plane

```text
W=span(w_1,w_2),
w_1=(-3,0,1,0,0,0,1,0)^T,
w_2=(0,0,0,3,-3,1,0,1)^T.                           (1)
```

It satisfies

```text
N_e W=W C_4(e)                                      (2)
```

identically.  Here

```text
C_4(e)=1/(6e^2-18e+13) *
 [18e^3-66e^2+78e-29       -6(3e^2-6e+2)
  18(e-1)^4                -(18e^3-42e^2+30e-7)].   (3)
```

Its characteristic polynomial is the fourth moving quadratic of the
corrected spectral audit.  Its pointwise limiting roots are
`-2+-sqrt(3)`, so this is the unique pointwise hyperbolic kernel block in the
constant flag.  These are not BT exponents: after the correct difference
gauge the exponential roots are `-5+-2sqrt(6)`; see
`T2-SIX-CHANNEL-AMPLITUDE-AUDIT.md`.

There is moreover a constant rational basis `T`, with `det T=-4`, in which

```text
T^(-1)N_eT =
 [C_4(e)  E_2(e) E_1(e) E_3(e)
  0       C_2(e) 0      0
  0       0      C_1(e) 0
  0       0      0      C_3(e)].                    (4)
```

The subscripts refer to the four nonconstant quadratic factors.  Thus the
six-dimensional quotient by `W` splits into three fixed two-dimensional
blocks.  Formula (4) is an exact block flag, not a block diagonalization:
the three extension blocks `E_i(e)` into `W` are nonzero.

The basis is obtained from one element of the common quotient commutant.  It
has three rational eigenvalues `3/2,1/2,-3/2`, each with a two-dimensional
eigenspace.  The checker verifies (4) symbolically for general `e`, rather
than extrapolating it from sample matrices.

## 2. Weighted covariant plane

For the proposed weight matrix `D_e`, put

```text
What_e=D_e^(-1)W.
```

Then (2) is exactly equivalent to

```text
Nhat_e What_e=What_(e-2) C_4(e).                    (5)
```

Hence `wedge^2 What_e` is a genuine parameter-dependent invariant Plucker
line.  Its Euclidean area is explicit:

```text
||wedge^2 What_e||_2^2=220/e^10.                    (6)
```

Also

```text
det C_4(e)=(6e^2-6e+1)/(6e^2-18e+13).               (7)
```

For `e>=6`, the exact identity

```text
e(6e^2-18e+13)
 -(e-2)(6e^2-6e+1)=2                                (8)
```

gives

```text
det C_4(e)<e/(e-2).
```

After normalizing the source and target Plucker vectors using (6), the local
gain therefore satisfies

```text
g_e
 =det C_4(e) e^5/(e-2)^5
 <(e/(e-2))^6.                                      (9)
```

Along a parity chain, (9) telescopes:

```text
product g_e <(e_top/e_bottom)^6.                    (10)
```

Thus the complete expanding/contracting pair on this actual invariant
two-plane costs only polynomial area growth.  Charging the expanding root
alone would be incorrect.

## 3. Formal slope ledger

The other three diagonal blocks have roots tending to `1`.  Their determinant
lines also have zero exponential slope.  If `a_i(e)x^2+b_i(e)x+c_i(e)` is
the corresponding quadratic, exact shifted-polynomial inequalities prove

```text
c_i(e)/a_i(e)<(e/(e-2))^k_i,
(k_1,k_2,k_3,k_4)=(3,2,3,1).                        (11)
```

Therefore all four **internal two-area lines** in (4) have BT exponential
slope zero and polynomial products.  This does not yet give the slopes of
all cross-block exterior directions.  In particular, (4) retains the three
extensions into the hyperbolic block.

This is the precise improvement over the raw `8 x 8` norm: the local
`Theta(e^2)` exterior norm contains one explicitly controlled invariant
Plucker line, while the unresolved growth is confined to three `2 x 2`
difference-Sylvester extensions and cross-wedges.

## 4. Relation to the actual cap-generated state

The invariant plane (1) is **not** the actual post-defect graph plane.  Exact
checks for every recorded post-defect and recovered graph state with
`5<=B<=12` give

```text
rank[W,Z_B]=4.                                       (12)
```

Thus the two planes are transverse.  In the constant flag basis `T`, the
first two coordinates of every sampled `Z_B` have rank two, so the sampled
actual plane has a full hyperbolic coordinate component.  These finite checks
do not prove the statement for all `B`.

More importantly, full coordinate projection is not yet an autonomous
hyperbolic quotient.  The extension blocks in (4) feed all three near-unipotent
blocks into `W`.  Consequently one cannot replace the actual plane evolution
by `C_4(e)`, nor use (10) alone to bound the full cap-to-bottom product.

What is now usable is narrower:

1. an exact low-growth invariant Plucker line exists;
2. all internal block determinant lines have polynomial products;
3. the actual sampled graph planes do not miss the hyperbolic coordinates;
4. all remaining coupling is explicitly localized in three extension blocks.

## 5. Rational splitting is impossible; revised next lemma

Write (4) as a first block row over three diagonal quotient blocks.  The
subsequent all-order audit proves that none of the three equations

```text
C_4(e)X_i(e)-X_i(e-2)C_i(e)=E_i(e)                  (13)
```

has a solution in `Q(e)^(2x2)`.  This is a complete pole-orbit and infinity
obstruction, not a bounded ansatz exclusion; see
`T2-KERNEL-SYLVESTER-ALL-ORDER-THEOREM.md`.

The revised next lemma must therefore avoid rational splitting: directly
control the actual graph-plane Plucker evolution or construct a nonrational
gauge with a proved quantitative product bound.  Independently, one must
prove for every `B` that the cap-generated state has the required nonzero
projection.  The unique all-order formal Laurent gauge is not enough because
no convergence or summability estimate is presently proved.

## 6. Checker

`computations/t2_kernel_invariant_flag.py` verifies exactly:

1. the constant plane (1) and action (3);
2. the general-parameter block support (4) and assignment of all four
   corrected quadratic factors;
3. the area formula (6), determinant identity (7), and telescoping bound
   (9)--(10);
4. the four determinant-line polynomial powers in (11).

It reports `full_kernel_rational_splitting=False` deliberately.  The finite
actual-state transversality checks use the existing exact graph-state
reproducer and are evidence only on `5<=B<=12`.
