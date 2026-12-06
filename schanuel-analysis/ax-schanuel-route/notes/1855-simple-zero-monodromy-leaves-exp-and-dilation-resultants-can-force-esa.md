# Note 1855: simple-zero monodromy leaves exp, while dilation resultants can force ESA

## 1. Verdict

Note 1851 reduced ESA to an exp-compatible conjugate packet.  This note asks
whether such a packet is supplied by the local algebraic cover of a simple
rational exponential zero.

The generic answer is negative, for a precise local reason:

> A simple exponential zero is transverse to every algebraic branch through
> it.  Analytic continuation and algebraic monodromy preserve the algebraic
> equations, but immediately leave the standard exponential graph.

There is one genuine symmetry: complex conjugation commutes with the standard
exponential and preserves rational equations.  It gives no second branch at
a real zero, however; at a nonreal zero it changes \(\lambda\) to
\(\overline\lambda\), which is not an algebraic multiple of \(\lambda\) in
general.

A different, verifiable special-case theorem does work.  If the same rational
exponential equation has actual standard-exp zeros at both \(\lambda\) and
an integer multiple \(r\lambda\), a nonzero elimination resultant forces
\(e^{\alpha\lambda}\) to be algebraic.  This mechanism respects the
exponential graph because both zeros are assumed to be actual exponential
zeros; it does not infer exp compatibility from algebraic monodromy.

## 2. Scalar transversality

Let
\[
 P(X,Y)\in\overline{\mathbf Q}[X,Y]
\]
and suppose
\[
 P(\lambda,e^{\alpha\lambda})=0,
 \qquad
 \alpha\in\overline{\mathbf Q}.                       \tag{2.1}
\]
Assume \(P_Y\ne0\) at the point.  The algebraic curve has a local branch
\[
 Y=f(X),\qquad f'(\lambda)=-\frac{P_X}{P_Y}.           \tag{2.2}
\]
On the other hand, the exponential branch has derivative
\[
 \frac d{dX}e^{\alpha X}\bigg|_{X=\lambda}
 =\alpha e^{\alpha\lambda}.                            \tag{2.3}
\]
The derivative of the restricted exponential polynomial is
\[
 \frac d{dX}P(X,e^{\alpha X})\bigg|_{X=\lambda}
 =P_X+\alpha YP_Y.                                     \tag{2.4}
\]
Consequently
\[
 f'(\lambda)=\alpha e^{\alpha\lambda}
 \quad\Longleftrightarrow\quad
 P_X+\alpha YP_Y=0.                                    \tag{2.5}
\]
Thus a simple exponential zero, for which (2.4) is nonzero, makes the two
germs transverse.  The continued algebraic branch differs from the standard
exponential already in first order.

If \(P_Y=0\), one may choose another local projection when the algebraic
curve is smooth.  More invariantly, any common positive-dimensional germ of
the algebraic locus and exponential graph would contradict isolation of the
simple zero.

## 3. The square-system version

Let \(P=(P_1,\ldots,P_n)\) be a square algebraic system in
\((X,Y)\in\mathbf A^n\times\mathbf G_m^n\), and suppose
\[
 P(a,e^a)=0.
\]
Write
\[
 J_{\exp}=P_X+P_Y\operatorname {diag}(e^a).            \tag{3.1}
\]
The zero is simple precisely when \(J_{\exp}\) is invertible.

If \(P_Y\) is invertible, the algebraic locus is locally a graph
\(Y=f(X)\), with
\[
 Df=-P_Y^{-1}P_X.                                      \tag{3.2}
\]
If this graph agreed to first order with the exponential graph, then
\[
 Df=\operatorname {diag}(e^a),
\]
and (3.2) would give \(J_{\exp}=0\), contradicting simplicity.  Hence the
local algebraic cover used to define its branch monodromy is transverse to
the exp graph at the selected point.

This explains why simplicity cannot be repurposed as exp compatibility.
It certifies an isolated intersection, not a horizontal exponential leaf.

## 4. What algebraic monodromy does and does not preserve

Fix a projection of the algebraic locus to a base coordinate and analytically
continue a selected algebraic branch around a loop.  At the end of the loop,
monodromy may replace \(Y\) by another root of the same algebraic equation.
It preserves
\[
 P(X,Y)=0.                                              \tag{4.1}
\]
It does not preserve
\[
 Y=e^X.                                                 \tag{4.2}
\]

At a fixed additive coordinate \(X=a\), the standard exponential value is
unique.  Therefore a distinct sheet over the same \(a\) cannot be another
standard-exp solution with the same additive coordinates.  To reinterpret
it as \(e^{\gamma\lambda}\), one must separately produce a new additive
coordinate \(\gamma\lambda\) and prove that the new pair still satisfies the
whole rational system.  That is exactly the exp-compatible packet hypothesis
of Note 1851, not a consequence of ordinary monodromy.

The same issue affects field conjugates of the function field.  An embedding
over \(\overline{\mathbf Q}(\lambda)\) fixes \(\lambda\) and permutes the
algebraic roots \(Y\), whereas the analytic expression
\(e^{\alpha\lambda}\) has only one value for the fixed branch of the standard
exponential.

## 5. All zeros of the exponential equation are genuine, but unaligned

There is a legitimate way to obtain more standard-exp points: take all zeros
of
\[
 F(X)=P(X,e^{\alpha X}).                               \tag{5.1}
\]
Every zero \(\lambda_j\) gives the actual point
\[
 (\lambda_j,e^{\alpha\lambda_j}).                     \tag{5.2}
\]
These zeros are analytic zeros of an exponential polynomial, not sheets of
the finite algebraic cover over one fixed \(X\).  Rational coefficients do
not imply that the ratios \(\lambda_j/\lambda_1\) are algebraic, nor that a
product of their exponential values is algebraic.

For example,
\[
 e^X=3X                                                   \tag{5.3}
\]
has two positive real simple zeros: the function is positive at \(0\),
negative at \(1\), and positive at \(2\); its derivative at a zero is
\(3(X-1)\), and \(X=1\) is not a zero because \(e\ne3\).  Thus one rational
equation can have several genuine real exponential zeros without supplying
an algebraic dilation relation between them.

The missing alignment is precisely what the next theorem assumes.

## 6. A scalar dilation-resultant theorem

### Theorem 6.1

Let
\[
 P(X,Y)\in\overline{\mathbf Q}[X,Y],\qquad r\ge2,
\]
and let \(0\ne\alpha\in\overline{\mathbf Q}\cap\mathbf R\).  Suppose
\(\lambda\in\mathbf R^\times\) and both
\[
 P(\lambda,e^{\alpha\lambda})=0,
 \qquad
 P(r\lambda,e^{\alpha r\lambda})=0.                  \tag{6.1}
\]
Put
\[
 R(Y)=\operatorname {Res}_X
 \bigl(P(X,Y),P(rX,Y^r)\bigr).                         \tag{6.2}
\]
If \(R\) is not the zero polynomial, then
\[
 e^{\alpha\lambda}\in\overline{\mathbf Q}^{\,*}.     \tag{6.3}
\]
In particular ESA holds in direction \(\alpha\).

### Proof

Set \(z=e^{\alpha\lambda}\).  The two assumptions in (6.1) say
\[
 P(\lambda,z)=0,
 \qquad
 P(r\lambda,z^r)=0.                                   \tag{6.4}
\]
Thus the two polynomials in \(X\) occurring in (6.2) have the common root
\(X=\lambda\), so
\[
 R(z)=0.                                               \tag{6.5}
\]
Since \(R\) is a nonzero polynomial over \(\overline{\mathbf Q}\), \(z\)
is algebraic. \(\square\)

The theorem extends to Laurent polynomials after clearing monomials.  The
nonzero-resultant hypothesis is algorithmically decidable.  Note 1857 closes
the branch where the resultant vanishes: for irreducible \(P\), invariance
under \((X,Y)\mapsto(rX,Y^r)\) forces either \(X=0\) or a torsion horizontal
line.  Consequently two actual dilation zeros on the same irreducible curve
always give ESA; there is no remaining resultant exception.

This is not circular.  The second zero asserts recurrence of the same
rational exponential equation under an integer dilation, but does not assert
that either exponential value is algebraic.  The elimination step forces
that conclusion.

## 7. Rank-two elimination criterion

Restrict a rational square system to the algebraic direction
\[
 a_i=\alpha_iX
\]
and write its equations as
\[
 Q_j(X,Y_1,Y_2)=0.                                    \tag{7.1}
\]
Suppose the standard-exp points at \(X=\lambda\) and \(X=r\lambda\) both
satisfy this same restricted system.  Form
\[
 I_r=\bigl(
 Q_j(X,Y),\ Q_j(rX,Y_1^r,Y_2^r):j
 \bigr).                                               \tag{7.2}
\]
At
\[
 (X,Y_1,Y_2)=(\lambda,b_1,b_2)
\]
every generator vanishes.  Therefore either of the following computable
conditions is sufficient for ESA:

1. the elimination ideal
   \(I_r\cap\overline{\mathbf Q}[Y_i]\) contains a nonzero polynomial;
   then \(b_i=e^{\alpha_i\lambda}\) is algebraic;
2. more generally, it contains a nonzero polynomial in one monomial
   \(Y_1^{m_1}Y_2^{m_2}\); then
   \(e^{(m_1\alpha_1+m_2\alpha_2)\lambda}\) is algebraic, provided the
   displayed slope is nonzero.

A zero-dimensional toric projection of (7.2) implies the first condition
for both coordinates.  Gröbner elimination or multivariate resultants can
verify these criteria in any proposed finite system.

What remains unproved is the second actual zero at \(r\lambda\).  Algebraic
monodromy of (7.1) does not provide it, because it changes a sheet of
\(Q=0\) without preserving the standard exponential graph.

## 8. Complex conjugation: the only automatic compatible symmetry here

For a rational or real-coefficient system,
\[
 P(a,e^a)=0
 \quad\Longrightarrow\quad
 P(\overline a,e^{\overline a})=0,                    \tag{8.1}
\]
because
\[
 \overline{e^a}=e^{\overline a}.                      \tag{8.2}
\]
Thus complex conjugation genuinely maps standard-exp zeros to
standard-exp zeros.

In the real rank-two problem, \(a=\alpha\lambda\) is real, so (8.1) fixes
the selected zero and supplies no second sheet.  If \(\lambda\) is nonreal,
conjugation changes it to \(\overline\lambda\).  To place the conjugate on
an algebraic scalar packet based at \(\lambda\), one still needs
\[
 \overline\lambda=\kappa\lambda,
 \qquad \kappa\in\overline{\mathbf Q},                \tag{8.3}
\]
which is not forced by rational coefficients.

There is a valid special consequence.  Let \(\gamma\ne0\) be real algebraic,
assume (8.3), and suppose an algebraic quadratic cover proves the constant
norm identity
\[
 e^{\gamma\lambda}e^{\gamma\overline\lambda}
 =C\in\overline{\mathbf Q}^{\,*}.                     \tag{8.4}
\]
If \(1+\kappa\ne0\), then
\[
 C=e^{\gamma(1+\kappa)\lambda}
\]
is a complex scalar anchor relative to \(\lambda\).  It is not ESA in the
real sense of Note 1848, because here \(\lambda\) is nonreal and the current
anchored-Hermite theorem does not cover that branch.  If \(\kappa=-1\), the
trace direction is zero and (8.4) supplies no anchor at all.  For real
\(\lambda\), conjugation is the identity rather than a nontrivial quadratic
packet.

## 9. Constant norms and resultants without exp compatibility

A quadratic algebraic cover may have reciprocal sheets \(u,u^{-1}\) and
constant norm one.  This does not help unless both sheets are identified
with standard exponentials.  Even under the compatible identification
\[
 u=e^{\gamma\lambda},\qquad u^{-1}=e^{-\gamma\lambda},
\]
the slope trace is zero.

Likewise, a resultant computed solely from algebraic branch equations
records common algebraic roots.  It does not certify that those roots lie on
the exponential graph.  Theorem 6.1 works because (6.1) separately asserts
two actual standard-exp zeros before elimination.  Dropping either assertion
returns to the invalid monodromy inference.

## 10. Updated frontier

The exact implication ledger is
\[
 \begin{array}{c}
 \text{simple rational exponential zero}
 \Longrightarrow\text{isolated transverse intersection},\\
 \text{algebraic cover/monodromy}
 \Longrightarrow\text{more algebraic sheets only},\\
 \text{complex conjugation}
 \Longrightarrow\text{a compatible zero, distinct only off the real locus},\\
 \text{two integer-dilation exp zeros}
 +\text{nonzero elimination resultant}
 \Longrightarrow\mathrm{ESA}.
 \end{array}                                            \tag{10.1}
\]

Thus the best concrete next target is no longer “use all algebraic sheets.”
It is:

> prove recurrence of one actual simple standard-exp zero under one rational
> or integer dilation on the same irreducible algebraic component.

This is stronger than monodromy but weaker than assuming an algebraic
exponential value.  Note 1857 shows that irreducibility automatically removes
the zero-resultant branch; exact elimination remains useful for computing the
forced algebraic value in explicit systems.

## 11. Reproducibility

Run

```text
python tools/check-note1855-simple-zero-monodromy-resultant.py
```

The checker verifies scalar transversality, a nonzero dilation resultant,
a rank-two Gröbner elimination example, conjugation compatibility and its
real fixed-point obstruction, the zero-trace constant-norm example, and the
logical implication ledger.  It does not prove dilation recurrence for a
hypothetical Schanuel counterexample.
