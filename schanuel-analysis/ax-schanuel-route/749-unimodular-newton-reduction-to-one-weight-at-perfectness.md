# 749. Unimodular Newton reduction to one-weight AT perfectness

The cusp theorem of Note 748 can be recast by an exact integer column
operation.  This removes the apparent two-index monomial complexity and
identifies the precise one-function Hermite--Padé problem underlying the
reciprocal route.

## 1. Exact block transform

Write

```text
z=2^r,  w=3^(1/r).
```

For every fixed `j` and `n>=0`, the `n`-th forward difference in `i` is

```text
sum_(i=0)^n (-1)^(n-i) binom(n,i) z^i w^j
 =w^j(z-1)^n.                                                    (1.1)
```

For a Ferrers row of length `m_j`, the transformation from
`(1,z,...,z^(m_j-1))w^j` to
`(1,z-1,...,(z-1)^(m_j-1))w^j` is integer upper triangular with diagonal
one.  Applying it independently in every row gives a block-unimodular
integer column transformation.  It preserves:

- every evaluation, Hermite, or Wronskian determinant exactly;
- primitive integer content and all Smith invariants;
- the grouped column order and hence its permutation sign.

The identities and determinant-one property through row length nine are
checked by `tools/check_ferrers_newton_transform.py`.

## 2. One weight and one variable

Set

```text
X=z-1=2^r-1,
kappa=log(2)log(3).
```

Since `r=log(1+X)/log 2`,

```text
w=W(X)=exp(kappa/log(1+X)).                                     (2.1)
```

Thus the Ferrers system with row lengths `(m_0,...,m_J)` is exactly

```text
{X^n W(X)^j : 0<=j<=J, 0<=n<m_j}.                               (2.2)
```

In standard approximation-theory language, the reciprocal Ferrers problem
is the AT/perfectness problem for the powers

```text
1,W,W^2,...,W^J                                                 (2.3)
```

with multi-index `(m_0,...,m_J)`.  No determinant approximation is involved
in this equivalence.

## 3. Common first-order spectral equation

The weights in (2.3) share the exact Pearson-type equation

```text
(1+X)log^2(1+X) d/dX W(X)^j = -j kappa W(X)^j.                   (3.1)
```

Hence they are eigenfunctions, with equally spaced real eigenvalues, of the
common first-order operator

```text
L=(1+X)log^2(1+X)d/dX.                                          (3.2)
```

The degree-eight zero from Note 747 shows that real ordered eigenvalues alone
do not make all polynomially weighted eigenfunctions an AT system on a fixed
interval.  Near `X=0`, however, (3.1) is a singularly separated spectral
problem, and Note 748 is its confluent-Vandermonde asymptotic.

## 4. Arithmetic relevance

At a rational time `r=m/n`, both `z=2^(m/n)` and `w=3^(n/m)` are algebraic.
The Newton transform uses only binomial integers and has determinant one.
Therefore any factorial or finite-place gain extracted in the basis (2.2)
returns to the original Kummer evaluation determinant without a denominator
or index penalty.  This is stronger than a real-analytic change of basis and
is the correct basis for the content side of RTAI.

The Bessel representation of Note 745 is the Laplace/convolution realization
of the same weight.  Existing total-positivity results for modified Bessel
matrices, and existing multiple-Bessel reciprocal-Gamma moment systems, do
not directly prove (2.3): they use common supports or unit-circle/Exton
functionals, whereas our translated measures carry a different atom at each
negative integer.  Their Gamma--Vandermonde and Christoffel factorizations
remain structural models, not imported theorems for this system.

## 5. Revised live target

The analytic and arithmetic tasks can now be stated in one basis:

```text
Quantitative cusp AT theorem:
  for the RTAI multi-index m(D), prove (2.2) is an ECT system on
  0<X<X_D with X_D>=D^(-A).

Primitive Newton determinant bound:
  after evaluation at the selected rational X-values, bound the primitive
  determinant/content sharply enough to gain at the Philippon D^2 wall.   (5.1)
```

The first statement refines Note 748; the second is now protected by exact
unimodularity.

## Status

- `THEOREM`: every reciprocal Ferrers determinant is unchanged by the
  block-Newton transform (1.1).
- `REDUCTION`: reciprocal Ferrers nonvanishing is exactly the AT/perfectness
  problem (2.2)--(2.3), with common spectral equation (3.1).
- `TARGET`: obtain a polynomial cusp radius and a primitive determinant
  estimate in the same unimodular Newton basis.

