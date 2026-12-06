# Note 1556. At \(p\mid T\), the first undivided row is a pure boundary pivot

This note separates an all-parameter boundary identity from the remaining
finite rank evidence.  It concerns the arithmetic, \(p^2\)-saturated matrix,
not the rational Forney matrix.

## 1. Parameters and the resonant row

Put

\[
 \tau=\left\lfloor{(D+2)^2\over4}\right\rfloor,
 \qquad h=\lceil D^{2/3}\rceil+1,
 \qquad T=\tau-h,
 \qquad R=\left\lfloor{T-1\over D+1}\right\rfloor .       \tag{1.1}
\]

Let \(p>D\) be prime and suppose

\[
                         T=np,\qquad 1\le n\le R.          \tag{1.2}
\]

Rows \(r<n\) satisfy \(pr<T\), and hence are divided by \(p\) in the
saturated matrix.  Row \(n\) is the first row which is not divided.

Write

\[
                         Q_p(K)=K^p-K.
\]

Note 1553 proves, in the complete periodic Hermite interpolation quotient,

\[
                  U_r={(-1)^r\over r!}Q_p(K)^r\pmod p.     \tag{1.3}
\]

Since \(R<D<p\), \(n!\) is a unit modulo \(p\).

## 2. The pure boundary-pivot theorem

The central Newton layer has width

\[
                         \lambda _0=\tau>T.                \tag{2.1}
\]

Consequently the degree-\(T\) polynomial \(Q_p^n\) needs no reduction in
that layer.  Its exact expansion is

\[
 Q_p(K)^n
 =K^{np}+\sum_{j=1}^n(-1)^j{n\choose j}
                 K^{np-j(p-1)}.                            \tag{2.2}
\]

The leading exponent is \(np=T\), while every exponent in the sum is
strictly smaller than \(T\).  Projection to the high Ferrers window
\(q+v\ge T\) therefore gives the all-parameter identity

\[
 \boxed{
  \pi_{\ge T}(U_n)
   ={(-1)^n\over n!}\,e_{(T,0)}\quad\hbox{in }\mathbf F_p.} \tag{2.3}
\]

In particular the boundary coefficient is a unit.  This is not a genericity
claim and not a finite-computation inference: it follows directly from
(1.3), (2.1), and the binomial expansion (2.2).

## 3. Exact block determinant

Let \(M=M_{D,p}^{\rm sat}\) be the \(R\)-row saturated high-window matrix,
and let \(e=(T,0)\).  Delete row \(n\) and column \(e\), obtaining the
rectangular residual matrix \(B\).  If \(J\) is any set of \(R-1\) columns
of \(B\), order the rows with row \(n\) last and the columns with \(e\)
last.  Equation (2.3) gives

\[
 \det M[\{1,\ldots,R\},J\cup\{e\}]
   ={(-1)^n\over n!}\det B[\{1,\ldots,R\}\setminus\{n\},J]. \tag{3.1}
\]

(With the original row and column orders one inserts only the corresponding
permutation sign.)  Equivalently,

\[
 \boxed{\operatorname {rank}M=1+\operatorname {rank}B.}     \tag{3.2}
\]

Thus the \(p\mid T\) resonance itself cannot destroy the target rank.  The
full all-\(D\) assertion is now exactly the residual statement

\[
                         \operatorname {rank}B=R-1.         \tag{3.3}
\]

There is a smaller forced-chain block as well.  Restrict rows \(1,\ldots,n-1\)
to strict-top columns \(q+v>T\), and call the resulting matrix \(A\).  For
any nonsingular \((n-1)\)-minor \(A_J\), the first \(n\) rows have the
explicit minor

\[
             \det M[\{1,\ldots,n\},J\cup\{e\}]
              ={(-1)^n\over n!}\det A_J.                  \tag{3.4}
\]

Hence the first undivided row is transverse to the divided Krylov chain as
soon as that chain is independent on the strict top.  No separate
``general-position'' assertion involving row \(n\) is needed.

## 4. Finite scan and its precise boundary

`tools/check-resonant-bottom-shell-transversality.py` constructs the matrix
modulo \(p^2\), divides exactly the rows with \(pr<T\), and then checks over
\(\mathbf F_p\):

1. row \(n\) has support exactly \(\{(T,0)\}\) and coefficient
   \((-1)^n/n!\);
2. rows \(1,\ldots,n-1\) have rank \(n-1\) on \(q+v>T\);
3. the residual matrix \(B\) has rank \(R-1\).

The exhaustive resonant cases through \(D=36\) are

\[
\begin{array}{c|c|c|c}
D&p&T&n=T/p\\ \hline
14&19&57&3\\
17&41&82&2\\
18&23&92&4\\
21&41&123&3\\
23&73&146&2\\
24&53&159&3\\
25&43&172&4\\
26&31&186&6\\
28&107&214&2
\end{array}                                                \tag{4.1}
\]

All three checks pass in every case.  There is therefore no finite
counterexample through \(D=36\).  Statements (2.3), (3.1), (3.2), and
(3.4) are all-parameter identities.  The rank assertions about \(A\) and
\(B\), including (3.3), are at present finite evidence only.

## 5. Remaining theorem

The old formulation asked for transversality between a divided Krylov block
and all undivided rows.  At divisor resonance it can now be sharpened:

> After removing the canonical boundary pair
> \((\text{row }T/p,\text{ column }(T,0))\), the residual saturated periodic
> Hermite matrix has full row rank.

This removes the longest observed Forney delay by a literal unit pivot.  A
proof of the residual theorem may use the Krylov description of the rows
below \(n\) and the reduced high powers above \(n\), but it no longer has to
explain the threshold row or recover any lost boundary slack.
