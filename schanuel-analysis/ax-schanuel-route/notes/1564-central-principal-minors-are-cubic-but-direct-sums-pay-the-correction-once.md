# Note 1564. Central principal-part minors are cubically tall, while an orthogonal multicentre sum pays one correction height

Note 1562 left two precise questions.  Can primitive row normalization lower
the local Andreief bound from \(O(D^3)\) to \(O(D^2\log D)\)?  If not, does
multicentre interpolation multiply the correction height by the number of
centres?  This note gives opposite answers: a concrete primitive maximal
minor has height \(\Omega(D^3)\), but the same centre-equivariant correction
on an orthogonal direct sum has exactly the one-centre adelic operator
height.  The latter applies to the Schanuel construction only after a still
open packet-identification theorem.

## 1. A square one-fibre family

Take

\[
                     s=m=n,\qquad D=s+m-1=2n-1.
\]

For \(1\le r<n\), the principal-part matrix of Notes 1530 and 1535 is

\[
 A_{r,(k,\ell)}={\rho_{k,n-r-\ell}\over r!},
 \quad 0\le k\le n,\quad1\le\ell\le n-r,             \tag{1.1}
\]

and is zero when \(\ell>n-r\).  Here

\[
 {1\over R_k(z)}=\sum_{a\ge0}\rho_{k,a}z^a,
 \qquad
 R_k(z)=\prod_{u\ne k}(k-u+z)^n.                    \tag{1.2}
\]

Put \(L_n=\operatorname {lcm}(1,\ldots,n)\), and multiply row \(r\) by

\[
                   c_r=(n!)^nL_n^{n-r-1}r!.         \tag{1.3}
\]

Note 1535's denominator formula proves that the resulting row \(Z_r\) is
integral.  Let \(g_r\) be the gcd of **all** entries of \(Z_r\), and put
\(P_r=Z_r/g_r\).  Thus \(P_r\) is the actual primitive integer row, not a
row made primitive only on the minor selected below.

## 2. Endpoint control of the complete row gcd

The constant principal part is

\[
 \rho_{k,0}={(-1)^{n(n-k)}\over(k!(n-k)!)^n}.         \tag{2.1}
\]

For every row \(r\), the column \((0,n-r)\) occurs in that same row and is
nonzero.  Equations (1.1)--(1.3) give

\[
                  |Z_{r,(0,n-r)}|=L_n^{n-r-1}.      \tag{2.2}
\]

Because \(g_r\) divides every coordinate of the complete row,

\[
                         g_r\le L_n^{n-r-1}.         \tag{2.3}
\]

This is the only content estimate needed.  It does not assume that the
endpoint coordinate is the row gcd.

Fix the central node

\[
                         k_0=\lfloor n/2\rfloor.
\]

At the diagonal column \((k_0,n-r)\), (2.1) gives

\[
 |Z_{r,(k_0,n-r)}|
 =\binom n{k_0}^{n}L_n^{n-r-1}.                     \tag{2.4}
\]

Dividing (2.4) by \(g_r\) and using (2.3) proves the exact primitive lower
bound

\[
                 \boxed{|P_{r,(k_0,n-r)}|
                        \ge\binom n{k_0}^{n}.}        \tag{2.5}
\]

Thus primitive row content cannot remove the central binomial scale.

## 3. An explicit triangular primitive maximal minor

Choose any \(1\le R<n\), use rows \(r=1,\ldots,R\), and choose columns

\[
                         C_j=(k_0,n-j),
                         \qquad1\le j\le R.           \tag{3.1}
\]

In row \(r\), column \(C_j\) uses the coefficient

\[
                        \rho_{k_0,j-r}.               \tag{3.2}
\]

It is zero for \(j<r\) by (1.1), while for \(j=r\) it is the nonzero
constant term (2.1).  Hence the selected \(R\times R\) matrix is upper
triangular and (2.5) gives

\[
 \boxed{
  |\det P[1{:}R,C_1{:}C_R]|
       \ge\binom n{\lfloor n/2\rfloor}^{nR}.}         \tag{3.3}
\]

Since

\[
 \binom n{\lfloor n/2\rfloor}\ge{2^n\over n+1},     \tag{3.4}
\]

taking \(R=\lfloor n/2\rfloor\) yields

\[
 \log|\det P[1{:}R,C_1{:}C_R]|
 \ge n\lfloor n/2\rfloor
       (n\log2-\log(n+1))
 =\Omega(n^3)=\Omega(D^3).                           \tag{3.5}
\]

This proves that Note 1562's \(O(D^3)\) local maximal-minor height scale is
sharp in order, even after complete row primitivization.

The conclusion is intentionally narrow.  Formula (3.5) concerns the
**maximum** height of maximal minors of this one-fibre principal-part
matrix.  It does not lower-bound their gcd, the smallest Bezout
certificate, the height of an optimally chosen right inverse, or the
globally Newton-corrected high-Ferrers matrix.  Other maximal minors can
cancel the displayed Pluecker coordinate in a Bezout identity.

## 4. Adelic operator height of repeated corrections

Let \(K\) be a number field and let

\[
                         X:E\longrightarrow F         \tag{4.1}
\]

be a linear correction between finite-dimensional adelically normed
\(K\)-spaces.  At archimedean places use Hilbert norms; at finite places use
the lattice sup norms.  Define its adelic operator height by

\[
 h_{\rm op}(X)=
 {1\over[K:\mathbf Q]}
 \sum_v n_v\log\max(1,\|X\|_v).                     \tag{4.2}
\]

On the orthogonal/sup direct sums put

\[
 X^{\oplus N}:E^{\oplus N}\longrightarrow F^{\oplus N},
 \qquad (x_1,\ldots,x_N)\mapsto(Xx_1,\ldots,Xx_N).  \tag{4.3}
\]

At an archimedean place,

\[
 \|X^{\oplus N}x\|_2^2
 =\sum_k\|Xx_k\|_2^2
 \le\|X\|_v^2\sum_k\|x_k\|_2^2,
\]

and equality is obtained by placing an extremizing vector in one block.
At a finite place the same argument with the maximum norm gives equality.
Therefore

\[
 \boxed{\|X^{\oplus N}\|_v=\|X\|_v\quad\hbox{for every }v,
        \qquad h_{\rm op}(X^{\oplus N})=h_{\rm op}(X).}             \tag{4.4}
\]

The integral matrix statement is equally literal.  If \(X=d^{-1}Y\) with
primitive integral matrix \(Y\), then

\[
                         X^{\oplus N}=d^{-1}(I_N\otimes Y).          \tag{4.5}
\]

Its denominator is still \(d\), not \(d^N\), and the projective height of
the repeated coefficient matrix is unchanged because its nonzero
coordinates are repetitions of those of \(Y\).  By contrast,
\(\det(X^{\oplus N})=(\det X)^N\): scalarizing the whole direct sum into
one determinant artificially charges \(N h(\det X)\).  The kernel/Siegel
argument of Notes 45 and 180 uses the morphism height (4.2), not that scalar
determinant height.

## 5. Dilation conjugacy and the exact one-payment condition

Suppose the centre-\(k\) packet admits factorizations

\[
 J_k=B_kJ_1A_k,                                      \tag{5.1}
\]

where \(A_k,B_k\) are the already charged dilation/frame maps, and the same
arithmetic correction \(X_D\) is used between the common packet spaces.
Then the multicentre correction is

\[
 \left(\bigoplus_{k=1}^NB_k\right)
 (X_D^{\oplus N})
 \left(\bigoplus_{k=1}^NA_k\right).                 \tag{5.2}
\]

By (4.4), \(X_D\) contributes exactly \(h_{\rm op}(X_D)\), once.  The
centre-dependent factors contribute their maximum/average dilation costs;
Note 177 computes the unavoidable \(T\log N\) term.  No \(N h(X_D)\) term
occurs in the direct-sum morphism height.

For the present Ferrers programme, however, (5.1) is not yet proved.  The
global primitive matrix of Note 1558 is a normal-symbol/leading-remainder
packet.  Its identification with the actual fixed-number-field jet map at
centre one is already part of Note 1557's `GLOBAL PACKET IDENTIFICATION`,
and compatibility of that identification with every dilation is stronger.
Without it, each centre could require a different correction \(X_{D,k}\);
the direct sum would then have

\[
 h_{\rm op}\left(\bigoplus_kX_{D,k}\right)
 \le\max_k h_{\rm op}(X_{D,k})                      \tag{5.3}
\]

only after all matrices are expressed in compatible adelic norms, and the
transition norms needed to obtain those compatible frames must be charged.

Thus two-radius interpolation can absorb a cubic correction only
conditionally: if the same \(X_D\) is transported equivariantly and paid
once, the gain \(NT\log(T/L)\) dominates \(O(D^3)\) whenever
\(N\log(T/L)\gg D\) and \(T\asymp D^2\).  The missing theorem is precisely

> **CENTRE-EQUIVARIANT GLOBAL PACKET IDENTIFICATION:** the primitive
> Newton--Andreief correction is a single adelic morphism whose centre-
> \(k\) realizations differ only by the already measured dilation/frame
> maps in (5.1).

No numerical scan proves this theorem.  Equations (2.2)--(3.5) and
(4.4)--(5.2) are all-parameter statements; only the identification in the
box remains open.

`tools/check-central-principal-cubic-and-direct-sum-height.py` verifies the
exact integral rows, the endpoint and central coordinates, the triangular
minor, the lower bound through a configurable finite range, and rational
block-direct-sum denominator/projective-height identities.  These checks
audit the formulas but are not used to extrapolate the all-parameter proof.
