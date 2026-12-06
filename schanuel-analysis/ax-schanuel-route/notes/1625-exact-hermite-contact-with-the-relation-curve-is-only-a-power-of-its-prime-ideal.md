# Note 1625. Exact Hermite contact with the relation curve is only a power of its prime ideal

## 1. The proposed source of high contact

Retain the hypothetical relation from Note 1620,

\[
 P(\lambda,\theta)=0,
 \qquad P(X,Y)\in K[X,Y]\text{ irreducible},
 \qquad \theta=e^{\alpha\lambda},                    \tag{1.1}
\]

where \(\alpha\in\overline{\mathbf Q}\setminus\mathbf Q\), and use the
exponential-direction derivation

\[
                    {\cal D}=\partial_X+\alpha Y\partial_Y. \tag{1.2}
\]

One possible attempt at the product-formula criterion is to choose
\(Q\in K[X,Y]\) for which many consecutive values
\((\mathcal D^rQ)(\lambda,\theta)\) vanish, and then use the first nonzero
derivative as a very small algebraic quantity.  The following result shows
that exact contact obtained from the assumed relation has no such surplus.

It is harmless, and cleaner, to work in the Laurent ring

\[
                         R=K[X,Y,Y^{-1}],             \tag{1.3}
\]

because \(\theta\ne0\).

## 2. There is no invariant relation curve

### Lemma 2.1

If a nonzero Laurent polynomial \(F\in R\) satisfies

\[
                              F\mid {\cal D}F,         \tag{2.1}
\]

then every irreducible factor of \(F\) which satisfies (2.1) is a unit of
\(R\).  In particular, the nonunit relation prime \(P\) satisfies

\[
                              P\nmid {\cal D}P.         \tag{2.2}
\]

### Proof

For irreducible \(F\), equation (2.1) gives

\[
                         {\cal D}F=GF                 \tag{2.3}
\]

for a Laurent polynomial \(G\).  Comparing the \(X\)-degree and the
extreme \(Y\)-degrees shows that \(G\) is a constant \(c\in K\).  Decompose

\[
                         F=\sum_m f_m(X)Y^m.           \tag{2.4}
\]

Then every nonzero coefficient satisfies

\[
                         f_m'(X)+\alpha m f_m(X)=c f_m(X). \tag{2.5}
\]

A nonzero polynomial solution exists only when \(c=\alpha m\), and is then
constant.  Since \(\alpha\ne0\), two different indices \(m\) cannot occur.
Thus \(F\) is a scalar multiple of \(Y^m\), hence a unit in \(R\).
The relation polynomial is not a unit, proving (2.2). \(\square\)

Analytically, (2.2) is exactly the statement that the curve \(P=0\) does
not contain a positive-dimensional germ of

\[
 q\longmapsto(q\lambda,e^{q\alpha\lambda}).           \tag{2.6}
\]

It is the algebraic form of Note 1608's isolated-zero conclusion.

## 3. The prime-adic contact identity

Write \(v_P(F)\) for the exponent of \(P\) in a nonzero \(F\in R\).

### Lemma 3.1

For every nonzero \(F\in R\) with \(v_P(F)=k>0\),

\[
                         v_P({\cal D}F)=k-1.           \tag{3.1}
\]

### Proof

Write \(F=P^kU\) with \(P\nmid U\).  Then

\[
 {\cal D}F=kP^{k-1}({\cal D}P)U+P^k{\cal D}U.        \tag{3.2}
\]

The first coefficient is nonzero in \(R/(P)\), by (2.2), characteristic
zero, and \(P\nmid U\).  The second term has one more factor of \(P\), so
there is no cancellation at order \(k-1\). \(\square\)

Iterating gives the exact equivalence.

### Theorem 3.2 (no exact Hermite surplus)

For \(Q\in R\) and \(T\ge1\),

\[
 \boxed{
 P\mid Q,{\cal D}Q,\ldots,{\cal D}^{T-1}Q
 \quad\Longleftrightarrow\quad
 P^T\mid Q.}                                           \tag{3.3}
\]

If \(Q=P^TU\), then the first possibly nonzero residue is

\[
 {\cal D}^{T}Q
 \equiv T!({\cal D}P)^TU\pmod P.                      \tag{3.4}
\]

The forward implication follows by applying (3.1) repeatedly; the reverse
implication follows directly from Leibniz.  Formula (3.4) is the unique
term in which all \(T\) differentiations strike distinct copies of \(P\).

Since \(P\) is the minimal polynomial of \(\lambda\) over \(K(\theta)\),

\[
 ({\cal D}^rQ)(\lambda,\theta)=0
 \quad\Longleftrightarrow\quad
 P\mid {\cal D}^rQ.                                   \tag{3.5}
\]

Thus (3.3) is also the exact numerical Hermite-contact statement at the
hypothetical counterexample.

## 4. Complexity and the product-formula interface

Exact order \(T\) contact therefore costs at least

\[
 \deg_XQ\ge T\deg_XP,qquad
 \deg_YQ\ge T\deg_YP                                  \tag{4.1}
\]

whenever the corresponding degree of \(P\) is positive.  Coefficient
heights also inherit the ordinary height of the power \(P^T\).  More
importantly, after removing the forced factor, (3.4) gives

\[
 ({\cal D}^{T}Q)(\lambda,\theta)
 =T!({\cal D}P(\lambda,\theta))^T U(\lambda,\theta).   \tag{4.2}
\]

There is no automatic small factor.  Raising the relation to a high power
creates exact zeroes, but the first nonzero derivative merely returns the
transverse derivative of the relation with the same multiplicity.

Consequently the assumed relation alone cannot manufacture the anchored
gain \(S\) in Note 1620's strict inequalities (PF) or (TM).  A successful
auxiliary construction must add genuinely approximate arithmetic
cancellation, not just exact membership in the prime ideal \((P)\).

This also explains why increasing Hermite multiplicity did not improve the
shared Newton envelope in Notes 1615 and 1617: on both sides the full contact
budget is already consumed by an ordinary power of the defining ideal.

The checker `tools/check-relation-prime-hermite-contact.py` verifies the
valuation drop, the first-residue formula, and representative symbolic
instances.  It checks the algebraic ledger, not the open transcendence
statement.
