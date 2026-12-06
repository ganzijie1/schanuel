# Note 2188. Ultrashifted signed product-Hankel determinants are led by the first nonzero derivative

## 1. Polynomial composition of the Cayley moment

Let

\[
 I_k=\int_0^1\phi(t)^k\,d\mu(t),\qquad
 \phi(t)={t(1-t)\over1+t},\qquad
 \rho=\max\phi=(\sqrt2-1)^2.                         \tag{1.1}
\]

Let

\[
 f(z)=\sum_{\ell=s}^dc_\ell z^\ell,\qquad c_s\ne0,   \tag{1.2}
\]

with (1\le s\le d).  In the nonlinear application,

\[
 f(z)=P(L-zv),                                        \tag{1.3}
\]

and (s) is the first nonzero directional derivative order of (P) at
(L).

Each sequence (I_k^\ell) is the moment sequence of the product variable

\[
 \Phi_\ell=\prod_{a=1}^\ell\phi(t_a),\qquad
 0\le\Phi_\ell\le\rho^\ell.                          \tag{1.4}
\]

Thus (f(I_k)) is the moment sequence of the finite signed measure

\[
 \sigma_f=\sum_{\ell=s}^dc_\ell(\Phi_\ell)_*
             \mu^{\otimes\ell}.                      \tag{1.5}
\]

Its first component has support endpoint (ho^s); every later component
has endpoint at most (ho^{s+1}), separated by the fixed factor (ho).

## 2. Endpoint lower bound for the leading positive component

Put

\[
 H_{m,n}^{(s)}=\det(I_{n+i+j}^s)_{0\le i,j<m}.        \tag{2.1}
\]

Andreief makes it strictly positive.  The function (phi) has a
nondegenerate quadratic maximum, so its pushforward measure assigns at
least a fixed power of (arepsilon) to every endpoint interval of width
(arepsilon).  The same polynomial endpoint-mass property holds for the
product variable (Phi_s).

Restrict the Andreief integral to (m) disjoint intervals of width
(c/n), separated by (c/n), lying within (O(m/n)) of (ho^s).
When (n\ge C m^2), this gives

\[
 \boxed{
 \log H_{m,n}^{(s)}
 \ge s\{mn+m(m-1)\}\log\rho
      -C_s m^2\log(nm).}                              \tag{2.2}
\]

Only the order of the error is needed below; no sharp endpoint constant is
used.

## 3. Dominance over every higher product component

Expand the signed Andreief determinant for the measure (1.5) according to
which component supplies each particle.  The term using the leading
(ell=s) component for all (m) particles is

\[
 c_s^mH_{m,n}^{(s)}.                                  \tag{3.1}
\]

Every other term contains at least one particle supported in
([0,\rho^{s+1}]).  Relative to a leading endpoint particle, it loses the
factor (ho^n).  Bounding the remaining Vandermonde and total-variation
factors above, and using (2.2), gives

\[
 { |\text{sum of all nonleading terms}| 
  \over |c_s|^mH_{m,n}^{(s)}}
 \le\exp\{-|\log\rho|n+C_{f,s}m^2\log(nm)\}.         \tag{3.2}
\]

Therefore, on any scale

\[
 \boxed{{n\over m^2\log(nm)}\longrightarrow\infty,} \tag{3.3}
\]

the Hankel determinant

\[
 \mathcal H_{m,n}(f)=\det(f(I_{n+i+j}))_{0\le i,j<m} \tag{3.4}
\]

is nonzero for all sufficiently large (m), and

\[
 \boxed{\operatorname {sgn}\mathcal H_{m,n}(f)
       =\operatorname {sgn}(c_s)^m.}                 \tag{3.5}
\]

This proves the analytic noncancellation part of HRP for an arbitrary
fixed polynomial relation: the first nonzero directional derivative wins
after an ultrashift.

## 4. Complete upper bound and the denominator wall

The total variation of (sigma_f) is fixed, and its support is contained
in ([0,\rho^s]).  Hence

\[
 \log|\mathcal H_{m,n}(f)|
 \le s\{mn+m(m-1)\}\log\rho+O_f(m)-\log(m!).         \tag{4.1}
\]

If every entry is cleared naively according to the highest power (d),
the column-lcm cost is

\[
 d\sum_{j=0}^{m-1}\psi(n+m-1+j)
 =d\{mn+\tfrac32m^2\}+o(mn+m^2).                    \tag{4.2}
\]

For (n/m\to\infty), strict smallness requires

\[
 \boxed{2s\log(1+\sqrt2)>d.}                         \tag{4.3}
\]

This fails for the generic quadratic tangent case (s=1,d=2), because
(2\log(1+\sqrt2)=1.762747\ldots<2).

If a collective Ferrers/Smith divisor recovers (d-s) lcm copies per
column, the effective cost in (4.2) becomes (s), and the strict margin is

\[
 s\{2\log(1+\sqrt2)-1\}>0                            \tag{4.4}
\]

on the (mn)-scale.  For (d=2,s=1), Note 2165 supplies exactly one
unconditional lcm copy in positive derivative rows.  Thus the quadratic
case has the correct numerical ledger once the derivative divisor and the
signed-composition Hankel determinant are realized on the same nested
minor of Notes 2186--2187.

## 5. Revised nonlinear Hankel target

For a relation of degree (d) and first directional order (s), the
remaining arithmetic theorem is:

> **DCR\((d,s)\)**: the Ferrers derivative rows transfer at least (d-s)
> complete odd-lcm copies per Hankel column into the second determinantal
> divisor of Note 2187.

Note 2165 proves DCR((2,1)) at the isolated Ferrers-block level.  What is
still required is its preservation under the nested theta-kernel image.
For higher degree, (d-s) is the exact number of missing copies; asking
for fewer cannot cross (4.3) on the ultrashifted scale.

Run

    python tools/check-note2188-signed-product-hankel.py

