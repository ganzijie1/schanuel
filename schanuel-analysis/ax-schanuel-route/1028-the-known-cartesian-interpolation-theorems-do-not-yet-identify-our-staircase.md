# Known Cartesian interpolation theorems do not yet identify our staircase

Status: literature boundary and exact translation.  This note records what
the standard least-interpolation and Cartesian-Vandermonde theorems do and do
not provide for the central minor of Notes 1022 and 1027.  It claims no new
nonvanishing theorem.

## 1. Least interpolation gives existence, not the prescribed staircase

De Boor and Ron associate to any finite-dimensional space `Delta` of
polynomial functionals a least space `Delta_downarrow` which is correct for
`Delta`.  Applied after the exponential-node/formal-series translation of
Note 1024, this guarantees that the central Birkhoff functionals possess
*some* homogeneous correct interpolation space of dimension `G_L(Q_L)`.

This does not prove that the explicit graded-lexicographic lower set

```text
Lambda_L = the first G_L(Q_L) labels in
           (i+j+u+v,i,j,u,v)
```

is correct.  To deduce that conclusion one must compute the least terms of
the functional space and show that they are exactly `Lambda_L`.  In matrix
language this is precisely the nonvanishing of the minor in Note 1027, so an
appeal to least interpolation without this identification would be circular.

The 2026 reverse-reduced-set algorithm of Yuanhe--Xue--Zhe makes the same
boundary especially clear.  For several nodes it translates the conditions
to formal series at the origin and obtains the minimal monomial basis from
pivot columns of a truncated coefficient matrix.  This is an effective way
to *discover* `Lambda_L`, but unless the pivots are proved symbolically it is
the same row-reduction oracle that Note 1027 was designed to remove.

References:

- C. de Boor and A. Ron, *The least solution for the polynomial
  interpolation problem*,
  <https://ftp.cs.wisc.edu/debooron/leastsol.pdf>.
- Li Yuanhe, Jiang Xue, Li Zhe, *Computing the minimal monomial basis for
  multivariate Birkhoff interpolation*, arXiv:2606.24054,
  <https://arxiv.org/abs/2606.24054>.

## 2. Cartesian lower-set theorems miss the parity-Pascal coupling

For ordinary Lagrange interpolation on an `S`-Cartesian node set, the lower
set `S` gives a triangular Newton basis.  Crainic's Cartesian-shape theorem
and the standard multivariate Newton construction apply in that setting.
Our node coordinates `(u,v)` do form a Cartesian grid, but a source column is
not merely a monomial evaluated at `(u,v)`.  It is one of the two coupled
functions

```text
X^i Y^j E_(i+j)(XY) exp(uX+vY),
X^i Y^j O_(i+j)(XY) exp(uX+vY),
```

and the rows are the two moving quadrant staircases of Note 1025.  Thus the
incidence pattern is lacunary Birkhoff data with an amplitude-dependent
diagonal convolution.  Ordinary Cartesian poisedness does not remove that
convolution.

Reference:

- N. Crainic, *Multivariate Birkhoff--Lagrange interpolation schemes and
  Cartesian sets of nodes*,
  <https://www.kurims.kyoto-u.ac.jp/EMIS/journals/AMUC/_vol-73/_no_2/_crainic/crainic.pdf>.

## 3. Separated-variable determinant factorizations suggest a target

De Marchi and Usevich factor certain almost-tensor-grid bivariate
Vandermonde determinants into univariate factors when the polynomial matrix
has the required upper/lower semiseparable rank-one structure.  If the
two-channel transfer of Note 1024 could be eliminated so that the minor on
`Lambda_L` acquired that structure, their argument would finish the node
part by products of ordinary Vandermonde determinants.

At present the transfer matrix

```text
[1  Z^(-1)]
[1       1]
```

and the moving quadrant truncation prevent that separation.  The positive
result of Note 1024 is narrower: each `E` or `O` diagonal convolution is
totally nonnegative on its own.  The missing lemma is still a sign-coherent
factorization after the two channels meet the boundary.

Reference:

- S. De Marchi and K. Usevich, *On certain multivariate Vandermonde
  determinants whose variables separate*, arXiv:1311.6455,
  <https://arxiv.org/abs/1311.6455>.

## 4. Sharpened next lemma

The literature reduces the remaining work to an identification problem,
not an existence problem:

> Prove that the least monomials of the parity-Laurent Birkhoff functional
> space, in graded lexicographic order, are exactly `Lambda_L`.

Equivalently, construct a reverse-reduced family whose least labels are the
first `G_L(Q_L)` labels and whose pivots are products of nonzero one-variable
node differences and nonnegative `E/O` convolution minors.  This is the
same all-degree central-minor statement, but now in the form best aligned
with both the interpolation literature and the exact structure already
proved in Notes 1024--1027.
