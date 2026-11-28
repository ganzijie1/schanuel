# T4 Kummer orbit/branch-derivative determinant no-go audit

Date: 2026-11-27

## 0. Verdict

Let

```text
q(V)=a_0+...+a_d V^d,      a_d!=0,
L=log(3),                  tau=2*pi*i.                 (0.1)
```

The complete branch orbit does contain a branch-invariant rational leading
coefficient.  There are two exact formulas:

```text
q^(d)(L)=d! a_d,
Delta_tau^d q(L)=d! a_d tau^d.                        (0.2)
```

The order `d` is minimal for arbitrary degree-`d` polynomials.  The full
confluent derivative determinant and branch-evaluation determinant are

```text
det(q^(i+j)(L))_(0<=i,j<=d)
 =(-1)^(d(d+1)/2)(d!a_d)^(d+1),                       (0.3)

det((L+n tau)^j)_(0<=n,j<=d)
 =tau^(d(d+1)/2) product_(k=1)^d k!.                  (0.4)
```

Thus a rational/Tate closure exists **if** all ordinary `V`-jets through
order `d`, or all `d+1` shifted branch values, inherit the smallness.
Neither hypothesis is supplied by the current Roy packet:

1. Roy controls `D=partial_V+W partial_W`, not `partial_V`;
2. its smallness is at the chosen lift `(L,3)`, not at
   `(L+n tau,3)`, `1<=n<=d`.

Eliminating the `W` modes using only the actual Roy `D`-jets has a sharp
order much larger than `d`.  If `q(V,W)=sum_(b=0)^B p_b(V)W^b` and every
`p_b` has degree at most `d`, the unique minimum-order scalar differential
operator which returns the sum of the leading coefficients at `W=3` is
obtained from the Hermite polynomial

```text
R_(d,B)(x)=S_B(x)^d T_(d,B)(x),
S_B(x)=product_(b=0)^B(x-b),
T_(d,B)(b)=S_B'(b)^(-d).                               (0.5)
```

Here `T_(d,B)` is the unique interpolant of degree at most `B`.  Its exact
order is

```text
r_(d,B)=d(B+1)+deg T_(d,B),
d(B+1)<=r_(d,B)<=d(B+1)+B.                            (0.6)
```

For the actual orbit function

```text
g(t)=q(L+t,3 exp(t)),
```

one has

```text
R_(d,B)(d/dt)g(0)=d! sum_(b=0)^B 3^b lead(p_b).       (0.7)
```

All entries on the left are actual Roy `D`-jets, but they extend through
order `r_(d,B)`.  With the current maximal degrees

```text
d=N^(t0+o(1)),  t0=6/5,
B=N^(t1+o(1)),  t1=3/5,
```

their required order has exponent

```text
t0+t1=9/5 > t0=6/5 and > u=27/20.                     (0.8)
```

It lies outside the existing halo before coefficient height is considered.
Therefore the complete unipotent orbit does not close the current arbitrary
Roy polynomial to a pure Tate rational section with inherited smallness.

```text
BRANCH_LEADING_COEFFICIENT:                    EXPLICIT
MINIMUM_ORDINARY_OR_DIFFERENCE_ORDER:           d
ALL_SHIFTED_BRANCH_VALUES_ROY_SMALL:            FALSE_NOT_SUPPLIED
ORDINARY_V_JETS_EQUAL_ROY_D_JETS:               FALSE_FOR_B_GT_0
MINIMUM_D_MODE_ELIMINATION_ORDER:                d(B+1)+deg_T
CURRENT_ORDER_EXPONENT:                          9/5
EXISTING_D_HALO_EXPONENT:                        6/5
ROY_SMALL_BRANCH_INVARIANT_CLOSURE:              NOT_AVAILABLE
LOW_DEGREE_ONE_MODE_CONDITIONAL_SECTOR:           VALID
SCHANUEL_PROVED:                                 FALSE
```

## 1. Ordinary derivatives and the confluent determinant

For a degree-`d` polynomial, `q^(k)=0` for `k>d`.  The matrix

```text
H_q=(q^(i+j)(L))_(0<=i,j<=d)                           (1.1)
```

is zero strictly beyond its anti-diagonal, while every anti-diagonal entry
is `q^(d)=d!a_d`.  Only the reversing permutation contributes to its
determinant, proving (0.3).

The single last derivative in (0.2) is already enough to extract `a_d`; the
determinant is useful only if a full orbit orientation is required.  Their
costs differ:

```text
single derivative factorial cost:       log(d!)=O(d log d),
confluent determinant factorial cost:    (d+1)log(d!)=O(d^2 log d). (1.2)
```

Order `d` is minimal.  For `r<d`, the `r`-jet map on degree-`d`
polynomials has a nonzero kernel containing `(V-L)^(r+1)V^(d-r-1)` over
the universal translation ring.  Adding this kernel element changes the
leading coefficient but not the first `r` jets.  Equivalently,
`Delta_tau^r V^d` still has positive degree `d-r` in `L`.

The discriminant or `Res(q,q')` is also translation invariant, but it does
not improve the order.  Recovering the coefficients from one local Taylor
packet requires `q,...,q^(d)`, and the resultant can vanish for a repeated
root.  The leading coefficient is the minimal universally nonzero invariant.

## 2. Finite branch differences

The exact difference identity is

```text
Delta_tau^d q(L)
 =sum_(n=0)^d (-1)^(d-n)binom(d,n)q(L+n tau)
 =d!a_d tau^d.                                        (2.1)
```

The coefficient row has integral content one and `l1` norm `2^d`; its
logarithmic combinatorial cost is `O(d)`.  Including `d!` and `tau^d` gives
`O(d log d)` logarithmic size.

Using all monomials instead gives the Vandermonde determinant (0.4), with

```text
log cost=O(d^2 log d).                                 (2.2)
```

If `d=N^(delta+o(1))`, (2.2) has power exponent `2delta`.  It is
subcritical at the synchronized low-degree cutoff `d<=H=N^(3/5+o(1))`,
because

```text
2delta<=6/5<27/20.                                    (2.3)
```

But the current arbitrary residual degree reaches exponent `t0=6/5`, for
which the determinant cost exponent is `12/5`; even the required number of
branch values is far beyond `H`.

More fundamentally, the Roy estimate at `L` does not estimate
`q(L+n tau)`.  Formula (2.1) is useful only after either all shifted values
or all ordinary derivatives through `d` are controlled.  Branch monodromy
of the Kummer object transports the period matrix; it is not an analytic
smallness theorem for the transported open matrix coefficient.

## 3. Why `D`-jets do not give the branch derivatives

Write

```text
q(V,W)=sum_(b=0)^B p_b(V)W^b.
```

Along the Roy orbit,

```text
g(t)=sum_(b=0)^B 3^b exp(bt)p_b(L+t),
g^(k)(0)=(D^kq)(L,3).                                  (3.1)
```

In contrast,

```text
partial_V^k q(L,3)=sum_b 3^b p_b^(k)(L).              (3.2)
```

There is no fixed identification of (3.1) with (3.2) when `B>0`.
Separating all exponential modes is exactly a confluent Hermite problem.

Let `R` be a polynomial in the orbit derivative.  On one mode,

```text
R(d/dt)[exp(bt)p(t)]|_(t=0)
 =sum_(j=0)^d R^(j)(b)/j! p^(j)(0).                   (3.3)
```

To return `p^(d)(0)` for every degree-at-most-`d` polynomial and every
`b=0,...,B`, it is necessary and sufficient that

```text
R^(j)(b)=0        (0<=j<d),
R^(d)(b)=d!.                                           (3.4)
```

The first conditions imply `S_B^d` divides `R`.  Writing `R=S_B^d T`, the
last condition gives `T(b)=S_B'(b)^(-d)`, proving (0.5)--(0.6).  This also
proves minimum order: every admissible `R` has that factor and the unique
interpolation residues; adding a multiple of `S_B^(d+1)` only raises its
degree.

The coefficients of `T` are rational.  Clearing them has logarithmic cost

```text
O(d B log(B+2)+B^2 log(B+2)),                          (3.5)
```

and expanding `R` has comparable `O(r log(B+r+2))` height.  At the current
scales this is already of power exponent `t0+t1=9/5`, above `u`, in
addition to the unavailable derivative order.

For a selected seed `q=D^aP_N`, (0.7) requires the original halo through
`a+r_(d,B)`.  Thus even an equality of power exponents at a restricted
cutoff would need hard finite slack for the seed offset `a`; the current
maximal-degree case has no such possibility.

## 4. Exact conditional positive sector

There is a genuine but insufficient special case.  If

```text
B=0,       d<=H,       a+d<=T0,                        (4.1)
```

then `D=partial_V` on the selected polynomial, every ordinary derivative is
an existing Roy-small jet, and (0.2)--(0.4) give a branch-invariant rational
leading coefficient with subcritical determinant cost `6/5`.

The same conclusion holds if an independent theorem supplies all ordinary
`V`-jets through `d`.  The present arbitrary polynomial does not satisfy
either hypothesis.  Selecting a low-degree or one-mode component is not
allowed without proving that it is nonzero and Roy-small on the same
certificate.

Even the optimistic bounds `d<=H` and `B<=H` give mode-elimination order of
exponent `2rho=6/5`, the full exponent of `T0`; the positive seed offset
`a` then consumes the missing finite slack.  For the actual possible
`d=N^(6/5+o(1))`, the sharper failure is (0.8).

## 5. Consequence

The orbit determinant successfully removes branch dependence only after it
has seen the complete polynomial degree and, for actual Roy jets, every
exponential `W` mode.  The complete data requirement is exactly what the
short synchronized halo was designed not to pay.

Therefore this route supplies useful exact formulas but no current terminal:

* ordinary/finite-difference closure needs `r=d` and unavailable rows;
* actual `D`-jet closure needs `r>=d(B+1)` and is supercritical;
* resultant variants need the same complete Taylor packet and may vanish;
* shifted branches do not inherit Roy smallness.

No branch-invariant rational determinant with all rows Roy-small and within
the existing `H`/`T0` windows is constructed for the arbitrary selected
polynomial.

## 6. Reproduction

Run

```text
python computations/check_t4_sixterm_kummer_orbit_derivative_determinant_nogo.py
```

The checker verifies the confluent and finite-difference determinants,
minimal difference order, exact Hermite mode-elimination polynomial and
its order, action on exponential-polynomial modes, and all exponent margins.

