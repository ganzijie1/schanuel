# Note 1851: ESA follows from exp-compatible norm or cross-ratio packets

## 1. Exact setting and verdict

Work with the standard real exponential.  Let
\[
 \alpha_1,\alpha_2\in\overline{\mathbf Q}\cap\mathbf R
\]
be linearly independent over \(\mathbf Q\), let \(\lambda\in\mathbf R^\times\),
and put
\[
 b_i=e^{\alpha_i\lambda}.
\]
Assume the rank-two defect-one equality
\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,b_1,b_2)=1.             \tag{1.1}
\]
The selected point may additionally be an essential simple zero of a square
rational exponential-polynomial system, as in Note 1845.

Five proposed sources of the external scalar anchor (ESA) were audited:
algebraic-curve parametrization, Ax--Schanuel/Ax--Lindemann, o-minimal
counting, analytic norms, and cross-ratios.  The verdict is:

1. (1.1) gives a finite algebraic curve field over
   \(\overline{\mathbf Q}(\lambda)\), but a relation at one transcendental
   value is not an algebraic-function identity with the exponential;
2. the natural derivation of that curve field is forced **not** to satisfy
   both exponential differential equations, so differential Ax cannot be
   applied to it;
3. simple-zero isolation supplies transversality, whereas Ax--Lindemann and
   Pila--Wilkie need respectively a positive-dimensional analytic germ or a
   large arithmetic packet;
4. a nonzero-trace, exp-compatible constant norm packet does imply ESA;
5. a nonconstant algebraic cross-ratio of exp-compatible branches with
   commensurable slope differences also implies ESA.

The last two are noncircular sufficient conditions.  Neither is currently a
consequence of defect one or simplicity.  Their missing hypothesis is now
precise: **algebraic conjugate branches must be identified with standard
exponential values at algebraic slopes**.

## 2. What defect one genuinely gives

First, \(\lambda\) is transcendental.  If it were nonzero algebraic, then
the numbers
\[
 (m\alpha_1+n\alpha_2)\lambda
\]
occurring in any polynomial relation between \(b_1,b_2\) would be distinct
algebraic numbers.  Lindemann--Weierstrass would make their exponentials
linearly independent over \(\overline{\mathbf Q}\).  Hence \(b_1,b_2\)
would be algebraically independent, contradicting (1.1).

It follows from (1.1) that
\[
 K=\overline{\mathbf Q}(\lambda,b_1,b_2)              \tag{2.1}
\]
is a finite extension of \(K_0=\overline{\mathbf Q}(\lambda)\).  Thus the
hypothetical counterexample is a point on the normalization of an algebraic
curve equipped with the nonconstant function \(\lambda\), and each \(b_i\)
is an algebraic function over \(K_0\).

This statement is often overread.  It says that the complex number
\(e^{\alpha_i\lambda}\) is algebraic over the complex number \(\lambda\).
It does not say that the analytic function \(z\mapsto e^{\alpha_i z}\) is
algebraic over \(\overline{\mathbf Q}(z)\).  Equality at the one selected
transcendental point does not continue to a germ.

Rational parametrization, genus zero, or low degree of the curve does not
change this distinction.  The partial model
\[
 \lambda=t,\qquad b_1=t,qquad b_2=t+1                 \tag{2.2}
\]
already has a rational parametrization and the exact defect-one field
ledger, but no constant multiplicative character.  It is not the standard
exponential; it shows only that curve algebra by itself cannot supply the
missing analytic identification.

## 3. The curve derivation is not an exponential derivation

The derivation \(d/d\lambda\) on \(K_0\) extends uniquely to the finite
separable extension \(K\).  Its constant field is
\(\overline{\mathbf Q}\).  Suppose it satisfied
\[
 \frac{D b_i}{b_i}=\alpha_iD\lambda=\alpha_i
 \quad(i=1,2).                                        \tag{3.1}
\]
Then \((\alpha_i\lambda,b_i)\) would be an exponential differential point
in a field of transcendence degree one.  Ax's differential theorem would
give a nonzero \((m,n)\in\mathbf Z^2\) for which
\[
 (m\alpha_1+n\alpha_2)\lambda
\]
is constant.  Applying \(D\) gives
\[
 m\alpha_1+n\alpha_2=0,
\]
contrary to rational independence.  Therefore
\[
 \boxed{
 \text{at least one of }Db_i/b_i=\alpha_i\text{ fails in }K.} \tag{3.2}
\]

This is stronger than saying that Ax--Schanuel has not yet been used: the
canonical curve derivation cannot obey the two differential identities under
the hypothetical defect-one equality.  Adding (3.1) would give a direct
contradiction, not a proof of ESA inside the surviving case.

The relevant form of Ax's theorem is recorded, for example, in
[Aslanyan, Theorems 2.1--2.2](https://arxiv.org/abs/1603.04712).

## 4. Why analytic Ax--Lindemann also stops

Analytic Ax--Lindemann controls a positive-dimensional algebraic or analytic
germ carried by the exponential map.  In a representative local form, if
the exponential induces a local analytic isomorphism between algebraic
germs, the multiplicative germ is a torus germ; see
[Budur--Wang](https://arxiv.org/abs/1702.02186).

Here the rational exponential-polynomial system has a simple zero.  Its
exponential Jacobian is invertible, so the graph intersection is a reduced
isolated point.  There is no nonconstant germ on which the equality
\[
 y_i=e^{\alpha_i x}
\]
holds.  If such a germ were added, Ax--Lindemann would force a rational
linear or toric direction and would contradict the assumed rational
independence.  Simple-zero isolation therefore lies on the opposite side of
the hypothesis needed by functional transcendence.

## 5. A positive nonzero-trace analytic norm theorem

The following is the cleanest norm interface found by the audit.

### Theorem 5.1 -- exp-compatible norm packet

Let \(L/K_0\) be a finite extension inside an algebraic closure of
\(K_0=\overline{\mathbf Q}(\lambda)\), and let \(u\in L^*\).  List the
\(K_0\)-embeddings \(\sigma_j:L\hookrightarrow\overline{K_0}\), with the
usual multiplicities.  Assume that there are
\[
 \xi_j\in\overline{\mathbf Q}^{\,*},
 \qquad
 \gamma_j\in\overline{\mathbf Q}\cap\mathbf R
\]
such that, at the selected complex realization fixing \(\lambda\),
\[
 \sigma_j(u)=\xi_j e^{\gamma_j\lambda}.               \tag{5.1}
\]
Assume also
\[
 N_{L/K_0}(u)=C\in\overline{\mathbf Q}^{\,*},
 \qquad
 \Gamma:=\sum_j\gamma_j\ne0.                          \tag{5.2}
\]
Then ESA holds in direction \(\Gamma\).

### Proof

Multiplying (5.1) over all embeddings gives
\[
 C=\left(\prod_j\xi_j\right)e^{\Gamma\lambda}.
\]
Consequently
\[
 e^{\Gamma\lambda}
   =C\left(\prod_j\xi_j\right)^{-1}
   \in\overline{\mathbf Q}^{\,*}.                     \tag{5.3}
\]
All quantities are real and \(\Gamma\ne0\), so this is ESA. \(\square\)

The constant-norm part can itself have a geometric source.  If the
normalization of the curve is finite over \(\mathbf A^1_\lambda\) and both
\(u\) and \(u^{-1}\) are integral over
\(\overline{\mathbf Q}[\lambda]\), then the norm and its inverse lie in
\(\overline{\mathbf Q}[\lambda]\).  Hence the norm is a unit of that ring,
so it lies in \(\overline{\mathbf Q}^{\,*}\).

This leaves two independent gates:

- the algebraic unit geometry can make the norm constant;
- standard-exp compatibility (5.1) identifies **every** conjugate branch.

Defect one gives neither.  In particular, an abstract conjugate
\(\sigma_j(b_i)\) need not equal \(e^{\sigma(\alpha_i)\lambda}\), because
field automorphisms fixing \(\overline{\mathbf Q}\) do not commute with the
standard exponential.

The nonzero-trace clause is essential.  The reciprocal cover
\[
 U^2-\lambda U+1=0
\]
has constant norm one.  If two branches were identified with
\(e^{\gamma\lambda}\) and \(e^{-\gamma\lambda}\), their product would be
one but their slope sum would be zero, yielding no anchor.

## 6. A positive commensurable cross-ratio theorem

An additive cross-ratio can eliminate a common exponential factor and can
therefore work when a norm is unavailable.

### Theorem 6.1 -- commensurable exp-compatible cross-ratio

Suppose four nonzero branch values have the form
\[
 u_j=\xi_j
 e^{(\gamma_0+p_j\delta/N)\lambda},                  \tag{6.1}
\]
where \(\xi_j\in\overline{\mathbf Q}^{\,*}\),
\(p_j\in\mathbf Z\), \(N\ge1\), and
\(0\ne\delta\in\overline{\mathbf Q}\cap\mathbf R\).  Assume the relevant
differences do not vanish and
\[
 \rho=\operatorname {CR}(u_1,u_2;u_3,u_4)
 \in\overline{\mathbf Q}.                             \tag{6.2}
\]
Put
\[
 R(Z)=\operatorname {CR}
 (\xi_1Z^{p_1},\xi_2Z^{p_2};
  \xi_3Z^{p_3},\xi_4Z^{p_4}).                         \tag{6.3}
\]
If \(R\) is nonconstant, then ESA holds in direction \(\delta/N\).

### Proof

For
\[
 w=e^{\delta\lambda/N},
\]
the common factor \(e^{\gamma_0\lambda}\) cancels from the cross-ratio,
so \(R(w)=\rho\).  Since \(R\in\overline{\mathbf Q}(Z)\) is nonconstant,
clearing its denominator gives a nonzero polynomial over
\(\overline{\mathbf Q}\) satisfied by \(w\).  Thus \(w\) is algebraic and
is the required scalar anchor. \(\square\)

Both qualifications are necessary.  The slope differences must be
commensurable so that the four branches are rational functions of one
exponential variable \(w\), and \(R\) must not be identically constant.

Cross-ratio algebra alone is insufficient.  In the partial model, the four
branches
\[
 t,\quad t+1,\quad t+2,\quad t+3
\]
have constant cross-ratio \(4/3\), while the valuation matrix of the first
three at \(0,-1,-2\) is the identity and hence admits no nonzero constant
multiplicative character.  What turns Theorem 6.1 into standard-exp
arithmetic is exactly (6.1), not the word “cross-ratio.”

## 7. Why o-minimal counting does not create either packet

Pila--Wilkie counts algebraic points of bounded height on the
transcendental part of a definable set.  Habegger's near-set theorem counts
bounded-degree algebraic points sufficiently close to a definable set; see
[Habegger](https://arxiv.org/abs/1608.04547).  The selected point in (1.1)
is a transcendental generic point of its algebraic curve, not an algebraic
point to which those counting statements directly apply.

A Pila--Zannier contradiction also needs a lower bound for the size of a
Galois packet.  Here an algebraic conjugate of the curve branch is not known
to remain on, or close to, the standard exponential graph.  That missing
equivariance is exactly the exp-compatible branch condition (5.1) or (6.1).
Without it the guaranteed near-graph packet has size one, which cannot
contradict a subpolynomial upper bound.  Note 1647 gives the quantitative
version of the same obstruction.

Thus o-minimality can exploit an exp-compatible arithmetic packet after it
is produced; it does not produce the packet from a single simple zero.

## 8. Exact frontier

The proved and unproved arrows are now
\[
 \begin{array}{c}
 \text{rank-two defect one}
 \Longrightarrow K/K_0\text{ finite},\\[2mm]
 \text{constant norm}+\text{exp-compatible branches}
   +\text{nonzero slope trace}
 \Longrightarrow\mathrm{ESA},\\[2mm]
 \text{algebraic nonconstant cross-ratio}
   +\text{commensurable exp-compatible branches}
 \Longrightarrow\mathrm{ESA}.
 \end{array}                                            \tag{8.1}
\]
There is no proved arrow from the first line to either packet in the next
two lines.  Moreover the natural curve derivation cannot provide it, by
(3.2).

This identifies a narrower positive research problem than G6:

> Starting from a simple standard-exponential zero, construct at least two
> algebraic conjugate branches whose selected complex values are provably
> standard exponentials with controlled algebraic slopes, and then prove
> either a nonzero-trace constant norm or a nonconstant commensurable
> cross-ratio.

Unlike a constant rational conormal, such a packet may yield an **external**
anchor direction.  Unlike formal Galois averaging, it explicitly includes
the missing compatibility with the standard exponential.

No standard-exp obstacle model satisfying (1.1) is constructed here: such a
model would already be a counterexample to the rank-two target under study.
The partial models are used only to refute deductions that omit the
standard-exp compatibility hypothesis.

## 9. Reproducibility

Run

```text
python tools/check-note1851-exp-compatible-packets.py
```

The checker verifies the nonzero-trace product identity, the zero-trace
reciprocal obstruction, algebraic extraction from a nonconstant
commensurable cross-ratio, the constant-cross-ratio partial-model false
positive, the curve-derivation mismatch, and the implication ledger.  It
does not prove the existence of an exp-compatible branch packet and does not
formalize Ax or Lindemann--Weierstrass.
