# Note 1981. The undressed defect core is a square Toeplitz determinant

## 1. Remove the two content multipliers

The positive magnitude in the endpoint Schur sum is

\[
 W_\lambda=s_{\lambda'}(1^m)^2
 { (D+4)_\lambda\over(D+3)_\lambda(C)_\lambda},
 \qquad \lambda\subseteq m^4.                    \tag{1.1}
\]

Before restoring the `C,D` content multipliers, its alternating Schur core
is

\[
 S_m=\sum_{\lambda\subseteq m^4}(-1)^{|\lambda|}
 s_{\lambda'}(1^m)^2.                            \tag{1.2}
\]

This core has an exact positive closed form.

## 2. Gessel's identity makes it a `4 x 4` Toeplitz determinant

Put `mu=lambda'`.  Then `mu_1<=4`, and

\[
 (-1)^{|\mu|}s_\mu(1^m)=s_\mu((-1)^m).
\]

The bounded Schur-sum/Toeplitz identity therefore gives

\[
 S_m=\det(\phi_{i-j})_{0\le i,j<4},              \tag{2.1}
\]

where the Laurent symbol is

\[
 \phi(z)=(1+z)^m(1-z^{-1})^m
 =z^{-m}(z^2-1)^m.                               \tag{2.2}
\]

This is the specialization of Gessel's Toeplitz identity; it can also be
proved directly here from Jacobi--Trudi and Cauchy--Binet.

The coefficients are especially sparse:

\[
 \phi_k=0\quad(k\not\equiv m\pmod2),\qquad
 \phi_{2j-m}=(-1)^{m-j}{m\choose j}.             \tag{2.3}
\]

After sorting row and column indices by parity, the Toeplitz matrix splits
into two `2 x 2` blocks.  The two block determinants agree up to the
permutation sign, so the final determinant is a square.

## 3. Closed positive formula

For `m=2r`, define

\[
 A_{2r}={2r\choose r}^2-{2r\choose r-1}^2.       \tag{3.1}
\]

For `m=2r+1`, define

\[
 A_{2r+1}={2r+1\choose r}^2
 -{2r+1\choose r}{2r+1\choose r-1},             \tag{3.2}
\]

with the second binomial interpreted as zero at `r=0`.  Direct evaluation
of the two parity blocks gives

\[
 \boxed{S_m=A_m^2>0.}                            \tag{3.3}
\]

The numbers `A_m` are the central (largest) Narayana numbers:

\[
 1,3,6,20,50,175,490,1764,\ldots
\]

This proves that the naked rectangular Schur cancellation is not the
source of any sign problem: it is already an exact square.  The unresolved
arithmetic difficulty lies entirely in restoring the content deformation

\[
 {(D+4)_\lambda\over(D+3)_\lambda(C)_\lambda}.   \tag{3.4}
\]

The identity suggests a concrete global strategy: seek a deformed Toeplitz
or biorthogonal determinant in which the parity splitting persists as a
positive product.  It also explains why local Young-edge comparisons miss
the actual cancellation.

For the bounded Schur/Toeplitz identity, see the discussion of Gessel's
identity in [Tracy--Widom, arXiv:math/0210255, Section 4](https://arxiv.org/abs/math/0210255).

Run

    python tools/check-note1981-toeplitz-narayana-core.py

