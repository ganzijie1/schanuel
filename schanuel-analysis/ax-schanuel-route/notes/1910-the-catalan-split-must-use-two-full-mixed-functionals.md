# The Catalan split must use two full mixed functionals

## 1. The exact mixed functional

Put \(s=e+\pi\) and

\[
 \Lambda_s(R)=sA(R)-B(R),\qquad
 A(R)=\sum_{j\ge0}(-1)^jR^{(j)}(1),\quad
 B(R)=\sum_{j\ge0}(-1)^jR^{(j)}(0).
\]

For integral \(R\), both endpoint forms are integral.  At the actual value,
\(\Lambda_s(R)\) is exactly the mixed integral of Note 1888.

Let the Catalan rows be centred at \(g\).  They obey

\[
 P_{g-d}=P_{g+d},\qquad D_{g-d}=-D_{g+d},\qquad D_g=0. \tag{1.1}
\]

## 2. Why the old split loses the mixed cancellation

For fixed rational feature matrices \(V,W\), Note 1895 used rows

\[
 R_r^{\rm old}=s\,A(P_rx^m)V_m-B(D_rx^m)W_m.            \tag{2.1}
\]

Write \(q=\min(g,n-1-g)\) for the number of mirror pairs among
\(r=0,\ldots,n-1\), and \(u=n-(2q+1)=|n-1-2g|\) for the unpaired rows.
For every mirror pair, half its sum is a pure \(sA(P)\) row and half its
difference is a pure \(-B(D)\) row.  The centre is also a pure \(sA(P_g)\)
row.  Therefore

\[
 \boxed{\det R^{\rm old}(s)=s^{q+1}H_{n,g}(s),\qquad
        \deg H_{n,g}\le u.}                            \tag{2.2}
\]

If \(n=2g+1\), this is the sharper identity

\[
 \boxed{\det R^{\rm old}(s)=\pm2^g s^{g+1}
   \det\begin{pmatrix}A(P_0)V\\ \vdots\\ A(P_g)V\\
                       B(D_1)W\\ \vdots\\ B(D_g)W
       \end{pmatrix}.}                                  \tag{2.3}
\]

Thus the centred old split is a monomial in \(s\).  It has full numerical
rank, but it has removed the entrywise \(sA-B\) cancellation which made the
mixed identity relevant.  This is a structural obstruction, independent of
parameter optimisation.

## 3. The nondegenerate two-channel packet

The symmetry-compatible repair is

\[
 \boxed{R_r^{\rm two}=\sum_m\Lambda_s(P_rx^m)V_m
                    +\sum_m\Lambda_s(D_rx^m)W_m.}       \tag{3.1}
\]

Now a mirror sum and difference give, respectively,

\[
 2\sum_m\Lambda_s(P_{g+d}x^m)V_m,qquad
 2\sum_m\Lambda_s(D_{g+d}x^m)W_m.                       \tag{3.2}
\]

Both rows retain their own \(sA-B\) cancellation.  Hence (2.2) no longer
applies.  This packet also lies outside Note 1890's positive-Gram no-go:
the two feature weights differ and the signed \(D\)-alternant is present.

For the ratio-compatible samples \((b,q,h,g)=(1,1,1,1)\), exact arithmetic
gives full rank and degree exactly \(n\) for \(n=3,4,5\), with nonzero
constant and leading coefficients.  Their primitive real energies at
\(s=e+\pi\) are approximately

\[
 4.268,\qquad 3.479,\qquad 3.255.                        \tag{3.3}
\]

They are still positive, so this is not yet an irrationality proof.  What
has been isolated is the correct unexcluded packet: two full mixed
functionals, not the crossed half-functional split.

## 4. Next arithmetic gate

Expand (3.1) by Cauchy--Binet only after placing the Taylor features in
divided-power coordinates.  For every selected feature set \(M\), the
quantity to control is the *paired* product

\[
 \det U_{:,M}\,\det H_{M,:}.                            \tag{4.1}
\]

Note 1896 proves that the beta minor can have zero residual \(2\)-valuation,
so no separate lower bound for \(\det H_{M,:}\) can work.  The immediate
target is a common determinantal divisor of the paired products (4.1), or
an explicit low-valuation allocation disproving it.

Run

    python tools/check-note1910-two-full-mixed-channels.py

for the mirror-factor theorem and the exact small packet audit.
