# Note 2016. Roy--Waldschmidt closes only the rational homogeneous quadratic base case

## 1. The positive base case

Let

\[
 a_i=\log\alpha_i,\qquad
 \alpha_i\in\overline{\mathbf Q}^{*},                 \tag{1.1}
\]

where \(a_1,\ldots,a_n\) are linearly independent over \(\mathbf Q\), and
assume

\[
 \operatorname {trdeg}_{\mathbf Q}\mathbf Q(a_1,\ldots,a_n)\le1.
                                                               \tag{1.2}
\]

Every \(a_i\) is nonzero.  It is also transcendental: if a nonzero
\(a_i\) were algebraic, Lindemann--Weierstrass would make
\(e^{a_i}=\alpha_i\) transcendental.  Hence (1.2) is exactly

\[
 \operatorname {trdeg}_{\mathbf Q}\mathbf Q(a_1,\ldots,a_n)=1. \tag{1.3}
\]

Roy--Waldschmidt prove that in this situation, for every nonzero
homogeneous quadratic form

\[
 Q\in\mathbf Q[X_1,\ldots,X_n],
\]

one has

\[
                         Q(a_1,\ldots,a_n)\ne0.        \tag{1.4}
\]

This is a genuine unconditional nonlinear fragment of the pure-log
problem.

The primary source is Roy--Waldschmidt,
[*Approximation diophantienne et independance algebrique de logarithmes*](https://www.numdam.org/item/ASENS_1997_4_30_6_753_0/),
whose abstract states (1.4).  The preceding announcement,
[*Quadratic Relations between Logarithms of Algebraic Numbers*](https://projecteuclid.org/journals/proceedings-of-the-japan-academy-series-a-mathematical-sciences/volume-71/issue-7/Quadratic-relations-between-logarithms-of-algebraic-numbers/10.3792/pjaa.71.151.full),
gives the geometric formulation used below.

## 2. Exact geometric deduction

Let \(V=Z(Q)\subset\mathbf C^n\).  The Roy--Waldschmidt geometric theorem
says that a logarithm point of transcendence degree one lying on a
rational homogeneous quadric is contained in a vector subspace

\[
 W\subseteq V                                             \tag{2.1}
\]

defined over \(\mathbf Q\).  A proper Q-defined vector subspace is cut out
by a nonzero rational linear form.  Since the coordinates of a are
Q-linearly independent, no such proper W contains a.  Therefore W must be
all of \(\mathbf C^n\).  Then \(V=\mathbf C^n\), forcing Q=0, a
contradiction.  This proves (1.4).

For the defect-one pure-log residue of Note 2008, the condition that the
transcendence degree be at most one forces precisely

\[
 n=2,qquad \operatorname {trdeg}\mathbf Q(a_1,a_2)=1,
\]

But a binary homogeneous quadratic factors over
\(\overline{\mathbf Q}\) into linear forms.  Its vanishing would already
give an algebraic-coefficient linear relation and is therefore excluded by
Baker.  Thus there is no irreducible binary homogeneous-quadratic residue;
Roy--Waldschmidt is consistent with, but stronger than needed for, this
particular n=2 branch.

The genuinely new quadratic content occurs for n at least three, where a
homogeneous quadric need not split into hyperplanes.  The theorem applies
there if the whole logarithm field has transcendence degree one.  This is
much stronger than defect one: for n>2 the defect-one residue has
transcendence degree n-1>1, outside the theorem's hypotheses.

## 3. Why algebraic quadratic coefficients do not descend quadratically

Suppose instead that

\[
 Q\in K[X_1,ldots,X_n],\qquad [K:\mathbf Q]=d,qquad Q(a)=0, \tag{3.1}
\]

with Q homogeneous quadratic.  Expanding its coefficients in a Q-basis
of K does not produce rational relations: an equality

\[
 \sum_j c_j M_j(a)=0,qquad c_j\in K,                  \tag{3.2}
\]

does not imply that the rational coordinate parts vanish separately,
because the complex numbers \(M_j(a)\) are not scalars in Q.

There is a valid coefficient descent, but it loses the degree.  The field
norm polynomial

\[
 N_{K/\mathbf Q}(Q)=\prod_{\sigma:K\hookrightarrow\overline{\mathbf Q}}
                         \sigma(Q)\in\mathbf Q[X_1,ldots,X_n] \tag{3.3}
\]

is nonzero, homogeneous of degree 2d, and vanishes at a because the
identity factor Q vanishes there.  Roy--Waldschmidt controls degree two,
not degree 2d.

The loss is real.  Let \(\gamma=2^{1/4}\) and consider

\[
 Q=X_2^2-\sqrt2X_1^2,qquad x=(1,\gamma).              \tag{3.4}
\]

Then Q(x)=0, while no nonzero rational homogeneous quadratic vanishes at
x, because \(1,\gamma,\gamma^2\) are Q-linearly independent.  The norm is

\[
 (X_2^2-\sqrt2X_1^2)(X_2^2+\sqrt2X_1^2)
 =X_2^4-2X_1^4.                                      \tag{3.5}
\]

This is only an algebraic descent model, not a logarithm counterexample:
the particular proportionality in (3.4) would be forbidden for
Q-independent algebraic logarithms by Baker.  It nevertheless proves that
trace/norm algebra alone cannot preserve quadratic degree.  Extending
Roy--Waldschmidt from Q to \(\overline{\mathbf Q}\)-coefficient quadratic
forms requires a new theorem.

## 4. Why affine homogenization leaves the logarithm category

Let

\[
 P(X)=Q_2(X)+L(X)+c,qquad P(a)=0,                     \tag{4.1}
\]

be an affine quadratic relation.  Its ordinary homogenization is

\[
 \widetilde P(X_0,X)=Q_2(X)+X_0L(X)+cX_0^2,qquad
 \widetilde P(1,a)=0.                                 \tag{4.2}
\]

Roy--Waldschmidt cannot be applied to \((1,a_1,\ldots,a_n)\), because 1
is not a logarithm of an algebraic number:

\[
 e^1=e\notin\overline{\mathbf Q}.                     \tag{4.3}
\]

Replacing 1 by the logarithm \(2\pi i\) of 1 does not help.  To recover
the terms in (4.2), the coefficients of \((2\pi i)X_i\) and
\((2\pi i)^2\) would involve \((2\pi i)^{-1}\) and
\((2\pi i)^{-2}\), which are transcendental, not rational coefficients.

Completing the square has the same defect.  In one variable,

\[
 AX^2+BX+C=A\left(X+\frac{B}{2A}\right)^2+
                 C-\frac{B^2}{4A}.                    \tag{4.4}
\]

If A and B are algebraic and \(B\ne0\), the translated coordinate is

\[
 a'=a+\frac{B}{2A},qquad
 e^{a'}=\alpha\,e^{B/(2A)}.                            \tag{4.5}
\]

Lindemann--Weierstrass says that the exponential of the nonzero algebraic
shift is transcendental.  Multiplication by the nonzero algebraic alpha
remains transcendental.  Thus a' is no longer a logarithm of an algebraic
number.  The only algebraic translation preserving the class is zero.

## 5. Why products cannot be renamed as logarithms

Another tempting maneuver is to promote a quadratic monomial \(a_i a_j\)
to a new logarithm.  Its exponential is

\[
 e^{a_i a_j}=\alpha_i^{,a_j},                         \tag{5.1}
\]

which is not known to be algebraic and is expected to be transcendental
in the relevant independent cases.  The basic warning example is
\((\pi i)^2=-\pi^2\): treating \(\pi^2\) as a logarithm of an algebraic
number would require algebraicity of \(e^{\pi^2}\), which is not known
(and Schanuel predicts the opposite).  Therefore quadratic monomials do
not furnish auxiliary algebraic logarithms.

This also explains why adding a period coordinate does not repair affine
homogenization: products of permitted logarithm coordinates leave the
linear logarithm category controlled by Baker and Roy--Waldschmidt.

## 6. Exact boundary

\[
\begin{array}{c|c}
\text{relation}&\text{status at trdeg }1\\ \hline
Q\in\mathbf Q[X]_2\text{ homogeneous}&
   Q(a)\ne0\text{ by Roy--Waldschmidt}\\
Q\in\overline{\mathbf Q}[X]_2\text{ homogeneous}&
   \text{norm descent has degree }2[K:\mathbf Q]\\
P\in\mathbf Q[X]_{\le2}\text{ affine}&
   \text{homogenization adds }1\text{, not an algebraic logarithm}\\
P\in\overline{\mathbf Q}[X]_{\le2}\text{ affine}&
   \text{both coefficient and translation obstructions}
\end{array}                                                   \tag{6.1}
\]

Hence the positive theorem is substantial but narrow.  The next honest
quadratic targets are either an \(\overline{\mathbf Q}\)-coefficient
version of Roy--Waldschmidt or an affine version that works directly with
the constant coordinate, without pretending that algebraic translation
or homogenization preserves logarithms of algebraic numbers.

Run

    python tools/check-note2016-roy-waldschmidt-boundary.py
