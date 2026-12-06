# Note 2172. The Cayley-border content is the determinantal divisor of one Cauchy--beta cokernel

## 1. Integral border at (h=0)

Keep Note 2171 with (h=0).  Put
\[
 \delta_j=\operatorname {lcm}(1,3,\ldots,
 2(n+m-1+j)-1),\qquad0\le j<m,                       \tag{1.1}
\]
and clear column (j) of the Hankel pencil by \(\delta_j\).  After the
integral row differences of Note 2171, its lower (r=m-1) rows form the
integer matrix
\[
 \boxed{
 C_{ij}=-{2q^2\delta_j\over2(n+i+j)+1},qquad
 0\le i<r,\quad0\le j<m.}                             \tag{1.2}
\]

Let
\[
 g_{m,n}^{(q)}=\Delta_r(C)
 =\gcd\{\det C_{:,J}:|J|=r\}                          \tag{1.3}
\]
be its maximal determinantal divisor.

## 2. Every maximal minor is explicit

For (0\le s<m), let (J_s=\{0,\ldots,m-1\}\setminus\{s\}).  Cauchy's
double alternant gives
\[
 \boxed{
 \begin{aligned}
 |M_s|:=|\det C_{:,J_s}|
 ={}&(2q^2)^r\left(\prod_{j\in J_s}\delta_j\right)\\
 &\times{2^{r(r-1)}
 \displaystyle\prod_{a=1}^{r-1}a!
 \displaystyle{\prod_{a=1}^{m-1}a!\over s!(m-1-s)!}
 \over
 \displaystyle\prod_{i=0}^{r-1}\prod_{j\in J_s}
 (2(n+i+j)+1)}.
 \end{aligned}}                                       \tag{2.1}
\]
Every displayed quotient is an integer because (1.2) is integral.
Consequently
\[
 \boxed{g_{m,n}^{(q)}=\gcd_{0\le s<m}|M_s|.}          \tag{2.2}
\]
Equivalently, for every prime (p),
\[
 v_p(g_{m,n}^{(q)})=\min_s v_p(M_s),                  \tag{2.3}
\]
where (2.1) reduces the right side to factorial valuations, odd-lcm
valuations, and a finite rectangle of odd linear factors.  This is an
exact all-order BCDD formula; no Smith form of a growing square matrix is
needed.

## 3. Transfer to the affine logarithmic determinant

Let (Z(S)in M_m(\mathbf Z[S])) be the column-cleared Cayley Hankel
pencil.  Its determinant is affine in (S=L_q).  After the same integral
row differences, Laplace expansion along the first row expresses each of
its two coefficients as an integer combination of the maximal minors
(M_s).  Therefore
\[
 \boxed{
 g_{m,n}^{(q)}\mid\operatorname {cont}\det Z(S).}      \tag{3.1}
\]
This is also the (W/A_W(\ker A_U)) factor in the cokernel sequence of
Note 2163.  It is the promised same-determinant-line transfer: no cofactor
loss is hidden in (3.1).

Writing \(\Delta_{m,n}^{(q)}\) for the positive real determinant,
the primitive value consequently satisfies the unconditional bound
\[
 \boxed{
 \log|\operatorname {prim}\det Z(L_q)|
 \le\log\Delta_{m,n}^{(q)}
 +\sum_{j=0}^{m-1}\log\delta_j
 -\log g_{m,n}^{(q)}.}                                \tag{3.2}
\]

## 4. The baseline is critical

The real determinant differs by only (O(m)) in logarithm from the
Jacobi beta determinant
\[
 \prod_{j=0}^{m-1}{(j!)^2\Gamma(n+\tfrac12+j)
 \over\Gamma(n+m+j+\tfrac12)},                        \tag{4.1}
\]
because (1\le(1-v/q^2)^{-1}\le(1-q^{-2})^{-1}).
Formula (2.3) makes the remaining finite-place side an explicit prime
sum.

Exact evaluation of (2.3) through (m=120), for
(n/m\in\{0,1/4,1/2,1,2,4\}), shows that the normalized right side of
(3.2) decreases to zero from above (with prime-step oscillations).  Thus
the proved beta-cokernel divisor restores the entrywise loss to the
critical boundary but does not by itself supply a stable negative
(m^2\)-constant.  This observation is not promoted here to an asymptotic
theorem; proving the corresponding prime-sum limit is straightforward in
form but still requires a written uniform estimate for the minimum in
(2.3).

The structural conclusion is already exact: the strict surplus must come
from the positive-density Ferrers tangent factors of Notes 2133--2134.
The Cayley border and its beta cokernel are the degree-neutral bridge; the
multilevel theta/Ferrers block is the only remaining source capable of
turning (3.2) into a strict product-formula contradiction.

Run

    python tools/check-note2172-cayley-cauchy-divisor.py

