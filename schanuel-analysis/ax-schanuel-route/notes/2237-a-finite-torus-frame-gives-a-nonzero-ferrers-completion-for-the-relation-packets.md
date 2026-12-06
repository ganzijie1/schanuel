# Note 2237. A finite torus frame gives a nonzero Ferrers completion for the relation packets

**Status correction.**  This note proves the claimed finite-center frame,
Ferrers triangularity and sorting sign.  When used with the diagonal
choice \(h=\lambda+q_s\), its density is not uniform in the separated
weights.  It remains a valid nonvanishing/sign model; the final route uses
the arbitrary nonzero minor and full-jet multiplication operator of Note
2240 instead.

## 1. A monomial frame for finitely many centers

Let \(b_1,\ldots,b_K\in(\mathbf C^\times)^n\) be distinct. The Laurent
coordinate ring separates these points, so its evaluation map onto
\(\mathbf C^K\) is surjective. Since Laurent monomials span that ring,
there are exponent vectors \(q_1,\ldots,q_K\in\mathbf Z^n\) such that

\[
 B=(b_c^{q_s})_{c,s=1}^K,qquad \det B\ne0.         \tag{1.1}
\]

Multiplying every monomial by one sufficiently large common monomial
adds the same nonzero row factor, so all \(q_s\) may be chosen in
\(\mathbf Z_{\ge0}^n\). For the tuple-family centers, character
distinctness in Proposition 10.4(T5') supplies the required distinctness.

The exponents \(q_s\) and the determinant in (1.1) are fixed after the
finite center set is fixed and before \(H\to\infty\).

## 2. Shift the frame through every diagonal jet type

For a row type \((\lambda,\beta)\), take columns

\[
 (h,\gamma)=(\lambda+q_s,\beta),qquad1\le s\le K. \tag{2.1}
\]

On the diagonal row type itself, choosing every \(u\)-term gives

\[
 A_{(c,\lambda,\beta),(\lambda+q_s,\beta)}
 =b_c^{\lambda+q_s}
  \prod_{j=1}^n\binom{\lambda_j+q_{s,j}}{\lambda_j}. \tag{2.2}
\]

Thus its \(K\times K\) center block equals

\[
 \operatorname {diag}(b_c^\lambda)_c\;
 B\;
 \operatorname {diag}\left(
   \prod_j\binom{\lambda_j+q_{s,j}}{\lambda_j}
 \right)_s,                                        \tag{2.3}
\]

and is nonzero.

Include also the adjacent exponents \(q_s+e_i\). Their center frame
contains exactly the Pluecker coordinates of Note 2236. They need not be
part of the base minor (2.3); they lie in the same rectangular full-rank
frame and feed the compound/circuit coordinates.

## 3. Ferrers triangularity with only a fixed-density loss

Put

\[
 R>1+\max_{s,j}q_{s,j}                              \tag{3.1}
\]

and retain one residue class of \(\lambda\) modulo \(R\) in every
coordinate. If \(\lambda'\) and \(\lambda\) are retained and
\(\lambda'\le\lambda+q_s\) coordinatewise, then

\[
 \lambda'_j-\lambda_j\in R\mathbf Z,qquad
 \lambda'_j-\lambda_j<R,
\]

so \(\lambda'\le\lambda\). Order the retained \(\lambda\)'s by a linear
extension of the coordinatewise partial order. Likewise order the
\(\beta\)'s by a linear extension of divisibility. The coefficient of
\(u^{\beta'}\) in a column with \(\gamma=\beta\) is zero unless
\(\beta'\le\beta\).

Consequently the matrix on the rows
\((c,\lambda,\beta)\) and the base columns (2.1) is block triangular.
Its diagonal blocks are (2.3), hence

\[
 \det M_{m frame}
 =\pm\prod_{\lambda,\beta}
 \left[
  \left(\prod_cb_c^\lambda\right)det B
  \prod_s\prod_j\binom{\lambda_j+q_{s,j}}{\lambda_j}
 \right]\ne0.                                      \tag{3.2}
\]

The sign is the sign of the declared linear extensions and center/column
orders; no unrecorded sorting sign remains.

Restricting to one residue class costs the fixed factor \(R^{-n}\), so
the number of retained row types is still a positive proportion of the
weighted simplex. Boundary removal for the adjacent columns is lower
order.

## 4. What this closes and what remains

Equation (3.2) proves a nonzero prescribed reference frame containing a
positive-density family of relation packets. Hence the packets no longer
depend on an arbitrary nonzero minor supplied after the fact, and the
base columns can be extended by ordinary matroid basis extension whenever
additional reference columns are needed.

The remaining SPCG problem is narrower: construct the square compound/
ABP completion over this explicit frame and compute its determinant-line
content. Its base nonvanishing and Ferrers sign are now fixed by (3.2).

## 5. Verification

Run `python tools/check-note2237-torus-ferrers-frame.py`.
