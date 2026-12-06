# Note 2112. Relative iterated integrals share only a split or monodromy-losing divisor

## 1. The closest explicit TAGPRE candidate

Let \(B(u)=a+k\log u\) be a one-parameter Kummer period with
\(e^a=\beta\in\overline{\mathbf Q}^{*n}\), and put

\[
 s(u)=F(B(u)),qquad s(1)=F(a)=0.                    \tag{1.1}
\]

Polynomial expressions in \(B\) are period coordinates of finite sums of
symmetric powers of the Kummer variation, so \(s\) is a legitimate linear
coordinate after enlarging the tensor construction.

Let \(h(u,t)\) be a period coordinate of a global pointed-curve/path-torsor
variation with nonabelian point-pushing monodromy.  A relative iterated
extension can produce a coordinate of the form

\[
 C(u,t)=\int_{1}^{u}h(v,t)\,d s(v).                  \tag{1.2}
\]

The algebraic section \(u=1\) gives the canonical normalization

\[
 s(1)=0,qquad C(1,t)=0                               \tag{1.3}
\]

for every \(t\).  Thus the two ambient equations \(s=C=0\) appear to share
one analytic divisor while \(h\) retains nonabelian monodromy in the
\(t\)-direction.

## 2. Least degree makes the normalized zero a simple Kummer slice

Differentiate (1.1):

\[
 {ds\over d\log u}(1)=D_kF(a).                       \tag{2.1}
\]

If this value were zero and \(D_kF\ne0\), it would be a relation of
smaller degree at \(a\).  If \(D_kF=0\), rational coordinate change gives
arity descent.  Hence for every nonzero rational direction surviving least
arity and least degree,

\[
 \boxed{D_kF(a)\ne0.}                                \tag{2.2}

The implicit-function theorem therefore says that, near the selected
point, the zero locus \(s=0\) is exactly the slice

\[
 u=1.                                                 \tag{2.3}

Restriction to this slice removes the Kummer monodromy direction used to
create \(s\).  The two-equation/one-divisor incidence is consequently
contained in a proper weak Mumford--Tate locus.  Bakker--Tsimerman
Proposition 5.5 predicts precisely this outcome; it gives no contradiction.

The surviving point-pushing monodromy of \(h(t)\) does not repair the lost
Kummer direction in the direct product, by the additivity already isolated
in Notes 2098 and 2107.

## 3. Product normalization collapses the algebraic codimension

If \(h\) is independent of \(u\), (1.2) becomes

\[
 C(u,t)=h(t)(s(u)-s(1))=h(t)s(u).                    \tag{3.1}

Then the period-torsor image itself satisfies the algebraic tensor relation

\[
 C-hs=0.                                             \tag{3.2}

Inside \(\operatorname {img}\mu\), the locus \(s=C=0\) is simply
\(s=0\); its algebraic codimension is one, not two.  Thus

\[
 \operatorname {codim}_{\Delta}U
 =\operatorname {codim}_{\operatorname {img}\mu}W=1. \tag{3.3}

This is the torsor version of an algebraic-unit or tensor-product
cancellation.

Allowing genuine \(u\)-dependence in \(h\) can remove the algebraic product
identity, but the canonical common divisor remains the normalized slice
\(u=1\) and hence remains monodromy-losing.

## 4. Why a Hodge-generic common divisor is the hard input

With at least two Kummer parameters, the analytic zero locus

\[
 F(a+KT)=0                                           \tag{4.1}

can be a nonlinear divisor whose Zariski closure in the algebraic parameter
torus is large.  Such a divisor could be Hodge generic.  However, to
normalize (1.2) to zero along the entire divisor one needs either

1. a lower integration section varying along that analytic divisor; or
2. analytic divisibility \(C=sH\) without an algebraic tensor relation.

The first is not an algebraic section unless the relation has already been
propagated.  The second is exactly the codimension-two/codimension-one
period-torsor defect that TAGPRE asks to construct.  Neither follows from a
single numerical zero.

Thus relative iterated integrals identify the right shape of a possible
off-diagonal coupling, but canonical algebraic normalization places it on
a weak-special slice.  Moving the shared zero to a Hodge-generic divisor is
the remaining entrance problem.

## 5. Consequence

An explicit TAGPRE construction must satisfy all three conditions
simultaneously:

* the auxiliary iterated period is not an algebraic tensor multiple of
  \(F(B)\);
* its zero divisor agrees analytically with \(F(B)=0\);
* that divisor retains the full quotient monodromy.

The first two conditions alone are attainable in a normalized relative
integral, and the last two alone are conceivable on a nonlinear Kummer
zero locus.  Their simultaneous realization is not supplied by standard
relative integration.

## 6. Verification

Run

```text
python tools/check-note2112-relative-integral-ledger.py
```

