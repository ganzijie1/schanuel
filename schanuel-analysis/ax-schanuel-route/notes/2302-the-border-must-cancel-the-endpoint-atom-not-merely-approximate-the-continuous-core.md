# The border must cancel the endpoint atom, not merely approximate the continuous core

Notes 2299--2301 solve the algebraic installation and all-order cofactor
nonvanishing.  Exact scans nevertheless show that increasing the endpoint
zero alone does not make the affine form small.  The reason is an exact
Schur-complement condition that must be imposed on the moving border.

## 1. Real-place decomposition of every admissible packet

For the isotropic form of Note 2167, write the endpoint vectors as
`a(q),a(r)` and the continuous vector polynomials as `q(x),r(x)`.  At the
actual value `S=e+pi`,
\[
 \mathbb B({\bf q},{\bf r})
 =(e+2)a({\bf q})^TJa({\bf r})
 +\int_0^1{\bf q}(x)^TJ{\bf r}(x)\rho(x)\,dx,          \tag{1}
\]
where
\[
 J=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 \rho(x)=\frac{4(1+x)^2}{(1+x^2)^2}.                  \tag{2}
\]
Take one endpoint row and one endpoint column, so the period matrix is the
single corner `e_0 e_0^t`.  Split the full matrix as
\[
 M_n(e+\pi)=
 \begin{pmatrix}e+2+g_{00}&R_n\\ C_n&K_n\end{pmatrix}. \tag{3}
\]
Here every entry in `G=(g00,R,C,K)` is a continuous pairing from the second
term of (1).  Note 2301 proves `det K_n != 0` for the even-filter packet.
Therefore
\[
 \boxed{
 \frac{\det M_n(e+\pi)}{\det K_n}
 =e+2+g_{00}-R_nK_n^{-1}C_n.}                          \tag{4}
\]

This quotient is exactly `(A_n(e+pi)+B_n)/A_n`.  Thus the required analytic
target is not merely a small continuous interpolation error.  It is
\[
 \boxed{g_{00}-R_nK_n^{-1}C_n\longrightarrow-(e+2).}   \tag{5}
\]

## 2. Why a fixed dense border has the wrong limit

There is a general conditional no-go hidden in (4).  Suppose the boundary
continuous vectors are fixed while the two core spaces increase, and their
biorthogonal projections are stable and converge on those boundary
vectors.  Then by the definition of the oblique projection,
\[
 g_{00}-R_nK_n^{-1}C_n\longrightarrow0.                \tag{6}
\]
Equation (4) then tends to `e+2`, not zero.  This is the indefinite analogue
of the endpoint-atom obstruction in Note 2161.  Indefiniteness removes the
positivity inequality, but it does not automatically remove the endpoint
atom.

The hypothesis in this paragraph is substantive: an unstable or moving
biorthogonal family need not satisfy (6).  Hence this is not a no-go for the
whole two-sheet architecture.  It is a rigorous design test for any fixed
boundary family.

## 3. Consequence for the Catalan transfer

The raw packets in Notes 2299 and 2301 use a fixed polynomial period section
and only increase the order of the core.  Exact primitive scans through
order six show no approach to (5); varying several fixed Chebyshev boundary
phases changes the finite values but does not produce a stable trend toward
zero.

A viable packet must therefore have a genuinely **moving border**.  Its
continuous Schur residual must approach `-(e+2)` while:

1. its endpoint vector remains the unit rank-one period label;
2. its coefficients and beta denominators obey the same all-place budget;
3. the even-filter Laurent cofactor of Note 2301 remains nonzero;
4. the choice is algebraic and predetermined, not selected using decimal
   knowledge of `e+pi`.

This identifies the precise role of Note 2143's contact-tail gauge and the
confluent Cayley borders from the later Hermite construction: they must be
installed in the **border**, not only in the Toeplitz body.  The next target
is consequently a moving-border identity satisfying (5), followed by its
prime-block ledger.  Merely increasing `ell` in the body cannot close the
irrationality inequality.

Checker: `tools/check-note2302-endpoint-cancellation-equation.py`.
