# Note 1974. The actual ray is an adjacent-parameter mixture

## 1. Exact contiguous collapse

Put
\[
 F_x(z)=\sum_{k=0}^n(-1)^k\binom nk^2x^{\underline k}z^k,
 \qquad x=n+u.
\]
On the actual ray (33v=26n+59u), one has (c=59x/33), and therefore
\[
 \boxed{\left(1-{33\theta\over59x}\right)F_x
 ={26\over59}F_x+{33\over59}F_{x-1}.}             \tag{1.1}
\]
Indeed, ((x-1)^{\underline k}=(x-k)x^{\underline k}/x).  Equivalently,
\[
 x^{\underline k}(59x-33k)
 =x\{26x^{\underline k}+33(x-1)^{\underline k}\}
 =26k x^{\underline k}+59x^{\underline{k+1}}.     \tag{1.2}
\]
Thus the actual ray is a positive mixture of two adjacent
falling-factorial multipliers, not a generic specialization of the
failed two-variable monomial cone.

## 2. Adjacent-mixture compound conjecture

For (a,b\ge0), let (Q_{a,b}=aF_x+bF_{x-1}) and, for even (d), define
\[
 \mathcal M_{n,d}(u,a,b)=(-1)^{d/2}
 \det\bigl((\theta^{i+j}Q_{a,b})(1)\bigr)_{0\le i,j<d}.    \tag{2.1}
\]
The new target is:

> For every even (d\ge4) and (n\ge d), every nonzero coefficient of the
> homogeneous polynomial (\mathcal M_{n,d}) in (u,a,b) is positive.

An exact moment-determinant computation, independent of the subset
expansion in Notes 1972--1973, verifies this for
\[
\begin{array}{c|c}
d&n\text{ checked}\\ \hline
4&4\le n\le100,\\
6&6\le n\le12,\\
8&8\le n\le11,\\
10&10\le n\le11.
\end{array}                                                 \tag{2.2}
\]
The analogous cone is false for (d=2), beginning at (n=6); the actual
first pair instead has the independent root/interlacing proof of Note
1969.  Setting ((a,b)=(26,33)) in (2.1) gives the actual ray.

## 3. Positive shifted-falling channels

Vandermonde convolution and the falling-factorial product law give
\[
 (n+u)^{\underline k}
 =\sum_{r=0}^k\binom kr n^{\underline{k-r}}u^{\underline r}, \tag{3.1}
\]
\[
 u^{\underline r}u^{\underline s}
 =\sum_{q=0}^{\min(r,s)}\binom rq\binom sq q!
 u^{\underline{r+s-q}}.                                  \tag{3.2}
\]
Together with (1.2), every fixed particle subset, after removal of its
parity sign, has a positive falling-factorial/LGV realization.  The
remaining obstruction is exactly the alternating subset diagonal
((-1)^{\sum S+d/2}); (3.1)--(3.2) are a positive local model, not yet a
global involution.

## 4. Exact spectral reformulation

Write
\[
 M_x=(\mu_{i+j}(x))_{i,j<d},\qquad
 M_x^{(1)}=(\mu_{i+j+1}(x))_{i,j<d}.
\]
Then
\[
 M_{x-1}=M_x-{1\over x}M_x^{(1)}.                 \tag{4.1}
\]
Whenever (M_x) is invertible, put (J_d=M_x^{-1}M_x^{(1)}).  Thus
\[
 \boxed{{\det(aM_x+bM_{x-1})\over\det M_x}
 =\det\left(aI+b\left(I-{J_d\over x}\right)\right)
 =\prod_{j=1}^d\left(a+b\left(1-{\zeta_j\over x}\right)\right),} \tag{4.2}
\]
where the (\zeta_j) are the zeros of the degree-(d) formal orthogonal
polynomial for the signed (F_x)-functional.

This gives a rigorous sufficient criterion.  If
\[
 (-1)^{d/2}\det M_x>0,
 \qquad \Re\zeta_j<x,                              \tag{4.3}
\]
then every coefficient in (a,b) of (\mathcal M_{n,d}) is positive at
that fixed (x).  A conjugate pair contributes
\[
 a^2+2\Re(1-\zeta/x)ab+|1-\zeta/x|^2b^2,          \tag{4.4}
\]
with positive coefficients.  Hence real-rootedness is unnecessary; the
strict left-half-plane bound is the correct spectral condition.

## 5. Scalar Jacobi shortcut fails

The tempting sufficient conditions (\beta_j<0) and (\alpha_j<x), which
would make the Jacobi matrix similar to ``real diagonal plus real
skew-symmetric'', are false in the target family.  Exact Gram--Schmidt
gives (\beta_2>0) at ((n,x)=(10,10)) and
(\alpha_0=16625/1506>7=x) at ((n,x)=(5,7)).
With (\Delta_j=\det(\mu_{r+s})_{r,s<j}), the exact value is
\[
 \beta_2={\Delta_3\Delta_1\over\Delta_2^2}
 ={7753930747442149030323617906037\over
 2505897202372988834301018453316}>0,                \tag{5.1}
\]
while (\alpha_0=\mu_1/\mu_0).

Therefore a scalar continuant or ordinary positive production matrix
cannot prove (4.3).  The next viable object is a paired (2\times2) block
Schur/transfer matrix, controlling each conjugate pair through the
positive quadratic (4.4).  This block half-plane bound is the precise
remaining gap; proving it gives value positivity for every adjacent
mixture.  The stronger coefficientwise (u,a,b) conjecture would require
a parameter-uniform refinement.

Run

    python tools/check-note1974-adjacent-mixture-ray.py

For the complete (d=4,n\le100) scan, run

    python tools/check-note1974-adjacent-mixture-ray.py --full
