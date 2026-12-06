# Note 1821. Orbit--Hermite over \(\mathbf Q(\log2)\) lowers the Forney degree but not the resultant width

## 1. Audit question

Assume, for contradiction, that

\[
 P(e,g)=0,\qquad g=\log2,
\]

for an irreducible \(P(X,Y)\in\mathbf Z[X,Y]\) of positive \(X\)-degree.
Consider

\[
 f_1(z)=e^z,\qquad f_2(z)=e^{gz}=2^z
\]

at the integer centres \(0,\ldots,S-1\).  For

\[
 F(z)=\sum_{0\le i<I,\ 0\le j<J}a_{ij}(g)e^{(i+jg)z},
\]

the orbit--Hermite rows are

\[
 F^{(t)}(n)=
 \sum_{i,j}a_{ij}(g)(i+jg)^t e^{in}2^{jn}.
 \tag{1.1}
\]

The proposed advantage over Notes 1658--1667 is real: after reducing powers
of \(e\) modulo \(P(e,g)\), the interpolation matrix is polynomial over
\(\mathbf Q(g)\), and its first Forney degree has an \(O(S+T)\), rather than
an \(O(JS)\), equation-counting bound.

The advantage does not by itself produce a positive slope.  The first
nonzero derivative contains \((i+jg)^u\); its degree and ordinary support
width grow with \(u\).  In every power regime in which the multicentre
Schwarz logarithm is positive, the full-width polynomial measure of
Note 1817 is asymptotically more expensive than the analytic gain.

This note proves that ledger statement.  It also records the exact
support-width hypothesis that would create a conditional window.

## 2. Reduction to a polynomial matrix over \(\mathbf Q(Y)\)

Put

\[
 r=\deg_XP,\qquad N=IJ,\qquad m=rST.
\]

Over \(\mathbf Q(Y)\), the residue classes
\(1,X,\ldots,X^{r-1}\) form a basis of
\(\mathbf Q(Y)[X]/(P)\).  Reduce \(X^n\) in this basis and multiply all
rows by a common power of the leading \(X\)-coefficient of \(P\).
Equation (1.1) becomes \(m\) scalar polynomial equations in the \(N\)
unknown coefficient polynomials \(a_{ij}(Y)\).

There is a constant \(c_P\) such that the coordinate row indexed by
\((n,t)\) has

\[
 \rho_{n,t}\le c_P(n+1)+t
 \tag{2.1}
\]

as its \(Y\)-degree.  Its logarithmic coefficient height is at most

\[
 H_0=O_P\!\left(
 S\log(S+2)+JS+T\log(I+J+2)
 \right).
 \tag{2.2}
\]

The three terms have different origins:

* reducing \(e^n\) by the companion recurrence costs \(O_P(S)\) degree
  and \(O_P(S\log(S+2))\) height;
* \(2^{jn}\) has zero \(Y\)-degree but logarithmic height \(O(JS)\);
* \((i+jY)^t\) has degree \(t\) and height
  \(O(t\log(I+J+2))\).

This is the first exact difference from the old packet.  In Notes
1660--1663 the factor \(\Theta^{jn}\) itself carried degree \(jn\).
Here \(2^{jn}\) carries height, while centre growth and differentiation
carry only additive \(Y\)-degree.

## 3. The improved Forney bound

Let \(\varepsilon_1\) be the least degree of a nonzero polynomial vector in
the right kernel of the cleared matrix.  A vector of degree at most \(d\)
has \(N(d+1)\) scalar unknowns.  The coefficient equations number at most

\[
 m(d+1)+R,\qquad
 R=\sum_{n,t}r\rho_{n,t}
   =O_P\!\left(rST(S+T)\right).
 \tag{3.1}
\]

Therefore

\[
 (N-m)(d+1)>R
 \quad\Longrightarrow\quad
 \varepsilon_1\le d,
\]

and in particular

\[
 \boxed{\displaystyle
 \varepsilon_1\le
 \left\lfloor{R\over N-m}\right\rfloor .}
 \tag{3.2}
\]

If \(N\ge(1+\eta)m\), with fixed \(\eta>0\), then

\[
 \varepsilon_1=O_{P,\eta}(S+T).
 \tag{3.3}
\]

Choosing \(d\) a sufficiently large fixed multiple of the right side and
applying the ordinary rational Siegel lemma to the convolution matrix also
gives a kernel vector whose coefficient height is

\[
 H_{\rm ker}=O_{P,\eta}\!\left(H_0+\log(NST+2)\right).
 \tag{3.4}
\]

Thus the old quadratic balanced Forney behaviour in Note 1667 does not
transfer unchanged.  Its polynomial variable was the orbit value
\(\Theta\), and its row degree was \(n(r_{\rm grid}-1)\).  The present
polynomial variable is \(Y=g\), and (2.1) is additive in \(n,t\).
This is a genuine improvement, not a restatement of the old obstruction.

## 4. The first nonzero derivative restores degree

The frequencies \(i+jg\) are distinct because \(g\) is irrational.
Consequently a nonzero \(F\) has multiplicity below \(N\) at every point.
At any interpolation centre there is a first nonzero derivative

\[
 T\le u<N.
 \tag{4.1}
\]

Reduce its value modulo \(P(X,Y)\), or equivalently take the fixed-degree
norm to \(\mathbf Q(Y)\).  After clearing the already recorded
denominators one obtains a nonzero polynomial

\[
 R_u(Y)=\operatorname {Res}_X(P(X,Y),B_u(X,Y))
\in\mathbf Z[Y],
\qquad R_u(g)\ne0.
\]

For fixed \(P\), its guaranteed degree and logarithmic length satisfy

\[
 q_u:=\deg R_u
 =O_P\!\left(\varepsilon_1+S+u\right),
 \tag{4.2}
\]

\[
 B_u:=\log L(R_u)
 =O_{P,\eta}\!\left(
 JS+S\log(S+2)+u\log(I+J+2)+\varepsilon_1\log(N+2)
 \right).
 \tag{4.3}
\]

The term \(u\) in (4.2) is unavoidable in the available bound because
\((i+jY)^u\) has all powers between \(0\) and \(u\) when \(ij\ne0\).
Kernel cancellation may reduce the actual degree or normalized support
width, but (3.2) alone proves no such cancellation.

Write

\[
 R_u(Y)=Y^v\widetilde R_u(Y),\qquad
 w_u=\deg\widetilde R_u.
\]

The generic guarantee is only \(w_u\le q_u\).  Note 1663's warning remains
fully applicable: determinants and norms take subset sums of exponents, so
thin entry support and a small number of frequencies do not imply small
resultant width.

## 5. Analytic ceiling

The exponential type of \(F\) is

\[
 L_f\asymp I+J.
\]

The \(ST\) imposed zeros lie in an interval of diameter \(S\).
Optimizing the standard circle estimate gives, up to coefficient-height
and lower-order terms, at most

\[
 \Gamma\asymp
 ST\log_+\!\left({T\over I+J}\right)
 \tag{5.1}
\]

of useful negative logarithm.  In particular, an unbounded Schwarz
logarithm requires

\[
 {T\over I+J}\longrightarrow\infty.
 \tag{5.2}
\]

Taking more centres is not free: the dimension condition requires
\(IJ>rST\), while the centre diameter removes the factor \(S\) from the
logarithm in (5.1).  Allowing arbitrarily many excess columns does not
change the comparison below.  This is the same analytic obstruction
identified in Notes 1659--1661, now with the correct integer orbit.

## 6. Full-width exponent theorem

Parameterize a power subsequence by

\[
 S=d^{\sigma+o(1)},\quad
 T=d^{\tau+o(1)},\quad
 I=d^{\iota+o(1)},\quad
 J=d^{\jmath+o(1)}.
\]

The dimension inequality gives

\[
 \nu_c:=\iota+\jmath\ge \mu:=\sigma+\tau,
\]

and (5.2) gives

\[
 \tau>\ell:=\max(\iota,\jmath)\ge{\nu_c\over2}.
 \tag{6.1}
\]

Since \(\nu_c\ge\sigma+\tau\), this implies \(\tau>\sigma\), even when
the column surplus grows.  Give the construction every advantage: suppose
that the first nonzero derivative already has \(u=d^{\tau+o(1)}\), rather
than its possible upper scale \(N=d^{\nu_c+o(1)}\).  Then

\[
 q_u=d^{\tau+o(1)},\qquad
 B_u=d^{\kappa+o(1)},\qquad
 \kappa=\max(\tau,\sigma+\jmath).
 \tag{6.2}
\]

If the normalized resultant has full width
\(w_u=d^{\tau+o(1)}\), Note 1817 permits a polynomial-measure cost with
power exponent

\[
 \max(2\tau+\kappa,3\tau)\ge3\tau.
 \tag{6.3}
\]

The analytic gain (5.1) has power exponent
\(\mu=\sigma+\tau\).  Since \(\tau>\sigma\),

\[
 3\tau>\sigma+\tau=\mu.
 \tag{6.4}
\]

Thus even the optimistic derivative order and improved Forney degree have
no positive full-width slope.  The actual worst-case bound \(u<N\) is
strictly less favourable.

This is a failure of the available uniform estimate, not a lower bound
asserting that every selected kernel must have full width.

## 7. Exact conditional width window

Note 1817 gives

\[
 -\log|R_u(g)|
 \le
 v\log(1/g)+C
 {w_u^2\bigl(B_u+w_u\log(w_u+2)\bigr)
  \over1+\log(w_u+2)}.
 \tag{7.1}
\]

Consequently the orbit--Hermite route would contradict \(P(e,g)=0\) if a
selected primitive kernel could be proved to satisfy

\[
 \Gamma\gg
 B_u+v+
 {w_u^2\bigl(B_u+w_u\log(w_u+2)\bigr)
  \over1+\log(w_u+2)},
 \tag{7.2}
\]

with \(R_u\ne0\).  This is a conditional theorem, since all other
ingredients above are already available.

In the power notation, put \(w_u=d^{\omega+o(1)}\).  A strict power window
is

\[
 \kappa<\mu,\qquad
 \omega<
 \min\left\{{\mu\over3},{\mu-\kappa\over2}\right\}.
 \tag{7.3}
\]

Because \(\kappa\ge\tau\), (7.3) forces

\[
 \omega<{\sigma\over2}.
 \tag{7.4}
\]

Thus the required improvement is very strong: after removing the initial
power \(Y^v\), the resultant width must be smaller than the square root of
the number-of-centres scale at the power level.  For fixed \(S\), there is
no strict power window; bounded width leaves only a boundary comparison of
the logarithmic factors and leading constants.

## 8. Which earlier obstacles survive

| Earlier note | Status in the integer-centre \(e,\log2\) packet |
|---|---|
| 1658--1659 selected transcendental place | Partly removed: elimination gives a nonzero polynomial at \(g=\log2\), for which a verified measure exists.  It is degree-square and too weak. |
| 1660 full-rank/no free centres | Still applies.  The \(i+jg\) are distinct and extra centres consume independent conditions. |
| 1661 anisotropic dichotomy | Survives in a new form: small \(j\)-range does not suppress the derivative degree \(u\), while positive Schwarz gain requires large \(T/(I+J)\). |
| 1662 and 1667 primitive Forney degree | The old numerical scale does not transfer.  Equation counting now proves the improved \(O(S+T)\) upper bound (3.3). |
| 1663 loss of sparsity | Still applies directly to \((i+jY)^u\), minors, norms, and resultants.  No small width follows from few entries. |
| 1664 total positivity | Still certifies real full rank because \(e^i2^j\) are distinct positive bases, but it does not bound normalized resultant width or primitive height favourably. |
| 1665 explicit \(q\)-Hermite generators | Still saturate finite orbit jets, but their type/degree is critical and their first nonzero mixed jet returns the same \(Y\)-width problem. |
| 1666 slope algebraization | The completely uncontrolled selected place is replaced by (7.1); the remaining obstruction is its \(w^2\) tax, not absence of every local inequality. |

The new target is therefore precise and nonredundant: construct a primitive
orbit--Hermite kernel whose first nonzero norm resultant has normalized
support width satisfying (7.2), ideally (7.4).  Merely lowering the Forney
degree, which this packet already does, is insufficient.

## 9. Finite checker

Run

    python tools/check-orbit-hermite-log2-ledger.py

The checker verifies the exact equation-counting Forney bound, linear
centre growth for a representative companion recurrence, the full-width
no-window exponent inequality, and the conditional width threshold.  It
checks the ledger, not the required support-width theorem.
