# Double-grid confluent transform for a rational log product

## 1. Conditional grid

Write

```text
x = log 2,   y = log 3,   c = x*y.
```

Assume, for the purpose of contradiction, that `c` is rational.  For
nonnegative integers `j,k`, introduce formal local variables `t,s` and set

```text
Y_j(t) = 2^j(1+t),
Z_k(s) = 3^k(1+s),
C_jk(t,s) = log(Y_j(t))*log(Z_k(s)).
```

With `T=log(1+t)` and `S=log(1+s)`, one has

```text
C_jk = c*j*k + j*x*S + k*y*T + T*S.              (1.1)
```

At `t=s=0`, the point `(Y_j,Z_k,C_jk)=(2^j,3^k,cjk)` is rational.  Hence
polynomial evaluation on this grid has an arithmetic lower-bound mechanism
which is unavailable without the hypothesis `c in Q`.

## 2. One-dimensional character-moment lemma

Let `Lambda={lambda_1,...,lambda_h}` be distinct nonzero rational numbers and
let `R>=0`.  The `h(R+1)` sequences

```text
n |-> lambda_i^n*n^r,       1<=i<=h, 0<=r<=R,    (2.1)
```

are linearly independent over `Q`.  Consequently, their evaluation matrix on

```text
n=0,...,h(R+1)-1
```

is invertible over `Q`.

To prove this, apply the shift operator.  Every sequence in (2.1) is killed by

```text
prod_i (E-lambda_i)^(R+1).
```

This is a recurrence of order `h(R+1)` with nonzero constant and leading
coefficients.  If a linear combination vanishes at the first `h(R+1)`
indices, the recurrence makes it vanish at every index.  The usual partial
fraction decomposition of its generating function, with distinct poles
`1/lambda_i`, then forces every polynomial coefficient to vanish.

The inverse evaluation matrix therefore gives rational linear functionals
which extract any specified character `lambda_i` and polynomial moment `n^r`
from a finite packet of values.

## 3. Two-dimensional transform

Take

```text
Lambda_2 = {2^a : 0<=a<=A},
Lambda_3 = {3^b : 0<=b<=B}.
```

Tensoring the one-dimensional evaluation matrices gives an invertible rational
matrix for the basis

```text
2^(a*j) * 3^(b*k) * j^r * k^q,
0<=a<=A, 0<=b<=B, 0<=r,q<=N.                    (3.1)
```

Thus a single rational row transformation on a sufficiently large rectangular
`(j,k)` grid simultaneously extracts every coefficient in the basis (3.1).
This is important: the transformation is global, not chosen separately for
each polynomial column.

## 4. Exact diagonalization of all monomial columns

Consider the monomial

```text
M_abn(Y,Z,C) = Y^a Z^b C^n,      n<=N.
```

After substitution of the conditional grid, (1.1) gives

```text
M_abn(Y_j,Z_k,C_jk)
 = 2^(a*j)3^(b*k)(1+t)^a(1+s)^b
   * (c*j*k + j*x*S + k*y*T + T*S)^n.            (4.1)
```

For fixed `t,s`, the last factor is a polynomial in `j,k` of degree at most
`n` in each variable.  Apply the inverse confluent evaluation matrix from
Section 3.  The row which extracts character `(2^a,3^b)` and moment
`j^0 k^0` sends (4.1) exactly to

```text
(1+t)^a(1+s)^b * (T*S)^n.                        (4.2)
```

It annihilates columns with a different character `(2^a',3^b')`.  Formula
(4.2) follows because the constant term in `j,k` of the polynomial in (4.1)
is `(T*S)^n`.

This proves a uniform version of the elementary three-point identity

```text
3*C_11 - C_21 - C_12 + c = T*S.
```

Unlike that identity, the confluent transform handles all powers `C^n` and
all finitely many characters `Y^a Z^b` at once.  It therefore removes the
previous algebraic obstruction caused by column-dependent factors
`2^(aj)3^(bk)`.

## 5. Functional nondegeneracy after the transform

The transformed functions

```text
F_abn(t,s)=(1+t)^a(1+s)^b(log(1+t)log(1+s))^n   (5.1)
```

are linearly independent for distinct triples `(a,b,n)`.  Indeed, after the
formal change `u=log(1+t), v=log(1+s)`, a relation becomes

```text
sum_(a,b) P_ab(u*v) exp(a*u+b*v)=0.              (5.2)
```

Distinct exponential characters `(a,b)` are linearly independent over the
polynomial ring `C[u,v]`; for each fixed character, the powers `(uv)^n` are
linearly independent.  Hence all `P_ab` vanish.  It follows that some finite
Taylor minor of the family (5.1) is nonzero.

This supplies the qualitative nonvanishing needed for a determinant method.

## 6. Shifted absolute-coordinate variant

To obtain analytic decay, use large base indices `J,K` and absolute local
variables:

```text
Y = 2^(J+j)+t,
Z = 3^(K+k)+s.
```

Taylor coefficients of the logarithmic increments then contain factors

```text
2^(-(J+j)*ell),   3^(-(K+k)*m).
```

For fixed Taylor cutoffs these merely enlarge the finite character sets from
`2^a,3^b` to rational characters such as `2^(a-ell),3^(b-m)`.  The same
confluent lemma still applies.  The common factors `2^(-J*ell)` and
`3^(-K*m)` provide the possible analytic smallness, while the rational grid
points have heights growing with `J,K`.

## 7. Remaining quantitative gate

The formal and algebraic parts of the double-grid construction now close:

1. conditional arithmetic centers are rational;
2. a single rational invertible transform removes all `x,y` moments;
3. the surviving formal functions are linearly independent;
4. shifted absolute coordinates offer exponential Taylor decay.

What remains is a sharp normalized determinant inequality comparing:

```text
arithmetic cost:
  grid heights + denominator of c + confluent-Vandermonde denominators
  + lcm denominators of powers of log(1+z),

analytic gain:
  powers 2^(-J*ell)3^(-K*m) selected by distinct Taylor indices.
```

The inverse confluent matrix can be avoided in the lower bound by multiplying
through by its explicit determinant; this replaces uncontrolled inverse
denominators by products of rational character differences.  A successful
parameter choice with analytic gain strictly larger than this arithmetic cost
would prove `log 2 * log 3` irrational.  No such inequality is asserted here;
it is the next concrete calculation.

## 8. Baseline budget has exactly zero margin

Large base indices alone do not create a contradiction.  This can be checked
on the subfamily

```text
F_n(t,s)
 = (log(1+t/2^J) log(1+s/3^K))^n,
0<=n<=N.
```

Use the Taylor rows `(p,q)=(n,n)`.  Since `log(1+z)^n` starts with `z^n`,
the resulting coefficient matrix is triangular and its diagonal is

```text
2^(-J*n) 3^(-K*n),       0<=n<=N.
```

Therefore

```text
abs(det) = 2^(-J*N*(N+1)/2) 3^(-K*N*(N+1)/2).   (8.1)
```

But clearing the rational Taylor denominators costs exactly the reciprocal of
the two powers in (8.1), before even paying the lcm cost of higher logarithmic
coefficients.  Thus the normalized base-point contribution is zero, not
negative.

The same count persists for the full rectangular family

```text
exp(a*u+b*v)*(u*v)^n,
0<=a<=A, 0<=b<=B, 0<=n<=N.
```

A minimal full-rank set uses `u`-orders `n+r`, `0<=r<=A`, and `v`-orders
`n+q`, `0<=q<=B`.  After subtracting the center characters, the average
excess order in each variable is exactly `N/2`, equal to the average
logarithmic-power denominator cost.  Again there is no strict gain.

Consequently the remaining gate is more specific than merely estimating the
confluent determinant.  One needs an oversampled/interpolated construction in
which determinant antisymmetry forces a total Taylor-index cost strictly above
the denominator and height cost.  This is the analogue of the joint
auxiliary/Taylor-index packing gain in the 2026 log-ratio theorem.  If every
admissible weighted parameter choice has nonnegative normalized cost, the
double-grid route is quantitatively closed despite its exact algebraic
diagonalization.
