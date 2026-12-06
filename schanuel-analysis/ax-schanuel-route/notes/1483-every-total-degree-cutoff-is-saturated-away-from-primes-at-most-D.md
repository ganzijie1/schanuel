# Every total-degree cutoff is saturated away from primes at most \(D\)

## 1. Result

Put

\[
 R_D=\mathbf Z[1/D!],\qquad
 Q_s(K)=\prod_{k=0}^{s}(K-k)^{D-s+1},
\]

and

\[
 I_D=\bigcap_{s=0}^{D}(S-s,Q_s(K))\subset R_D[K,S].
\]

Let \(E_t\) be the filtered Hasse-evaluation matrix whose columns are
\(K^iS^j\), \(i+j\leq t\), and whose rows are

\[
 {1\over h!}\partial_K^h\big|_{(k,s)},\qquad
 0\leq k\leq s,\quad 0\leq h\leq D-s.
\]

This note proves the all-degree statement that was left open in Notes 1480
and 1481:

\[
 \boxed{\operatorname{rank}_{\mathbf F_p}E_t
       =\operatorname{rank}_{\mathbf Q}E_t
       \quad\hbox{for every }D,t\hbox{ and every prime }p>D.}       \tag{1}
\]

More strongly, the image of the degree-\(t\) polynomial lattice in
\(R_D[K,S]/I_D\) is a free direct summand.  Thus every nonzero Smith factor
of every rectangular cutoff is a unit in \(R_D\).  This is not inferred
from the full square Ferrers determinant: it follows from a separate
degree-compatible Newton construction.

## 2. Central ordering of the fibres

Write \(r_s=\deg Q_s=(s+1)(D-s+1)\).  Order the horizontal layers from the
centre outwards.  If \(D=2d\), take

\[
 \sigma_0=d,\qquad \sigma_{2j-1}=d-j,\quad
 \sigma_{2j}=d+j\quad(1\leq j\leq d).
\]

If \(D=2d+1\), take

\[
 \sigma_{2j}=d-j,\qquad \sigma_{2j+1}=d+1+j
 \quad(0\leq j\leq d).
\]

Set \(\lambda_v=r_{\sigma_v}\).  Then

\[
\begin{array}{ll}
D=2d:&\lambda_0=(d+1)^2,
\quad\lambda_{2j-1}=\lambda_{2j}=(d+1)^2-j^2,\\[2mm]
D=2d+1:&\lambda_{2j}=\lambda_{2j+1}
=(d+1)(d+2)-j(j+1).
\end{array}                                                        \tag{2}
\]

Besides being decreasing, this special sequence satisfies

\[
 \lambda_w+w-1\leq\lambda_v+v\qquad(0\leq v<w\leq D).             \tag{3}
\]

Indeed, equal values occur only in adjacent pairs, while the drop between
successive pairs is respectively \(2j-1\) or \(2j\).  Summing these drops
gives (3).  This one inequality is the degree control missing from the
full-determinant argument.

## 3. Newton interpolation constructs monic border relations

Define

\[
 B_q(S)=\prod_{\ell<q}(S-\sigma_\ell).
\]

Fix \(v\).  We recursively construct univariate polynomials
\(c_v(K),\ldots,c_D(K)\).  Start with

\[
 c_v=Q_{\sigma_v}.
\]

Suppose \(c_v,\ldots,c_{w-1}\) have been chosen.  Divide

\[
 \sum_{q=v}^{w-1}c_q(K)B_q(\sigma_w)
\]

by the monic polynomial \(Q_{\sigma_w}\), and denote its remainder by
\(R_w(K)\).  Put

\[
 c_w(K)=-{R_w(K)\over B_w(\sigma_w)}.                              \tag{4}
\]

Every factor of \(B_w(\sigma_w)\) is a nonzero integer of absolute value
at most \(D\), hence is a unit of \(R_D\).  Therefore all \(c_w\) lie in
\(R_D[K]\), and monic division gives

\[
 \deg c_w<\lambda_w.                                               \tag{5}
\]

Now set

\[
 G_v(K,S)=\sum_{q=v}^{D}c_q(K)B_q(S).                              \tag{6}
\]

For a layer \(u<v\), every \(B_q(\sigma_u)\) in (6) vanishes.  At a
processed layer \(u\geq v\), (4) makes \(G_v(K,\sigma_u)\) divisible by
\(Q_{\sigma_u}\), and all later Newton terms vanish there.  Hence
\(G_v\in I_D\).

Use graded lexicographic order with \(K>S\).  The first summand in (6) is
monic with leading monomial \(K^{\lambda_v}S^v\).  For \(q>v\), (3) and
(5) give

\[
 \deg(c_qB_q)\leq\lambda_q-1+q\leq\lambda_v+v.                    \tag{7}
\]

If equality occurs, its \(S\)-degree is larger than \(v\), so its
\(K\)-degree is smaller and it is still earlier than
\(K^{\lambda_v}S^v\) in graded lexicographic order.  Consequently

\[
 \operatorname{LM}(G_v)=K^{\lambda_v}S^v.                          \tag{8}
\]

Also

\[
 G_{D+1}=\prod_{s=0}^{D}(S-s)\in I_D,qquad
 \operatorname{LM}(G_{D+1})=S^{D+1}.                              \tag{9}
\]

## 4. The integral initial ideal

Let

\[
 J_D=\langle K^{\lambda_v}S^v:0\leq v\leq D\rangle
       +\langle S^{D+1}\rangle .                                  \tag{10}
\]

Its standard monomials are exactly

\[
 \mathcal O_D=\{K^iS^v:0\leq v\leq D,\ 0\leq i<\lambda_v\}.      \tag{11}
\]

Their number is

\[
 \sum_v\lambda_v=\sum_s r_s={ (D+1)(D+2)(D+3)\over6}.            \tag{12}
\]

The row ideals are pairwise comaximal over \(R_D\), because every
nonzero difference \(s-s'\) is a unit.  Thus the Chinese remainder map
identifies the quotient with

\[
 R_D[K,S]/I_D\simeq\bigoplus_{s=0}^{D}R_D[K]/(Q_s),                \tag{13}
\]

a free module of the rank in (12).  The block alternant from Note 1480
shows directly that the evaluations of (11) have determinant

\[
 \pm\prod_s\prod_{k<\ell\leq s}(\ell-k)^{(D-s+1)^2}
 \prod_{s<t}(t-s)^{\min(r_s,r_t)},                                 \tag{14}
\]

which is a unit of \(R_D\).  Hence (11) is an \(R_D\)-basis.  Equations
(8)--(12) therefore leave no room for another standard monomial.  More
explicitly, division by the monic \(G_v\)'s and \(G_{D+1}\) leaves a unique
remainder in the span of (11).  If the dividend lies in \(I_D\), that
remainder evaluates to zero; the unit determinant (14) forces every one of
its coefficients to vanish.  Hence these relations generate \(I_D\) and
form a monic Groebner basis.  In particular,

\[
 \operatorname{in}_{\rm grlex}(I_D)=J_D                           \tag{15}
\]

over \(R_D\), not merely over \(\mathbf Q\).  Removing redundant
generators in (10) gives exactly the parity formulas conjectured in Note
1480.

## 5. Every rectangular cutoff is a direct summand

The relations (6) are degree nonincreasing by (7).  Division by their
unit leading coefficients therefore reduces every polynomial of total
degree at most \(t\) to an \(R_D\)-linear combination of

\[
 \mathcal O_{D,t}=\{K^iS^v\in\mathcal O_D:i+v\leq t\},             \tag{16}
\]

without ever leaving degree \(t\).  Conversely, (11) says that the
elements of (16) are independent.  Thus the filtered image is precisely
the free direct summand spanned by (16), and

\[
 \operatorname{rank}E_t
 =\sum_{v=0}^{D}\max\{0,\min(\lambda_v,t-v+1)\}.                  \tag{17}
\]

Finally, for every prime \(p>D\), all point differences and all factorials
through \(D\) remain units.  The local Chinese-remainder coordinates in
(13) are equivalent to the Hasse rows defining \(E_t\).  Reducing (16)
modulo \(p\) preserves a basis of the filtered image.  This proves (1).

## 6. Consequence and limitation

This closes the precise algebraic question raised in Note 1481: no
rectangular total-degree cutoff of the restricted logarithmic toy can
create Smith torsion at a prime larger than \(D\).  In particular, moving
to a subterminal layer cannot cancel the large-prime part of the Hasse
factorial wall.

It does **not** prove Schanuel's conjecture.  It is a no-go theorem for this
restricted auxiliary family.  Any successful replacement must change the
local arithmetic module, for example through a genuinely coupled
theta/Frobenius lift, rather than merely selecting another cutoff or
another maximal minor of the same Ferrers evaluation map.

`tools/check-integral-ferrers-cutoffs.py` independently executes the
Newton recursion, checks ideal membership and the degree inequality, and
compares the predicted layers with direct modular ranks in finite ranges.
Those computations audit the formulas; the proof above is all-degree.
