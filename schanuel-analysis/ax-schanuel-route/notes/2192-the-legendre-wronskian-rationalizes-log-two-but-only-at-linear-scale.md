# Note 2192. The Legendre Wronskian rationalizes \(\log 2\), but only at linear scale

## 1. The symmetric beta resolvent

Put

\[
 I_n=\int_0^1\frac{t^n(1-t)^n}{(1+t)^{n+1}}\,dt,
 \qquad A_n=P_n(3),
\]

where \(P_n\) is the Legendre polynomial.  The change of variables in the
standard integral for the Legendre function of the second kind gives

\[
 I_n=2Q_n(3).
\]

Consequently both sequences obey

\[
 (n+1)u_{n+1}=3(2n+1)u_n-nu_{n-1},                 \tag{1.1}
\]

with

\[
 A_0=1,quad A_1=3,qquad I_0=\log2,quad I_1=3\log2-2.
\]

In particular \(A_n\in\mathbf Z\) and \(I_n=A_n\log2+B_n\) for a rational
number \(B_n\).

## 2. Exact discrete Wronskian

The recurrence determinant in (1.1), or the standard \(P,Q\) Wronskian,
gives

\[
 \boxed{A_nI_{n-1}-A_{n-1}I_n=\frac2n.}             \tag{2.1}
\]

This is an exact two-channel cancellation of the extra period \(\log2\).
It is useful in a rational determinant only if the two adjacent channels
are kept together.  For a block of length \(m\), however, the total factor
obtainable by multiplying (2.1) is at most

\[
 \prod_{n\asymp m}\frac2n,
 \qquad \log|\cdot|=-O(m\log m),                     \tag{2.2}
\]

not a negative constant times \(m^2\).  Thus the Wronskian alone cannot
replace the missing quadratic lcm layer in Notes 2188--2190.

## 3. A genuine quadratic small-value phenomenon

There is nevertheless a different effect.  Form

\[
 H_{m,n}(S)=\det\bigl(A_{n+i+j}(A_{n+i+j}S+B_{n+i+j})\bigr)_{0\le i,j<m}
\]

and divide its rational coefficients by their complete common content,
obtaining a primitive polynomial \(h_{m,n}\in\mathbf Z[S]\).  Exact
calculation gives \(\deg h_{m,n}=m\).  At the fixed shift \(n=1\), the
following normalized data result:

\[
\begin{array}{c|cc}
m& m^{-2}\log|h_{m,1}(\log2)|&m^{-2}\log H(h_{m,1})\\ \hline
4&-0.774976&2.845630\\
5&-0.694819&2.906657\\
6&-0.615038&2.974503\\
7&-0.521401&3.059182\\
8&-0.477127&3.100749
\end{array}
\]

Thus primitive reduction preserves a real \(\exp(-c_m m^2)\) value through
the tested orders.  This is exactly the shape needed for a *rationality*
contradiction, since a fixed rational denominator costs only \(O(m)\) for
a degree-\(m\) integer polynomial.  The data do not prove that
\(\liminf c_m>0\), and the simultaneous height is too large to claim a
general algebraic-independence estimate.

## 4. Why this does not yet attach to the \(e+\pi\) kernel

The mixed functional of Note 1888 is conditionally rational under
\(e+\pi\in\mathbf Q\).  If the full Hankel block above is inserted, its
determinant is instead an integer polynomial in the additional period
\(\log2\).  Conditional rationality is then lost.  Eliminating \(\log2\)
by (2.1) restores rationality but retains only the subquadratic gain (2.2).

Therefore the symmetric beta-resolvent provides two distinct resources,
which cannot currently be used simultaneously:

1. exact period elimination, with only \(O(m\log m)\) gain;
2. quadratic Hankel smallness, while retaining \(\log2\) as a new period.

To use the second resource in the quadratic Weyl rows of Note 2190 one
needs a *global* period-elimination identity whose determinant has
quadratic content, not merely the adjacent Wronskian (2.1).  Equivalently,
one needs the mixed theta--Hankel image lattice to absorb the entire
primitive \(\log2\)-polynomial block while its final scalar lies in the
original conditional coefficient field.  No such identity is proved here.

## 5. Reproducibility and verdict

Run

```text
python tools/scan-note2192-legendre-wronskian-hankel.py
```

The script works wholly over \(\mathbf Q[S]\), verifies (1.1)--(2.1)
through order 70, and computes every displayed primitive determinant
exactly.  An earlier version accidentally introduced floating-point
Legendre coefficients at the first recurrence step; the current checker
forces integer initial data and rational divisors.

The result is a useful narrowing, not an irrationality proof for
\(e+\pi\) and not a proof of Schanuel's conjecture.
