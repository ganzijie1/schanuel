# Note 1817. Only resultant support width can lower the `log 2` degree-square tax

## 1. Audit question and answer

Note 1816 eliminates a hypothetical relation

\[
 P(e,g)=0,\qquad g=\log 2,                              \tag{1.1}
\]

against an auxiliary polynomial \(A(X,Y)\), producing

\[
 R(Y)=\operatorname {Res}_X(P,A)\in\mathbf Z[Y],
 \qquad R(g)=V(e,g)A(e,g).                              \tag{1.2}
\]

This note audits whether the polynomial lower bound for \(R(g)\) can be
made materially cheaper because:

1. the algebraic number in the logarithm is the special value \(2\);
2. the hypothetical relation \(P\) is fixed;
3. the resultant is sparse;
4. Kawashima's Hermite--Mahler measure for powers of logarithms is used.

The strict answer is:

* the Nesterenko--Waldschmidt measure quoted in Note 1816 is correctly
  scaled;
* no published uniform growing-degree improvement specific to \(\log2\)
  was found;
* fixed \(P\) and a bounded number of resultant terms do not by themselves
  reduce the tax;
* Kawashima gives a real improvement for logarithms of algebraic numbers
  sufficiently close to one, but its positivity hypothesis fails at
  \(\alpha=1\), where \(\log(1+\alpha)=\log2\), and root extraction restores
  a conjugate-field penalty;
* a genuine improvement occurs if the **normalized support width** of the
  resultant is smaller than its degree.  This gives an exact break-even
  parameter and a useful positive target.

## 2. The verified general measure

Nesterenko--Waldschmidt's theorem, in the notation used by Kawashima, says
that for a fixed algebraic \(\alpha\ne0,1\), a fixed logarithm branch, and
every nonzero \(Q\in\mathbf Z[Y]\) with

\[
 \deg Q\leq m,\qquad L(Q)\leq L,
\]

one has

\[
 -\log|Q(\log\alpha)|
 \leq C(\alpha)
 \frac{m^2\bigl(\log L+m\log m\bigr)}{1+\log m}.       \tag{2.1}
\]

Waldschmidt's earlier Corollary 3.7 has the same dependence, with an
effective constant expressed through the degree and height of \(\alpha\).
Kawashima states (2.1) explicitly as Theorem 1.1 before refining it in a
restricted near-one regime.  Thus Note 1816's use of (2.1) at \(\alpha=2\)
is not a conversion error between height, length, or Mahler measure.

The constant \(C(2)\) is fixed.  The small degree and height of the number
\(2\) improve that constant, but the theorem retains the factor
\(m^2/(1+\log m)\).  Irrationality measures for \(\log2\) concern degree-one
polynomials and cannot be substituted when \(m\to\infty\).

## 3. A fixed relation does not restrict the resultant class

There is an exact obstruction to using only the phrase ``resultant with a
fixed polynomial.''

**Lemma 3.1 (resultant universality).**  Let
\(P(X,Y)\in\mathbf Z[X,Y]\) have positive \(X\)-degree \(r\).  For every
nonzero \(Q(Y)\in\mathbf Z[Y]\), regarded as a polynomial independent of
\(X\),

\[
 \operatorname {Res}_X(P(X,Y),Q(Y))=Q(Y)^r.            \tag{3.1}
\]

If \(P\) involves \(X\), then \(Q(Y)\) is not divisible by an irreducible
mixed \(P\).  Hence the class of nonzero resultants against one fixed
relation already contains fixed powers of every integer polynomial.

Consequently a uniform improvement of (2.1) for all resultants with fixed
\(P\), based only on that description, would give the same improvement for
arbitrary \(Q(g)\).  The fixed relation changes constants and the
degree/height transfer from \(A\) to \(R\); it does not formally lower the
degree exponent in the one-variable measure.

This does not rule out a more rigid *selected auxiliary family*.  Such a
family must prove and use an additional support, divisibility, recurrence,
or coefficient constraint not shared by (3.1).

## 4. The correct sparse parameter is width, not term count

Write a nonzero resultant uniquely as

\[
 R(Y)=Y^v\widetilde R(Y),\qquad
 v=\operatorname {ord}_{Y=0}R,\qquad
 \widetilde R(0)\ne0,                                 \tag{4.1}
\]

and put

\[
 w=\deg\widetilde R
   =\max\operatorname {supp}(R)-\min\operatorname {supp}(R). \tag{4.2}
\]

Since \(0<g<1\), (2.1) applied to \(\widetilde R\) gives, for \(w\ge2\),

\[
 -\log|R(g)|
 \leq v\log(1/g)+C(2)
 \frac{w^2\bigl(\log L(\widetilde R)+w\log w\bigr)}
      {1+\log w}.                                     \tag{4.3}
\]

The cases \(w=0,1\) use the elementary monomial or linear-form bounds.
Formula (4.3) is a rigorous improvement whenever \(w=o(\deg R)\).

A bounded number of terms alone gives no such conclusion.  The binomial

\[
 a+bY^M                                               \tag{4.4}
\]

has two terms and width \(M\).  Baker's theorem does not apply to
\(a+b(\log2)^M\): it is a linear form in *powers of a logarithm*, not a
linear form in logarithms of algebraic numbers.  Kawashima's theorem also
uses the largest power, not merely the number of nonzero coefficients.

At the opposite extreme, a resultant \(cY^v\) has width zero and

\[
 -\log|c g^v|\leq v\log(1/g)                           \tag{4.5}
\]

for nonzero integer \(c\).  A bounded-width or monomial resultant is
therefore a genuine positive exit, but it has to be constructed; ordinary
sparsity does not imply it.

## 5. Why Kawashima does not improve the `log 2` row

Kawashima studies the linear form

\[
 \beta_0+\beta_1\log(1+\alpha)+\cdots+
 \beta_{M-1}\log^{M-1}(1+\alpha).                     \tag{5.1}
\]

When his explicit quantity \(\delta(\alpha)\) is positive, the lower bound
is height-linear:

\[
 \log|(5.1)|>
 -\left(\frac{[K:\mathbf Q]\nu(\alpha)}
 {[K_\infty:\mathbf R]\delta(\alpha)}
 +\frac{\varepsilon[K:\mathbf Q]}{2[K_\infty:\mathbf R]}\right)\log H. \tag{5.2}
\]

For rational \(\alpha=c/d\), his Corollary 2.2 gives explicit formulas.
At the direct specialization \(\alpha=1\), let

\[
 \ell=\log2,\qquad s=\sqrt{1+4\ell}.
\]

Those formulas give

\[
 \begin{aligned}
 \delta_1(M)={}&M\log(M/\ell)
 -\left(\frac{M(1+s)}2+\frac{2\ell}{1+s}\right)\\
 &-(M-2)\bigl(M(1+\log2)+\log2\bigr).                \tag{5.3}
 \end{aligned}
\]

One has \(\delta_1(2)=-1.2941527\ldots\).  If
\(D=2\ell/(1+s)\), differentiation of (5.3) divided by \(M\) gives

\[
 \frac d{dM}\frac{\delta_1(M)}M
 =\frac1M-(1+\ell)+\frac{D-2\ell}{M^2}<0
 \qquad(M\ge2).                                        \tag{5.4}
\]

Thus

\[
 \delta_1(M)<0\qquad(M\ge2).                           \tag{5.5}
\]

so Kawashima's hypothesis fails for every polynomial degree relevant to
\(\log2\).  More generally, for each fixed nonzero rational \(\alpha\),
the displayed rational formula has

\[
 \delta(\alpha)=-(1+\log2)M^2+M\log M+O_\alpha(M),     \tag{5.6}
\]

and is eventually negative.  The theorem improves (2.1) only when the
argument \(\alpha\) itself becomes sufficiently small as the number of
powers grows.

Could one write \(\log2=k\log(2^{1/k})\)?  Put

\[
 \alpha_k=2^{1/k}-1,\qquad K_k=\mathbf Q(2^{1/k}).     \tag{5.7}
\]

Although the selected complex value \(|\alpha_k|\) is small,
\([K_k:\mathbf Q]=k\) by Eisenstein and the other conjugates are
\(2^{1/k}\zeta_k^j-1\).  Kawashima's exact definition contains

\[
 -\frac{(M-1)\sum_{j=1}^{k}\mathcal A^{(j)}(\alpha_k)}
 {[K_{k,\infty}:\mathbf R]},
 \qquad
 \mathcal A^{(j)}(\alpha_k)
 =M(1+\log2)+\log\bigl(1+|\alpha_k^{(j)}|\bigr)
 \geq M(1+\log2).                                    \tag{5.8}
\]

Here \(\operatorname {den}(\alpha_k)=1\), because \(\alpha_k\) is an
algebraic integer, a root of the monic polynomial \((X+1)^k-2\).  At the
selected real embedding \([K_{k,\infty}:\mathbf R]=1\).  The
positive part is only \(O(M\log(Mk))\), whereas (5.8) costs at least
\(kM(M-1)(1+\log2)\).  Root extraction therefore does not produce a
uniform growing-degree measure for \(Q(\log2)\); it moves the loss into the
number-field conjugates.

For rational reparametrizations the obstruction is even simpler.  If
\(r=p/q\) is reduced and \(2^r\in\mathbf Q\), unique factorization forces
\(q=1\).  Thus a rational \(\alpha=2^r-1\) giving a rational multiple of
\(\log2\) has integer \(r\), and every nontrivial such \(\alpha\) satisfies
\(|\alpha|\ge1/2\); it never enters the shrinking near-zero regime.

Recent shifted-logarithm approximation measures concern approximation or
linear forms of fixed logarithmic depth.  They do not state a uniform
arbitrary-polynomial bound replacing (2.1) for \(Q(\log2)\) with growing
degree.

## 6. Exact break-even ledger

Let \(d\) be the auxiliary scale and assume

\[
 \log L(A)=O(d^\kappa\log d),\qquad
 w=O(d^\rho),\qquad v=O(d),                             \tag{6.1}
\]

with \(\kappa\ge1\) and \(0<\rho\le1\).  The fixed-\(P\) Sylvester bound
gives the same height scale for \(\widetilde R\), up to
\(O_P(d\log d)\).  Formula (4.3) then costs

\[
 O_P\left(d^{\kappa+2\rho}+d^{3\rho}+d\right),         \tag{6.2}
\]

up to boundary logarithms.  The cofactor in (1.2) costs only
\(O_P(d^\kappa\log d+d\log d)\).  Hence if the analytic construction gives
\(S(d)=d^{\sigma+o(1)}\), the strict power-level condition is

\[
 \sigma>\max\{\kappa+2\rho,3\rho,1\}.                 \tag{6.3}
\]

Equality in (6.3) is only a boundary: the explicit leading constants and
logarithmic factors must still be favorable.

| resultant regime | height regime | measure/cofactor scale | strict power target |
|---|---:|---:|---:|
| \(w\asymp d\) | \(d\log d\) | \(d^3\) | \(\sigma>3\) |
| \(w\asymp d\) | \(d^2\log d\) | \(d^4\) | \(\sigma>4\) |
| \(w\asymp d\) | \(d^3\log d\) | \(d^5\) | \(\sigma>5\) |
| \(w\asymp d^{1/2}\) | \(d\log d\) | \(d^2\) | \(\sigma>2\); quadratic is boundary only |
| \(w\asymp d^{1/3}\) | \(d\log d\) | \(d^{5/3}\) | every genuine quadratic decay has power surplus |
| \(w\asymp d/\log d\) | \(d\log d\) | \(d^3/(\log d)^2\) | \(d^3\) decay has a logarithmic surplus |
| \(w=O(1)\) | \(d^\kappa\log d\) | \(d^\kappa\log d+d\) | must beat the height/cofactor scale |
| term count \(O(1)\), width \(\asymp d\) | \(d\log d\) | still \(d^3\) | no fewnomial gain is presently justified |
| monomial after removing content | any | \(O(d)+\) cofactor scale | elementary lower bound (4.5) |

For \(w=d/\log d\), the first term in (4.3) is
\(d^3/(\log d)^2\), while its \(w^3\) term is smaller.  This is why the
table records a genuine logarithmic, though not power, gain.

## 7. Corrected target for the route

The generic conclusion of Note 1816 remains valid: near-linear height and
full resultant width require better than cubic smallness, with constants
still decisive at cubic order.  The audit sharpens its third proposed exit.

The useful target is not merely a ``sparse resultant.''  It is one of:

1. \(Y^{-v}R(Y)\) has width \(w=O(d^{1/2-\varepsilon})\), so quadratic
   analytic decay has a power surplus in the near-linear-height regime;
2. \(w\asymp d/\log d\) together with cubic decay and controlled leading
   constants, giving a logarithmic surplus;
3. a bounded-width or monomial resultant, reducing the lower bound to
   height/cofactor cost;
4. a new theorem genuinely exploiting term count or the selected
   resultant recurrence, since no such improvement follows from existing
   polynomial measures, Baker theory, or Kawashima's positivity range.

Fixed \(P\), \(\alpha=2\), or a bounded number of widely separated
monomials does not establish any of these conditions.

## 8. Finite audit

Run

```text
python tools/check-log2-resultant-measure-break-even.py
```

The checker verifies (3.1) for several exact symbolic degrees, support
normalization, the exponent table in (6.2), the negativity of (5.3), the
root-cover conjugate penalty on a finite grid, and the logarithmic saving
when \(w=d/\log d\).  It checks the ledger, not a new transcendence measure.

## Primary references

* Yu. Nesterenko and M. Waldschmidt, [*On the approximation of the values of
  exponential function and logarithm by algebraic numbers*](https://arxiv.org/abs/math/0002047),
  Mat. Zapiski 2 (1996), 23--42; English preprint arXiv:math/0002047.
* M. Waldschmidt, [*Transcendence measures for exponentials and logarithms*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C5635244FCFA72CC15E5DFA69FFB568E/S1446788700021431a.pdf/div-class-title-transcendence-measures-for-exponentials-and-logarithms-div.pdf),
  J. Austral. Math. Soc. A 25 (1978), 445--465, especially Corollary 3.7.
* M. Kawashima, [*Linear independence of values of logarithms revisited*](https://arxiv.org/abs/1904.01737),
  Theorem 2.1 and Corollary 2.2.
* P. L. Cijsouw, [*Transcendence measures of exponentials and logarithms of
  algebraic numbers*](https://www.numdam.org/item/CM_1974__28_2_163_0/),
  Compositio Math. 28 (1974), 163--178.
