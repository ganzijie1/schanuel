# Derivative-orbit analytic top exterior audit

Date: 2026-11-28

## 0. Verdict

The high-precision finite matrix and a Roy-small analytic top exterior can
be put on the same `2r` derivative-orbit columns.  Let

```text
f(z)=P(z,e^z),                 Q_h=D^hP,
D=partial_Z+W partial_W,       0<=h<n=2r.             (0.1)
```

The analytic confluent determinant is

```text
W_n(f)(z)=det(f^(i+j)(z))_(0<=i,j<n)
          =Wr(f,f',...,f^(n-1))(z).                  (0.2)
```

If `ord_0 f=nu` and `n<=nu+1`, then the columns in (0.1) are independent,
so (0.2) is not identically zero.  If `|f|<=exp(-U)` on a disk with Cauchy
margin `rho`, then on the inner disk

```text
|W_n(f)| <= exp(-nU)
  n! (2/rho)^(n(n-1)) product_(i=0)^(n-1)(i!)^2.    (0.3)
```

Thus its logarithmic loss is

```text
O(n^2 log n+n^2 |log rho|).                          (0.4)
```

For `n=2r` on the active schedule this is
`N^(6/5+o(1))`, strictly below the analytic gain
`nU=N^(39/20+o(1))`.  The derivative orbit therefore owns a nonzero
Roy-small analytic top exterior.

This does not yet prove that the finite determinant `det A_fin` has the same
small archimedean norm.  It is another nonzero coordinate of the same
abstract exterior line, and the transition ratio between the two Pluecker
coordinates remains uncontrolled.  Nonvanishing of one small coordinate
does not upper-bound the norm of the whole exterior vector.

```text
SINGLE-P ORBIT WRONSKIAN NONZERO:              PROVED UNDER EXACT ORDER
MINIMAL CONSTANT-COEFFICIENT ODE CRITERION:    PROVED
WRONSKIAN NONZERO AT z=0:                      FALSE IN GENERAL
ROY-SMALL ANALYTIC TOP EXTERIOR:               PROVED
2r INDEPENDENT P_i VERSION:                    PROVED CONDITIONALLY
IDENTIFICATION WITH FINITE A_fin PLUCKER VALUE: SAME LINE, RATIO OPEN
LITERAL T4/T2 ARCHIMEDEAN NORM TRANSFER:        OPEN
SCHANUEL PROVED:                               FALSE
```

## 1. Exact nonzero criterion for one derivative orbit

Write

```text
P(Z,W)=sum_(j in J) p_j(Z)W^j,
f(z)=sum_(j in J) p_j(z)e^(jz),                  (1.1)
```

where each `p_j` is nonzero.  The minimal constant-coefficient annihilator
of `f` is

```text
L_f=product_(j in J)(partial-j)^(deg p_j+1),
m=ord L_f=sum_(j in J)(deg p_j+1).                  (1.2)
```

The functions `f,f',...,f^(n-1)` are linearly independent exactly when
`n<=m`.  By the analytic Wronskian criterion, this is equivalent to

```text
W_n(f) not identically zero.                         (1.3)
```

An exact zero of order `nu` gives `m>=nu+1`: otherwise the first `m`
initial values would all vanish and uniqueness for (1.2) would force
`f=0`.  Hence the active assumption `n=2r<=nu+1` implies (1.3) without any
genericity hypothesis.

Equivalently, before substitution one may compute the exact polynomial

```text
H_(P,n)(Z,W)=det(D^(i+j)P)_(0<=i,j<n).              (1.4)
```

Since `e^z` is transcendental over `C(z)`, (1.3) is equivalent to
`H_(P,n)!=0` in `C[Z,W]`.  Formula (1.4) is a finite symbolic certificate.

## 2. Exact-order does not select a fixed evaluation point

The origin is usually the wrong confluent point.  If `ord_0 f=nu`, then
the first row of (0.2) is zero at zero whenever `nu>=n`.  Therefore

```text
W_n(f)(0)!=0  iff  nu=n-1                         (2.1)
```

under the active condition `nu>=n-1`.  At the boundary `nu=n-1`, the
Hankel matrix is anti-triangular and

```text
W_n(f)(0)=(-1)^(n(n-1)/2) (f^(n-1)(0))^n.          (2.2)
```

A concrete counterexample is

```text
f(z)=(e^z-1)^2,
W_2(f)(z)=-2e^z(e^z-1)^2.                           (2.3)
```

The two derivative columns are independent and the Wronskian is not the
zero function, but `W_2(f)(0)=0`.  Thus the old exact-order node cannot be
silently reused as the analytic top-exterior point.  A point in the inner
disk outside the discrete zero set exists, but a quantitative lower bound
or a prescribed algebraic point requires a separate zero-avoidance theorem.

Without the exact-order assumption even nonvanishing fails: for `f=e^z`,
the columns `f,f'` coincide and `W_2=0`.

## 3. Roy-smallness bound

Assume

```text
sup_(|z|<=R)|f(z)|<=epsilon=exp(-U)
```

and evaluate on `|z|<=R-rho`.  Cauchy's inequality gives

```text
|f^(k)(z)|<=k! rho^(-k) epsilon.                    (3.1)
```

For every permutation `sigma`, the corresponding determinant term in
(0.2) has total derivative order

```text
sum_i(i+sigma(i))=n(n-1).                            (3.2)
```

Using

```text
(i+j)!<=i!j!2^(i+j),                                (3.3)
```

and summing the `n!` Leibniz terms proves (0.3).  This is a genuine top
exterior estimate: the leading smallness is `epsilon^n`, not one copy of
`epsilon`.

It also shows the limitation.  Equation (0.3) bounds the analytic
functional

```text
ell_an(wedge_(h<n) Q_h)=W_n(f)(z).                  (3.4)
```

The finite high-precision construction instead bounds or evaluates

```text
ell_fin(wedge_(h<n) Q_h)=det A_fin.                 (3.5)
```

Both are coordinates of the same one-dimensional exterior line generated
by the same ordered columns, but

```text
ell_fin/ell_an                                      (3.6)
```

is a condition/Pluecker ratio.  Neither exact-order independence nor
Cauchy smallness bounds (3.6).  The repeated-T2 attachment multiplies this
issue by its finite lattice index; it does not remove it.

## 4. Independent polynomials are different

For `n` independently selected exponential polynomials

```text
f_a(z)=P_a(z,e^z),       1<=a<=n,                   (4.1)
```

the natural determinant is

```text
W(f_1,...,f_n)=det(f_a^(i))_(0<=i<n,1<=a<=n).       (4.2)
```

It is not a Hankel determinant.  It is nonzero identically exactly when the
`f_a` are linearly independent.  If
`sup |f_a|<=epsilon_a`, Cauchy gives the sharper bound

```text
|W(f_1,...,f_n)|
 <=n! product_a epsilon_a
       product_(i=0)^(n-1)(i!) rho^(-n(n-1)/2).     (4.3)
```

This route does not inherit the single-`P` exact-order proof of
independence.  It needs an independent Roy selection theorem and a common
finite T4 matrix for all `P_a`.  Conversely, the single-`P` route gets
independence for free from its distinct derivative orders, but uses
derivatives through order `2n-2` in (0.2).

## 5. Remaining theorem

The analytic rank/smallness gate is closed.  The remaining statement is a
metric comparison, not another Wronskian theorem:

```text
FiniteAnalyticPlueckerComparison:
  put ell_an and the actual two-channel ell_fin on one labelled integral
  determinant line;
  bound the transition ratio (3.6), including F_L, the orbit Smith index,
  and the repeated-T2 metric;
  retain the same line through the relation/conormal/four-face chain map
  and the product formula.
```

Without this comparison, the small analytic coordinate cannot be promoted
to a small norm for the literal finite `A_fin` endpoint.

## 6. Reproduction

Run

```powershell
python computations/check_t4_derivative_orbit_analytic_top_exterior.py
```

The checker verifies the minimal-annihilator criterion on an exact-order
packet, the dependent-orbit and origin-vanishing counterexamples, the
single-orbit and independent-column Wronskian formulas, and the exact
Cauchy multiplier in (0.3).
