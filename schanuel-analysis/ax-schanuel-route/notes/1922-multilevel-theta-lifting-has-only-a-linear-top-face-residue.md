# Note 1922. Multilevel theta lifting has only a linear top-face residue

## 1. One Pearson equation for all three endpoint measures

Each density used in Notes 1919--1921 has the form

\[
 w(t)=\text{constant}\cdot e^t(1-t)^h
\]

on its corresponding interval.  Hence

\[
 \bigl((1-t)w(t)\bigr)'=-(t+h)w(t).                   \tag{1.1}
\]

For

\[
 \mathcal M_a^{\mu}(R)=\int t^aR(t)\,d\mu(t),
 \qquad T=(1-t){d\over dt},                           \tag{1.2}
\]

integration by parts gives

\[
 \boxed{
 \mathcal M_a^{\mu}(TR)
 =\mathcal M_{a+1}^{\mu}(R)
 +(a+h)\mathcal M_a^{\mu}(R)
 -a\mathcal M_{a-1}^{\mu}(R).}                       \tag{1.3}
\]

For \(\mu_A\), the endpoint term vanishes for \(a\ge0\).  For
\(\mu_B\) and \(\mu_E\), it vanishes for \(a\ge1\), which is far below
all exponent ranges used here.

## 2. The exact triangular lifting diamond

If

\[
 \mathcal M_a^{\mu}(R)=0\qquad(A\le a\le B),          \tag{2.1}
\]

then repeated use of (1.3) proves

\[
 \boxed{
 \mathcal M_a^{\mu}(T^jR)=0
 \quad(A+j\le a\le B-j).}                            \tag{2.2}
\]

For the \(\mu_A\)-packet of Note 1920 this gives

\[
 \mathcal M_a^{A}(T^jQ)=0,
 \quad19N+j\le a\le63N-1-j.                         \tag{2.3}
\]

For the \(\mu_B\)-packet, \(T(Q-Q(0))=TQ\), so for every \(j\ge1\),

\[
 \mathcal M_a^{B}(T^jQ)=0,
 \quad59N-1+j\le a\le63N-2-j.                       \tag{2.4}
\]

Subtracting the overlapping negative-support part yields the compact
lifting diamond

\[
 \boxed{
 \mathcal M_a^{E}(T^jQ)=0,
 \quad59N-1+j\le a\le63N-2-j,}                       \tag{2.5}
\]

for

\[
 1\le j\le2N-1.                                      \tag{2.6}
\]

The rank-one \(Q(0)\) boundary has disappeared after the first lift.

## 3. Theta lifting on the beta side

For \(\deg X<n\), write

\[
 c_r(X)=\int_0^1s^{r+b}(1-s)^qX(s)\,ds,
 \qquad
 Q_L[X](t)=\sum_{r=0}^Lc_r(X)t^r.                    \tag{3.1}
\]

Define the Jacobi raising operator

\[
 \boxed{
 \mathcal R_{b,q}X
 =s(1-s)X'(s)
 +\bigl((b+1)(1-s)-qs\bigr)X(s).}                    \tag{3.2}
\]

An integration by parts in \(s\) gives, for every \(0\le r<L\),

\[
 (r+1)c_{r+1}(X)-rc_r(X)=c_r(\mathcal R_{b,q}X).      \tag{3.3}
\]

At \(r=L\), truncation omits the next beta moment.  Therefore

\[
 \boxed{
 TQ_L[X]
 =Q_L[\mathcal R_{b,q}X]
 -(L+1)c_{L+1}(X)t^L.}                               \tag{3.4}
\]

This is the precise top-face commutator.

## 4. Iteration grows only linearly

Since

\[
 T(t^k)=kt^{k-1}-kt^k,                               \tag{4.1}
\]

iteration of (3.4) gives

\[
 \boxed{
 T^jQ_L[X]
 =Q_L[\mathcal R_{b,q}^{,j}X]+E_j(t),
 \qquad
 E_j\in\operatorname {span}
 \{t^{L-j+1},\ldots,t^L\}.}                         \tag{4.2}
\]

Hence the entire \(j\)-level truncation defect has dimension at most
\(j\).  In the useful compact range \(j\le2N-1\), it occupies at most
\(2N-1\) top coefficients.

This is the rigorous multilevel-theta version of the proposed
``lifting past multiplicity'':

* the endpoint orthogonality forms a triangular diamond;
* the \(Q(0)\) rank-one term is killed at level one;
* beta truncation creates only a linearly growing top-face residue;
* the main term remains in the explicitly raised Jacobi family.

The next nonvanishing target is to show that the compact diamond (2.5)
cannot contain the raised family in (4.2), even after adjoining its
\((2N-1)\)-dimensional top-face residue.

Run

    python tools/check-note1922-multilevel-theta-lifting.py

