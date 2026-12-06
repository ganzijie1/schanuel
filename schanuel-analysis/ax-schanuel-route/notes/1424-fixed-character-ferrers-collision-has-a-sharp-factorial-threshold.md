# Fixed-character Ferrers collision has a sharp factorial threshold

## 1. The quantity that must be compared

Let a fixed-character exponential Ferrers determinant have `N` columns,
distributed over `F` consecutive characters with multiplicities

\[
                         m_0,\ldots,m_{F-1},qquad
                         \sum_jm_j=N.                   \tag{1.1}
\]

The exact Hasse determinant constant from Note 1422 is

\[
 C(m)=
 {\prod_j\prod_{i=0}^{m_j-1}i!\over\prod_{k=0}^{N-1}k!}
 \prod_{j<\ell}(\ell-j)^{m_jm_\ell}.                   \tag{1.2}
\]

Thus its exact logarithmic arithmetic loss is

\[
                         A_{\rm fact}:=-\log|C(m)|.      \tag{1.3}
\]

It is essential to use (1.2), not merely the sum of factorials inside each
character block.  The global Hasse denominator and the cross-character
Vandermonde cancel only partially.  For a bounded diffuse profile

\[
 m_j={N\over F}\rho(j/F)+o(N/F),qquad
 \int_0^1\rho=1,                                       \tag{1.4}
\]

Note 1422 gives

\[
 A_{\rm fact}={N^2\over2}\log{N\over F}
 -N^2\{\tfrac34+I(\rho)\}+o(N^2),                     \tag{1.5}
\]

where

\[
 I(\rho)=\int_{0<x<y<1}\rho(x)\rho(y)\log(y-x)\,dx\,dy. \tag{1.6}
\]

Rows of the same analytic type give the collision count

\[
 K=\sum_j{m_j\choose2}
   ={N^2\over2F}\int_0^1\rho(x)^2dx+o(N^2/F).          \tag{1.7}
\]

If one same-type pair supplies logarithmic gain `g_D`, the collision
saving is `S_coll=K g_D`.  The factorial route therefore has the sharp
leading acceptance condition

\[
 \boxed{
 g_D>{F\over\int\rho^2}\log{N\over F}+O_\rho(F).}      \tag{1.8}
\]

A bounded gain per pair, or merely `O(log D)`, cannot pay a diffuse
fixed-character determinant when `F` grows.

## 2. Exact total-degree simplex ledger

For the triangle of monomials `X^iY^j`, `i+j<=d`, put `F=d+1`.  The
frequency `j` has multiplicity

\[
 m_j=F-j,qquad
 N={F(F+1)\over2}.                                     \tag{2.1}
\]

The profile is `rho(x)=2(1-x)`, so

\[
 I(\rho)=-{7\over8},qquad
 \int_0^1\rho^2={4\over3}.                             \tag{2.2}
\]

Moreover the collision count is exact:

\[
                         K_\triangle=\sum_{j=0}^{F-1}{F-j\choose2}
                           ={F+1\choose3}.              \tag{2.3}
\]

Consequently

\[
 A_{\rm fact}={N^2\over2}\log{N\over F}+{N^2\over8}+o(N^2),          \tag{2.4}
\]

and the required gain per collision is

\[
 \boxed{
 g_D>{3F\over4}\log{N\over F}+{3F\over16}+o(F).}      \tag{2.5}
\]

Since `N/F=(F+1)/2`, this is of order `D log D` per collision.  The total
collision count is only of order `D^3`, while the exact factorial loss is
of order `D^4 log D`.

## 3. The LCM certificate is a different arithmetic lower bound

For a truncated logarithm, Note 1423 factors every closed Ferrers minor as
a fixed character times a rational constant and proves

\[
             \operatorname{den}(C_{R,S,T})mid L_T^E,
 \qquad L_T=\operatorname{lcm}(1,\ldots,T-1),           \tag{3.1}
\]

where

\[
                         E=\sum_{(i,j)\in S}i-sum_{(s,\beta)\in R}\beta. \tag{3.2}
\]

Hence the certified LCM cost is

\[
                         A_{\rm lcm}=E\psi(T-1),qquad
                         \psi(U)=\log\operatorname{lcm}(1,\ldots,U).    \tag{3.3}
\]

This must use the actual `E` after row recovery; a common denominator is
not paid once.  If an exact evaluation such as (1.2) and (3.3) both apply
to the same rational number, they are two lower-bound certificates, not
two costs to be added.  One uses the sharper certified bound

\[
                         A_{\rm arith}\le
                         \min(A_{\rm fact},A_{\rm lcm}).                \tag{3.4}
\]

Independent denominator factors are added only when a separate
factorization proves that they coexist.

For the triangular column set and rows with `beta=0`,

\[
 E=\sum_{i+j\le d}i={F+1\choose3}=K_\triangle.          \tag{3.5}
\]

Thus the LCM certificate asks only

\[
                         g_D>\psi(T-1).                 \tag{3.6}
\]

If `T=cD^t`, then `psi(T-1)=cD^t+o(D^t)`.  For `t<=1`, the exact
factorial threshold (2.5) is larger, while for `t>1` the LCM certificate is
larger.  Which certificate is available depends on whether the selected
truncated minor is proved nonzero and whether its exact value is known.
Formula (3.6) does not itself prove rank.

## 4. Sparse profiles `N=D^p`

Let the number of occupied characters be

\[
                         F=D^q,qquad N=D^p,qquad
                         a=p-q>0,                       \tag{4.1}
\]

and assume a bounded diffuse profile.  Then

\[
 A_{\rm fact}={a\over2}D^{2p}\log D+O(D^{2p}),qquad
 K={\|\rho\|_2^2\over2}D^{2p-q}(1+o(1)).              \tag{4.2}
\]

Suppose

\[
                         g_D=\gamma D^u\log D+O(D^u).  \tag{4.3}
\]

The exact factorial alternatives are

\[
\begin{array}{c|c}
u>q&\text{a strict power-scale window exists},\\
u<q&\text{no window},\\
u=q&\gamma>{p-q\over\|\rho\|_2^2}.
\end{array}                                             \tag{4.4}
\]

For a rectangular profile `rho=1`, the endpoint constant is simply
`gamma>p-q`.

Assume also that `E/K -> eta>0` and `T=cD^t`.  The LCM certificate requires

\[
                         g_D>\eta cD^t(1+o(1)).         \tag{4.5}
\]

Therefore (4.3) beats the LCM bound when `u>=t` (strictly at `u=t`
because of the extra `log D`) and fails when `u<t`.  To beat both
independent costs, if both really occur, one needs

\[
                         u>q,qquad u\ge t,             \tag{4.6}
\]

with the endpoint constant from (4.4).  If (1.2) and (3.3) are alternative
certificates for the same determinant, it is enough to beat the smaller
of their two right sides.

In the common one-dimensional frequency situation `q=1`, every diffuse
profile with `N=D^p` therefore needs a gain of order

\[
                         D(p-1)\log D                  \tag{4.7}

per same-frequency collision to pay the exact factorial determinant.

## 5. Several centres and transverse type packets

Let `R=JK` be the product of the number of unrelated algebraic centres and
additional transverse type packets, while the total row budget `N` stays
fixed.  In the optimistic balanced model this replaces `F` by `RF` and
the average occupancy `N/F` by `N/(RF)`.  The factorial threshold becomes

\[
 g_D>{RF\over\|\rho\|_2^2}
                 \log{N\over RF}+O(RF).                \tag{5.1}
\]

Thus fixed `R>1` worsens the leading constant by `R`; the reduction of the
logarithm is only additive.  If `R` grows polynomially but remains below
`N/F`, the damage is stronger.  For the triangle, the fixed-`R` leading
condition is

\[
                         g_D>{3RF\over4}
                         \log{N\over RF}+O(RF).         \tag{5.2}
\]

The LCM ratio `E/K` is likewise multiplied by `R` if `E` is unchanged.
Replicating all rows at every centre instead multiplies the arithmetic cost
and collision saving by the same `J`; it creates no surplus.

Accordingly, multiple centres or transverse groups help only if a separate
global transport theorem identifies their analytic types, so that `F` is
not replaced by `RF`.

## 6. Verdict for the current fixed-character route

Fixed character removes an uncontrolled transcendental minor, but it does
not lower (1.5).  A degree-faithful Ferrers profile has the strict exact
threshold (1.8).  Ordinary Cauchy collision supplies at most a logarithmic
gain per pair and therefore has no window when `F` grows polynomially.

There are only two possible escapes:

1. a tail or arithmetic mechanism supplies `g_D` on the scale
   `F log(N/F)` with a strictly larger constant;
2. a sparse-row determinant has a new exact arithmetic value much cheaper
   than (1.2) and than the uniform LCM bound (3.3).

The mixed-radix determinant of Note 1425 is of the second kind and must be
audited separately against its exact tail assignment.  It is not covered
by the diffuse complete-Hasse no-window statement proved here.

## 7. Verification

`tools/check-fixed-character-ferrers-ledger.py` verifies the exact
confluent formula, the total-degree collision and additive-exponent
identities, convergence to the constants in (2.4)--(2.5), the rectangular
`N=D^p`, `F=D^q` threshold, the exact LCM/Chebyshev identity, and the
multi-type scaling in (5.1).

