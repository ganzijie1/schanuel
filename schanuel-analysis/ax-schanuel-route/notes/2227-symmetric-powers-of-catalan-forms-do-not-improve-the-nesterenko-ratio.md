# Note 2227. Symmetric powers of Catalan forms do not improve the Nesterenko ratio

## 1. Linear forms and the determinant threshold

Let

\[
 v=(1,\theta_1,\ldots,\theta_r)^t
\]

and suppose \(r+1\) integer linear forms are the rows of an invertible
integer matrix \(C_N\), with

\[
 \|C_N\|\le e^{\sigma N+o(N)},\qquad
 \|C_Nv\|\le e^{-\tau N+o(N)}.                    \tag{1.1}
\]

Since \(|\det C_N|\ge1\), the adjugate bound gives

\[
 1\ll\|v\|e^{r\sigma N}\|C_Nv\|.                \tag{1.2}
\]

Thus simultaneous smallness can contradict nonzero \(v\) only if

\[
 \tau>r\sigma.                                     \tag{1.3}
\]

This is the elementary determinant core of Nesterenko-type criteria.

## 2. Passing to polynomial monomials

To exclude a polynomial relation of degree at most \(d\) in \(n\)
numbers, use the monomial vector

\[
 V_d=(\theta^\alpha)_{|\alpha|\le d},\qquad
 M_d=\binom{n+d}{n}.                                \tag{2.1}
\]

An invertible integer coefficient matrix on this space requires the
analogue of

\[
 \tau_d>(M_d-1)\sigma_d.                            \tag{2.2}
\]

Now take degree-\(d\) products of basic small linear forms. If every
factor has coefficient exponent \(\sigma\) and value exponent \(\tau\),
then

\[
 \sigma_d=d\sigma,\qquad \tau_d=d\tau,\qquad
 \frac{\tau_d}{\sigma_d}=\frac{\tau}{\sigma}.       \tag{2.3}
\]

The efficiency does not improve, while \(M_d-1\) tends to infinity like
\(d^n/n!\). Hence simple products or symmetric powers of Catalan/Padé
forms cannot prove algebraic independence in unbounded degree.

## 3. Application to the symmetric beta form

For

\[
 I_N=A_N\log2+B_N,
\]

the analytic decay exponent is \(\log(3+2\sqrt2)=2\log(1+\sqrt2)\),
while integral coefficient clearing also pays the Legendre coefficient
growth and the lcm growth. Taking \(I_N^d\) multiplies both ledgers by
\(d\); it does not create the \(M_d\)-dependent gain required by (2.2).

The Hankel alternant improves a *fixed* determinant through a
Vandermonde energy, which is why it proves sharp irrationality statements.
But tensoring that fixed construction over monomials still does not
automatically provide enough independent rows for the full polynomial
space.

## 4. What a viable APCI must supply

A successful algebraicity-preserving construction must add a collision
or alternant term whose normalized size grows with the number of
monomials, rather than merely multiplying the one-form exponents. More
precisely, for each \(d\) it needs an algebraic integer matrix on the
\(M_d\)-dimensional monomial packet with

\[
 \tau_d-(M_d-1)\sigma_d>0                           \tag{4.1}
\]

after all embeddings and finite places are included.

This is the legitimate multivariate interpolation-determinant target.
The labelled-collision machinery of arXiv:2611.39117 has the correct
structural feature -- a superlinear collision exponent -- but the current
notes have not coupled it to the Kummer monomial packet under an assumed
polynomial relation.

## 5. Verification

Run `python tools/check-note2227-symmetric-power-ratio.py`.

The checker verifies the monomial dimensions, invariance of the exponent
ratio under symmetric powers, and failure of every fixed ratio at large
degree.
