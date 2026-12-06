# Note 1804. Triangular IPS is exactly an exp--log algebraic-independence target

## 1. Scope

Recall the arity-two IPS conclusion. If a
\(\mathbf Q\)-linearly independent tuple \(c=(c_1,c_2)\) is a simple zero
of a square exponential-polynomial system over \(\overline{\mathbf Q}\),
then IPS asserts

\[
 \operatorname{trdeg}_{\mathbf Q}
 \mathbf Q(c_1,c_2,e^{c_1},e^{c_2})\ge2.               \tag{1.1}
\]

This note classifies two elementary triangular families. Let

\[
 \alpha,\beta\in\overline{\mathbf Q},
 \qquad \alpha\ne0,
 \qquad \beta\ne0,                                    \tag{1.2}
\]

and choose a logarithm \(L\in\mathbf C\) such that

\[
                         e^L=\beta,qquad L\ne0.       \tag{1.3}
\]

For each family, the hypotheses of IPS hold unconditionally, and its
conclusion is equivalent to

\[
              e^\alpha\ \text{ and }\ L
              \quad\text{being algebraically independent}. \tag{1.4}
\]

No independence in (1.4) is claimed here. The point is an exact reduction
of a concrete IPS subclass to a familiar two-number problem.

## 2. The direct triangular family

Take

\[
 P_1=X_1-\alpha,
 \qquad
 P_2=Y_2-\beta.                                        \tag{2.1}
\]

Then

\[
 c=(\alpha,L),
 \qquad
 e^c=(e^\alpha,\beta)                                 \tag{2.2}
\]

is a zero. With

\[
 D_j={\partial\over\partial X_j}
     +Y_j{\partial\over\partial Y_j},                 \tag{2.3}
\]

the exponential Jacobian is

\[
 J_P=
 \begin{pmatrix}
 1&0\\0&Y_2
 \end{pmatrix},
 \qquad
 \det J_P(c,e^c)=\beta\ne0.                           \tag{2.4}
\]

The tuple \((\alpha,L)\) is \(\mathbf Q\)-linearly independent. Indeed,
if \(r\alpha+sL=0\) with \(r,s\in\mathbf Q\), then \(s\ne0\) would make
\(L\) algebraic. Lindemann--Weierstrass forbids a nonzero algebraic
logarithm of the nonzero algebraic number \(\beta\). Thus \(s=0\), and
then \(r=0\) because \(\alpha\ne0\).

Since \(\alpha,\beta\) are algebraic,

\[
 \overline{\mathbf Q}(c,e^c)
 =\overline{\mathbf Q}(L,e^\alpha).                   \tag{2.5}
\]

Algebraic base extension does not change transcendence degree. Therefore
the IPS conclusion (1.1) for (2.1) is equivalent to

\[
 \operatorname{trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(L,e^\alpha)=2,                  \tag{2.6}
\]

which is exactly (1.4).

## 3. The shifted triangular family

Take instead

\[
 Q_1=X_1-\alpha,
 \qquad
 Q_2=Y_2-\beta Y_1.                                   \tag{3.1}
\]

Its zero is

\[
 c'=(\alpha,\alpha+L),
 \qquad
 e^{c'}=(e^\alpha,\beta e^\alpha).                   \tag{3.2}
\]

The exponential Jacobian is

\[
 J_Q=
 \begin{pmatrix}
 1&0\\
 -\beta Y_1&Y_2
 \end{pmatrix},
 \qquad
 \det J_Q(c',e^{c'})=\beta e^\alpha\ne0.             \tag{3.3}
\]

If \(r\alpha+s(\alpha+L)=0\), then
\((r+s)\alpha+sL=0\). The argument of Section 2 gives \(s=0\) and then
\(r=0\), so \(c'\) is also rationally independent. Moreover

\[
 \overline{\mathbf Q}(c',e^{c'})
 =\overline{\mathbf Q}(L,e^\alpha),                   \tag{3.4}
\]

because \(L=c'_2-c'_1\) and
\(e^{c'_2}=\beta e^{c'_1}\). Thus its IPS conclusion is again precisely
(1.4).

The shifted form is the numerical specialization underlying the moving
character in Note 1802, but here \(\beta\) is fixed and algebraic.

## 4. Exact degeneracy ledger

The restrictions in (1.2)--(1.3) are structural, not cosmetic.

* If \(\beta=0\), there is no torus logarithm and the proposed zero does
  not exist in \(\mathbf G_m\).
* If \(\alpha=0\), the first coordinate is zero, so both tuples fail the
  rational-independence hypothesis of IPS. Also \(e^\alpha=1\) is
  algebraic, making (1.4) impossible.
* If \(L=0\), necessarily \(\beta=1\). The direct tuple has a zero second
  coordinate, while the shifted tuple is \((\alpha,\alpha)\); both are
  rationally dependent.
* If \(\beta=1\) but \(L=2\pi i k\) with \(k\ne0\), the instance is not
  degenerate. The zero remains simple and rationally independent. Its IPS
  conclusion is the still-unknown algebraic independence of
  \(e^\alpha\) and \(\pi\).
* More generally, if \(\beta\) is a root of unity and \(L\ne0\), then
  \(L\) is a nonzero rational multiple of \(2\pi i\). This is a valid IPS
  instance, not a known exception.

Under the nondegenerate hypotheses, Lindemann--Weierstrass separately
proves that \(e^\alpha\) and \(L\) are transcendental. It does not prove
their algebraic independence. Thus (1.4) isolates the genuine remaining
content without confusing individual transcendence with joint
independence.

## 5. The smallest positive-real test

The concrete choice

\[
                         \alpha=2,qquad\beta=2,qquad L=\log2           \tag{5.1}
\]

gives either

\[
 (X_1-2,Y_2-2),\qquad c=(2,\log2),                     \tag{5.2}
\]

or

\[
 (X_1-2,Y_2-2Y_1),\qquad c'=(2,2+\log2).              \tag{5.3}
\]

Both are parameter-free simple systems over \(\mathbf Q\), and for both
the IPS conclusion is exactly

\[
                         e^2\ \text{ and }\ \log2
                         \quad\text{algebraically independent}.         \tag{5.4}
\]

Since \(e\) is algebraic over \(e^2\) and conversely \(e^2\in\mathbf Q(e)\),
(5.4) is equivalent to algebraic independence of \(e\) and \(\log2\).
This is a particularly small explicit IPS target, but it is open.

## 6. Relation to \(\pi+e\)

Choose

\[
                         \alpha=1,qquad\beta=-1,qquad L=i\pi.          \tag{6.1}
\]

The direct system is

\[
                         X_1-1=0,qquad Y_2+1=0,        \tag{6.2}
\]

with simple rationally independent zero \((1,i\pi)\). Its IPS conclusion
is exactly algebraic independence of \(e\) and \(i\pi\), equivalently of
\(e\) and \(\pi\). This would imply that \(\pi+e\) is transcendental, and
hence irrational. It is much stronger than the desired irrationality; the
triangular IPS reduction does not directly isolate only the sum.

## 7. Relation to \(\log2\log3\)

The exp--log family cannot produce two logarithms while keeping
\(P_1=X_1-\alpha\) with algebraic \(\alpha\). A neighboring triangular IPS
system does:

\[
                         R_1=Y_1-2,qquad R_2=Y_2-3.    \tag{7.1}
\]

At the real zero

\[
                         d=(\log2,\log3),              \tag{7.2}
\]

the exponential Jacobian is
\(\operatorname{diag}(2,3)\), hence simple. The coordinates are
\(\mathbf Q\)-linearly independent: after clearing denominators, a linear
relation would give \(2^a3^b=1\), and unique factorization forces
\(a=b=0\). The numerical field is

\[
 \overline{\mathbf Q}(d,e^d)
 =\overline{\mathbf Q}(\log2,\log3).                  \tag{7.3}
\]

Therefore this IPS instance is exactly algebraic independence of
\(\log2\) and \(\log3\). If their product were algebraic, they would
satisfy the polynomial relation
\(UV-\log2\log3=0\) over \(\overline{\mathbf Q}\); IPS would exclude it.
Thus this neighboring instance proves the transcendence, not merely the
irrationality, of \(\log2\log3\). Again, it is a stronger open target, not
a solution of the endpoint problem.

## 8. What has and has not been reduced

For the two families (2.1) and (3.1), all geometric IPS hypotheses are
elementary and unconditional. The only missing assertion is the exact
arithmetic specialization (1.4). Consequently these systems are useful
minimal test cases for any proposed proof of IPS: a method that cannot
prove the algebraic independence of \(e^2\) and \(\log2\) cannot prove IPS
even on this triangular subclass.

Conversely, rewriting the IPS conclusion as (1.4) does not make that
independence known. No claim is made that current Lindemann--Weierstrass,
Baker, four-exponentials, or period results prove it.

## 9. Reproducibility

Run

    python tools/check-triangular-ips-equivalences.py

The checker verifies the three exponential Jacobians, zero substitutions,
field-generator transformations, rational-rank coefficient ledgers, and
the endpoint implication graph. Transcendence and algebraic-independence
claims are theorem inputs or explicitly marked open; the checker does not
attempt to decide them.
