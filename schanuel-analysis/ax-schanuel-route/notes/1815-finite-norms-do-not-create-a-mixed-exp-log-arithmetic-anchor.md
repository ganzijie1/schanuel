# Note 1815. Finite norms do not create a mixed exp--log arithmetic anchor

## 1. Question and verdict

For the mixed curve

\[
 (E(z),L(z))=(e^z,\operatorname {Log}(1+z)),             \tag{1.1}
\]

Note 1813 leaves a precise gap.  Geometric interpolation can produce a
nonzero complex minor and Taylor collision can make it small, but a
Liouville lower bound needs that minor to be a nonzero algebraic number of
controlled degree and height.  This note tests the most direct proposed
repairs:

* algebraic, exponential-period, or one-sided algebraic centers;
* traces and norms over algebraic conjugates;
* products over analytically defined conjugate-center packets;
* rational changes of variables and finite or iterated covers.

None gives a formal arithmetic descent.  There are two independent
obstructions.

1. **Orbit compatibility.**  An algebraic embedding does not commute with
   the chosen analytic exponential or logarithm.  Values obtained by
   replacing a center by an algebraic conjugate are not automatically
   field conjugates of the original determinant.
2. **Fixed-field dimension.**  Even if a genuine finite group action is
   available, its trace and norm land in a fixed *function field* of the
   same transcendence degree, not in the ground number field.

The second point is an exact obstruction theorem.  It does not exclude a
new determinant whose nonconstant invariant parameters cancel for a
special structural reason.  It says that invariance, trace/norm, or a
finite cover alone cannot prove that cancellation.

## 2. The local constants cannot all be anchored away

At a center \(a\ne-1\), with a fixed logarithm branch, write

\[
 E_a=e^a,\qquad L_a=\operatorname {Log}(1+a),
 \qquad c_a=(1+a)^{-1}.                                 \tag{2.1}
\]

The complete Taylor data are

\[
 e^{a+h}=E_a\sum_{r\geq0}\frac{h^r}{r!},\qquad
 \operatorname {Log}(1+a+h)
 =L_a+\sum_{r\geq1}\frac{(-1)^{r+1}}r c_a^r h^r.      \tag{2.2}
\]

Thus a full local jet matrix is defined over

\[
 K(E_a,L_a,c_a)                                         \tag{2.3}
\]

when its polynomial coefficients lie in a number field \(K\).  Translating
the constant terms does not remove this field: the row and column changes
then contain the same constants.

There is one unconditional classification for algebraic centers.

**Lemma 2.1 (algebraic-center rigidity).**  Let
\(a\in\overline{\mathbf Q}\setminus\{-1\}\).  If \(a\ne0\), then both
\(e^a\) and every value of \(\operatorname {Log}(1+a)\) are transcendental.
At \(a=0\), the only algebraic logarithm branch is zero.  Hence the only
algebraic center with all three quantities in (2.1) algebraic is the
trivial center

\[
 (a,E_a,L_a,c_a)=(0,1,0,1).                            \tag{2.4}
\]

**Proof.**  Lindemann--Weierstrass gives the transcendence of \(e^a\) for
nonzero algebraic \(a\).  If a logarithm value \(L_a\) were nonzero
algebraic, then \(e^{L_a}=1+a\) would be both algebraic and transcendental.
At \(a=0\), the branches are \(2\pi i k\), and only \(k=0\) is algebraic.
\(\square\)

The trivial center is useful for one-point Hermite--Pade constructions,
but it does not supply the separated family of distinct arithmetic centers
used by the multivariable collision determinant.

## 3. One-sided anchors still leave a transcendental jet coefficient

The two natural parametrizations do not improve (2.3).

* If \(E_a=\alpha\in\overline{\mathbf Q}^{\times}\) and \(a\ne0\), then
  \(a\) is transcendental.  Moreover \(c_a\) is transcendental: otherwise
  \(a=c_a^{-1}-1\) would be algebraic.  This includes nontrivial periods
  \(a=2\pi i k\), for which \(E_a=1\).
* If \(L_a=\beta\in\overline{\mathbf Q}\setminus\{0\}\), then
  \(1+a=e^\beta\) and

  \[
   c_a=e^{-\beta}                                      \tag{3.1}
  \]

  is transcendental by Lindemann--Weierstrass.  The arithmetic nature of
  \(E_a=\exp(e^\beta-1)\) is not known in general and is not needed for
  this obstruction.

Consequently an algebraic value of one displayed coordinate never makes
the complete nontrivial jet packet a number-field packet.

A local reparametrization only moves the same constant.  With

\[
 w=\operatorname {Log}\frac{1+z}{1+a},
\]

one has

\[
 L(z)=L_a+w,\qquad
 E(z)=E_a\exp\bigl((1+a)(e^w-1)\bigr).                 \tag{3.2}
\]

The logarithmic derivative has become one, but the exponential Taylor
coefficients now contain \(1+a\).  Formula (3.2) is therefore a coordinate
trade, not arithmetic descent.

## 4. What trace identities actually provide

Let \(a_1,\ldots,a_d\) be the algebraic conjugates of an algebraic center
\(a\), and choose analytic logarithm branches.  Put

\[
 E_i=e^{a_i},\qquad L_i=\operatorname {Log}(1+a_i).    \tag{4.1}
\]

The two elementary identities are

\[
 \prod_iE_i=e^{\operatorname {Tr}(a)},
 \qquad
 \exp\left(\sum_iL_i\right)=\operatorname {N}(1+a). \tag{4.2}
\]

They do not produce algebraic additive coordinates.

* If \(\operatorname {Tr}(a)\ne0\), the first member of (4.2) is
  transcendental by Lindemann--Weierstrass.  If the trace is zero, it gives
  the single relation \(\prod_iE_i=1\), not algebraicity of the remaining
  symmetric functions.
* The second member says that \(\sum_iL_i\) is a logarithm of an algebraic
  number, modulo periods.  Except for the zero branch over norm one, such a
  logarithm is transcendental.  Exponentiating an invariant is not the same
  as proving the invariant algebraic.

For example, in a trace-zero quadratic packet \(a_2=-a_1\), one has
\(E_2=E_1^{-1}\), but

\[
 (1+E_1)(1+E_2)=2+E_1+E_1^{-1}.                       \tag{4.3}
\]

The product is invariant under reciprocity and remains a nonconstant
function of \(E_1+E_1^{-1}\).  This is the same fixed-field phenomenon as
Note 1623, now at the center level.

There is an earlier typing problem as well.  If \(\sigma\) is an embedding
of the number field containing \(a\), field theory does not assert

\[
 \sigma(e^a)=e^{\sigma(a)},\qquad
 \sigma(\operatorname {Log}(1+a))
   =\operatorname {Log}(1+\sigma(a)).                  \tag{4.4}
\]

The left sides are not even defined by \(\sigma\) until an extension to a
field containing the transcendental values is chosen, and such an
extension need not respect analytic functions or branches.  Thus the
analytic product over the centers \(a_i\) is not automatically the
number-field norm of one selected determinant value.

## 5. The finite-norm obstruction theorem

The following statement isolates the general issue.

**Theorem 5.1 (finite descent preserves transcendence dimension).**  Let
\(K\) be a number field, let \(F/K\) be a finitely generated field of
positive transcendence degree, and let \(G\) be a finite group of
\(K\)-automorphisms of \(F\).  For \(0\ne\Delta\in F\), define

\[
 \operatorname {Tr}_G(\Delta)=\sum_{g\in G}g\Delta,
 \qquad
 \operatorname {N}_G(\Delta)=\prod_{g\in G}g\Delta.  \tag{5.1}
\]

Then

\[
 \operatorname {N}_G(\Delta)\ne0,qquad
 \operatorname {Tr}_G(\Delta),\operatorname {N}_G(\Delta)\in F^G,
 \qquad
 \operatorname {trdeg}_K F^G=\operatorname {trdeg}_K F>0. \tag{5.2}
\]

In particular, finite-group invariance does not imply membership in
\(\overline{\mathbf Q}\).  Trace may vanish even when \(\Delta\ne0\), while
norm preserves nonvanishing but normally remains a transcendental
invariant.

If \(F'/F\) is any finite extension, then

\[
 \operatorname {trdeg}_K F'=operatorname {trdeg}_K F,
 \qquad \operatorname {N}_{F'/F}(F'^\times)\subset F^\times. \tag{5.3}
\]

Hence any finite tower of algebraic variable substitutions, root covers,
or finite deck quotients still ends in a positive-dimensional function
field unless a separate theorem specializes all residual invariants to
algebraic numbers.

**Proof.**  The extension \(F/F^G\) is finite, of degree at most \(|G|\),
so algebraic extensions preserve transcendence degree.  Formula (5.1)
gives invariance, and a product of nonzero elements of a field is nonzero.
The same algebraic-extension argument proves (5.3).  \(\square\)

For a concrete cover, if \(u^q=y\), then

\[
 \operatorname {N}_{K(u)/K(y)}(u-c)=(-1)^q(c^q-y),     \tag{5.4}
\]

up to the displayed harmless sign.  The root variable disappears, but the
base parameter \(y\) remains.  Iterating (5.4) never creates a constant.

There is also a useful integral rigidity statement.  If \(A\) is a Laurent
polynomial ring over \(K\), a finite deck group preserves \(A\), and
\(f\in A\setminus\{0\}\) has \(\prod_g g(f)\in K^\times\), then \(f\) must
be a unit of \(A\), hence a Laurent monomial.  Indeed the product being a
unit in a domain forces every factor to be a unit.  Constant norm is
therefore an exceptional unit/monomial event, not a consequence of taking
enough conjugates.  Rational functions allow coboundaries such as
\(h/g(h)\), but their pole divisors and denominator heights restore the
cost that polynomial interpolation was meant to control.

## 6. Birational changes and finite covers cannot algebraize a point

Let \(p\) be the tuple of mixed constants in (2.1).  An invertible rational
change of variables over \(K\) preserves the residue field

\[
 K(p)=K(\phi(p)).                                      \tag{6.1}
\]

It therefore preserves its transcendence degree.  A generically finite
change makes one of these fields finite over the other and again preserves
transcendence degree.  In particular:

* adjoining roots of \(E_a\), \(1+a\), or a determinant does not make a
  transcendental base value algebraic;
* adjoining the lifted coordinate \(Z=1+z\) algebraizes the differential
  chain but not the numerical center \((E_a,Z_a,L_a)\);
* iterating exponential/logarithmic covers is not a finite algebraic cover
  at all, and simply introduces new transcendental values unless an
  independent specialization theorem is supplied.

This distinguishes algebraization of the *functional equations* from
arithmetic algebraization of their selected values.

## 7. Exact Liouville interface

For a nonzero algebraic number \(\gamma\), an embedding \(\sigma\), and
\(D=[\mathbf Q(\gamma):\mathbf Q]\), the elementary height inequality gives

\[
 -\log|\sigma(\gamma)|\leq D\,h(\gamma).               \tag{7.1}
\]

up to the chosen standard normalization.  This is the lower-bound input
needed after the analytic determinant upper bound.  Theorem 5.1 supplies
instead an element of \(F^G\) with positive transcendence degree; Weil
height and (7.1) do not apply to it as a numerical algebraic number.

Accordingly a successful arithmetic-anchor theorem must contain all of:

1. a genuine algebraic orbit of the selected determinant, not merely an
   analytic list of conjugate-center evaluations;
2. collapse of every surviving invariant parameter to a number field;
3. controlled degree, denominator, and Weil height after that collapse;
4. a strict analytic smallness surplus over the Liouville cost.

The first two clauses precede any slope calculation.  More centers, a
larger finite Galois closure, or deeper finite covers do not establish
them.

## 8. Consequences for the current route

The classification is therefore:

| proposed anchor | what becomes algebraic | unavoidable remaining datum |
|---|---|---|
| \(a\) algebraic, \(a\ne0,-1\) | \(a,c_a\) | both \(E_a,L_a\) transcendental |
| \(a=0\), zero branch | complete local jet | only one trivial center |
| \(a=2\pi i k\), \(k\ne0\) | \(E_a=1\) | \(a,c_a\) transcendental; \(L_a\) uncontrolled |
| \(a=\operatorname {Log}\alpha\ne0\) | \(E_a=\alpha\) | \(c_a\) transcendental; \(L_a\) uncontrolled |
| \(a=e^\beta-1\), algebraic \(\beta\ne0\) | \(L_a=\beta\) | \(c_a=e^{-\beta}\) transcendental; \(E_a\) uncontrolled |
| algebraic-conjugate packet | traces and multiplicative identities (4.2) | nonconstant symmetric invariants and orbit mismatch |
| finite cover or deck norm | root/deck coordinate removed | same-transcendence-degree base invariant |

Thus the sharp obstruction is not that every conceivable mixed determinant
must be transcendental.  It is:

> **No finite-descent principle.**  Starting from the usual mixed jet
> constants, algebraic conjugation, finite traces/norms, rational changes,
> and finite towers of covers cannot by themselves turn nonzero complex
> determinant data into a controlled nonzero algebraic number.  They either
> lack a legitimate arithmetic orbit or retain a positive-transcendence-
> degree invariant field.

The only remaining positive exits are genuinely stronger: an infinite
adelic/product-formula construction with compatible local realizations; a
special determinant identity proving cancellation of every nonconstant
invariant; or a new mixed E/G specialization theorem that makes the
selected value algebraic under the hypothetical relation.  None is
provided by ordinary trace, norm, or finite covering theory.

## 9. Finite symbolic audit

Run

```text
python tools/check-mixed-exp-log-arithmetic-anchor.py
```

The checker verifies the local Taylor coefficients, the reciprocal
invariant (4.3), the finite-cover norm (5.4), persistence of a base
parameter through iterated root norms, and the reparametrized first jets in
(3.2).  These exact identities illustrate the obstruction theorem; they do
not prove a new transcendence result.

## References

* F. Lindemann, *Ueber die Zahl pi*, Mathematische Annalen 20 (1882),
  213--225.
* A. Baker, *Transcendental Number Theory*, Cambridge University Press,
  1975, Chapters 1--2.
* S. Lang, *Algebra*, revised third edition, Springer, 2002, chapters on
  fixed fields, norms, and transcendence degree.
