# Note 1957. Hurwitz continued fractions reduce the window to the base row and positive diagonals

## 1. The signed recurrence has the Hurwitz orientation

For the shifted functional

\[
 {cal L}_u(f)={\cal L}(x^u f),\qquad
 D_m(u)=\det(\mu_{u+i+j})_{0\leq i,j<m},
\]

let \(p_n^{[u]}\) be its monic formal orthogonal polynomials. Whenever
the required pivots are nonzero, write

\[
 p_{n+1}^{[u]}(x)=(x-\alpha_n^{[u]})p_n^{[u]}(x)
                  -\beta_n^{[u]}p_{n-1}^{[u]}(x).             \tag{1.1}
\]

If \(E_j(u)>0\) for \(j\leq K\), then

\[
 \beta_n^{[u]}={D_{n+1}(u)D_{n-1}(u)\over D_n(u)^2}<0
 \qquad(1\leq n<K).                                          \tag{1.2}
\]

Put \(\gamma_n^{[u]}=-\beta_n^{[u]}>0\) and
\(q_n^{[u]}(z)=(-1)^n p_n^{[u]}(-z)\). Then

\[
 \boxed{q_{n+1}^{[u]}(z)
 =(z+\alpha_n^{[u]})q_n^{[u]}(z)
  +\gamma_n^{[u]}q_{n-1}^{[u]}(z).}                         \tag{1.3}
\]

## 2. A two-line continued-fraction Hurwitz theorem

Suppose \(\alpha_n>0\) and \(\gamma_n>0\). Set
\(R_n=q_{n-1}/q_n\). The recurrence gives

\[
 R_1(z)={1\over z+\alpha_0},\qquad
 R_{n+1}(z)={1\over z+\alpha_n+\gamma_nR_n(z)}.              \tag{2.1}
\]

For \(\Re z\geq0\), induction gives \(\Re R_n(z)>0\): a number
with positive real part has a reciprocal with positive real part.
No denominator in (2.1) vanishes there. Therefore every \(q_n\) is
Hurwitz stable and

\[
 q_n(0)=(-1)^np_n(0)>0.                                     \tag{2.2}
\]

This allows nonreal zeros. It is compatible with Note 1954's exact
example: \(p_8^{[0]}\) at \(N=2\) has a nonreal conjugate pair even
though the reflected polynomial remains Hurwitz stable.

## 3. Conditional propagation of the whole Ferrers window

The one-step Christoffel identity is

\[
 {D_m(u+1)\over D_m(u)}=(-1)^mp_m^{[u]}(0)=q_m^{[u]}(0).      \tag{3.1}
\]

Let

\[
 K(u)=\min\left(4N,\left\lfloor{10N-u\over2}\right\rfloor\right).
\]

Assume that the complete base row has \(E_m(0)>0\) for
\(1\leq m\leq4N\), and that \(\alpha_n^{[u]}>0\) at every required
shift for \(0\leq n<K(u+1)\). Then induction on \(u\) proves

\[
 \boxed{E_m(u)>0\quad(1\leq m\leq K(u)),}                   \tag{3.2}
\]

the exact sharp triangle of Note 1945. Positivity of the current row
makes every \(\gamma_n^{[u]}\) positive by (1.2); the continued fraction
gives (2.2); and (3.1) preserves the determinant sign in the next row.

Thus the two-dimensional no-zero theorem has a smaller sufficient
interface: the full \(u=0\) hard-wall row plus positivity of the Jacobi
diagonals under successive Christoffel transforms.

## 4. What remains unproved

This is a conditional reduction, not a proof of the base row. The sign
\(\gamma_n^{[u]}>0\) is equivalent to adjacent determinant signs in the
current row and cannot be assumed before that row is known. Nor does
support on positive nodes force \(\alpha_n^{[u]}>0\) for a signed
functional.

Exact rational scans for the complete target triangles at \(N=1,2\),
and high-precision scans at \(N=3,4\), find all required
\(\alpha_n^{[u]}>0\) and all reflected polynomials Hurwitz stable. This
is evidence only. The next proof target is a Pearson or hard-wall tau
argument for the base row and the diagonal inequalities; ordinary
real-root interlacing is false and unnecessarily strong.

Run

    python tools/check-note1957-hurwitz-propagation.py

