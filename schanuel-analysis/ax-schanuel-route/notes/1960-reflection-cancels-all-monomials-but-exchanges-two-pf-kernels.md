# Note 1960. Reflection cancels all monomials but exchanges two PF kernels

## 1. The odd-wall problem

At shift zero, Notes 1950--1951 give

\[
 E_m(0)=C_{M,m}\int_{x_1<\cdots<x_m}K_g(x)\Delta(e^x)
 \prod_{a=1}^m(e^{x_a}-1)^Pdx,
 \qquad P=L-m,quad M=L-1,                       \tag{1.1}
\]

with (C_{M,m}>0) and (K_g>0).  The known parity half has (P)
even.  This note treats the unknown case (P) odd.

## 2. Exact reflection of the confluent PF kernel

Define the unnormalized reflected and tilted density

\[
 g^\vee(u)=e^{-Mu}g(-u).                          \tag{2.1}
\]

If (u_1<\cdots<u_m) and (x_a=-u_{m+1-a}), then

\[
 \boxed{K_{g^\vee}(u)=e^{-M\sum_a u_a}K_g(x).}   \tag{2.2}
\]

Indeed,

\[
 (-1)^j(g^\vee)^{(j)}(u)
 =e^{-Mu}(M+D_x)^jg(x),qquad x=-u.               \tag{2.3}
\]

The triangular change from (((-1)^k g^{(k)})_k) to the columns
in (2.3) has determinant ((-1)^{\binom m2}).  Reversing the (m)
rows has the same determinant, so the two signs cancel and yield
(2.2).

## 3. Every monomial Jacobian cancels

Put (w_a=e^{u_a}).  Under the same reversed reflection,

\[
 \Delta(e^x)={\Delta(w)\over\prod_aw_a^{m-1}},
\]

and

\[
 \prod_a(e^{x_a}-1)^P
 =(-1)^{mP}{\prod_a(w_a-1)^P\over\prod_aw_a^P}.
\]

Using (2.2), the remaining power of each (w_a) is

\[
 M-(m-1)-P=(L-1)-(m-1)-(L-m)=0.                 \tag{3.1}
\]

Therefore reflection gives the exact identity

\[
 \boxed{{\cal I}_m(g)=(-1)^{mP}{\cal I}_m(g^\vee),}           \tag{3.2}
\]

where ({\cal I}_m) denotes the integral in (1.1) without its
positive constant.  More finely, if (Z_j(g)) is the absolute mass
of the chamber with exactly (j) particles below (1), then

\[
 \boxed{Z_j(g)=Z_{m-j}(g^\vee).}                \tag{3.3}
\]

This is the exact all-particle sector pairing.  It has no missing
Vandermonde, derivative, or endpoint factor.

## 4. Reflection changes the density

The Mellin transform of (g) is

\[
 Q(t)={\Gamma(s+2+t)\Gamma(1+t)\Gamma(L-t)
 \over\Gamma(L)(L+1+t)}.
\]

Thus

\[
 Q^\vee(t)=Q(M-t)
 ={\Gamma(L+s+1-t)\Gamma(L-t)\Gamma(1+t)
 \over\Gamma(L)(2L-t)}.                         \tag{4.1}
\]

After normalization by (Q(M)), this is precisely the corrected
reverse endpoint law (S=RW) of Note 1951.  It is not (Q(t)) times
a constant.  In fact

\[
 {Q(M-t)\over Q(t)}
 ={\Gamma(L+s+1-t)\over\Gamma(s+2+t)}
 {L+1+t\over2L-t},                               \tag{4.2}
\]

which already takes different relative values at (t=0) and (t=1).
Hence (3.2) is not a self-duality identity.

## 5. Even scalar pointwise domination reverses at the tails

The nearest right and left poles of (Q) are (t=L) and (t=-1).
Their exact residue coefficients give

\[
 g(x)\sim C_+e^{-Lx}\quad(x\to+\infty),
 \qquad
 g(x)\sim C_-e^x\quad(x\to-\infty),              \tag{5.1}
\]

where

\[
 C_+={L\Gamma(L+s+2)\over2L+1},
 \qquad C_-=\Gamma(s+1).                          \tag{5.2}
\]

Equation (2.1) swaps these constants:

\[
 {g^\vee(x)\over g(x)}\longrightarrow {C_+\over C_-}
 \quad(x\to-\infty),
 \qquad
 {g^\vee(x)\over g(x)}\longrightarrow {C_-\over C_+}
 \quad(x\to+\infty).                            \tag{5.3}
\]

For the actual parameters (L=59N,s=7N), (C_+>C_-).  Thus neither
(g\ge g^\vee) nor (g\le g^\vee) holds globally.  A pointwise
reflection domination of confluent kernels is already impossible at
(m=1).

## 6. The exact remaining matrix inequality

For odd (P), (1.1) is

\[
 E_m(0)/C_{M,m}=\sum_{j=0}^m(-1)^jZ_j(g).         \tag{6.1}
\]

Reflection supplies (3.3), but it replaces (g) by (g^\vee).
Consequently the unknown parity half is exactly the assertion

\[
 \boxed{\sum_{j=0}^m(-1)^jZ_j(g)>0,\qquad
 Z_j(g)=Z_{m-j}(g^\vee),}                         \tag{6.2}
\]

on the target orders.  A sufficient reflection proof would require a
sectorwise or cumulative matrix inequality comparing the two full
confluent kernels (K_g) and (K_{g^\vee}).  Scalar pointwise
domination cannot be that inequality by (5.3).

Thus reflection achieves an exact and useful cancellation of every
geometric power, but it does not prove the odd-wall half.  The missing
input is a genuinely compound sector comparison between two distinct
PF-infinity laws, equivalently the original law and its normalized
(S=RW) endpoint reversal.

## 7. Equivalent spectral compression target

There is a finite spectral formulation of exactly the missing sign.
In endpoint coordinates let

\[
 v_m(k)=(1,k,\ldots,k^{m-1})^T
\]

and split the positive endpoint weight \(\rho_k\) by parity:

\[
 G_{\rm ev}=\sum_{k\ {\rm even}}\rho_kv_m(k)v_m(k)^T,
 \qquad
 G_{\rm odd}=\sum_{k\ {\rm odd}}\rho_kv_m(k)v_m(k)^T.          \tag{7.1}
\]

Put \(S_m=G_{\rm ev}+G_{\rm odd}>0\) and compress the odd-node
projection to the polynomial subspace:

\[
 \mathcal K_{\rm odd}=S_m^{-1/2}G_{\rm odd}S_m^{-1/2},
 \qquad 0<\mathcal K_{\rm odd}<I.                              \tag{7.2}
\]

The zero-shift signed Gram matrix is

\[
 G_{\rm ev}-G_{\rm odd}
 =S_m^{1/2}(I-2\mathcal K_{\rm odd})S_m^{1/2}.                 \tag{7.3}
\]

Consequently the full base-row sign theorem follows from the sharp
inertia statement

\[
 \boxed{
 \#\{\lambda(\mathcal K_{\rm odd})>1/2\}
 =\left\lfloor{m\over2}\right\rfloor,
 \qquad 1/2\notin\operatorname{Spec}(\mathcal K_{\rm odd}).}  \tag{7.4}
\]

Indeed (7.3) then gives

\[
 \operatorname{sgn}\det(G_{\rm ev}-G_{\rm odd})
 =(-1)^{\lfloor m/2\rfloor}=(-1)^{\binom m2}.                 \tag{7.5}
\]

Thus (7.4) is the precise matrix inequality sought by the reflection
analysis: the even/odd Gram pencil must have alternating inertia across
the level \(1/2\).  Exact small-scale Gram calculations show this
pattern; proving it uniformly would close every unknown parity member
of the \(t=0\) base row.  Unlike pointwise density domination, (7.4)
allows the necessary global crossings and is compatible with the tail
reversal in (5.3).

Run

    python tools/check-note1960-reflection-exchanges-pf-kernels.py
