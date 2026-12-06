# Note 1762. One fixed exact toric cut is the minimal radial compression theorem

## 1. Status

This note sharpens the one-toric-cut radial compression target of Note 1759.
The main statement below is unconditional and elementary.  It says that a
single fixed Laurent polynomial which vanishes exactly at an accumulating set
of radial samples cannot retain any genuine toric part.

What remains open is not the contradiction after such an equation is found.
It is the production of that one fixed exact equation from the changing,
growing-support, small-value Hermite packets.

## 2. The minimal theorem

Let

\[
 a=(a_1,\ldots,a_n)\in\mathbf C^n
\]

have \(\mathbf Q\)-linearly independent entries, and put

\[
 \gamma_a(t)=(ta_1,\ldots,ta_n,e^{ta_1},\ldots,e^{ta_n}).       \tag{2.1}
\]

Define the additive radial ideal

\[
 J_a=\{P\in\overline{\mathbf Q}[X_1,\ldots,X_n]:
             P(ta)=0\text{ identically in }t\}.                 \tag{2.2}
\]

### Theorem 2.1 (fixed exact cut theorem)

Let \(S\subset\mathbf C\) have a finite accumulation point.  Suppose

\[
 F(X,Y)=\sum_{u\in U}P_u(X)Y^u
 \in\overline{\mathbf Q}[X_1,\ldots,X_n,Y_1^{\pm1},\ldots,Y_n^{\pm1}]
                                                                  \tag{2.3}
\]

has finite support \(U\subset\mathbf Z^n\) and satisfies

\[
                         F(\gamma_a(q))=0\qquad(q\in S).          \tag{2.4}
\]

Then every coefficient polynomial belongs to \(J_a\):

\[
                         P_u\in J_a\qquad(u\in U).                \tag{2.5}
\]

Equivalently,

\[
 F\in J_a\,
 \overline{\mathbf Q}[X_1,\ldots,X_n,Y_1^{\pm1},\ldots,Y_n^{\pm1}].
                                                                  \tag{2.6}
\]

In particular, no fixed exact equation on accumulating radial samples can
give a genuine toric cut over the additive radial closure.

### Proof

The entire function

\[
 f(t)=F(ta,e^{ta})
     =\sum_{u\in U}P_u(ta)e^{(u\cdot a)t}                         \tag{2.7}
\]

vanishes on \(S\), hence vanishes identically by the identity theorem.
If \(u\ne v\), then \((u-v)\cdot a\ne0\), because the entries of \(a\)
are rationally independent.  Thus the frequencies \(u\cdot a\) are
pairwise distinct.

Exponential polynomials with distinct frequencies are linearly independent
over \(\mathbf C[t]\).  For completeness, to isolate a nonzero term indexed
by \(u\), apply

\[
 \prod_{v\ne u}\left(D-v\cdot a\right)^{1+\deg P_v(ta)}.         \tag{2.8}
\]

All other terms are killed.  On the \(u\)-term, after removing
\(e^{(u\cdot a)t}\), every factor is of the form \(D+c\), with \(c\ne0\),
and is injective on \(\mathbf C[t]\).  Therefore \(P_u(ta)=0\).
This holds for every \(u\), proving (2.5).  \(\square\)

### Corollary 2.2 (algebraic-direction form)

If \([a]\in\mathbf P^{n-1}(\overline{\mathbf Q})\), let
\(L_a=\mathbf Ca\), viewed as an \(\overline{\mathbf Q}\)-line.  Then

\[
 J_a=I(L_a),
\]

and Theorem 2.1 says exactly that every such \(F\) vanishes on the full
cylinder

\[
                         L_a\times\mathbf G_m^n.                  \tag{2.9}
\]

Hence a fixed equation not in the cylinder ideal is already impossible; no
separate dimension estimate, character equation, weak-CIT argument, or
formal algebraization step is needed after the equation exists.

## 3. Relation to OTCRC

The geometric OTCRC statement in Note 1759 asks for a fixed variety of
dimension at most \(n+1\) containing accumulating radial samples, with a
component different from the full cylinder in the equality case.  Theorem
2.1 exposes its exact algebraic core.

* If the projective direction has transcendence degree \(\rho>0\), Note 1604
  already gives radial closure dimension \(n+1+\rho\), so the dimension bound
  alone is contradictory.
* If \(\rho=0\), the radial closure is
  \(L_a\times\mathbf G_m^n\).  A proper fixed component containing it would
  have an equation outside \(I(L_a)\), contradicting Theorem 2.1.

Thus the minimal new hypothesis needed from a compression construction is:

> produce one fixed, nonzero, exact Laurent equation on an accumulating
> radial sample set whose image modulo \(J_a\) is nonzero.

This hypothesis is still unproved.  Calling small values, order-dependent
equations, or formal equations a fixed exact cut would assume the missing
step.

## 4. The finite-support stabilization theorem

There is one useful unconditional reduction.  Let \(E\) be a fixed
finite-dimensional \(\overline{\mathbf Q}\)-subspace of the ambient Laurent
ring, and let \(q_1,q_2,\ldots\) have a finite accumulation point.  Set

\[
 K_M=\{F\in E:F(\gamma_a(q_j))=0\text{ for }1\le j\le M\}.       \tag{4.1}
\]

Then

\[
                         K_1\supseteq K_2\supseteq\cdots          \tag{4.2}
\]

is a descending chain in a finite-dimensional vector space, so it stabilizes:
\(K_M=K_\infty\) for all sufficiently large \(M\).  Moreover

\[
 K_\infty=\{F\in E:F(\gamma_a(q_j))=0\text{ for every }j\}.      \tag{4.3}
\]

Theorem 2.1 therefore proves

\[
                         K_\infty\subseteq E\cap J_aR,           \tag{4.4}
\]

where \(R\) denotes the ambient Laurent ring.

Consequently, a fixed-support construction would close OTCRC if it proved

\[
                         K_M\not\subseteq J_aR                    \tag{4.5}
\]

for every \(M\).  Stabilization would put a non-additive vector in
\(K_\infty\), contradicting (4.4).

This criterion is proved, but its premise (4.5) is not known for the present
Hermite packets.  Those packets use supports which grow with the order; their
coefficients change; and they normally provide high-order smallness rather
than exact zero on every earlier radial sample.  Finite-dimensional
stabilization cannot be applied across changing spaces.

## 5. Low-dimensional and rank-one audit

### 5.1 The case \(n=1\)

There is no Schanuel counterexample in arity one.  If \(a\ne0\) and
\(\operatorname {trdeg}_{\mathbf Q}\mathbf Q(a,e^a)<1\), then both \(a\)
and \(e^a\) are algebraic.  Lindemann--Weierstrass makes \(e^a\)
transcendental for nonzero algebraic \(a\), a contradiction.  Thus the
one-variable branch is already unconditional; OTCRC is unnecessary there.

### 5.2 The case \(n=2\)

After algebraic projective direction is obtained, write

\[
 a_i=\alpha_i\lambda,qquad
 \alpha_1,\alpha_2\in\overline{\mathbf Q},
 \quad \alpha_1,\alpha_2\text{ rationally independent}.          \tag{5.1}
\]

The remaining target is essentially

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,e^{\alpha_1\lambda},
                                e^{\alpha_2\lambda})\ge2.         \tag{5.2}
\]

This is still open.  Differential Ax--Schanuel computes the radial
functional closure, but does not turn the isolated numerical point at
\(t=1\) into a fixed arithmetic equation along infinitely many values of
\(t\).

Note 1611 proves that the lattice of characters having algebraic values has
rank at most one.  In the minimal two-dimensional branch the toric Zariski
closure of \(b=(e^{\alpha_1\lambda},e^{\alpha_2\lambda})\) is therefore an
irreducible curve.  This does not imply that \(b^q\) remains on that curve:
the radial toric functions \(e^{q\alpha_1\lambda}\) and
\(e^{q\alpha_2\lambda}\) have full torus closure as functions of \(q\).
Thus “toric closure dimension one” is not OTCRC.

### 5.3 Three meanings of “rank one”

They must not be conflated.

1. A one-dimensional toric Zariski closure of the single point \(b\) is
   available in the minimal \(n=2\) branch, but is not stable under radial
   powers and supplies no fixed cut on accumulating samples.
2. A rank-one lattice of algebraic-valued characters is only an upper bound.
   Existence of a nonzero character remains the ACE/G6 gap.
3. Rank one of the radial frequency group would mean rational dependence
   among the \(a_i\); this is excluded by the Schanuel setup unless \(n=1\).

Hence no rank-one interpretation presently proves the open \(n=2\) case.

## 6. Why the cited general theories do not supply the fixed cut

### 6.1 Ax--Schanuel and weak CIT

Ax--Schanuel controls a nonconstant functional germ.  For the radial germ,
Note 1604 calculates its equality case exactly: it is the algebraic additive
line times the full torus.  It therefore supplies no missing toric equation.
At a static point all coordinates are constants in the differential-field
sense, so a “constant character” need not be algebraic over
\(\overline{\mathbf Q}\).

Weak CIT and weak Zilber--Pink organize subgroup directions of already
existing positive-dimensional atypical components.  They do not promote the
isolated point \((a,e^a)\) to a component containing infinitely many radial
powers, and hence do not produce (2.4).

Primary references are Ax's theorem in
[Aslanyan](https://arxiv.org/abs/1603.04712), analytic semiabelian
Ax--Schanuel in [Noguchi](https://arxiv.org/abs/2203.00470), and the weak
Zilber--Pink framework in [Bays--Kirby](https://arxiv.org/abs/1512.04262).

### 6.2 Formal GAGA and Bost algebraization

A compatible formal equation such as \(Y-e^X\) is not thereby the completion
of a polynomial equation.  Proper Grothendieck existence algebraizes
coherent formal data under properness and effectivity hypotheses.  The Bost
appendix to Esnault--Srinivas gives strong algebraization criteria for formal
subschemes, but the relevant closure-dimension/effectivity condition is an
input, not a consequence of formal compatibility.  Here the formal radial
graph is one-dimensional while its arithmetic Zariski closure has dimension
\(n+1+\rho\).  Thus this route does not yield the fixed polynomial (2.3).
See [Esnault--Srinivas, with Appendix A by Bost](https://arxiv.org/abs/1404.7838).

### 6.3 Period results

[Huber--Wüstholz](https://arxiv.org/abs/1805.10104) determine
\(\overline{\mathbf Q}\)-linear relations among 1-periods and prove the
corresponding Kontsevich period statement.  The fixed-cut problem asks for
polynomial algebraic independence of logarithms and exponentials; it is not
a linear-relation problem.

[Bertolin](https://arxiv.org/abs/2509.08700) explains that classical
Schanuel is equivalent to the Grothendieck--André period conjecture for
1-motives without abelian part, and proves special results for certain
CM-elliptic/torsion 1-motives.  Consequently, assuming the full relevant
period conjecture would prove much more than OTCRC, but that is a conditional
restatement of the missing transcendence theorem.  The proved CM-elliptic
torsion cases do not contain the arbitrary toric point
\(e^{\alpha_i\lambda}\).  The same distinction is visible in the general
semiabelian formulation of
[Bertolin--Philippon--Saha--Saha](https://arxiv.org/abs/2010.15170).

## 7. Exact frontier

| Statement | Status | What it gives |
|---|---|---|
| Fixed exact cut theorem, Theorem 2.1 | proved | every fixed accumulating-sample equation is purely additive |
| Fixed finite-dimensional kernel stabilization | proved | reduces OTCRC to (4.5) in one fixed coefficient space |
| Arity \(n=1\) | proved by Lindemann--Weierstrass | no counterexample |
| Arity \(n=2\) | open | toric point-closure dimension one is insufficient |
| Nonzero algebraic character | open in the needed branch | would enable the anchored route, but is not implied by rank \(\le1\) |
| Fixed non-additive exact equation from current Hermite packets | open | this is the minimal OTCRC compression gap |
| Full relevant Grothendieck--André period conjecture | conjectural | would imply Schanuel, hence is not a proved shortcut |

The positive conclusion is therefore precise: once one fixed exact toric cut
is produced, the radial contradiction is finished.  The present work has not
produced that cut, even in the open \(n=2\) branch.
