# Literal Sylvester endpoint for the corrected two-logarithm criterion

Date: 2026-11-26

## 0. Verdict

The first corrected resultant in `LOW-TRDEG-RESULTANT-OBJECT.md` can be
emitted as a completely labelled finite matrix.  It is constructed **after**
the Waldschmidt--Roy vector has been chosen, and therefore neither asserts nor
uses a lower singular-value bound on the full Roy coefficient lattice.

The resulting endpoint is a genuine same-object theorem:

```text
Roy coefficient vector c_N
  -> the same polynomial P_N
  -> Q_m(U,V)=P_N(mU+V,3*2^m)
  -> Syl_V(G,Q_m)
  -> A_m(U)=det Syl_V(G,Q_m).
```

It is nonzero, and its value at `U=log 2` contains the selected Roy-small
value as one literal branch factor.  This closes the previously unissued
matrix/object part of the corrected endpoint.  It does **not** close its
arithmetic lower-bound part.

## 1. Data and the deterministic specialization

Put

```text
x=log 2,  y=log 3.
```

Under the two-logarithm contradiction hypothesis, fix a primitive irreducible

```text
G(U,V)=sum_(i=0)^d g_i(U)V^i in Z[U,V],
G(x,y)=0,  d=deg_V G>=1.
```

Let

```text
P(Z,W)=sum_(0<=a<=A,0<=b<=B)c_(a,b)Z^aW^b !=0
```

be the actual Waldschmidt--Roy polynomial.  Among the `B+1` distinct integers

```text
w_m=3*2^m,  0<=m<=B,
```

at least one makes `P(Z,w_m)` nonzero: a nonzero coefficient of `P` as a
polynomial in `Z` has `W`-degree at most `B`.  Define `m(P)` to be the least
such `m`, and put

```text
R_m(T)=P(T,w_m),
Q_m(U,V)=R_m(mU+V)=P(mU+V,w_m).                (1.1)
```

This makes the endpoint a deterministic function of the same coefficient
vector `c`; there is no independently selected auxiliary polynomial.

## 2. The literal based matrix

Write `e=deg_V Q_m=deg R_m`.  For `e>0`, define the `(d+e)` square Sylvester
matrix `S_m(U)` as follows.

```text
columns: V^(d+e-1), V^(d+e-2), ..., 1;
rows 0,...,e-1: coefficient rows of V^(e-1-r)G(U,V);
rows e,...,e+d-1: coefficient rows of V^(d-1-s)Q_m(U,V).
```

For `e=0`, use the standard constant-polynomial endpoint
`A_m(U)=Q_m(U)^d`.  In every case set

```text
A_m(U)=det S_m(U)=Res_V(G,Q_m) in Z[U].        (2.1)
```

Here the first equality for `e=0` means the declared one-by-one/resultant
convention, rather than an empty Sylvester display.  Every entry is an
explicit integral linear expression in the coefficients of `G` or in the
same Roy vector `c`.  The determinant is degree `d` in `c`; it is deliberately
not a linear relation operator.

## 3. Nonvanishing theorem

### Theorem 3.1

For the `m=m(P)` above,

```text
A_m(U) != 0 in Z[U].                            (3.1)
```

### Proof

If the resultant vanished, irreducibility of `G` would give
`G | Q_m` in `Q[U,V]`.  In the function field of the curve `G=0`, the element

```text
T=mU+V
```

would then satisfy the nonzero polynomial `R_m(T)=0` with
`R_m in Z[T]`.  Hence `T` would be algebraic over `Q`.  At the selected
complex point it becomes

```text
T(x,y)=mx+y=log(2^m 3).
```

This number is nonzero and transcendental: if it were nonzero algebraic,
Hermite--Lindemann would make its exponential transcendental, whereas its
exponential is the algebraic number `2^m 3`.  This contradiction proves
(3.1).  Notice that no algebraic independence of `x,y` was used.

## 4. The Roy-small factor is retained literally

The leading coefficient `g_d(x)` is nonzero.  Indeed `g_d` is a nonzero
integer polynomial and `x=log 2` is transcendental.  If
`v_0=y,v_1,...,v_(d-1)` are the roots of `G(x,V)` with multiplicity, the
Poisson formula gives

```text
A_m(x)=g_d(x)^e product_(s=0)^(d-1)Q_m(x,v_s),
Q_m(x,v_0)=P(mx+y,3*2^m).                     (4.1)
```

Thus if the actual Roy family supplies

```text
|P(mx+y,3*2^m)| <= delta_N,
```

then

```text
|A_m(x)|
 <= |g_d(x)|^e delta_N
    product_(s=1)^(d-1)|P(mx+v_s,3*2^m)|.     (4.2)
```

All factors other than `delta_N` have elementary coefficient bounds.  If
`H=max|c_(a,b)|`, then, for a constant `C_G>=1`,

```text
log max_(s>=1)|P(mx+v_s,3*2^m)|
 <= log H+log((A+1)(B+1))
    +A log(C_G(m+1))+B(m log 2+log 3).         (4.3)
```

The coefficients of `Q_m` obey the same scale.  The literal Sylvester
determinant consequently has

```text
deg_U A_m <= d A+e deg_U G,
log H(A_m)
 <= O_G(log H+A log(m+2)+Bm+ A log(A+2)).      (4.4)
```

For the original parameters this is `O_G(N^1.2 log N)`.  On the epsilon
production track `A=N`, `B=N^epsilon`, `m<=B`, it is
`O_G(N log N+N^(2epsilon))`, strictly below
`N^(1+3epsilon/8)` for `0<epsilon<8/29`.  Therefore (4.2) preserves the Roy
gain with a strict upper-bound margin.

## 5. Why this endpoint avoids the full-lattice contradiction

Let `Lambda_Roy` be the full coefficient lattice.  The map

```text
c |-> Q_m
```

is integral and linear, but

```text
c |-> A_m=Res_V(G,Q_m)
```

is homogeneous of degree `d`.  It is evaluated only on the already supplied
small vector `c_N`.  No assertion of the form

```text
sigma_min(S_N)>=exp(-o(N^u))
```

is made for the scalar Roy sampling matrix or the actual relation operator.
Accordingly, the Waldschmidt--Roy near-kernel is retained rather than
contradicted.  This is consistent with
`OM3-ACTUAL-RELATION-MAP-TYPE-AND-GRAM-AUDIT.md`.

## 6. Exact remaining obstruction

The integral coefficient vector of `A_m` is nonzero, so its coefficient norm
is at least one.  That fact does not lower-bound `|A_m(log 2)|`.  The small
quantity in (4.2) is one transcendental evaluation functional; it does not
make the coefficient vector small.

Collecting many such resultants also does not by itself solve this problem.
Taylor translation is unipotent, but only its zeroth column is controlled by
(4.2); Hadamard then pays the complementary minors and restores a
degree-times-height cost.  This is precisely the theorem-level barrier in
`SIMULTANEOUS-RESULTANT-ONE-FUNCTIONAL-BARRIER.md`.

Hence the earliest still-unissued supplier is now:

> **Structured resultant maximum-type lower bound.**  For the literal family
> `(S_m,A_m)` arising from one Roy-small `P_N` and the fixed curve `G`, prove a
> nonzero simultaneous ideal/determinant lower bound at `x=log 2` whose total
> cost is
> `O_G(log H(Q_m)+deg_U(A_m) polylog N)`, not their product.

Equivalently, one may emit several independent Roy-controlled functionals or
prove complementary-minor compression on this same labelled Sylvester
family.  Current one-variable transcendence measures and ordinary Bezout
bounds have a degree-times-height cost and are supercritical throughout the
Roy region.

## 7. Status

```text
ACTUAL ROY VECTOR RETAINED                         = YES
DETERMINISTIC SPECIALIZATION m(P)                 = EMITTED
LITERAL LABELLED SYLVESTER MATRIX                 = EMITTED
NONVANISHING WITHOUT ALGEBRAIC INDEPENDENCE       = PROVED
ROY-SMALL SELECTED-BRANCH FACTOR                  = PROVED
FULL-LATTICE SIGMA_MIN                            = NOT USED / IMPOSSIBLE
COEFFICIENT-NORM TO ANCHORED-VALUE LOWER BOUND    = NOT IMPLIED
MAX-TYPE STRUCTURED RESULTANT LOWER BOUND         = OPEN
TWO-LOGARITHM SCHANUEL CASE                       = OPEN
SCHANUEL                                          = NOT CLAIMED
```

## 8. Reproduction

Run

```powershell
python computations/check_corrected_eaac_literal_sylvester_endpoint.py
```

The checker uses small exact symbolic matrices only.  It verifies the row
convention, determinant/resultant identity, split-branch factorization,
line-curve nonvanishing regression, degree-`d` homogeneity in the actual Roy
vector, and all status anchors.

