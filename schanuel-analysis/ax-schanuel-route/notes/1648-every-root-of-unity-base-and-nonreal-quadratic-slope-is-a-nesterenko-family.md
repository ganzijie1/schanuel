# Note 1648. Every root-of-unity base and nonreal quadratic slope is a Nesterenko family

## 1. Exact statement

Let

\[
 b\in\mu_\infty,
 \qquad e^\lambda=b,
 \qquad \lambda\ne0,
\]

and let \(\alpha\) be any nonreal algebraic number of degree two over
\(\mathbf Q\).  The power is branch-sensitive and is defined using the same
chosen logarithm,

\[
 \theta=b^\alpha:=e^{\alpha\lambda}.
\]

Then

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,\theta)=2.                 \tag{1.1}
\]

Equivalently, \(\lambda\) and \(b^\alpha\) are algebraically independent.
This includes \(b=1\), provided that a nonzero logarithm branch is chosen.

This is a larger family than the single normalization in Note 1646.  No
matching condition between the root of unity, the branch, and the nonreal
quadratic number is required.

## 2. All logarithm branches of a root of unity

Write \(b=e^{2\pi i u}\) with \(u\in\mathbf Q/\mathbf Z\).  Every logarithm
of \(b\) is therefore

\[
 \lambda=2\pi i r,
 \qquad r\in\mathbf Q,                                  \tag{2.1}
\]

and the hypothesis \(\lambda\ne0\) is exactly \(r\ne0\).  Conversely,
every rational \(r\) gives a root of unity \(e^{2\pi i r}\).  Thus (2.1)
precisely parametrizes all pairs consisting of a root of unity and one of its
nonzero logarithm branches; it is not a restriction to principal branches.

## 3. Normal form of every nonreal quadratic number

Let the minimal polynomial of \(\alpha\) be

\[
 X^2-TX+N,
 \qquad T,N\in\mathbf Q.
\]

Its discriminant \(\delta=T^2-4N\) is a negative rational number.  Every
positive rational number has a unique squarefree part modulo rational
squares.  Hence, for a positive squarefree integer \(D\),

\[
 \delta=-Dq^2
 \quad(q\in\mathbf Q^*).
\]

After choosing the sign of \(q\),

\[
 \alpha=\frac{T+\sqrt\delta}{2}
       =a+c\,i\sqrt D,
 \qquad a,c\in\mathbf Q,\qquad c\ne0.                 \tag{3.1}
\]

Thus (3.1) is the normal form of **every** nonreal quadratic algebraic
number, not merely of a purely imaginary one.

## 4. Reduction to Nesterenko, with signs retained

Substitute (2.1) and (3.1):

\[
 \alpha\lambda
  =(a+c i\sqrt D)(2\pi i r)
  =2\pi i ra-2\pi rc\sqrt D.                            \tag{4.1}
\]

Put

\[
 \zeta=e^{2\pi i ra}\in\mu_\infty,
 \qquad s=-2rc\in\mathbf Q^*.
\]

Then, with \(X=e^{\pi\sqrt D}\),

\[
 \theta=\zeta e^{s\pi\sqrt D}.                         \tag{4.2}
\]

The sign of \(s\) causes no exception.  Write \(s=m/n\), where
\(m\in\mathbf Z\setminus\{0\}\), \(n\ge1\), and \((m,n)=1\), and put
\(Y=e^{s\pi\sqrt D}\).  Then

\[
 Y^n=X^m.                                                \tag{4.3}
\]

For \(m<0\), (4.3) means equivalently \(Y^nX^{-m}=1\).
Consequently \(Y\) is algebraic over \(\overline{\mathbf Q}(X)\), and
\(X\) is algebraic over \(\overline{\mathbf Q}(Y)\).  Multiplication by
the nonzero algebraic number \(\zeta\) does not alter either assertion, so
\(X\) and \(\theta\) are mutually algebraic over the respective generated
fields.

Nesterenko's Corollary 6 says that, for every natural number \(D\),

\[
 \pi,\qquad X=e^{\pi\sqrt D}                             \tag{4.4}
\]

are algebraically independent over \(\mathbf Q\).  Algebraic independence
is unchanged by the algebraic base extension
\(\mathbf Q\subset\overline{\mathbf Q}\): equivalently, transcendence
degree is unchanged under an algebraic extension of the coefficient field.
Moreover,

\[
 \lambda=2ri\,\pi
\]

differs from \(\pi\) by a nonzero algebraic factor.  Let \(F\) and \(G\)
denote respectively the two fields

\[
 \overline{\mathbf Q}(\lambda,\theta),
 \qquad
 \overline{\mathbf Q}(\pi,X)                            \tag{4.5}
\]

Their compositum \(FG\) is algebraic over both \(F\) and \(G\):
indeed \(\lambda\in G\), \(\theta\) is algebraic over \(G\),
\(\pi\in F\), and \(X\) is algebraic over \(F\).  Therefore \(F\) and
\(G\) have the same transcendence degree.  The latter has transcendence
degree two by (4.4), proving (1.1).

Two provenance points matter here.

1. Corollary 6 itself states (4.4); it does not separately state every
   rational-power variant.
2. The passage from \(X\) to \(\zeta X^s\), including negative \(s\), is
   the elementary mutual-algebraicity argument (4.3), not an unquoted
   strengthening of Nesterenko's theorem.

The original source is Yu. V. Nesterenko,
[*Modular functions and transcendence questions*](https://www.mathnet.ru/links/14cb2e3131de83d7fbb9a1cd521d43f3/sm158_eng.pdf),
*Sbornik: Mathematics* **187** (1996), 1319--1348, Corollary 6 (English
translation p. 1322).  The journal record and DOI are
[Math-Net.Ru, paper sm158](https://www.mathnet.ru/php/archive.phtml?jrnid=sm&option_lang=eng&paperid=158&wshow=paper)
and [10.1070/SM1996v187n09ABEH000158](https://doi.org/10.1070/SM1996v187n09ABEH000158).

## 5. Why real quadratic slopes are not contained

For comparison, a real quadratic number has the form

\[
 \alpha=a+c\sqrt D,
 \qquad a,c\in\mathbf Q,\qquad c\ne0,\qquad D>0.
\]

The same root-of-unity branch gives

\[
 e^{\alpha\lambda}
   =e^{2\pi i ra}\,e^{2\pi i rc\sqrt D}.                \tag{5.1}
\]

The second factor in (5.1) lies on the unit circle.  It is not the nonzero
rational power of the positive real number \(e^{\pi\sqrt D}\) occurring in
Corollary 6.  In modular language, after inversion if necessary, the
nonreal-quadratic case produces a decaying CM nome through a point in the
upper half-plane, whereas the real quadratic expression is on the real
boundary, where that specialization does not apply.

Thus the real quadratic case is **not disproved** and is not claimed to be
dependent; it is simply outside this reduction.  Proving
\(\pi\) algebraically independent from \(e^{2\pi i q\sqrt D}\) for general
nonzero rational \(q\) remains part of the open logarithm--algebraic-power
problem.  Replacing \(D\) by a negative integer in Corollary 6 is invalid:
the published quantifier is a natural number \(D\), and its square root in
(4.4) is positive real.

## 6. Exact boundary added to the main route

The complete proved torsion-base boundary is now

\[
\boxed{
 b\in\mu_\infty,\quad
 0\ne\lambda\in\log b,\quad
 [\mathbf Q(\alpha):\mathbf Q]=2,\quad
 \alpha\notin\mathbf R
 \Longrightarrow
 \lambda\ \text{and}\ b^\alpha\ \text{are algebraically independent}.}
\]

This does not prove the general anchored Schanuel target.  It does show that
for quadratic slopes the modular positive locus is the whole imaginary
quadratic locus over every torsion base and every nonzero branch, rather than
only the normalization \((-1,i\pi,-i\sqrt D)\).  The remaining quadratic
frontier contains all nontorsion algebraic bases and, even at torsion bases,
all real quadratic slopes.
