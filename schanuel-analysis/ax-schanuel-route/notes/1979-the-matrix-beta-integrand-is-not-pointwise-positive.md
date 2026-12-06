# Note 1979. The matrix-beta integrand is not pointwise positive

## 1. The remaining kernel

Note 1978 gives, with `m=n-d+1` and `D=B-n`,

\[
 {H_d\over G_d}=\mathbb E_X\,\Phi_{m,D,d}(X),
\]

where `X` has a positive complex matrix-beta law on `0<X<I_d` and

\[
 \Phi_{m,D,d}(X)=
 {}_3F_3^{(1)}\!\left(
 \begin{matrix}-m,-m,D+d\\d,d,D+d-1\end{matrix};-X\right). \tag{1.1}
\]

A tempting completion would be to prove `Phi(X)>0` throughout the matrix
interval.  This is false even at actual arithmetic parameters.

## 2. An exact anisotropic counterexample

Take

\[
 N=2,\quad n=8,\quad d=4,\quad m=5,\quad D=228
\]

and

\[
 X=\operatorname{diag}\left({31\over50},{12\over25},
                             {23\over25},{1\over50}\right).
\]

Every eigenvalue lies strictly between zero and one.  Direct evaluation of
the finite Schur sum (1.1), using exact rational arithmetic, gives

\[
 \boxed{\Phi_{5,228,4}(X)<0}                                \tag{2.1}
\]

(numerically `-0.1371640786978694...`).  Thus the positive matrix-beta
average cannot be proved by pointwise positivity of its integrand.

The obstruction is anisotropic.  Exact scans on the scalar slice `X=tI_4`
at the first target values find positivity on a fine rational grid, while
distinct eigenvalues already give (2.1).  Any valid use of the beta integral
must therefore exploit averaging over the eigenvalue distribution, not just
the spectral interval `0<X<I_4`.

## 3. Surviving routes

The Gross--Richards formula for the Schur (`alpha=1`) matrix
hypergeometric function expresses (1.1), after confluence, as a Wronskian
of scalar terminating `3F3` functions.  Combining that determinant with
the matrix-beta density may expose a total-positive integral even though
the determinant changes sign pointwise.  Alternatively one can seek a
signed Schur involution only after the `(K-n+d)_lambda` beta moments have
been inserted.

The distinction is essential: Note 1978's beta representation remains
correct, but its proposed pointwise matrix-Jacobi completion is now ruled
out.  The unresolved assertion is positivity of the specific average.

Run

    python tools/check-note1979-beta-integrand-no-go.py

