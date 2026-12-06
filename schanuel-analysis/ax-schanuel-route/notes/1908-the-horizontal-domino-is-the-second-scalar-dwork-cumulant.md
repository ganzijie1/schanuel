# The horizontal domino is the second scalar Dwork cumulant

## 1. Separate the first derivative

Let

\[
 F_{D,k}(t)=\tau_{D,k}(0,t,t),\qquad
 f_{D,k}(t)={F_{D,k}(t)\over F_{D,k}(0)},\qquad
 F_{D,k}(0)=2^{a},\quad a=k(D-1).
\]

The degree-one Schur coefficient gives

\[
 r_{D,k}:={F'_{D,k}(0)\over F_{D,k}(0)}
 ={H_{D,k,1}\over3}.                                  \tag{1.1}
\]

This is an ordinary integer.  Indeed, Note 1877 gives

\[
 \sum_{k\geq1}H_{D,k,1}u^k
 ={u\bigl(3-(3-2u)^D\bigr)\over2(1-u)^2}.              \tag{1.2}
\]

For \(k\leq D\), the coefficient of \(u^k\) in the numerator after
multiplication by \((1-u)^{-2}\) is

\[
 {1\over2}\left(
 3k-\sum_{j=0}^{k-1}(k-j)\binom Dj3^{D-j}(-2)^j
 \right).                                              \tag{1.3}
\]

Every summand has a factor three because \(j\leq k-1\leq D-1\).
Division by two preserves divisibility by three, proving (1.1).

## 2. The connected second scalar

Define

\[
 L_{D,k}:=(\log F_{D,k})''(0).
\]

Jacobi's formula and Note 1903 give the exact identities

\[
\boxed{
 L_{D,k}
 =\operatorname {tr}(2{\cal Y}-{\cal X}^2)
 =Q_{D,k}-r_{D,k}^2,}                                 \tag{2.1}
\]
\[
 Q_{D,k}=2^{1-a}c_{20}(D,k).
\]

Since \(r_{D,k}\in\mathbf Z\), the horizontal-domino assertion is
equivalent to the single linear-trace statement

\[
\boxed{\mathbf {HD}(D,k)\quad\Longleftrightarrow\quad
       L_{D,k}\in\mathbf Z_2.}                         \tag{2.2}
\]

Thus the exterior-square term in \(Q\) is not an independent
obstruction.  It is the square of the already integral first packet
plus the connected scalar \(L\).

The observed next bit becomes simpler:

\[
\boxed{
 L_{D,k}\equiv
 \begin{cases}
 D\pmod2,&k<D,\\
 0\pmod2,&k=D.
 \end{cases}}                                          \tag{2.3}
\]

Indeed, (1.2) gives
\(r_{D,k}\equiv D+k\pmod2\) for \(k<D\), and \(r_{D,D}=0\).
Combining this with Note 1903's predicted
\(Q_{D,k}\equiv k\) off the boundary gives (2.3).

## 3. A scalar Dwork quotient

Write

\[
 f_{D,k}(t)=1+r_{D,k}t+s_{D,k}t^2+O(t^3).
\]

A direct division gives

\[
\boxed{
 {f_{D,k}(t)^2\over f_{D,k}(2t)}
 =1-L_{D,k}t^2+O(t^3).}                               \tag{3.1}
\]

The linear coefficient cancels identically:

\[
 {1+2rt+(r^2+2s)t^2\over1+2rt+4st^2}
 =1+(r^2-2s)t^2+O(t^3),
\]

and \(2s-r^2=L\).

Consequently HD is also equivalent to integrality of the degree-two
coefficient of the scalar Frobenius quotient (3.1).  This is a genuine
change from Notes 1903--1906: no entrywise lattice, exterior power, or
half-translation appears in the target.

## 4. Why this is a plausible recurrence interface

The determinant in Note 1903,

\[
 F_{D,k}(t)=
 \det\bigl(b_{0,j},{\cal F}_j(t),{\cal G}_j(t)\bigr),
\]

is a two-node confluent Wronskian.  Desnanot--Jacobi or a Toda equation
acts naturally on \(\log F\), hence on \(L\), rather than on \(Q\).
Any adjacent-\((D,k)\) identity needs only transport the scalar
coefficient in (3.1); the known first derivative has already been
removed.

Likewise, a Dwork congruence of the form

\[
 f_{D,k}(t)^2/f_{D,k}(2t)\in\mathbf Z_2[[t]]
 \pmod {t^3}                                           \tag{4.1}
\]

would prove HD immediately.  The expected reduction modulo two of its
quadratic coefficient is \(D\) off the terminal flag and zero on it.

## 5. Status

Equations (1.1), (2.1), and (3.1) are all-order proved identities.
They reduce HD to the integrality of one scalar logarithmic derivative,
and show exactly which coefficient a two-node Toda or Dwork argument
must control.  An all-order recurrence or Frobenius congruence proving
(4.1) is not yet supplied here, so HD remains open.

Run

    python tools/check-note1908-scalar-dwork-cumulant.py

to compare the scalar cumulant with the collision determinant and
verify its finite parity pattern.
