# Note 1942. The binomial packet reduces to one alternating Hankel wall

## 1. The binomial rows are only a Pascal left factor

Put

\[
 A^{(h)}_{k n}=\sum_{\ell=0}^{h}{h\choose\ell}
 \Gamma(L+k+\ell+n+1),\qquad 0\leq k<g,quad 0\leq n<L,
\]

and let

\[
 A^{(0)}_{m n}=\Gamma(L+m+n+1),\qquad 0\leq m<g+h.
\]

If

\[
 ({\cal P}_h)_{km}=
 \begin{cases}{h\choose m-k},&0\leq m-k\leq h,\\0,&\text{otherwise},\end{cases}
\]

then, entry by entry,

\[
 \boxed{A^{(h)}={\cal P}_hA^{(0)}.}                 \tag{1.1}
\]

The matrix \({\cal P}_h\) is totally nonnegative: it is the path
matrix of the usual Pascal network.  Moreover every principal minor
\({\cal P}_h[I,I]\) equals one.  Consequently, if
\(C_0J_g\) is rectangular strictly totally positive, then

\[
 C_hJ_g={\cal P}_hC_0J_g                         \tag{1.2}
\]

is strictly totally positive.  Indeed every Cauchy--Binet summand is
nonnegative and the summand with the intermediate row set equal to the
chosen output row set is strictly positive.  Thus the binomial packet
does not create the remaining cancellation; it can be removed from the
proof target.

For the Catalan ratios, the reduced core has size

\[
 p\times q=(g+h)\times g=6N\times4N,\qquad L=59N. \tag{1.3}
\]

## 2. The reduced ADB core is a signed Hankel form

Use the beta factor of Note 1941,

\[
 B_{n0}=w(n),\qquad
 B_{nj}=w(n)(n+L+1)(n+s+2)_{j-1}\quad(j\geq1),
\]

where \(w(n)=\Gamma(n+s+2)/\Gamma(n+L+2)\).  Define

\[
 \omega_n=(-1)^{L-1-n}{\Gamma(n+s+2)\over n+L+1},\qquad
 {cal L}_N(f)=\sum_{n=0}^{L-1}\omega_nf(n),       \tag{2.1}
\]

and the two monic nested polynomial flags

\[
 R_k(x)=(x+L+1)_k,
\]

\[
 P_0(x)=1,\qquad
 P_j(x)=(x+L+1)(x+s+2)_{j-1}\quad(j\geq1).       \tag{2.2}
\]

Cancelling the adjacent Gamma factors in \(A^{(0)}DB\) gives the exact
identity

\[
 \boxed{(C_0)_{kj}={\cal L}_N(R_kP_j).}           \tag{2.3}
\]

Let

\[
 \mu_d={\cal L}_N(x^d),\qquad
 H_N=(\mu_{a+b})_{0\leq a<p,\ 0\leq b<q}.        \tag{2.4}
\]

The coefficient arrays of the two flags (2.2) are unit lower
triangular totally nonnegative matrices.  This follows directly from
their positive bidiagonal recurrences

\[
 R_{k+1}=(x+L+k+1)R_k,
\]

\[
 P_1=(x+L+1)P_0,qquad
 P_{j+1}=(x+s+j+1)P_j\quad(j\geq1),               \tag{2.5}
\]

or, equivalently, from the corresponding planar coefficient networks.
If these arrays are denoted by \(U_R,U_P\), then

\[
 C_0=U_RH_NU_P^T.                                 \tag{2.6}
\]

After reversing the \(q\) columns,

\[
 C_0J_q=U_R(H_NJ_q)(J_qU_P^TJ_q).                 \tag{2.7}
\]

Both outside factors are unit triangular TN.  Hence the remaining
all-scale determinant theorem is reduced to the single statement

\[
 \boxed{H_NJ_{4N}\text{ is rectangular STP for every }N\geq1.} \tag{2.8}
\]

This is a finite signed-moment theorem, with no incomplete Gamma
function, Cauchy denominator, border exception, or binomial packet left.

## 3. Exact finite evidence for the new wall

The rectangular Fekete boundary minors of \(H_NJ_{4N}\) are all
strictly positive for

\[
 N=1,2,3,4.                                       \tag{3.1}
\]

The computation is exact over the rationals.  It tests, for every
order, the top consecutive-column minors and the left
consecutive-row minors.  These are the initial minors in the
rectangular total-positivity criterion.  Thus (2.8) is certified at the
first four scales, not merely sampled numerically.

This finite certificate is evidence only; the uniform proof of (2.8)
is still the analytic gate.

## 4. Why a general alternating-sandwich theorem cannot be used

It is tempting to assert that \(ADB\) is reverse TP whenever \(A,B\)
are STP and \(D\) has alternating signs.  This is false even in the
smallest useful example.  Let \(L=3\),

\[
 A_{in}=x_i^n,\quad B_{nj}=y_j^n,\quad
 (x_1,x_2)=(y_1,y_2)=(1,2),\quad D=\operatorname{diag}(1,-1,1).
\]

Both rectangular Vandermonde matrices are STP, but

\[
 ADB=\begin{pmatrix}1&3\\3&13\end{pmatrix},
 \qquad \det(ADB)=4>0,                            \tag{4.1}
\]

whereas a reverse-TP matrix would have a negative determinant of order
two.  Therefore the proof of (2.8) must use the special factorial
weight (2.1), not an abstract alternating-diagonal closure rule.

The next target is to represent the Fekete minors of (2.4) by finite
differences or a sign-definite beta integral.  That is now the whole
noncancellation problem for the Catalan \(e+\pi\) determinant.

Run

    python tools/check-note1942-alternating-hankel-wall.py

