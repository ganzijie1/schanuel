# Note 2001. A fixed beta weight cannot cancel the two phases on a saddle chamber

## 1. The sharply restricted modification

Start from the exact integral of Note 2000, but replace its second channel by

\[
 \tau y^\delta D_r(x),\qquad \tau\in\mathbf Z\setminus\{0\},\quad
 \delta\in\mathbf Z_{\geq0}.                            \tag{1.1}
\]

Equivalently, in the finite beta matrix one replaces

\[
 W_{mk}=B(m+b+k+2,q+1)
 \quad\hbox{by}\quad
 \tau B(m+b+k+1+\delta,q+1).                           \tag{1.2}
\]

This is a deliberately small family.  It preserves integrality, the exact
mixed functional, reflection, and the Cauchy--Andreief representation, while
giving the two Chebyshev phases one scalar relative amplitude

\[
 w(y)=\tau y^\delta.                                   \tag{1.3}
\]

## 2. Proportional-parameter phase audit

Let the row distance be (d\asymp n).  In the positive chamber (0<x<1),
put (z=1/x>1), \(\rho=(z^2-1)^{1/2}\), and
\(\alpha=z+\rho>1\).  The modified bracket is

\[
 T_d(z)+\epsilon w(y)U_{d-1}(z)
 ={1\over2}\left(1+{\epsilon w(y)\over\rho}\right)\alpha^d
 +{1\over2}\left(1-{\epsilon w(y)\over\rho}\right)\alpha^{-d}. \tag{2.1}
\]

The dominant coefficient can vanish only on the curve

\[
 w(y)=-\epsilon\rho(x).                                \tag{2.2}
\]

It cannot vanish on a two-dimensional saddle chamber: the left side depends
only on (y), while \(\rho\) is nonconstant in (x\).  Away from that curve,
the modification changes only the prefactor and not the exponential phase
\(d\log\alpha\).

The factorial chamber is (x< -1).  Write (z=\cos\theta\), so that

\[
 T_d(z)+\epsilon w(y)U_{d-1}(z)
 =\cos(d\theta)+\epsilon w(y){\sin(d\theta)\over\sin\theta}. \tag{2.3}
\]

At the gamma saddle (x=-\kappa n t), with (d=un+O(1)),

\[
 \theta={\pi\over2}+{1\over\kappa nt}+O(n^{-3}),\qquad
 d\theta={d\pi\over2}+{u\over\kappa t}+O(n^{-1}).     \tag{2.4}
\]

Both Chebyshev phases therefore have modulus one.  A fixed (w(y)) can
cancel (2.3) only on zero hypersurfaces.  It cannot cancel it on an open set
of the proportional row variable (u): differentiating the hypothetical
identity

\[
 \cos\phi(u)+c\sin\phi(u)=0
\]

on an interval and combining it with the original identity would force
\(\cos\phi=\sin\phi=0\), which is impossible when \(\phi'(u)\ne0\).

Hence the fixed-beta modification (1.1) supplies no uniform entrywise
exponential saving in either saddle chamber.  This is a bounded no-go, not a
no-go for the determinant: a negative (n^2)-energy could still arise from
collective oscillation in the first determinant of Andreief's formula.

## 3. Exact low-dimensional test

Take the fully specified family

\[
 b=q=g=h=1,\quad L=n+2,\quad C=n+3,\quad
 \delta=1,\quad\tau=-2.                               \tag{3.1}
\]

For each (n), form

\[
 \Delta_n(s)=\det\left((sA-B)(P_r x^m)V_{mk}
 -2(sA-B)(D_r x^m)W_{mk}\right),                      \tag{3.2}
\]

sum over (0\le m<L), clear the rational coefficients, and divide by the
complete integer content.  If the resulting primitive polynomial is
\(F_n(s)\), define

\[
 E_n={1\over n^2}\log|F_n(e+\pi)|.                    \tag{3.3}
\]

Exact determinant interpolation and high-precision evaluation give

\[
\begin{array}{c|rrrrrr}
n&3&4&5&6&7&8\\ \hline
E_n&4.267582085&3.610342418&3.324670529&3.158021615&
2.911762040&2.688001376
\end{array}                                             \tag{3.4}
\]

The modification improves the observed normalized energy, and the sequence
is decreasing on this window, but every audited value remains positive.
Thus (3.1) is a useful stress test, not a candidate irrationality packet.
Finite monotonicity is not extrapolated to an asymptotic theorem.

A slightly wider exact scan

\[
 0\le\delta\le3,qquad
 \tau\in\{-3,-2,-1,1,2,3\},\qquad 3\le n\le8          \tag{3.5}
\]

with the other parameters fixed as in (3.1) found no negative primitive
energy.  Its smallest value was (3.4)'s (n=8,\delta=1,\tau=-2\) value.
This is only a finite no-candidate result.

## 4. Consequence

The next analytic target should not be another constant scalar reweighting
of the (D) channel.  One needs either a row-dependent/confluent weight whose
zeros follow the proportional phase, or a genuine signed Andreief steepest
descent proving determinant-level cancellation after the exact content
ledger is subtracted.  Neither is supplied here, and no irrationality claim
is made.

Run

    python tools/check-note2001-fixed-beta-phase-audit.py

for the phase identities and exact primitive energies in (3.4).
