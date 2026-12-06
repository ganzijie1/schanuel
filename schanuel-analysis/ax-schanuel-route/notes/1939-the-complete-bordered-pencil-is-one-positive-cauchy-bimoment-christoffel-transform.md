# Note 1939. The complete bordered pencil is one positive Cauchy-bimoment Christoffel transform

## 1. A single Laplace representation includes the border

Put \(q=L-s=52N\).  For \(t>1\), define

\[
 \rho_0(t)={(t-1)^{q-1}\over\Gamma(q)t},
 \qquad
 \rho_j(t)={(t-1)^{q-j-1}\over\Gamma(q-j)}quad(1\le j<g).
\]

Then every adapted column, including the incomplete-Gamma border, has
the uniform representation

\[
 \boxed{v_j(y)=\int_1^\infty e^{-yt}\rho_j(t)\,dt.} \tag{1.1}
\]

For \(j\ge1\), this is the elementary Gamma integral for
\(e^{-y}y^{j-q}\).  For \(j=0\), differentiate the right side and use
its zero limit at infinity; its derivative is
\(-e^{-y}y^{-q}=v_0'(y)\).

## 2. Adjoint transfer makes the whole binomial packet positive

Combining (1.1) with Note 1938 gives, for \(m=k+\ell\),

\[
 (-1)^my^mD^mv_j(y)
 =\int_1^\infty(yt)^me^{-yt}\rho_j(t)\,dt.
\]

Therefore the complete transferred packet is

\[
 \boxed{\sum_{\ell=0}^h\binom h\ell
 (-1)^{k+\ell}y^{k+\ell}D^{k+\ell}v_j
 =\int_1^\infty(yt)^k(1+yt)^he^{-yt}\rho_j(t)\,dt>0.} \tag{2.1}
\]

Thus the alternating associated-Laguerre expansion of Note 1938 is the
coefficient shadow of a strictly positive Laplace packet.

## 3. Exact positive bivariate moment form

In the double integral use

\[
 x=yt,\qquad r=t^{-1}\in(0,1).
\]

For the low component \(c=1\), set

\[
 d\mu_N(x,r)=
 {x^L(1+x)^he^{-x}r^{s+1}(1-r)^{q-1}\over1+xr}\,dx\,dr, \tag{3.1}
\]

and

\[
 \phi_0(r)={1\over\Gamma(q)},
 \qquad
 \phi_j(r)={r^{j-1}\over\Gamma(q-j)(1-r)^j}quad(1\le j<g). \tag{3.2}
\]

Then both complete bordered component matrices are

\[
 \boxed{
 M^B_{k,j}=\iint x^k\phi_j(r)\,d\mu_N,
 \qquad
 M^H_{k,j}=\iint x^k\phi_j(r)(xr)^L\,d\mu_N.}       \tag{3.3}
\]

The derivation for \(j=0\) uses the extra factor \(1/t=r\) in
\(\rho_0\); this is exactly why the common base measure has
\(r^{s+1}\), rather than \(r^s\).  No separate border remainder remains.

After \(z=r/(1-r)\), the column system is, up to positive constants,

\[
 1,\quad1+z,\quad z(1+z),\ldots,z^{g-2}(1+z),       \tag{3.4}
\]

so it is a strict ECT system.  The only coupling between the two
variables is the Cauchy factor \((1+xr)^{-1}\), whose ordered minors have
checkerboard rather than positive orientation.

## 4. The correct spectral target

Equation (3.3) is the strongest reduction so far: the original
two-component problem is one bordered positive Cauchy bimoment matrix
and its \((xr)^L\) Christoffel transform.  It also explains why ordinary
Loewner arguments do not apply: this is not a symmetric Gram matrix.

High-precision evaluation at \(N=1\) gives four real generalized
eigenvalues of \((M^H)^{-1}M^B\), approximately

\[
 -1.3763\,10^{-75},\quad-1.8879\,10^{-84},\quad
 -3.9290\,10^{-93},\quad-3.9138\,10^{-102}.         \tag{4.1}
\]

Thus the tempting target ``all eigenvalues lie in \((0,1)\)'' is
numerically false; the sign-regular Cauchy coupling is essential.  This
diagnostic is not yet used as an all-scale theorem.  The revised target
is to prove real one-sign spectrum with modulus below one (or merely to
exclude the parity-selected value \((-1)^N\)).  The enormous first-scale
margin is consistent with Note 1936's factorial domination.

Run

    python tools/check-note1939-positive-cauchy-bimoment.py
    python tools/diagnose-note1938-christoffel-spectrum.py

