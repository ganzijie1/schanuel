# Note 1938. Adjoint transfer turns the two Gamma blocks into one Christoffel pencil

## 1. The exact weighted adjoint

Use the common pre-component weight \(y^{L-1}dy\).  Boundary terms vanish
for all functions in the present packet, and

\[
 \theta^*=-\theta-L,
 \qquad(\theta+L)^*=-\theta.
\]

Since all Euler factors commute,

\[
 \boxed{((\theta+L)_m)^*
 =\prod_{i=0}^{m-1}(-\theta+i)
 =(-1)^my^mD^m.}                                  \tag{1.1}
\]

This is the point of retaining the factor \(y^{L-1}\) outside the two
geometric components.

## 2. The ordinary columns become explicit Laguerre columns

Put \(a_j=j-q\), where \(q=L-s=52N\).  For \(j\ge1\),

\[
 v_j(y)=e^{-y}y^{a_j}.
\]

Rodrigues' identity gives

\[
 (-1)^my^mD^mv_j
 =(-1)^mv_j(y)m!L_m^{(a_j-m)}(y).                  \tag{2.1}
\]

Thus define the common polynomial packet

\[
 \Phi_{k,j}(y)=\sum_{\ell=0}^h\binom h\ell
 (-1)^{k+\ell}(k+\ell)!
 L_{k+\ell}^{(a_j-k-\ell)}(y).                     \tag{2.2}
\]

For either geometric component \(c\in\{1,L+1\}\), every ordinary
entry is now

\[
 \boxed{M^{(c)}_{k,j}=\int_0^\infty
 {y^{L+c-1}\over1+y}v_j(y)\Phi_{k,j}(y)\,dy.}      \tag{2.3}
\]

In particular, the functions in the integrand are independent of
\(c\).  The high component is the \(L\)-fold Christoffel transform of
the low component:

\[
 d\mu_H=y^L d\mu_B,
 \qquad d\mu_B={y^L\over1+y}\,dy.                  \tag{2.4}
\]

The exponential and negative power remain inside \(v_j\); equivalently
one may absorb their common part into \(d\mu_B\).

## 3. The border is the same packet plus one rank-one term

Write \(w(y)=e^{-y}y^{-q}\).  Since \(v_0'=-w\), for \(m\ge1\)

\[
 (-1)^my^mD^mv_0
 =(-1)^{m+1}yw(y)(m-1)!
 L_{m-1}^{(-q-m+1)}(y).                            \tag{3.1}
\]

Only the \((k,\ell)=(0,0)\) summand has \(m=0\).  Hence the complete
border is an explicit Laguerre packet plus

\[
 \delta_{k0}\int_0^\infty {y^{L+c-1}\over1+y}v_0(y)\,dy. \tag{3.2}
\]

Thus the incomplete-Gamma obstruction is rank one after adjoint
transfer; Note 1937 proves directly that it has the correct strict
orientation.

## 4. The revised remaining theorem

For even \(N\), the original determinant is the bordered
Christoffel pencil obtained by replacing the common measure in
(2.3), (3.1), and (3.2) by

\[
 (y^L-1)d\mu_B.                                    \tag{4.1}
\]

For odd \(N\) the multiplier is instead \(y^L+1\).  A plus sign between
two component matrices is not, by itself, a noncancellation theorem;
Note 1935 already warns that the merged evaluation system is not
Chebyshev.  For both parities, however, the all-scale issue is no longer
an unstructured comparison of two unrelated row systems.  It is the
following precise statement:

> exclude the generalized eigenvalue \((-1)^N\) for the \(L\)-fold
> Christoffel transform versus the identity in this explicit
> associated-Laguerre biorthogonal packet, including the one rank-one
> border functional.  The stronger sufficient target is that all these
> generalized eigenvalues lie in \((0,1)\).

Note 1936 supplies the factorial norm gap.  What remains is to control
the explicitly alternating Laguerre packet (2.2), either by a
sign-regular factorization after permissible row/column changes or by a
generalized-eigenvalue bound.  Equation (1.1) prevents paying the badly
conditioned change between the two original row bases; it does not by
itself establish positivity of the transferred packet.

Run

    python tools/check-note1938-adjoint-christoffel-pencil.py
