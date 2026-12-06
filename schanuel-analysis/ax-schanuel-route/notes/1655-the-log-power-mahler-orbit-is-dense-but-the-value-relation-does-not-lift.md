# Note 1655. The log-power Mahler orbit is dense, but a value relation does not lift

## 1. The tempting equations

Fix an integer \(k\geq2\), an algebraic number \(b\) with
(0<|b|<1), a branch

\[
 L(q)=\log q
\]

continued from \(b\), and an algebraic irrational number \(\alpha\).  Put

\[
 Y(q)=q^\alpha=\exp(\alpha L(q)).
\]

On the universal cover of the punctured disc one has

\[
 L(q^k)=kL(q),\qquad Y(q^k)=Y(q)^k.                 \tag{1.1}
\]

At first sight (1.1) looks tailor-made for Mahler's method.  This note
checks the hypotheses rather than the appearance.  The conclusion is
negative for every existing value theorem, but the audit gives two useful
positive statements:

1. \(L\) and \(Y\) are algebraically independent as multivalued functions
   over \(\overline{\mathbf Q(q)}\).
2. The forward orbit of \((L(b),Y(b))\) under
   \((x,y)\mapsto(kx,y^k)\) is Zariski dense, even if the initial pair is
   hypothetically algebraically dependent.

Thus a future Mahler **lifting theorem** for logarithmic/generalized-power
germs would prove the anchored pair at once.  What (1.1) does not do by
itself is supply that lifting theorem.

## 2. Exact hypotheses of the linear lifting theorem

In the modern formulation of Adamczewski--Faverjon, a linear
\(T\)-Mahler system has

\[
 \boldsymbol f(Tq)=A(q)\boldsymbol f(q),\qquad
 A(q)\in\operatorname {GL}_m(\overline{\mathbf Q}(q)),       \tag{2.1}
\]

with

\[
 \boldsymbol f(q)\in\overline{\mathbf Q}\{q\}^{m}.          \tag{2.2}
\]

For \(Tq=q^k\), an algebraic evaluation point \(b\) with \(0<|b|<1\)
is admissible; it must also be regular, meaning that \(A\) and \(A^{-1}\)
have no pole on the full orbit \(b,b^k,b^{k^2},\ldots\).  The lifting
theorem then says that an algebraic relation among the values is the
specialization of a functional relation among the analytic Mahler
functions.

The logarithm satisfies the constant linear system

\[
 \binom{1}{L(q^k)}=
 \begin{pmatrix}1&0\\0&k\end{pmatrix}
 \binom{1}{L(q)}.                                           \tag{2.3}
\]

Its matrix is invertible and even constant, so neither orbit regularity nor
regular singularity is the problem.  The failure is (2.2):

\[
                         L(q)\notin\mathbf C\{q\}.           \tag{2.4}
\]

Adamczewski's survey states this boundary explicitly: ordinary Mahler's
method does not apply to \(\log q\), despite its simple linear Mahler
equation.

The second coordinate has a separate obstruction.  Its equation in (1.1)
is nonlinear.  In fact \(Y\) satisfies no nonzero finite linear Mahler
equation over \(\overline{\mathbf Q}(q)\).  If

\[
 \sum_{r=0}^s a_r(q)Y(q^{k^r})=0,
\]

then

\[
 \sum_{r=0}^s a_r(q)q^{\alpha k^r}=0.                       \tag{2.5}
\]

After enough turns around \(q=0\) to fix all algebraic coefficient
branches, the summands in (2.5) acquire distinct multipliers
\(e^{2\pi iN\alpha k^r}\).  Their distinctness follows from

\[
 N\alpha(k^r-k^t)\notin\mathbf Z\qquad(r\ne t),             \tag{2.6}
\]

and the standard Vandermonde/difference-operator argument forces every
\(a_r\) to vanish.

Hence there is no finite-dimensional linear Mahler system containing
\(Y\) as a coordinate.  Adding all powers \(Y,Y^2,Y^3,\ldots\) linearizes
\(Y\mapsto Y^k\) only in infinite dimension, outside (2.1).

## 3. Nonlinear and generalized-series versions still miss the target

Classical nonlinear results study functions analytic at the attracting
fixed point and satisfying equations such as

\[
 f(q^k)=R(q,f(q))
\]

or implicit polynomial equations.  T\"opfer's hypotheses start with an
analytic function on a neighbourhood of (0), with arithmetic Taylor
coefficients; Greuel's implicit-system value theorem has the same local
arithmetic input.  Neither \(L\) nor \(Y\) supplies it.  Finite ramification
\(q=t^N\) changes the pair to

\[
                 N\log t,\qquad t^{N\alpha},                \tag{3.1}
\]

so the logarithm and the irrational exponent survive.

The recent algebraic theory of skew-invariant curves does allow Puiseux
series and polynomial-type equations, but its independence theorem assumes
a **non-exceptional** polynomial.  The map in our second equation is

\[
                              X\longmapsto X^k,              \tag{3.2}
\]

which is precisely one of its excluded exceptional monomial maps.  It also
compares multiplicatively independent substitutions, whereas both
coordinates here use the same substitution \(q\mapsto q^k\).  Thus that
theorem cannot be re-read as a result about (1.1).

Hahn-series work enlarges the formal solution ring and is useful for
solving linear Mahler equations.  The cited Faverjon--Roques paper is
algorithmic: it determines supports and solutions.  It does not prove a
special-value lifting theorem for logarithmic transmonomials at algebraic
points.  Moreover, for nonreal \(\alpha\), \(q^\alpha\) is not even a
monomial in the usual real ordered Hahn value group without a further
choice of generalized setting.

Changing variables does not help.  With \(q=e^{-t}\), (1.1) becomes the
dilation \(t\mapsto kt\) applied to

\[
                        L=-t,\qquad Y=e^{-\alpha t},         \tag{3.3}
\]

but the evaluation point is \(t=-\log b\), which is transcendental.  This
is the same algebraic-point failure in different coordinates.

## 4. Functional independence is already available

There is no functional-algebraic obstruction left to prove.  More strongly,

\[
 \operatorname {trdeg}_{\overline{\mathbf Q(q)}}
       \overline{\mathbf Q(q)}(L(q),Y(q))=2.                \tag{4.1}
\]

To see this, suppose that a nonzero polynomial relation exists and write it
as

\[
 \sum_{j=0}^d A_j(q,L(q))Y(q)^j=0,                          \tag{4.2}
\]

where the coefficients of the polynomials \(A_j\) are algebraic functions
of \(q\).  Choose \(N>0\) so that \(N\) turns around zero return every
coefficient branch to itself.  Repeating those turns \(m\) times sends

\[
 L\mapsto L+2\pi iNm,\qquad
 Y^j\mapsto e^{2\pi iN\alpha jm}Y^j.                       \tag{4.3}
\]

At any generic base point, (4.2)--(4.3) give an exponential-polynomial
identity in the integer \(m\).  The bases

\[
                        e^{2\pi iN\alpha j}\quad(0\leq j\leq d)
\]

are pairwise distinct because \(\alpha\notin\mathbf Q\).  Successively
applying the shift operators \(E-e^{2\pi iN\alpha j}\), with the necessary
multiplicities for the polynomial factors in \(m\), shows that every
\(A_j\) vanishes.  This contradicts the choice of (4.2) and proves (4.1).

Consequently the desired numerical theorem would follow immediately from
the following sharply formulated missing bridge:

> **Log-power Mahler lifting bridge.**  Every algebraic relation over
> \(\overline{\mathbf Q}\) among \(L(b),Y(b)\), for algebraic
> (0<|b|<1), is the specialization of an algebraic relation over
> \(\overline{\mathbf Q(q)}\) among the multivalued solutions \(L(q),Y(q)\)
> of (1.1).

Combining this bridge with (4.1) gives the algebraic independence of
\(\log b\) and \(b^\alpha\).  The bridge is exactly what present analytic,
linear, nonlinear, Puiseux, and Hahn versions do not provide.

## 5. A single relation does not propagate along the orbit

Let

\[
 \ell=L(b),\qquad y=Y(b),\qquad
 F(x,y)=(kx,y^k).                                           \tag{5.1}
\]

Then

\[
 F^n(\ell,y)=(k^n\ell,y^{k^n})
             =(L(b^{k^n}),Y(b^{k^n})).                     \tag{5.2}
\]

Suppose hypothetically that an irreducible
\(P\in\overline{\mathbf Q}[X,Y]\) satisfies \(P(\ell,y)=0\).  This does
**not** imply

\[
                         P(k^n\ell,y^{k^n})=0.              \tag{5.3}
\]

What propagates is the curve itself.  If \(m=k^n\), an equation for its
image can be obtained by elimination:

\[
 Q_m(X,Z)=\operatorname {Res}_T
       \left(P(X/m,T),T^m-Z\right).                         \tag{5.4}
\]

After clearing denominators,

\[
 Q_m(m\ell,y^m)=0,\qquad
 \deg_ZQ_m\leq\deg_YP,\qquad
 \deg_XQ_m\leq m\deg_XP.                                 \tag{5.5}
\]

Thus one gets one zero on each of a sequence of changing curves.  The
natural elimination bound permits the \(X\)-degree to grow on the
\(m=k^n\) scale (and it is exactly \(m\) already for \(P=Y-X\)).  This is
not a fixed auxiliary polynomial acquiring more and more zeros.

In fact the failure of fixed propagation is stronger than (5.3).

### Orbit-density lemma

For algebraic \(b\), \(0<|b|<1\), and algebraic irrational \(\alpha\), the
orbit

\[
             \{(k^n\ell,y^{k^n}):n\geq0\}                 \tag{5.6}
\]

is Zariski dense in \(\mathbf A^1\times\mathbf G_m\), whether or not
\(\ell\) and \(y\) are algebraically dependent.

Indeed, Lindemann--Weierstrass makes \(\ell\) transcendental, and
Gelfond--Schneider makes \(y=b^\alpha\) transcendental.  For each \(s\),
let \(Z_s\) be the Zariski closure of the tail with \(n\geq s\).  The
descending chain \(Z_0\supseteq Z_1\supseteq\cdots\) stabilizes by
Noetherianity; replace the orbit by such a stable tail and call its closure
\(Z\).  Since \(F\) is finite, hence closed, \(F(Z)=Z\).  If \(Z\) had
dimension one, the induced surjection on its finite set of irreducible
curve components would permute them, so one component would be periodic
under some \(F^r\).

Periodic irreducible curves are elementary to classify.  On the projective
normalization of a curve \(C\) with both coordinate functions nonconstant,
let \(\varphi=F^r|_C\) have degree \(\delta\).  From

\[
 x\circ\varphi=k^r x
\]

one obtains

\[
 \delta\deg(x)=\deg(k^r x)=\deg(x),
\]

and hence \(\delta=1\).  But

\[
 y\circ\varphi=y^{k^r}
\]

then gives

\[
 \deg(y)=k^r\deg(y),
\]

which is impossible.  If one coordinate is constant, the only periodic
curves in \(\mathbf A^1\times\mathbf G_m\) are

\[
 x=0\quad\text{or}\quad y=\zeta,
 \qquad \zeta^{\,k^r-1}=1.                                \tag{5.7}
\]

The orbit (5.6) lies on neither kind because \(\ell\ne0\) and \(y\) is
transcendental.  Thus \(\dim Z=2\), proving density.  Applying the same
argument to \(F^r\) shows that every arithmetic-progression subsequence of
the orbit is also dense.

Therefore no nonzero fixed polynomial can vanish on all sufficiently large
iterates, or on all iterates in an arithmetic progression.  A hypothetical
relation at \(n=0\) is a genuinely single-point relation; (1.1) moves it
through the changing image curves (5.4).

## 6. The Schneider--Lang orbit has the same arithmetic-field obstruction

There is a second, very direct way to package the integer orbit.  Under a
hypothetical bad relation, set

\[
 K_0=\mathbf Q(\alpha,b,\ell,y).
\]

Since \(\ell\) and \(y\) are individually transcendental but are
hypothetically algebraically dependent,

\[
                 \operatorname {trdeg}_{\mathbf Q}K_0=1.    \tag{6.1}
\]

Consider the three entire functions

\[
                   f_1(z)=z,\qquad f_2(z)=e^z,
                   \qquad f_3(z)=e^{\alpha z}.              \tag{6.2}
\]

They have order at most one, and their algebra is stable under
differentiation over the number field \(\mathbf Q(\alpha)\):

\[
             f_1'=1,\qquad f_2'=f_2,\qquad f_3'=\alpha f_3. \tag{6.3}
\]

Because \(1,\alpha\) are linearly independent over \(\mathbf Q\), the
usual exponential-polynomial argument gives

\[
 \operatorname {trdeg}_{\mathbf C(z)}
       \mathbf C(z,e^z,e^{\alpha z})=2,
 \qquad
 \operatorname {trdeg}_{\mathbf C}
       \mathbf C(z,e^z,e^{\alpha z})=3.                    \tag{6.4}
\]

At every point \(z=n\ell\), however,

\[
             (f_1,f_2,f_3)(n\ell)=(n\ell,b^n,y^n)
                                      \in K_0^3.            \tag{6.5}
\]

This does **not** contradict the classical Schneider--Lang theorem.  Its
arithmetic value field \(K\) is required to be a number field.  In a
standard quantitative form, for meromorphic functions of order at most
\(\rho\), the number of common \(K\)-value points is bounded by

\[
                         20\rho[K:\mathbf Q].               \tag{6.6}
\]

The proof uses number-field Siegel's lemma, common denominators, and the
nonzero integral norm to obtain the arithmetic lower bound.  For the field
\(K_0\) in (6.1), \([K_0:\mathbf Q]=\infty\), there is no nonzero
integer norm of the required kind, and (6.6) says nothing.  Enlarging to
\(\overline{\mathbf Q}(\ell,y)\) only makes this mismatch more explicit;
one should instead use the finitely generated subfield \(K_0\), but finite
generation does not make it a number field.

Specializing a transcendence basis of \(K_0\) to algebraic numbers does
not repair the proof: such a specialization does not preserve the analytic
identities \(b=e^\ell\), \(y=e^{\alpha\ell}\), nor the complex small-value
estimate at the actual points \(n\ell\).  The arithmetic norm lower bound
and the analytic upper bound would then concern different objects.

No applicable theorem in the cited Schneider--Lang literature permits one
to replace the number field by an arbitrary finitely generated field of
transcendence degree one.  A statement strong enough to say that three
functionally independent, differential-algebraic finite-order functions
cannot take all their orbit values in such a field would itself settle the
present anchored problem by (6.2)--(6.5).  Thus this is another exact
formulation of the missing arithmetic bridge, not an existing shortcut.

## 7. What Mahler geometry contributes, and what remains

The map \(F\) gives a clean invariant-curve statement:

\[
 \boxed{\text{the only periodic curves are }x=0
        \text{ and root-of-unity horizontal curves}.}      \tag{6.1}
\]

Since the anchored point is on neither, any mechanism that turned a
single value relation into a periodic or fixed curve would already yield a
contradiction.  This is a useful conditional bridge, but current Mahler
theorems turn value relations into functional relations only inside their
analytic arithmetic germ categories.  Our two functions sit exactly
outside those categories.

The obstruction is therefore not a missing classification of invariant
curves.  It is an arithmetic specialization theorem for a mixed logarithmic
and irrational-power solution at the singular attracting point.  Such a
theorem must simultaneously allow:

* logarithmic monodromy;
* irrational-power monodromy (not removable by finite ramification);
* the exceptional nonlinear monomial map \(Y\mapsto Y^k\);
* algebraic evaluation points and coefficient-height control.

Without this new lifting input, Mahler iteration produces the tautological
relations (5.4), not the repeated fixed-polynomial zeros needed by the
method.  In particular it supplies no present \(o(D^2h)\) improvement to
the Roy--Waldschmidt critical ledger.

## 8. Primary sources

* B. Adamczewski and C. Faverjon, *Mahler's method in several variables
  and finite automata*, https://arxiv.org/abs/2012.08283, especially
  Definition 2.1 and Theorem 2.3 (analytic linear systems and lifting).
* B. Adamczewski, *Mahler's Method*, in *Transcendence in Algebra, Geometry
  and Number Theory* (2019),
  https://adamczewski.perso.math.cnrs.fr/Mahler_selecta_new.pdf,
  Remark 2.1 (the explicit exclusion of \(\log z\)).
* T. T\"opfer, *Zero order estimates for functions satisfying generalized
  functional equations of Mahler type*, Acta Arith. **85** (1998), 1--31,
  https://matwbn.icm.edu.pl/ksiazki/aa/aa85/aa8511.pdf.
* B. Greuel, *Algebraic independence of the values of Mahler functions
  satisfying implicit functional equations*, Acta Arith. **93** (2000),
  1--20, https://bibliotekanauki.pl/articles/1207125.pdf.
* A. Medvedev, K. D. Nguyen and T. Scanlon, *Skew-invariant curves and the
  algebraic independence of Mahler functions*,
  https://arxiv.org/abs/2203.05083 (non-exceptional polynomial type and
  the explicit monomial exception).
* C. Faverjon and J. Roques, *Hahn series and Mahler equations: algorithmic
  aspects*, J. London Math. Soc. **109** (2024), e12945,
  https://doi.org/10.1112/jlms.12945.
* S. Lang, *Introduction to Transcendental Numbers*, Addison--Wesley
  (1966), Chapter III, Theorem 1 (the number-field Schneider--Lang
  criterion).  For a directly accessible statement with its explicit
  number-field hypothesis, see M. Waldschmidt, *Values of Special
  Functions: Aspects of Arithmetic and Transcendence* (2017), Section 4,
  https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/ValuesSpecialFunctionsICSFA2016.pdf.
