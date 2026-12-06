# Note 1732. The clean adjacent-star determinant has two explicit factors

## 1. The `T=r-1` packet

Write `m=T=r-1`, `x=Theta`, and `u=x^m`.  Use the complete top layer

\[
 H=\{(h,m):0\le h\le m\}
\]

and the bottom columns `(0,0),...,(m-1,0)`.  Remove `(0,0)` and insert in
turn every outside column.  The moving set is

\[
 E^*=\{(0,0),(m,0)\}\cup
      \{(i,j):0\le i\le m, 1\le j<m\}.                 \tag{1.1}
\]

It has `m^2+1` elements.  These are exactly the base and all `m^2`
one-column exchanges, and every chart is layer separated.

Put `v(z)=(1,z,...,z^{m-1})^t`, `q=alpha*m`, and let `R(z)` be the vector
polynomial of degree at most `m` interpolating

\[
 R(q+h)=b^h v(q+h),\qquad0\le h\le m.                  \tag{1.2}
\]

After eliminating the top Vandermonde block, the Schur column at `(i,j)` is

\[
 s_{i,j}=b^i x^jv(i+\alpha j)-uR(i+\alpha j).           \tag{1.3}
\]

Fix `s_{1,0},...,s_{m-1,0}` and define

\[
 \begin{aligned}
 A(z,u)&=\det(s_{1,0},\ldots,s_{m-1,0},v(z)),\\
 B(z,u)&=\det(s_{1,0},\ldots,s_{m-1,0},R(z)).           \tag{1.4}
 \end{aligned}
\]

Then the low-side determinant belonging to the moving column is exactly

\[
 p_{i,j}(x)=b^ix^jA(i+\alpha j,u)-uB(i+\alpha j,u).     \tag{1.5}
\]

Both `A` and `B` have `u`-degree at most `m-1`; `A` has `z`-degree at most
`m-1`.  Formula (1.5) is an identity, with no genericity assumption.

## 2. Exact block factorization

Write

\[
 A(z,u)=\sum_{k=0}^{m-1}A_k(z)u^k,
 \qquad
 \Phi_m=\det([z^ell]A_k(z))_{0\le k,ell<m}.              \tag{2.1}
\]

For a middle layer `j`, its nonzero residue class modulo `m` has evaluation
matrix

\[
 E_j=(b^iA_k(i+\alpha j))_{0\le k<m, 0\le i\le m}.     \tag{2.2}
\]

The first `m` columns have determinant

\[
 \det E_j[0,\ldots,m-1]
 =b^{m(m-1)/2}\Phi_m\prod_{0\le a<c<m}(c-a),             \tag{2.3}
\]

independent of `j`.  This is just coefficient matrix times evaluation
Vandermonde; in particular it is a proved identity, not a conjectural
factorization.

Set

\[
 \lambda_i=(-1)^{m+i}{m\choose i}b^{m-i}.               \tag{2.4}
\]

Since `lambda_m=1` and
`sum_i lambda_i b^i f(c+i)=0` for every polynomial `deg f<m`, replacing the
last column in each middle layer by the determinant-preserving combination
`sum_i lambda_i p_{i,j}` kills its nonzero residue class.  The surviving
zero-residue polynomials are

\[
 \begin{aligned}
 P_0(u)&=A(0,u)-uB(0,u),\\
 P_m(u)&=b^mA(m,u)-uB(m,u),\\
 Q_j(u)&=-u\sum_{i=0}^m\lambda_iB(i+\alpha j,u),
                  &&1\le j<m.                            \tag{2.5}
 \end{aligned}
\]

Let

\[
 \Psi_m=\det([u^k]F(u))_{
 0\le k\le m, F\in(P_0,P_m,Q_1,\ldots,Q_{m-1})}.       \tag{2.6}
\]

Grouping coefficient rows by their residue modulo `m` now proves the exact
factorization, up to the sign of that row permutation,

\[
 \boxed{\det([x^d]p_e)_{0\le d\le m^2, e\in E^*}
 =\pm\left(
 b^{m(m-1)/2}\Phi_m\prod_{a<c}(c-a)
 \right)^{m-1}\Psi_m.}                                  \tag{2.7}
\]

The original augmented residuals have the additional common factor
`det(W_H)` in every column, hence their coefficient determinant is (2.7)
times `det(W_H)^(m^2+1)`.

## 3. Precisely what remains

The clean adjacent star has full coefficient rank if and only if

\[
 \Phi_m(\alpha,b)\Psi_m(\alpha,b)\ne0.                  \tag{3.1}
\]

Thus the former `m^2+1` dimensional problem is reduced to two explicit
lemmas:

1. **moving-cofactor lemma:** `Phi_m` is not the zero polynomial;
2. **zero-residue lemma:** `Psi_m` is not the zero polynomial modulo the
   first lemma.

Neither lemma is proved here for arbitrary `m`.  The first says that the
`u`-coefficient polynomials of the cofactor polynomial `A` form a basis of
`K[z]_{<m}`.  The second is a weighted finite-difference/resultant statement
for `B`.  Any claimed general proof must address both: ordinary Vandermonde
nonvanishing proves (2.3) only after `Phi_m` is known to be nonzero.

For `m=2`, their product reproduces the `(r,T)=(3,2)` symbolic
factorization of Note 1728 (including the top Vandermonde factor).  Exact
rational specializations also make both factors nonzero in the small
packets checked below.  This is evidence that (3.1) is the right remaining
lemma, not an asymptotic theorem.

Even after (3.1), the arithmetic route still needs an additive-height bound
for the inverse coefficient matrix.  Nonvanishing alone gives no such bound.

## 4. Exact check

`tools/check-clean-family-block-factorization.py` constructs `R,A,B`, checks
(1.5), the finite-difference cancellation, and (2.7) over exact rationals
for small `m`; it also audits the chart counts and separation for a wider
range.  It proves no all-`m` nonvanishing or height statement.
