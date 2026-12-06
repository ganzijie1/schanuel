# Note 1658. The three-function Schneider--Lang packet is exact, but the value field is not arithmetic

## 1. A bad anchored relation produces infinitely many common values

Fix a number field \(K_0\) containing \(b,\alpha\) and the coefficients of
an alleged relation

\[
 b=e^\lambda\in\overline{\mathbf Q}^{\times}\setminus\{1\},\qquad
 \theta=e^{\alpha\lambda},\qquad
 P(\lambda,\theta)=0,
 \tag{1.1}
\]

where \(\alpha\in\overline{\mathbf Q}\setminus\mathbf Q\).  Hermite--
Lindemann and Gel'fond--Schneider show that both \(\lambda\) and \(\theta\)
are transcendental.  Hence

\[
 K=K_0(\lambda,\theta),\qquad \operatorname{trdeg}_{K_0}K=1. \tag{1.2}
\]

Consider the three entire functions

\[
 f_0(z)=z,\qquad f_1(z)=e^z,\qquad f_2(z)=e^{\alpha z}. \tag{1.3}
\]

For every integer \(n\), at \(w_n=n\lambda\) one has

\[
 f_0(w_n)=n\lambda\in K,\qquad
 f_1(w_n)=b^n\in K_0,\qquad
 f_2(w_n)=\theta^n\in K. \tag{1.4}
\]

Thus one bad point really does propagate to infinitely many simultaneous
\(K\)-valued points.  This is stronger than propagation along a fixed
algebraic relation curve: the three values lie in one fixed function field,
although the polynomial relation between the first and third coordinates
changes with \(n\).

## 2. The functional packet has the full rank three

The differential algebra is closed over \(K_0\):

\[
 f_0'=1,\qquad f_1'=f_1,\qquad f_2'=\alpha f_2. \tag{2.1}
\]

Moreover

\[
 \operatorname{trdeg}_{\mathbf C}
 \mathbf C(f_0,f_1,f_2)=3. \tag{2.2}
\]

Indeed, a polynomial relation would expand as a finite exponential
polynomial

\[
 \sum_{i,j}p_{ij}(z)e^{(i+j\alpha)z}=0,
 \qquad p_{ij}\in\mathbf C[z]. \tag{2.3}
\]

The exponents \(i+j\alpha\) are pairwise distinct because \(\alpha\) is
irrational, and exponential functions with distinct exponents are linearly
independent over \(\mathbf C[z]\).  Hence every \(p_{ij}\) is zero.

Consequently (1.3)--(1.4) have exactly the shape one would want for a
relative Schneider--Lang theorem: three functionally independent,
finite-order, differentiation-stable functions take values infinitely often
in a field of transcendence degree one.

## 3. Why the classical Schneider--Lang theorem does not apply

The classical theorem starts with a **number field** \(L\).  In one standard
form, if a differentiation-stable algebra of finite-order meromorphic
functions has functional transcendence degree at least two, then there are
only finitely many points at which all chosen generators take values in
\(L\).  Taking \(e^z,e^{\alpha z}\) recovers Gel'fond--Schneider when both
\(b\) and \(\theta\) are algebraic.

Here the common value field is \(K=K_0(\lambda,\theta)\), not a number
field.  Replacing \(L\) by \(K\) is not a harmless base extension.  The
proof uses Siegel's lemma over the ring of integers of \(L\), followed by a
product-formula/Liouville lower bound for a nonzero algebraic derivative
value.  A one-variable function field has an abstract product formula for
its divisorial valuations, but the selected embedding

\[
 K\hookrightarrow\mathbf C,\qquad
 \lambda\mapsto\log b,\quad\theta\mapsto b^\alpha, \tag{3.1}
\]

is not one of those divisorial places and gives no lower bound for the
ordinary complex absolute value of a nonzero element of \(K\).

This is the exact failed inference:

\[
 \operatorname{trdeg}K=1
 \quad\not\Rightarrow\quad
 -\log|u|\ \text{is controlled by the function-field height of }u.
 \tag{3.2}
\]

Allowing the auxiliary coefficients to lie in \(K\) makes the interpolation
linear algebra easy but destroys the arithmetic lower bound.  Restricting
them to \(K_0\) restores arithmetic, but then (1.4) does not consist of
\(K_0\)-valued points and the required exact vanishing conditions are no
longer available.

Recent refinements of the degenerate Schneider--Lang case classify
differentiation-stable **function fields** of functional transcendence
degree one.  They do not replace the number-field value condition by a
transcendence-degree-one value field, so they do not fill (3.2).

## 4. The earlier cubic heuristic and its quantitative correction

Under (1.1), \(K\) is finite over either \(K_0(\lambda)\) or
\(K_0(\theta)\).  One may therefore take a field norm and reduce a nonzero
auxiliary value in \(K\) to a nonzero polynomial value at \(\theta\), at
the cost of constant factors in degree and logarithmic height.  The best
verified general measure recalled in Notes 1622 and 1633 is, up to
logarithms,

\[
 -\log|F(\theta)|\ \ll_\theta D^3(B+\log D), \tag{4.1}
\]

for \(\deg F\le D\) and logarithmic coefficient height at most \(B\).

The three-function auxiliary space of total degree at most \(D\) has

\[
 \binom{D+3}{3}=\frac{D^3}{6}+O(D^2) \tag{4.2}
\]

monomials.  This suggests a cubic-versus-cubic dimension heuristic, but it
is not the quantitative ledger.  The high derivative rows contain factors
such as \((i+j\alpha)^t\), whose number-field coefficient height is
\(\asymp t\log D\).  With \(T\asymp D^3/S\), that height is already
\(\asymp D^3\log D\).  Applying the cubic degree charge in (4.1) then costs
about \(D^6\log D\) for fixed \(S\), while analytic zero removal gains only
about \(D^3\log D\).

Note 1659 separates function-field divisor degree, number-field
coefficient height, and the factorial/eigenvalue cost.  It supersedes the
earlier claim that (4.1)--(4.2) alone yield a critical equality: the known
general measure is quantitatively farther from closing the argument.

## 5. A precise sufficient replacement

Any one of the following would close the anchored pair:

1. a relative Schneider--Lang theorem for the particular field (1.2) and
   selected complex place (3.1), proving that the set (1.4) must be finite;
2. a relation-sensitive lower bound for the actual derivative values with
   degree cost \(o(D^3)\), or with a negative term growing along the integer
   orbit;
3. a propagation theorem putting the values (1.4) in a fixed number field
   after a nonconstant algebraic quotient without lowering the functional
   rank below two.

The first statement would immediately contradict the infinitely many
distinct points \(n\lambda\).  But none is a consequence of the classical
Schneider--Lang criterion.  Proving the first by the standard auxiliary
function method requires exactly the new arithmetic lower bound described
in the second.

The packet (1.3) is therefore a useful reorganization of the main gap: the
missing theorem is not another functional zero estimate, since functional
rank and infinitely many common values are already present.  It is an
arithmetic inequality at a transcendental place of a one-dimensional
relation field.

## 6. Sources

* S. Lang, *Introduction to Transcendental Numbers*, Addison--Wesley, 1966,
  Chapter III, for the Schneider--Lang criterion.
* M. Waldschmidt, [*Values of special functions: a survey*](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/ValuesSpecialFunctionsICSFA2016.pdf),
  Section 4, for a modern statement of the number-field criterion.
* M. Waldschmidt, [*Transcendence measures for exponentials and
  logarithms*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C5635244FCFA72CC15E5DFA69FFB568E/S1446788700021431a.pdf/div-class-title-transcendence-measures-for-exponentials-and-logarithms-div.pdf),
  J. Austral. Math. Soc. A **25** (1978), Theorem 4.7, for (4.1).
* A. Ya. Yanchenko, [*On a refinement of the Schneider--Lang theorem. II.
  The arithmetic of the degenerate case*](https://www.mathnet.ru/eng/mzm14265),
  *Math. Notes* **117** (2025), 158--167, for the distinct functional
  transcendence-degree-one classification.

`tools/check-relative-schneider-lang-packet.py` verifies the exponent
lattice, differential closure, orbit-value membership, monomial count, and
critical cubic ledger used above.
