# Note 1624. Constant-norm high contact is an \(S\)-unit transversality condition

## 1. Setup and the generic-point rigidity

Keep the notation of Note 1620:

\[
 R=K[X,Y,Y^{-1}],\qquad
 P\in R\text{ irreducible},\qquad
 P(\lambda,\theta)=0,
                                                               \tag{1.1}
\]

where \((\lambda,\theta)\) is the generic point of the curve \(P=0\), and

\[
 {\cal D}=\partial_X+\alpha Y\partial_Y.                      \tag{1.2}
\]

The isolated-zero conclusion of Note 1616 is exactly

\[
                         P\nmid{\cal D}P.                     \tag{1.3}
\]

Indeed, if \(P\mid{\cal D}P\), every iterated radial derivative of \(P\)
vanishes on the curve and the radial germ through the anchor remains in
\(P=0\), contrary to isolation.

Let \(Q\in R\) have radial contact at least \(T\) at the anchor:

\[
 ({\cal D}^kQ)(\lambda,\theta)=0\qquad(0\le k<T).             \tag{1.4}
\]

Since the anchor is generic, (1.4) is equivalent to

\[
                         P\mid{\cal D}^kQ\qquad(0\le k<T).    \tag{1.5}
\]

### Theorem 1.1 (high contact is a power of \(P\))

Under (1.3), conditions (1.4)--(1.5) imply

\[
                              P^T\mid Q.                      \tag{1.6}
\]

Writing \(Q=P^TH\), the first possible nonzero derivative is rigid:

\[
 {\cal D}^TQ\equiv T!\,H({\cal D}P)^T\pmod P.                \tag{1.7}
\]

#### Proof

Localize the UFD \(R\) at the height-one prime \((P)\).  It is a discrete
valuation ring with uniformizer \(P\).  If \(v_P(F)=m>0\), Leibniz gives

\[
 {\cal D}F\equiv
 mP^{m-1}({\cal D}P)(F/P^m)\pmod {P^m}.                      \tag{1.8}
\]

Because \({\cal D}P\) is a unit in this local ring and the characteristic
is zero,

\[
                    v_P({\cal D}F)=v_P(F)-1.                 \tag{1.9}
\]

Thus (1.5) for \(k=0,\ldots,T-1\) forces \(v_P(Q)\ge T\), proving
(1.6).  Applying Leibniz \(T\) times to \(P^TH\), exactly the term in
which each copy of \(P\) is differentiated once survives modulo \(P\).
This gives (1.7). \(\square\)

This theorem removes most freedom from the auxiliary construction.
Increasing anchored multiplicity cannot produce an arbitrary residue
class: it produces a power of the fixed transversality function
\({\cal D}P\), times \(H\).

## 2. Constant or monomial norm means a unit

Let \(\overline C\) be the smooth projective normalization of \(P=0\), and
let

\[
 \pi:\overline C\longrightarrow\mathbf P^1_Y                \tag{2.1}
\]

be the finite map induced by \(Y\).  In the clean monic case, where \(P\)
is monic in \(X\), put

\[
 S=\pi^{-1}(\{0,\infty\}),\qquad
 B=\Gamma(\overline C\setminus S,{\cal O}_{\overline C}).    \tag{2.2}
\]

Then \(B\) is the integral closure of \(K[Y,Y^{-1}]\) in \(K(C)\).
For \(A\in B\),

\[
 \operatorname {Norm}_{K(C)/K(Y)}(A)=cY^m,\quad c\in K^\times,
                                                               \tag{2.3}
\]

if and only if \(A\) is a unit of \(B\).  One direction follows because
the norm of a unit is a unit.  Conversely, multiplication by \(A\) has
unit determinant, so its characteristic polynomial expresses \(A^{-1}\)
as an element integral over the base; normality puts \(A^{-1}\) in \(B\).

Over \(\overline K\), the divisor map embeds

\[
 B^\times/\overline K^\times
 \hookrightarrow
 \left\{\sum_{s\in S}n_s[s]:\sum n_s=0\right\},              \tag{2.4}
\]

so

\[
 \operatorname {rank}B^\times/\overline K^\times\le |S|-1.  \tag{2.5}
\]

The constant-norm subgroup is the kernel of the exponent and constant
norm maps inside this finite-rank \(S\)-unit group.  Thus constant norm is
not a large coefficient space; it is a finitely generated divisor
lattice supported at infinity.

If \(P\) is not monic, one must enlarge \(S\) by the points at which \(X\)
has a pole over finite \(Y\), equivalently the bad fibers introduced by
the leading \(X\)-coefficient.  This only enlarges the explicitly visible
\(S\)-unit lattice.  It does not turn constant norm into a generic
condition.

## 3. The obstruction theorem

Combine (1.7) with the unit criterion.

### Theorem 3.1

Assume the monic normal model (2.2).  Let \(T\ge1\), let \(Q\) satisfy
(1.4), and suppose its first nonzero radial residue

\[
 A_T=({\cal D}^TQ)\bmod P                                   \tag{3.1}
\]

has constant or monomial norm.  Then

\[
                     {\cal D}P\in B^\times.                  \tag{3.2}
\]

In particular, if \({\cal D}P\) has even one zero on
\(\overline C\setminus S\), no such auxiliary polynomial exists at any
positive contact order.

#### Proof

By Theorem 1.1,

\[
 A_T=T!\,\overline H\,(\overline{{\cal D}P})^T.              \tag{3.3}
\]

Constant or monomial norm makes \(A_T\) a unit of \(B\).  A product in a
commutative ring is a unit only if every factor is a unit.  Hence
\(\overline{{\cal D}P}\) is a unit. \(\square\)

Conversely, if \({\cal D}P\) is a unit already in the affine coordinate
ring \(R/(P)\), choose a Laurent polynomial \(H_T\) representing
\(({\cal D}P)^{-T}\) modulo \(P\).  Then

\[
 Q_T=P^TH_T,\qquad
 {\cal D}^TQ_T\equiv T!\pmod P,                              \tag{3.4}
\]

so its norm is the constant \((T!)^{\deg\pi}\).  Thus, in the normal
affine model, the unit condition is also sufficient.  Passing from the
normalization back to a nonnormal polynomial model may require clearing a
conductor; that payment must be recorded separately.

The classification is therefore exact:

\[
 \boxed{\text{arbitrarily high contact with monomial norm}
 \iff {\cal D}P\text{ is an affine }S\text{-unit}}.           \tag{3.5}
\]

## 4. A broad no-go class: Laurent graph curves

Suppose

\[
                         P(X,Y)=X-f(Y),\qquad f\in K[Y,Y^{-1}].
                                                               \tag{4.1}
\]

The curve has coordinate ring \(K[Y,Y^{-1}]\), and

\[
                {\cal D}P=1-\alpha Yf'(Y).                   \tag{4.2}
\]

The only units of this ring are \(cY^m\).  But \(Yf'(Y)\) has zero constant
coefficient.  Hence (4.2) has constant coefficient one.  If it were a
monomial, its exponent would have to be zero, its value would have to be
one, and \(f'\) would vanish.  Therefore:

### Corollary 4.1

For every nonconstant Laurent polynomial \(f\), no positive-order
high-contact auxiliary polynomial on \(X=f(Y)\) can have constant or
monomial first-residue norm.

This includes \(P=X-Y^n\), where

\[
 {\cal D}P\equiv1-\alpha nY^n\pmod P                         \tag{4.3}
\]

has \(n\) affine zeros over \(\overline K\).

## 5. Positive cases and why they do not solve \(RAI_2\)

The vertical line

\[
                              P=X-c                          \tag{5.1}
\]

has \({\cal D}P=1\).  Taking \(Q_T=(X-c)^T\) gives

\[
 {\cal D}^TQ_T\equiv T!\pmod P                              \tag{5.2}
\]

and a constant norm for every \(T\).  This is a genuine positive case,
but \(P(\lambda,\theta)=0\) would say \(\lambda=c\in\overline{\mathbf Q}\),
which Lindemann--Weierstrass already excludes in the \(RAI_2\) setup.

Horizontal lines \(Y=c\) similarly have constant transversality, but make
\(\theta\) algebraic and are excluded by Gelfond--Schneider.  Thus the
obvious positive cases are precisely the already eliminated coordinate
branches.

There can in principle be nontrivial covers with
\({\cal D}P\) an \(S\)-unit.  They form a sharply constrained divisor
problem: the divisor of \({\cal D}P\) must be supported entirely over
\(Y=0,\infty\) (and over explicitly added bad fibers in a nonmonic
model).  Any proposed exceptional \(P\) can now be tested by normalization,
computing the divisor of \({\cal D}P\), and checking its class in the
rank-\(\le|S|-1\) lattice (2.4).

## 6. Consequence for Note 1620

The constant-resultant exit in Note 1620 is generically unavailable.
At a generic relation curve, \({\cal D}P\) has an affine zero, and Theorem
3.1 blocks the exit at every contact order simultaneously.  Taking larger
\(T\) only raises the same nonunit divisor to the \(T\)-th power.

The viable refinements are now precise:

1. classify the exceptional relation curves for which
   \({\cal D}P\) is an \(S\)-unit;
2. allow a nonconstant resultant and pay a quantitative transcendence
   measure as in (TM) of Note 1620; or
3. introduce genuinely new arithmetic specializations rather than
   increasing the same anchored contact multiplicity.

The checker tools/check-constant-norm-high-contact-s-units.py verifies the
power-of-\(P\) derivative formula, the unit-support ledger, the Laurent
graph no-go theorem, and the vertical-line positive case.
