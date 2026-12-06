# Note 1725. Adjacent-star residuals span the full coefficient space in small boxes

## 1. A different way around Euclid

Keep the normalized augmented residuals `g_J` of Note 1720 for the appended
row `(n,t)=(0,T)`.  Fix one high--low layer-separated chart `J_0`, and let
`S(J_0)` consist of `J_0` and every one-column exchange which remains layer
separated.  If all these residuals have degree at most `D`, form their
coefficient matrix

\[
 C=( [\Theta^d]g_J)_{0\le d\le D,\ J\in S(J_0)}.           \tag{1.1}
\]

If `rank C=D+1`, then the residuals span the whole vector space
`K[Theta]_{<=D}` using **constant** coefficients.  In particular there are
constants `a_J` with

\[
 \sum_{J\in S(J_0)}a_Jg_J=1.                               \tag{1.2}
\]

For the normalized cofactor vectors `c_J` of Note 1720 this immediately gives

\[
 c=\sum_Ja_Jc_J,\qquad Ac=0,qquad vc=1.                   \tag{1.3}
\]

Thus full coefficient rank bypasses polynomial Euclid altogether.  It is
strictly stronger than saying that the residual ideal is the unit ideal.

## 2. Exact packets

Use `(alpha,b)=(2/7,3)`.  The base contains the globally lowest `T` columns
and `T+1` columns from the highest layers, taking the lexicographically first
columns in the boundary layer.  Determinants and normalization are computed
by the exact formula of Note 1723.

| `(r,T)` | `kappa` | degree `D` | matrix shape | rank | star input bits | certificate support/bits |
|:---:|---:|---:|:---:|---:|---:|:---:|
| `(3,1)` | 0 | 2 | `3 x 14` | 3 | 7 | `2 / 5` |
| `(3,2)` | 0 | 4 | `5 x 18` | 5 | 19 | `5 / 18` |
| `(3,3)` | 0 | 6 | `7 x 9` | 7 | 31 | `7 / 54` |
| `(4,3)` | 0 | 9 | `10 x 60` | 10 | 38 | `10 / 38` |
| `(4,4)` | 0 | 12 | `13 x 52` | 13 | 60 | `13 / 102` |
| `(4,5)` | 1 | 13 | `14 x 28` | 14 | 88 | `14 / 297` |

Every tested star has full coefficient rank.  The certificate is obtained by
row reduction with all free variables set to zero; it is not optimized for
height or support.

For `(4,5)`, the base is exactly

\[
 (0,1,2,3,4,8,9,12,13,14,15),                             \tag{2.1}
\]

and the star consists of the base plus the 27 separated swaps from Note 1723.
The largest residual coefficient in the whole star has 88 bits.  The
14-term constant certificate has 297-bit coefficients, improving on the
best two-residual polynomial Bezout certificate (506 bits), although it is
still substantially larger than the input.

## 3. A genuine finite generic consequence

For fixed `(r,T)`, after clearing the fixed rational denominators, every entry
of (1.1) is polynomial in `alpha` and `b`.  A full-rank minor which is nonzero
at `(2/7,3)` is not the zero polynomial.  Therefore:

> For each of the six displayed pairs `(r,T)`, the selected adjacent star has
> full coefficient rank, and hence a constant residual certificate, on a
> nonempty Zariski-open set of parameters `(alpha,b)`.

This is stronger than a numerical statement at one specialization, but it is
still six fixed-size theorems, not an asymptotic result.  The rational
functions giving `a_J` can acquire large height near the exceptional rank
divisor.

## 4. What Pluecker and Lagrange formulas do and do not prove

Let `H=(A;v)`.  For a neighboring chart `J_0-c+e`, Cramer's rule writes

\[
 \det H_{J_0-c+e}
 =\pm\det H_{J_0}\,(H_{J_0}^{-1}H_e)_c.                   \tag{4.1}
\]

This identifies the star with numerators of the Lagrange coordinate functions
of the external columns.  It explains why a large star can explore many
coefficient directions.  Pluecker incidence also controls their common
zeros.

Neither formula proves `rank C=D+1`.  In the Laplace expansion, the coefficient
of `Theta^d` is a sum over all lower subsets whose layer sum is `d+kappa`:

\[
 C_{d,J}=\sum_{\substack{L\subset J,\ |L|=T\\
                         \sum_{(i,j)\in L}j=d+\kappa}}
 \epsilon(L,J)\Delta(\beta_L)\Delta(\beta_{J\setminus L})
 \prod_{(i,j)\in L}b^i.                                   \tag{4.2}
\]

Layer separation makes the lowest summand unique, but full coefficient rank
requires controlling every layer-sum slice in (4.2).  Repeated layer sums
create many ties.  A general proof would need to select `D+1` swaps and show
that one `(D+1)`-minor of (4.2) has a unique nonzero monomial (or factor it
into confluent Vandermonde pieces).  The present calculations identify this
precise determinant target but do not prove it for arbitrary `r,T`.

## 5. Existence rank is not an additive-height theorem

Full rank supplies constants by linear algebra.  Generic determinant bounds
for solving (1.2) can still multiply the residual height by `D+1`.  The
297-bit certificate versus the 88-bit star input at `(4,5)` is smaller than
the Euclidean alternative but does not establish

\[
 h(a_J)=O(T\log T+\operatorname{poly}(r)\log r).            \tag{5.1}
\]

One still needs a structured inverse for a selected coefficient minor of
(4.2), with entrywise Lagrange-type height rather than its full determinant
height.  If such an inverse is found, (1.3) would directly solve the final
residual lift without constructing a complete saturated kernel basis.

No asymptotic height theorem or Schanuel consequence is claimed.

## 6. Exact checker

`tools/check-adjacent-star-constant-span.py` constructs every displayed star,
computes (4.2) over the rationals, verifies its rank, solves (1.2), and checks
the `(4,5)` base, support, and 297-bit certificate exactly.
