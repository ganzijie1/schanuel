# Note 1932. Abel factorization is exact, but the tail factor is not TP

## 1. A column basis adapted to the signed factorial weight

Let

\[
 \mu_r=(-1)^{L-r}{(r+s)!\over r+L},
 \qquad L=59N,\quad s=7N,
\]

and replace the monomial columns by the monic basis

\[
 p_0(r)=1,\qquad
 p_j(r)=(r+L)(r+s+1)_{j-1}\quad(1\le j<g),          \tag{1.1}
\]

where \(g=4N\).  Define tail cumulants

\[
 \nu_j(a)=\sum_{r=a}^L\mu_rp_j(r).                  \tag{1.2}
\]

Then

\[
 \nu_0(a)=\sum_{r=a}^L(-1)^{L-r}{(r+s)!\over r+L},
\]

while every other column simplifies to

\[
 \boxed{\nu_j(a)=\sum_{r=a}^L(-1)^{L-r}(r+s+j-1)!}
 \qquad(j\ge1).                                     \tag{1.3}
\]

All these entries are positive by reverse pairing.

## 2. Exact discrete Abel factorization

For the high row functions \(G_k\) of Note 1929, summation by parts gives

\[
\begin{aligned}
 M_{k,j}
 &=\sum_{r=1}^L\mu_rG_k(r+L)p_j(r)\\
 &=\nu_j(1)G_k(L+1)
 +\sum_{a=2}^L\nu_j(a)
   \bigl(G_k(a+L)-G_k(a+L-1)\bigr).                 \tag{2.1}
\end{aligned}
\]

Thus

\[
 \boxed{M=A\Nu,}                                    \tag{2.2}
\]

where the columns of \(A\) are the left boundary value followed by
successive backward differences of \(G\), and
\(\Nu=(\nu_j(a))\).

The matrix \(A\) is totally nonnegative, with contributing strict maximal
minors.  This follows either from the confluent LGV network or from

\[
 (x)_m-(x-1)_m=m(x)_{m-1}                           \tag{2.3}
\]

combined with the Pascal/rising-factorial factorization of Note 1929.

## 3. The tempting TP closure is false

The other Abel factor \(\Nu\) is not totally positive.  Already for
\(N=1\), rows \(a=(1,3)\) and columns \(j=(0,1)\) give a negative
minor, whereas rows \((1,2)\) with the same columns give a positive one.
An exhaustive exact scan at \(N=1\) finds no zero minors but both signs at
orders two, three, and four.  In particular, since the corresponding
maximal minors of \(A\) are positive, the Cauchy--Binet expansion of
\(A\Nu\) still has both signs.

Thus (2.2) is a useful localization of the obstruction, but it is not a
factorization into two positive matrices.

## 4. Abstract MTP2 preservation is also false

Nor can one repair the argument by claiming that every increasing MTP2
array remains MTP2 after a reverse alternating tail.  Take

\[
 f(x,y,t)=\exp((c+x+y)t),\qquad c>0,quad t\in\{1,2\}.
\]

This is an exponential TP kernel in every relevant pair of variables.
Writing \(z=c+x+y\), its two-term reverse tail is

\[
 H(x,y)=e^{2z}-e^z=e^z(e^z-1)>0.
\]

But

\[
 {d^2\over dz^2}\log H
 =-{e^z\over(e^z-1)^2}<0,                            \tag{4.1}
\]

so \(H\) is log-submodular, not MTP2.  Any all-level induction must use
the present factorial *double-alternant* structure, not an abstract MTP2
closure theorem.

## 5. Revised all-level target

The viable target is a compound identity coupling the positive difference
minors of \(A\) to the checkerboard tail minors of \(\Nu\), or an
equivalent LGV network in which the two factors are not separated.  This
is strictly stronger and more specific than ordinary TP or MTP2.

Run

    python tools/check-note1932-abel-factorization-boundary.py

