# Note 1753. The endpoint collision is a confluent Loewner observability problem

## 1. Result

For the `d=0` collision, this note writes the matrix `X_0` and cyclic row
`eta_0` of Note 1749 explicitly in consecutive-node finite-difference
coordinates.  They form a confluent Loewner matrix for the exponential
sequence `1,b,...,b^m`, plus one rank-one boundary correction.  Every
entry has logarithmic height

\[
 O(m(\log(m+1)+h(b))).                                 \tag{1.1}
\]

This is the desired explicit input for a companion/observability inverse;
it avoids constructing `H_0` by determinants.

Two scalar endpoint blocks are now completely controlled without an
adjugate:

* at `d=0`, the block `D_0` has size one;
* at `d=m-1`, the block `A_(m-1)` has size one.

Their inverses have height `O(m^2(log m+h(b)))`.  The nonscalar partner
blocks are not yet controlled.  In particular, the explicit Loewner
formula alone does not prove the quadratic bound for `A_0^{-1}`: applying
a generic Krylov/observability inverse estimate to it can still cost
cubic height.  This note therefore does not claim the collision-unit
wedge lemma.

## 2. The consecutive-node derivative matrix

Let `l_r(x)`, `0<=r<=m`, be the cardinal polynomials on `0,1,...,m`, and
let `L_c(x)`, `0<=c<m`, be those on `0,1,...,m-1`.  Put

\[
 \omega_r={(-1)^{m-r}\over r!(m-r)!}.                  \tag{2.1}
\]

For `r != a`, the standard barycentric formula is

\[
 l_r'(a)={\omega_r\over\omega_a(a-r)},                 \tag{2.2}
\]

while

\[
 l_a'(a)=H_a-H_{m-a}.                                  \tag{2.3}
\]

Also

\[
 L_c(m)=(-1)^{m-1-c}\binom mc.                         \tag{2.4}
\]

All these rational numbers have numerator and denominator logarithmic
height `O(m log(m+1))`.

## 3. Exact formula for `E_a`

At `d=0`, differentiation of the moving interpolation vector gives

\[
 R'_0(a)=\sum_{r=0}^m
 \{-l_r'(a)b^rv(r)+\delta_{ra}b^av'(a)\}.              \tag{3.1}
\]

Because polynomial differentiation of degree `<m` is exact on the first
`m` nodes,

\[
 v'(a)=\sum_{r=0}^{m-1}L_r'(a)v(r).
\]

Equivalently, using the degree-`m` cardinal family and the identity for
`v(m)`, one obtains the symmetric formula

\[
 \boxed{E_a=-R'_0(a)=
 \sum_{r=0}^m l_r'(a)(b^r-b^a)v(r).}                   \tag{3.2}
\]

Write `E_a=sum_(c=0)^(m-1) lambda_(ca)v(c)`.  Eliminating `v(m)` by
`v(m)=sum_c L_c(m)v(c)` gives

\[
 \boxed{\lambda_{ca}=
 l_c'(a)(b^c-b^a)+l_m'(a)(b^m-b^a)L_c(m).}             \tag{3.3}
\]

Formula (3.3) is valid also for `c=a`; its first summand is then zero.
For `c != a`, its first term is explicitly

\[
 {(-1)^{a-c}a!(m-a)!\over c!(m-c)!(a-c)}(b^c-b^a).    \tag{3.4}

\]

Thus it is a barycentric Loewner quotient of the sequence `b^r`.  The
second term in (3.3) is an outer product in `c,a`, hence a rank-one
boundary correction.

## 4. Explicit `X_0` and `eta_0`

For `a=1,...,m-1`, Note 1749 uses

\[
 F_a=-b^av(a).

Take the quotient basis

\[
 (F_1,\ldots,F_{m-1},g),\qquad g=v(0).

Then (3.3) gives directly

\[
 \boxed{(X_0)_{ca}=-b^{-c}\lambda_{ca}\quad(1\le c,a<m),
 \qquad(\eta_0)_a=\lambda_{0a}.}                       \tag{4.1}

\]

No determinant or matrix inversion occurs in (4.1).  From (2.2)--(2.4),
the factorization `b^r-b^a=(b-1)\sum b^j`, and the standard height rules,

\[
 h((X_0)_{ca}),h((\eta_0)_a)
 =O(m(\log(m+1)+h(b))).                                \tag{4.2}

The block `A_0` is, up to the explicit row factorials and column powers
of `b`, the coefficient matrix of

\[
 \eta_0\operatorname {adj}(X_0+tI).                   \tag{4.3}

Equivalently it is a triangular characteristic-polynomial transform of
the observability matrix

\[
 \mathcal O_0=
 \begin{pmatrix}\eta_0\\eta_0X_0\\\vdots\\
 \eta_0X_0^{m-2}\end{pmatrix}.                         \tag{4.4}

The exact companion identity behind (4.4) is useful, but it is not a
height estimate: bounding the powers separately and then inverting
`mathcal O_0` reintroduces the cubic loss.  What remains is an explicit
inverse theorem for the barycentric Loewner-plus-rank-one pair (4.1).

## 5. The two scalar endpoint blocks

At `d=0`, `h=m-1`, so `D_0` is one by one.  Its single entry is a
determinant of `m` vectors selected from `F_a`, `B_a`, and one node vector.
At `d=m-1`, `h=1`, and `A_(m-1)` is likewise a single valuation-initial
wedge determinant.  Each vector coordinate is a sum of at most `m+1`
cardinal terms.  Equations (2.1)--(2.4) give coordinate height

\[
 O(m(\log(m+1)+h(b))).

Expanding the scalar wedge contains `m!` products of `m` coordinates.
Therefore, directly from the Leibniz sum,

\[
 h(D_0),\ h(A_{m-1})
 =O(m^2(\log(m+1)+h(b))).                              \tag{5.1}

They are nonzero because `H_d(0)` is a unit and Note 1749 is block
triangular.  The height of the reciprocal of a nonzero rational/algebraic
number is the same as its height, proving

\[
 \boxed{h(D_0^{-1}),h(A_{m-1}^{-1})
 =O(m^2(\log(m+1)+h(b))).}                             \tag{5.2}

This uses a scalar wedge expansion, not an adjugate estimate.

The complementary blocks `A_0` and `D_(m-1)` have size `m-1`.  Exact
packets show that `D_(m-1)` is not obtained from `A_0` merely by row and
column diagonal scalings (already for `m=3`).  Hence the tempting direct
endpoint identification is false; both confluent Loewner pencils must be
handled, or related by a less trivial Pascal transformation.

## 6. What is left

The most economical next lemma is:

> **Confluent Loewner observability lemma.**  For the pair `(X_0,eta_0)`
> in (4.1), the inverse of the coefficient matrix of
> `eta_0 adj(X_0+tI)`, after removal of row factorials and column powers
> of `b`, has `l1` norm at most
> `exp(O(m^2(log(m+1)+h(b))))`.

A proof should use the displacement-rank-two identity visible in (3.3),
or an explicit Pascal/`q`-binomial LU decomposition.  A theorem for a
generic observability matrix is insufficient.

For general `d`, Note 1749 suggests two smaller Loewner pencils of sizes
`m-d` and `d`.  A recursive identification would be ideal because

\[
 (m-d)^2+d^2\le m^2.                                   \tag{6.1}

Direct diagonal-equivalence tests fail, so any such recursion must include
translation/Pascal and Schur-complement factors.

## 7. Exact checker

`tools/check-endpoint-confluent-loewner.py` verifies (3.2)--(4.1)
symbolically for `m<=6`, compares the resulting cofactor polynomial with
the `d=0` block of Note 1749 for `m<=4` at `b=3`, and confirms that the
naive diagonal equivalence between `D_(m-1)` and `A_0` fails for `m=3,4`.
