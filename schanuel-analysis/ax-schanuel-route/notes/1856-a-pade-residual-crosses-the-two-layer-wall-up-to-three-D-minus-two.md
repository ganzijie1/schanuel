# A Padé residual crosses the two-layer wall up to \(3D-2\)

## 1. Scope and notation

Put
\[
 V=-\log(1-t),\qquad f(V)=\frac{e^{2(1-e^{-V})}-1}{2},
\]
and use divided-power columns
\[
 b_{i,j}=\frac{f^i}{i!}\frac{V^j}{j!},\qquad c_{i,j}=2^i b_{i,j}
 \quad(0\le i,j<D).
\]
The \(c_{i,j}\) are the original normalized endpoint columns.  The ordinary
jet changes \(t\leftrightarrow V\) are integral lower-unitriangular.

Write \(\mu_p(D,T)=v_p(\Delta_T)\), where \(\Delta_T\) is the gcd of the
\(T\)-row maximal minors.  The Pascal minor of Note 1853 also allows its
previously omitted endpoint \(r=D\), so
\[
                         \boxed{\mu_2(D,2D)=D}.                 \tag{1.1}
\]
The genuine new wall is the next row.  This note constructs a rigorous
two-adic minor certificate throughout
\[
                         2D\le T\le3D-2.                       \tag{1.2}
\]
This is a determinant-content result, not a proof of Schanuel's conjecture.

## 2. The regular diagonal Padé residual

Let \(K_D\) be the first \(2D\) jets of
\(b_{0,0},\ldots,b_{0,D-1},b_{1,0},\ldots,b_{1,D-1}\).  The same Schur
reduction as in Note 1853 gives modulo two the consecutive Pascal matrix
\((\binom{D+q}{j})_{0\le q,j<D}\), whose determinant is one.  Consequently
\[
                       \kappa_D:=\det K_D\quad\hbox{is odd}.    \tag{2.1}
\]
There is a unique two-adic pair
\[
 P_D=\sum_{j<D}P_{D,j}\frac{V^j}{j!},\qquad
 Q_D=\sum_{j<D}Q_{D,j}\frac{V^j}{j!},
 \quad P_{D,j},Q_{D,j}\in\mathbb Z_2,                         \tag{2.2a}
\]
such that
\[
 R_D=P_D+fQ_D,\quad R_D^{(n)}(0)=0\ (n<2D-1),\quad
 R_D^{(2D-1)}(0)=1.                                           \tag{2.2}
\]
Thus \(R_D\) has order exactly \(2D-1\), not \(2D\).  A nonzero residual
using only the first two layers cannot begin after the first \(2D\) jets,
because that would contradict (2.1).

Its parity is explicit:
\[
 P_D\equiv0\pmod2,\qquad
 Q_D\equiv\sum_{j=0}^{D-1}\binom{2D-2-j}{D-1-j}
 \frac{V^j}{j!}\pmod2.                                      \tag{2.3}
\]
In particular the top coefficient of \(Q_D\) is a unit.

For the proof, use \(f^{(n)}(0)\equiv1\pmod2\) for \(n\ge1\), and put
\(q_j=\binom{2D-2-j}{D-1-j}\).  The product coefficient is
\(r_n=\sum_{j<n}\binom njq_j\).  On adding the omitted \(j=n\) term,
Vandermonde gives
\[
 \sum_j\binom njq_j
 =[x^{D-1}](1+x)^{2D-2-n}(1+2x)^n.
\]
Modulo two this equals the omitted term for \(n<D\), and is zero for
\(D\le n\le2D-2\).  Thus \(r_n=0\) in that range; at \(n=2D-1\), the same
formal coefficient with \((1+x)^{-1}\) is one.  This proves (2.3), while
(2.1) supplies uniqueness and the two-adic lift.

## 3. The correct second residual is \(f^sR_D\)

For \(s\ge1\), put
\[
 m_s=\max\{\operatorname{popcount}(s)-1,
            \operatorname{popcount}(s+1)\},\qquad
 H_s=2^{m_s}f^sR_D.                                           \tag{3.1}
\]
The two summands \(f^sP_D+f^{s+1}Q_D\) use only layers \(i=s,s+1\), with
\(j<D\).  More precisely,
\[
 f^sP_D=\sum_j\frac{s!}{2^s}P_{D,j}c_{s,j},\qquad
 f^{s+1}Q_D=\sum_j\frac{(s+1)!}{2^{s+1}}Q_{D,j}c_{s+1,j}.     \tag{3.2}
\]
Legendre's identity \(n-v_2(n!)=\operatorname{popcount}(n)\), together with
\(P_D\in2\mathbb Z_2[V]_{<D}\), shows that \(H_s\) is a
\(\mathbb Z_2\)-linear combination of original columns.  It is available
for \(1\le s\le D-2\).

Let
\[
 N_s=2D-1+s,\qquad
 \lambda_s=m_s+v_2\!\left(\frac{N_s!}{(2D-1)!}\right).       \tag{3.3}
\]
Because \(f(V)=V+O(V^2)\),
\[
 \operatorname{ord}H_s=N_s,qquad
 v_2(H_s^{(N_s)}(0))=\lambda_s.                               \tag{3.4}
\]
Appending \(H_1,\ldots,H_S\) to the \(2D\)-column block gives a triangular
jet matrix.  Expansion in actual columns proves
\[
 \boxed{\mu_2(D,2D+S)\le D+\sum_{s=1}^{S}\lambda_s,
 \quad0\le S\le D-2.}                                       \tag{3.5}
\]
The rank-mod-two bound gives the complementary bracket
\[
 D+S\le\mu_2(D,2D+S)\le D+\sum_{s=1}^{S}\lambda_s.           \tag{3.6}
\]
This lower bound is completely general, not computational: modulo two every
column with \(i\ge1\) vanishes because \(c_{i,j}=2^ib_{i,j}\), while the
\(i=0\) layer has only \(D\) columns.  Hence the \(T\)-row matrix has mod-two
rank at most \(D\); at most \(D\) Smith factors are odd, and therefore
\(\mu_2(D,T)\ge T-D\) for every \(D\le T\le D^2\).

For the first new row,
\[
 m_1=1,\qquad\lambda_1=1+v_2(2D)=2+v_2(D),                   \tag{3.7}
\]
so the named quotient pivot is \(4D\) times a two-adic unit.  This is the
explicit first quotient obstruction in the Padé chart.  Exact Smith
computations for \(3\le D\le10\) also give
\[
 \mu_2(D,2D+1)-\mu_2(D,2D)=2+v_2(D),                         \tag{3.8}
\]
but (3.8) is a finite exact audit here, not yet a uniform lower-bound theorem.

At the far endpoint of the new range, the certificate and exact small Smith
data compare as follows.  The gap for even \(D\) shows that this iterated
Padé family is a genuine extension but is not always the optimal minor.

| \(D\) | \(T=3D-2\) | new pivot valuations \((\lambda_s)\) | bound (3.5) | exact audited \(\mu_2\) |
|---:|---:|:---|---:|---:|
| 3 | 7 | 2 | 5 | 5 |
| 4 | 10 | 4, 5 | 13 | 12 |
| 5 | 13 | 2, 3, 4 | 14 | 14 |
| 6 | 16 | 3, 4, 4, 5 | 22 | 20 |
| 7 | 19 | 2, 3, 6, 7, 8 | 33 | 31 |
| 8 | 22 | 5, 6, 6, 7, 9, 10 | 51 | 44 |
| 9 | 25 | 2, 3, 4, 5, 6, 7, 9 | 45 | 44 |
| 10 | 28 | 3, 4, 4, 5, 8, 9, 9, 9 | 61 | 54 |

## 4. Why \(A=f-V\) is the wrong exchange

The product
\[
 (f-V)R_D=fP_D-VP_D+f^2Q_D-fVQ_D
\]
contains an unavailable \(fV^D/D!\) boundary with coefficient
\(-D Q_{D,D-1}\).  Its valuation is exactly \(v_2(D)\) by (2.3).  Thus the
attempted \(A\)-residual reproduces the obstruction.  Multiplication by
\(f\) has no \(V\)-degree shift and is the boundary-free exchange.

## 5. Odd-prime certificate

The normalized residual can have odd denominators dividing \(\kappa_D\).
The adjugate normalization \(\widetilde R_D=\kappa_DR_D\) is an integral
combination of the \(b\)-columns.  Since two is a unit at odd primes, the same
triangular determinant gives, for \(T=2D+S\),
\[
 \boxed{\mu_p(D,T)\le(S+1)v_p(\kappa_D)
 +\sum_{s=1}^{S}v_p\!\left(\frac{(2D-1+s)!}{(2D-1)!}\right),
 \quad p\text{ odd}.}                                       \tag{5.1}
\]
If \(p\nmid\kappa_D\), the first term vanishes.  This is weaker than Note
1853 in its old range, but remains valid throughout (1.2) and identifies
exactly where the Padé denominator enters.

## 6. Reproducibility

Run
```text
python tools/check-note1856-pade-residual-three-D.py
```
The checker verifies parity, regularity, two-adic column conversion, leading
pivots, adapted determinants, the finite first-Fitting Smith audit, and the
odd-prime ledger.
