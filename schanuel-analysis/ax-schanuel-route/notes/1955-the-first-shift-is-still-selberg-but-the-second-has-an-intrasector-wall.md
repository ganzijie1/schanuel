# Note 1955. The first shift is still Selberg, but the second has an intrasector wall

## 1. The correct endpoint convolution only supplies a positive kernel

Retain the notation of Note 1951.  Thus

\[
 M=L-1,\qquad h(x)=(e^x-1)^M,\qquad z=e^x,
\]

and the sharp Hankel determinant has the exact representation

\[
 E_m(r)=\int_{x_1<\cdots <x_m}A_{m,r}(x)K_m(x)\,dx,             \tag{1.1}
\]

where

\[
 A_{m,r}=\det[\theta^{r+i}(z_a-1)^M]_{0\leq i<m,1\leq a\leq m},
 \qquad \theta=z{d\over dz},                                  \tag{1.2}
\]

and

\[
 K_m=\det[(-1)^jg^{(j)}(x_a)]_{1\leq a\leq m,0\leq j<m}>0.   \tag{1.3}
\]

The reversed endpoint variable of the measure in (1.3) is

\[
 S=RW,
\]

with independent factors

\[
 {\mathbb E}R^k={\Gamma(A-k)\over\Gamma(A)}{2L\over2L-k},
 \qquad
 W\sim L(1+w)^{-L-1}dw,
 \qquad
 {\mathbb E}W^k={1\over\binom{L-1}{k}}.                       \tag{1.4}
\]

On logarithms, multiplication in (1.4) is convolution.  The continuous
Cauchy--Binet formula for a convolution \(g=g_1*g_2\) writes every
translation minor of \(g\) as an integral of a product of translation
minors of \(g_1\) and \(g_2\).  Passing one set of nodes to a confluent
limit gives

\[
 K_m^g(x)=\int_{u_1<\cdots<u_m}
 \det[g_1(x_i-u_a)]K_m^{g_2}(u)\,du.                           \tag{1.5}
\]

All factors in (1.5) are nonnegative for the PF-infinity factors at
hand.  An HCIZ representation of the translation determinant gives the
same conclusion: it refines \(K_m\) into positive factors, but supplies
no sign with which to cancel a residual sign of \(A_{m,r}\).  Therefore
a pointwise Selberg-square reduction preserving the particle variables
is possible only if the derivative alternant itself has fixed sign.

## 2. The first shifted alternant still has a closed product

The zero-shift identity of Note 1950 has a first-shift companion:

\[
\boxed{
 A_{m,1}=(-1)^{\binom m2}
 \left(\prod_{i=1}^{m}(M)_i^{\rm fall}\right)
 \Delta(z)\prod_{a=1}^m z_a(z_a-1)^{M-m}.}                    \tag{2.1}
\]

Indeed, every entry in (1.2) has a factor \(z_a\).  After removing it
from column \(a\), divide that column by \((z_a-1)^{M-m}\).  The
remaining row polynomials have degree at most \(m-1\); in the reversed
power basis their coefficient matrix is anti-triangular with diagonal
\((M)_1^{\rm fall},\ldots,(M)_m^{\rm fall}\).  Its determinant gives
(2.1).

Consequently (1.1), (1.3), and (2.1) prove the additional all-scale
half-layer

\[
\boxed{E_m(1)>0\quad\hbox{when}\quad m\equiv M=L-1\pmod2.}     \tag{2.2}
\]

Since \(L=59N\), this is \(m\equiv N-1\pmod2\).  Thus the exact
one-wall mechanism survives one positive moment shift at every particle
order, not merely at low order.

## 3. The second shift has a wall inside one geometric sector

The product collapse stops sharply at \(r=2\).  For two particles,
direct elimination gives

\[
\begin{split}
 A_{2,2}(z_1,z_2)
  ={}&-M^2(M-1)z_1z_2(z_2-z_1)
       (z_1-1)^{M-3}(z_2-1)^{M-3}\\
 &\times\bigl(M(M-1)z_1z_2-M(z_1+z_2)+2\bigr).                \tag{3.1}
\end{split}
\]

The final factor is not sign-definite even in the single chamber
\(0<z_1<z_2<1\).  For every \(M\geq5\), put

\[
 (z_1,z_2)=\left({1\over4M},{1\over2M}\right).
\]

Then the factor is

\[
 {11M-1\over8M}>0.                                             \tag{3.2}
\]

At

\[
 (z_1,z_2)=\left({1\over4M},{1\over2}\right)
\]

it equals

\[
 {-3M+13\over8}<0.                                             \tag{3.3}
\]

This is an exact same-sector counterexample at every actual scale,
where \(M=59N-1\geq58\).  It is stronger than the scalar internal wall
of Note 1951: increasing particle order does not restore a Chebyshev
orientation.

## 4. Consequence for Andreief, HCIZ, and Selberg attempts

Equations (1.3) and (1.5) show that all standard TP convolution or HCIZ
refinements multiply (3.1) by positive kernels.  Hence they cannot turn
the actual integrand into one square, or into a Selberg density times a
fixed-sign insertion, by a pointwise identity on the same ordered
particle chamber.  The obstruction occurs already at \((m,r)=(2,2)\).

This does not rule out a nonlocal integral identity which first sums
different sign regions.  Indeed the discrete formula

\[
 E_m(r)=\sum_{0\leq n_1<\cdots<n_m\leq M}
 \left(\prod_a(-1)^{M-n_a}a_{n_a}n_a^r\right)\Delta(n)^2      \tag{4.1}
\]

shows that such an identity would have to perform a genuine global
Pearson/Meixner cancellation.  It cannot follow from total positivity
of the endpoint convolution alone.

Thus the precise outcome is:

1. \(r=0\) and \(r=1\) have exact one-wall Selberg-type alternants and
   yield the parity-positive families of Notes 1950 and (2.2);
2. \(r=2\) is the first genuine residual-alternant layer; and
3. all higher-shift progress must use a nonlocal full-packet identity,
   not a sectorwise TP/HCIZ square.

Run

    python tools/check-note1955-first-shift-and-intrasector-wall.py
