# 748. Every Ferrers shape is sign regular near the reciprocal cusp

> **Global-ledger audit (Note 766).**  Note 760 proves a uniform polynomial
> local chamber, but its `D^(-8)` width is too narrow to populate the current
> complete-triangle interpolation packet while retaining even one jet.  Thus
> the local ECT gate is closed; packet feasibility and supercritical
> determinant smallness are not.

Note 747 rules out a fixed all-degree chamber.  Near the reciprocal cusp
`r=0`, however, every finite Ferrers lower set has an explicit nonzero
Wronskian leading term.  This gives an all-shape theorem and reduces the
analytic problem to a quantitative estimate for the size of the chamber.

## 1. Ferrers notation and column order

Let a finite Ferrers lower set be written by its row lengths

```text
m_0>=m_1>=...>=m_J>0,
Lambda={(i,j):0<=j<=J, 0<=i<m_j}.                                (1.1)
```

Order the columns first by increasing `j`, then by increasing `i`.  Put

```text
M=sum_j m_j,
S=sum_j binom(m_j,2),
T=sum_(j<k) m_j m_k=binom(M,2)-S.                                (1.2)
```

Every prefix in this column order is again a Ferrers lower set.

## 2. Cusp expansion

Set `u=1/r`.  The reciprocal functions become

```text
f_(i,j)(u)=exp(a i/u+b j u),  a=log 2, b=log 3.                  (2.1)
```

Within the `j`-th block,

```text
exp(a i/u)=sum_(n>=0)(a i)^n/(n!u^n).                           (2.2)
```

By determinant multilinearity, the first nonzero selection in a block of
length `m_j` is exactly `n=0,...,m_j-1`.  Its coefficient determinant is

```text
det[(a i)^n/n!]_(n,i=0,...,m_j-1)=a^binom(m_j,2).                (2.3)
```

The selected basis functions are `exp(b j u)u^(-n)`.  Their Wronskian has
the confluent-Vandermonde leading term

```text
(-1)^S
 product_j product_(q=1)^(m_j-1) q!
 product_(j<k) (b(k-j))^(m_j m_k)
 u^(-2S).                                                       (2.4)
```

Combining (2.3)--(2.4), and removing the positive exponential gauge, gives

```text
Wr_u(f_Lambda)/product_(i,j) f_(i,j)
 =C_Lambda u^(-2S)(1+O(1/u)),                                   (2.5)

C_Lambda=(-1)^S a^S b^T
 product_j product_(q=1)^(m_j-1)q!
 product_(j<k)(k-j)^(m_jm_k).                                  (2.6)
```

Every factor in the magnitude of `C_Lambda` is strictly positive.

## 3. Return to the rational-time coordinate

Under `u=1/r`, an `M`-column Wronskian gains the standard change-of-variable
factor `(du/dr)^binom(M,2)`.  Therefore

```text
Wr_r(f_Lambda)/product_(i,j) f_(i,j)
 =(-1)^T |C_Lambda| r^(-2T)(1+O(r)).                             (3.1)
```

In particular, for every finite Ferrers shape there exists
`epsilon_Lambda>0` such that its Wronskian is nonzero and has the explicit
sign `(-1)^T` on `0<r<epsilon_Lambda` in the grouped column order.

Because every prefix is Ferrers, taking the minimum of the finitely many
prefix radii proves:

```text
THEOREM.  Every finite Ferrers lower set admits the grouped Markov/ECT order
on some punctured interval (0,epsilon_Lambda).                   (3.2)
```

Consequently all ordered Hermite determinants for that shape are nonzero on
the same sufficiently small interval, with column permutation signs
completely determined by the grouped order.

`tools/check_small_r_ferrers_leading.py` verifies (2.5)--(2.6)
coefficientwise for every integer partition of total size at most eight.  In
the six-column triangle, (3.1) gives the known exponent `r^(-22)` and the
correct grouped-column sign.

## 4. The remaining quantitative theorem

The existence radius in (3.2) is not enough for Philippon's ledger.  For the
degree-`D` triangle or the chosen RTAI Ferrers shape one needs an explicit
lower bound such as

```text
epsilon_D >= D^(-A)                                             (4.1)
```

with a controlled constant `A`. An interval of width `epsilon_D` contains
on the order of `epsilon_D H^2` reduced rational times of height at most
`H`. Note 750 refines the resulting ledger: the selected Kummer degree sum
also gains a second factor of `epsilon_D`, while the Chow-height sum gains
only one. Thus a polynomial radius can be absorbed into a polynomial
parameter choice, but survival of the apparent `1/epsilon_D` Hilbert gain
depends on a primitive determinant-height estimate. An exponentially small
radius would force `H` outside the present polynomial-height regime; node
loss alone is not the reason.

The exact leading coefficient (2.6) is the starting point for such a bound:
the task is to majorize the sum of all higher Laurent coefficients relative
to `|C_Lambda|`.  The factorials and integer-difference products in (2.6)
also expose the arithmetic content that was invisible in the large mixed
factors of Notes 740--743.

## Status

- `THEOREM`: formulas (2.5)--(3.1) hold for every finite Ferrers lower set.
- `THEOREM`: every such shape is an ECT system on some punctured cusp
  interval, with explicit grouped-column sign.
- `CLOSED BY NOTE 760`: the explicit bound
  `epsilon_Lambda>=log(3)/(4|Lambda|^4)` follows from the two-series
  monomial-jet expansion.  In particular every prefix of the degree-`d`
  triangle shares a `Theta(d^(-8))` ECT chamber.
- `NEXT TARGET`: combine this polynomial chamber with a primitive-content
  estimate strong enough for the Philippon square-wall ledger.
