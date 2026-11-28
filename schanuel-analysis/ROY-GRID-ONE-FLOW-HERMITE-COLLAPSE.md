# Roy grid: one-flow Hermite collapse

Date: 2026-11-28

## 0. Verdict

At the target point `x=log 2`, the Roy indices `(m,k)` are not two
independent arithmetic directions.  If

```text
D=partial_Z+W partial_W,
q_(m,k)=(D^kP)(mx+y,3*2^m),
```

then all entries are Hermite samples of the single exponential polynomial

```text
f(t)=P(y+t,3 exp(t)):
q_(m,k)=f^(k)(mx).                                      (0.1)
```

Thus the surviving height problem is a primitive confluent-Hermite/Krylov
conditioning problem.  Counting `m` and `k` as independent transverse
multiplicities double-counts the same one-parameter flow.

```text
ROY_GRID_TWO_INDEPENDENT_FLOWS:              FALSE_AT_TARGET
ONE_FLOW_HERMITE_IDENTITY:                   PROVED
FULL_RECTANGULAR_REAL_SAMPLING_MAP:          INJECTIVE
GENERIC_HADAMARD_CRAMER_BOUND:               SUPERCRITICAL
PRIMITIVE_SMITH_PLUCKER_PIVOT_BOUND:         OPEN
SCHANUEL_PROVED:                             FALSE
```

## 1. Exact flow identity

The invariant derivation has flow

```text
exp(tD)P(Z,W)=P(Z+t,exp(t)W).                          (1.1)
```

Since `D` commutes with its flow, putting `Z=y`, `W=3`, `t=mx` and
`exp(x)=2` gives

```text
(exp(mxD)D^kP)(y,3)
  =(D^kP)(y+mx,3 exp(mx))
  =(D^kP)(y+mx,3*2^m).                                (1.2)
```

This proves (0.1).  Algebraically, the orbit operator

```text
T_U:P(Z,W) |-> P(Z+U,2W)
```

commutes with `D`, but it becomes `exp(UD)` only after evaluation at the
analytic condition `exp(U)=2`.  A polynomial relation `G(U,V)=0` does not
by itself turn this analytic identity into a polynomial identity in
`Q[U,V]/(G)`.

## 2. The exact sampling matrix

Write

```text
P(Z,W)=sum_(0<=i<=A,0<=j<=B) p_(i,j) Z^i W^j.
```

Changing from `Z^i` to `(Z-y)^i` is triangular.  Apart from the harmless
nonzero factors `3^j`, the coefficient-to-sample matrix for the rectangle
`0<=m<=B`, `0<=k<=A` is therefore

```text
H_(m,k),(i,j)
 = 2^(mj) sum_(0<=a<=min(i,k))
     binom(k,a) (i)_a j^(k-a) (mx)^(i-a).              (2.1)
```

It has size `(A+1)(B+1)`.  The functions

```text
t^i exp(jt),  0<=i<=A, 0<=j<=B,                       (2.2)
```

form an extended complete Chebyshev system on the real line.  Hence a
nonzero member has at most `(A+1)(B+1)-1` real zeros, counted with
multiplicity.  Vanishing of all derivatives `0,...,A` at the `B+1`
distinct points `0,x,...,Bx` would have total multiplicity
`(A+1)(B+1)`, so the square matrix (2.1) is injective for every real
`x!=0`.

This qualitative invertibility is just the real zero estimate.  It is not
the required integer-height inequality.

## 3. Why qualitative interpolation does not close the height gate

The matrix rank is

```text
n=(A+1)(B+1)=N^(1.7+o(1)),                            (3.1)
```

whereas the Roy smallness budget is `N^u=N^1.3`.  Applying Hadamard and
Cramer to an `n` by `n` matrix charges the full rank and is therefore
supercritical before any useful arithmetic cancellation.

The small cases already show that the determinant is not a plain product
of independent additive and spectral Vandermondes.  After imposing
`exp(x)=2`, exact determinants include

```text
(A,B)=(1,1):  1-2x^2,
(A,B)=(1,2):  4(4x-3)(12x^2-4x-3),
(A,B)=(2,1): -2(x^4-12x^3+12x^2-2).                  (3.2)
```

Consequently neither a tensor-product condition number nor a separate
`m`/`k` multiplicity count is valid.  What can still be smaller is the
**primitive adjacent quotient** after common determinantal contents are
removed.

## 4. Refined missing inequality

The literature boundary audit in
`SAME-P-PRIMITIVE-DIFFERENTIAL-BEZOUT-LITERATURE-BOUNDARY.md` can now be
stated more precisely.  One needs an arithmetic pivot-product theorem for
the confluent Krylov/Hermite matrix (2.1), or for its curve-conditioned
Macaulay mapping cone, of the form

```text
log primitive_adjacent_quotient
 <= O(log H(P)+K log(A+B)+A log(A+B)),                (4.1)
```

after the common polynomial divisor and Smith contents are removed.
Generic arithmetic Nullstellensatz estimates, differential prolongation
order, and raw determinant bounds do not imply (4.1).  The hypothetical
relation curve must enter through the primitive content or mapping cone;
it cannot enter by pretending that `(m,k)` supplies two independent local
directions.

## 5. Reproduction

Run

```powershell
python computations/check_roy_grid_one_flow_hermite_collapse.py
```

The checker verifies the flow identity on a symbolic bidegree `(2,2)`
polynomial, constructs (2.1), and reproduces the exact determinants in
(3.2).  It performs only constant-size symbolic calculations.
