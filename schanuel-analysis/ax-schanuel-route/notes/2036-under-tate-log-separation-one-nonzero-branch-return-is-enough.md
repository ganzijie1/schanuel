# Note 2036. Under Tate--log separation, every nonzero branch is generic

## 1. Result

Let

\[
 a=(a_1,\ldots,a_n),\qquad e^{a_i}=\beta_i\in\overline{\mathbf Q}^{*}
                                                               \tag{1.1}
\]

be a least-arity counterexample to the algebraic-logarithm Schanuel
statement.  After the defect-one reduction,

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(a)=n-1,
 \qquad
 \ker\bigl(\overline{\mathbf Q}[X]\to\overline{\mathbf Q}(a)\bigr)
 =(F),                                                        \tag{1.2}
\]

where \(F\) is irreducible.  Assume the full-torus branch
\(\Lambda_\beta=0\), and put \(\tau=2\pi i\).

Note 2010 used rank-\((n-1)\) branch propagation to force a rational
conormal.  Once Tate--log separation is available, much less is needed.

> **One-return theorem.**  Assume \(\mathrm {TLS}_{n-1}\).  If there is one
> nonzero \(k\in\mathbf Z^n\) such that
> \[
> F(a+\tau k)=0,                                             \tag{1.3}
> \]
> then the least-arity hypothesis is contradicted.

Thus, conditional on TLS in lower arity, the missing geometric input in the
full-torus branch can be reduced from a rank-\((n-1)\) lattice of returns to
one nontrivial deck return.

In fact Section 5 proves a stronger statement: the returned branch need not
satisfy the same polynomial.  Under TLS, every nonzero branch
\(a+2\pi i k\) is algebraically independent.  Hence any mechanism that
propagates *algebraic dependence itself* to one other branch is sufficient.

## 2. TLS makes the Tate period transcendental over the full point field

Least arity implies that every \((n-1)\)-coordinate subtuple is
algebraically independent.  In particular,

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(a_1,\ldots,a_{n-1})=n-1.           \tag{2.1}
\]

The tuple \(a_1,\ldots,a_{n-1},\tau\) is linearly independent over
\(\mathbf Q\).  Indeed, a relation

\[
 q_1a_1+\cdots+q_{n-1}a_{n-1}+q_0\tau=0                 \tag{2.2}
\]

would exponentiate, after clearing denominators, to a torsion character of
\(\beta\).  Since \(\Lambda_\beta=0\), all \(q_i\) with \(i>0\) vanish, and
then \(q_0=0\).

Applying \(\mathrm {TLS}_{n-1}\) to the first \(n-1\) logarithms gives

\[
 \tau\text{ is transcendental over }
 \overline{\mathbf Q}(a_1,\ldots,a_{n-1}).               \tag{2.3}
\]

Since the full tuple has transcendence degree \(n-1\), the remaining
coordinate \(a_n\) is algebraic over the field in (2.3).  Algebraic
extension does not destroy transcendence, so

\[
 \boxed{\tau\text{ is transcendental over }
 \overline{\mathbf Q}(a_1,\ldots,a_n).}                  \tag{2.4}
\]

This is the extra leverage absent from the unconditional branch-return
audit.

## 3. One return becomes a complete affine line

Fix a nonzero \(k\in\mathbf Z^n\), and form

\[
 G_k(T)=F(a+Tk)\in\overline{\mathbf Q}(a)[T].            \tag{3.1}
\]

The assumed return (1.3) is \(G_k(\tau)=0\).  By (2.4), \(\tau\) is
transcendental over the coefficient field of \(G_k\).  Therefore

\[
 G_k(T)\equiv0.                                          \tag{3.2}
\]

In particular,

\[
 D_kF(a)=0,
 \qquad D_k=\sum_{j=1}^n k_j{\partial\over\partial X_j}. \tag{3.3}
\]

The polynomial \(D_kF\) has algebraic coefficients.  By the kernel identity
in (1.2), (3.3) implies \(D_kF\in(F)\).  If \(D_kF\ne0\), its degree is
strictly smaller than \(\deg F\), impossible for a nonzero multiple of
\(F\).  Hence

\[
 D_kF=0.                                                  \tag{3.4}
\]

Equivalently, \(F(X+Tk)=F(X)\) identically.  The single selected return has
become a global rational translation stabilizer because TLS made the branch
period transcendental over the point field.

## 4. Translation invariance contradicts least arity

Choose \(P\in\operatorname {GL}_n(\mathbf Q)\) whose last column is \(k\),
and set

\[
 b=P^{-1}a,
 \qquad \widetilde F(Z)=F(PZ).                            \tag{4.1}
\]

Equation (3.4) becomes

\[
 {\partial\widetilde F\over\partial Z_n}=0.              \tag{4.2}
\]

Thus \(\widetilde F\) is a nonzero polynomial in
\(Z_1,\ldots,Z_{n-1}\) alone, and

\[
 \widetilde F(b_1,\ldots,b_{n-1})=0.                     \tag{4.3}
\]

The coordinates of \(b\) remain linearly independent over \(\mathbf Q\).
Each \(b_j\) is a rational linear combination of the \(a_i\), so
\(e^{b_j}\) is algebraic after clearing a denominator and taking an
algebraic root.  Hence \((b_1,\ldots,b_{n-1})\) is a smaller-arity
algebraically dependent tuple of linearly independent logarithms of
algebraic numbers, contradicting the choice of \(n\).

This proves the one-return theorem.

## 5. Stronger theorem: all nonzero branches are algebraically independent

Fix \(0\ne k\in\mathbf Z^n\), and suppose merely that there is a nonzero
polynomial \(P\in\overline{\mathbf Q}[X]\) with

\[
 P(a+\tau k)=0.                                           \tag{5.1}
\]

As before, (2.4) makes \(P(a+Tk)\) the zero polynomial in
\(\overline{\mathbf Q}(a)[T]\).  In particular \(P(a)=0\), so \(F\mid P\).
Factor

\[
 P=F^rS,\qquad r\ge1,\qquad F\nmid S.                    \tag{5.2}
\]

Since \(\overline{\mathbf Q}(a)[T]\) is a domain,

\[
 F(a+Tk)^rS(a+Tk)\equiv0                                 \tag{5.3}
\]

implies that one factor is identically zero.  The second alternative is
impossible: \(S(a+Tk)\equiv0\) would give \(S(a)=0\), hence \(F\mid S\),
contrary to (5.2).  Therefore \(F(a+Tk)\equiv0\), and Sections 3--4 again
give the smaller-arity contradiction.

We have proved

\[
 \boxed{\mathrm {TLS}_{n-1}+\text{least full-torus counterexample}}
 \Longrightarrow
 \boxed{\operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(a+2\pi i k)=n\quad(0\ne k\in\mathbf Z^n).} \tag{5.4}
\]

Thus a hypothetical minimal counterexample is forced into an extreme
branch asymmetry: its selected branch \(k=0\) is dependent, while every
other logarithm branch of the same algebraic point is independent.

## 6. The reduced conditional route

Define **OBR\(_n\)** only on least-arity full-torus counterexample data:

> there is a nonzero \(k\in\mathbf Z^n\) for which
> \(F(a+2\pi i k)=0\).

Then the exact contradiction chain is

\[
 \boxed{\mathrm {TLS}_{n-1}}
 +\boxed{\mathrm {OBR}_n}
 \Longrightarrow
 \boxed{\tau\notin\overline{\mathbf Q}(a)^{\rm alg}}
 +\boxed{F(a+\tau k)=0}
 \Longrightarrow
 \boxed{D_kF=0}
 \Longrightarrow
 \boxed{\text{smaller-arity counterexample}}
 \Longrightarrow\bot.                                  \tag{6.1}
\]

Together with Note 2028, TLS also eliminates the toric-rank \(n-1\) branch.
Consequently

\[
 \boxed{\mathrm {TLS}\text{ in all arities}}
 +\boxed{\mathrm {OBR}\text{ for least full-torus counterexamples}}
 \Longrightarrow
 \boxed{\mathrm {ALS}}.                                 \tag{6.2}
\]

There is a weaker sufficient input than OBR.  Define **OBD\(_n\)** by asking
only that some nonzero branch be algebraically dependent over
\(\overline{\mathbf Q}\), with no prescribed polynomial.  Equation (5.4)
gives

\[
 \boxed{\mathrm {TLS}\text{ in all arities}}
 +\boxed{\mathrm {OBD}\text{ for least full-torus counterexamples}}
 \Longrightarrow
 \boxed{\mathrm {ALS}}.                                 \tag{6.3}
\]

This is a genuine weakening of the *geometric* input DBP/RBP: only one
nonzero deck return is requested.  It is not an unconditional proof.  Notes
2026, 2027, 2030, and 2032 explain why fixed orbit equations, difference
gauges, expected Kummer incidence, and direct point counting do not yet
produce that return.  The new target is nevertheless sharper: after TLS,
one integral point of the branch-sensitive return hypersurface suffices.

## 7. What would establish OBR or OBD

The branch-return polynomial is

\[
 \mathcal R_k=F(a+\tau k),\qquad k\in\mathbf Z^n.        \tag{7.1}
\]

A successful continuation may supply a nonzero zero of (6.1) through any
of the following genuinely arithmetic mechanisms:

1. a height or reciprocity theorem forcing a second integral zero;
2. a period-torsor symmetry that acts on the selected comparison point and
   not merely on the abstract torsor;
3. a transverse small-value packet whose limiting zero is certified to be
   a nonzero deck point;
4. an arithmetic monodromy family with one nontrivial deck displacement.

Ordinary polynomial geometry cannot force OBR: a polynomial in the integer
variables may have only the tautological zero \(k=0\).  The required input
must use that \(a\) logarithmically lifts the algebraic point \(\beta\).
