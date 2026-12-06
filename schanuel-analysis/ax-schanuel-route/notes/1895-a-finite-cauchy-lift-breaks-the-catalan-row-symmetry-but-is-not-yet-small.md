# Note 1895. A finite Cauchy lift breaks the Catalan row symmetry but is not yet small

## 1. Nonconsecutive Laguerre flags

Let (I=(d_0<\cdots<d_{n-1})).  Write

\[
 \lambda_k=d_{n-k}-(n-k),\qquad 1\le k\le n.             \tag{1.1}
\]

For the monic integral Laguerre polynomials (\ell_d=d!L_d(-x)),

\[
 \det(\ell_{d_i}(x_a))_{i,a}=\Delta(x)\,\mathcal S_I(x), \tag{1.2}
\]

where (\mathcal S_I) is symmetric integral and its top homogeneous part
is the Schur polynomial (s_\lambda).  It is not generally equal to
(s_\lambda): lower Laguerre terms supply lower Schur components.

With both index lists increasing, (1.2) has the displayed sign.  If row or
column labels are presented in orders (\sigma_I,\sigma_J), every determinant
below acquires exactly

\[
 \operatorname {sgn}(\sigma_I)\operatorname {sgn}(\sigma_J). \tag{1.3}
\]

This is the same explicit column-order rule as the arbitrary rational-curve
Hermite/Ferrers determinant of Note 807.  No hidden shape-dependent sign is
introduced.

For two Laguerre index sets (I,J), the endpoint matrix remains diagonal:

\[
 B_{I,J}=((i!)^2\mathbf1_{i=j})_{i\in I,j\in J},\qquad
 \operatorname {rank}B_{I,J}=|I\cap J|.                 \tag{1.4}
\]

At (s=e+\pi), Andréief gives

\[
 \det\Lambda_s(\ell_i\ell_j)
 ={1\over n!}\int\Delta(x)^2\mathcal S_I(x)\mathcal S_J(x)
                 \prod_a d\mu(x_a).                    \tag{1.5}
\]

The exact search used two-block sets

\[
 I(a,h)=\{0,\ldots,a-1\}\cup\{a+h,\ldots,n+h-1\},      \tag{1.6}
\]

and shifted analogues for (J).  Zero overlap makes the reduced polynomial
a constant primitive unit: the apparent zero energy is merely the period-free
factorization (D(s)=c s^n).  With positive-density overlap, no negative
primitive value was found.  Requiring at least three common indices gives
minimum energies (0.555) at (n=6) and (0.611) at (n=7) in the audited
two-block window.  Thus ordinary gap engineering does not beat Note 1894.

## 2. Why the Catalan rows cannot be inserted naively

The OpenAI Catalan construction uses

\[
 \begin{aligned}
 P_r(t)&=(1-t)^h t^{C-1}T_{|r-g|}(1/t),\\
 D_r(t)&=\operatorname {sgn}(r-g)(1-t)^h t^{C-1}
                         U_{|r-g|-1}(1/t).
 \end{aligned}                                           \tag{2.1}
\]

These are integer polynomials.  The apparent division by (t) is cancelled
by (t^{C-1}); no extra factor (2) is required.  The original definition
(P_r=(R_r+R_r^*)/2) is integral precisely because it equals the normalized
Chebyshev polynomial in (2.1).  Also (D_g=0).

There is an immediate obstruction:

\[
                         P_{g-d}=P_{g+d}.                 \tag{2.2}
\]

Consequently a matrix whose (r)-th row depends linearly only on (P_r)
has duplicate rows whenever both indices occur.  The direct matrices
(\Lambda_s(P_r\psi_k)), and even a Cauchy lift using only (P_r), are
identically singular.  This is not an asymptotic failure; it is an exact
rank defect.

The antisymmetric rows satisfy (D_{g-d}=-D_{g+d}).  They are therefore the
natural second channel needed to separate the duplicate (P)-rows.

## 3. Finite Cauchy lift

For

\[
 K_L(x,y)=\sum_{m=0}^{L-1}(xy)^m,
\]

define the same-weight lift

\[
 \mathcal C_L(P,\psi)
 =\sum_{m<L}\Lambda_s(Px^m)\int_0^1y^m\psi(y)\,dy.       \tag{3.1}
\]

At the actual point this is

\[
 \iint P(x)K_L(x,y)\psi(y)\,d\mu(x)dy.                 \tag{3.2}
\]

Two applications of Andréief give

\[
 \det(\mathcal C_L(P_r,\psi_k))
 ={1\over(n!)^2}\iint
 \det(P_r(x_a))\det(K_L(x_a,y_b))\det(\psi_k(y_b))
 \prod_a d\mu(x_a)dy_a.                                \tag{3.3}
\]

Algebraically, if (U_{rm}=\Lambda_s(P_rx^m)) and
(V_{mk}=\int y^m\psi_k(y)dy), then (C=UV), and

\[
 \det C=\sum_{|S|=n}\det U_{:,S}\det V_{S,:}.           \tag{3.4}
\]

For monomial features,

\[
 \det K_L(x_a,y_b)=\Delta(x)\Delta(y)
 \sum_{\lambda\subseteq((L-n)^n)}s_\lambda(x)s_\lambda(y), \tag{3.5}
\]

with positive coefficient one and canonical increasing feature order.
Equations (1.3) and (3.5) completely control the sorting signs.

However (3.1) still depends only on (P_r), so (2.2) keeps it singular.

## 4. The first full-rank split lift

Take the Catalan columns

\[
 \psi_k(y)=y^{b+k}(1-y)^q,qquad
 V_{mk}={ (b+k+m)!q!\over(b+k+m+q+1)!}.                 \tag{4.1}
\]

Use a shifted second weight

\[
 W_{mk}={ (b+1+k+m)!q!\over(b+1+k+m+q+1)!}.             \tag{4.2}
\]

The split candidate is

\[
 C^{\rm split}_{rk}(s)
 =s\sum_{m<L}A(P_rx^m)V_{mk}
  -\sum_{m<L}B(D_rx^m)W_{mk}.                           \tag{4.3}
\]

It has the rectangular factorization

\[
 C^{\rm split}=[,sU_A\; -U_D,]
                 \begin{bmatrix}V\\W\end{bmatrix},    \tag{4.4}
\]

so Cauchy--Binet applies over (2L) features.  The shifted weight prevents
the symmetric and antisymmetric channels from recombining into the old
one-variable Hankel pairing.

There is also an exact rationality ledger.  Let

\[
 \delta_k=\operatorname {lcm}_{m<L}
   (\operatorname {den}V_{mk},\operatorname {den}W_{mk}). \tag{4.5}
\]

If (s=u/v\in\mathbf Q), then column (k) of (4.3), multiplied by
(v\delta_k), is integral.  Hence

\[
 v^n\prod_{k<n}\delta_k\det C^{\rm split}(u/v)\in\mathbf Z. \tag{4.6}
\]

This is an exact sufficient denominator.  It is not claimed minimal.

## 5. Toy exact results

Ratio-compatible toys take (a=b+q), (L=n+a), and (C=L+g).  Exact
rational determinants give:

| (n,b,q,g,h) | rank of (P)-only | rank of split | split primitive energy |
|---:|---:|---:|---:|
| (3,1,1,1,1) | 2 | 3 | 0.393 |
| (4,1,1,1,1) | 3 | 4 | 3.452 |
| (5,1,1,1,1) | 4 | 5 | 2.938 |
| (6,1,1,1,1) | 5 | 6 | 2.709 |
| (8,1,1,1,1) | 7 | 8 | 2.486 |

Thus the finite split Cauchy lift really restores full rank.  But every
audited primitive energy is positive.  These values are not yet the final
arithmetic normalization: the ordinary monomial features pay large Beta
denominators, and their powers of two have not been placed in a local Smith
normal form.

## 6. Verdict and next target

Nonconsecutive Laguerre flags and ordinary two-block Ferrers shapes do not
produce a negative primitive window.  The Catalan rows identify a sharper
structural lesson: (P)-only constructions are exactly singular, whereas a
two-channel (P/D) Cauchy lift with mismatched Beta weights is full rank.

The next candidate should replace the monomials (x^m,y^m) by divided-power
or binomial Cauchy features.  The required test is whether their local Smith
normalization removes the Beta denominator wall while preserving the split
full rank.  No (p)-adic surplus theorem is claimed here.

Run

    python tools/explore-ferrers-laguerre-index-sets.py
    python tools/explore-cauchy-lift-catalan-rows.py
    python tools/check-note1895-cauchy-lift-catalan-rows.py

