# Note 1589. Resultants and function-field norms eliminate the branch but not the transcendental anchor

Notes 1581 and 1583 show that every normalized finite jet of the universal
translate hypersurface has coefficients in

\[
                         K=\overline{\mathbf Q}(V),
\]

where the selected anchored point \(p\) is a
\(\overline{\mathbf Q}\)-generic point of the positive-dimensional minimal
locus \(V\). This note asks whether resultants, Chow forms, traces, or norms
can eliminate \(p\) and produce a number-field quantity while retaining
\(b=e^a\). The answer is negative without an additional arithmetic
realization of the anchor.

## 1. Complete elimination detects only constant jet coefficients

Let \(k=\overline{\mathbf Q}\), let \(V/k\) be irreducible of positive
dimension, and let \(r\in K=k(V)\) be a normalized jet coefficient. On an
open set where \(r\) is regular, consider its graph

\[
                         \Gamma_r\subset V\times\mathbf A^1_U.
\]

There is an exact dichotomy:

\[
\Gamma_r\text{ has a nonzero elimination equation in }k[U]
\quad\Longleftrightarrow\quad r\in k.                          \tag{1.1}
\]

Indeed, if \(r\) is nonconstant, the rational map
\(r:V\dashrightarrow\mathbf A^1\) is dominant, so the projection of its
graph is Zariski dense and

\[
                         I(\Gamma_r)\cap k[U]=0.                \tag{1.2}
\]

If \(r=c\in k\), the intersection is \((U-c)\). Thus eliminating every
coordinate of the generic point gives either no equation for a nonconstant
coefficient or merely recovers a coefficient already known to be constant.

This also describes the Chow-form computation. A Chow form can eliminate a
finite branch over a chosen normalization base, but eliminating the base
parameters as well gives (1.2), not a nonzero algebraic number.

## 2. A finite norm remains a function-field norm

Choose a Noether normalization

\[
 k(t_1,\ldots,t_d)\subset K,\qquad [K:k(t)]<\infty.             \tag{2.1}
\]

For \(r\in K\),

\[
 \operatorname{Tr}_{K/k(t)}(r),\quad
 \operatorname{N}_{K/k(t)}(r)\in k(t_1,\ldots,t_d).             \tag{2.2}
\]

Resultants or multiplication matrices compute these quantities effectively,
and their degrees, coefficient heights, and denominators can be bounded by
the degree and height of \(V\) and of \(r\). But (2.2) is still a
positive-transcendence-degree function field. Evaluation at the generic
point gives a transcendental complex value in general, with no number-field
Weil height.

A degree-two complete-intersection model already shows the issue. Let

\[
 K=k(t,u),\qquad u^2=t+1,\qquad r=u+t.
\]

Then

\[
 \operatorname{Tr}(r)=2t,\qquad
 \operatorname{N}(r)=t^2-t-1.                                 \tag{2.3}
\]

The branch variable \(u\) has disappeared, but the normalization parameter
\(t\) has not. Eliminating \(t\) from the graph of \(r\) produces no
polynomial in the value of \(r\) alone.

## 3. The exponential anchor has no algebraic elimination equation

The condition selecting the standard exponential leaf is

\[
                              b=e^a.                            \tag{3.1}
\]

It has zero algebraic ideal in \(G_n\): every nonempty analytic open subset
of \(\Gamma_n\) is Zariski dense. Therefore (3.1) cannot be appended to a
classical resultant or Chow form. Treating \(e^a\) as a new variable merely
renames \(b\); eliminating it forgets the equality to the exponential
function.

The one-dimensional model

\[
                         V:\ b=a^2                              \tag{3.2}
\]

makes this explicit. A selected anchored point satisfies

\[
                         e^a=a^2.                               \tag{3.3}
\]

Such an \(a\) is transcendental: a nonzero algebraic \(a\) would contradict
Lindemann--Weierstrass, and \(a=0\) does not satisfy (3.3). For the
nonconstant coefficient \(r=a+b=a+a^2\), eliminating \(b\) gives only

\[
                         U-a-a^2=0,                             \tag{3.4}
\]

while eliminating \(a\) as well gives the zero ideal in \(k[U]\). Equation
(3.3) cannot enter that algebraic elimination.

Replacing \(e^a\) by a finite Taylor polynomial does not fix the problem.
The resulting resultant concerns roots of the truncation, and the
transcendental remainder at the selected point supplies neither exact
vanishing nor a number-field lower bound.

## 4. Exact vanishing descends, but arithmetic smallness does not

Genericity gives one useful statement without any norm:

\[
 r(p)=0,\quad r\in k(V),\quad p\text{ generic}
 \quad\Longrightarrow\quad r=0\text{ in }k(V).                 \tag{4.1}
\]

Thus an exactly vanishing anchored jet determinant that is genuinely a
rational function on \(V\) automatically becomes a function-field identity.
No resultant is needed.

The difficult case is the one required by interpolation and slope methods:
\(r(p)\ne0\) but is analytically very small. Then \(r(p)\), its trace, and
its norm are generally transcendental values. A function-field product
formula controls divisors of \(r\), not the absolute value at the chosen
complex generic embedding. Hence it supplies no Liouville lower bound for
that value.

## 5. What a conditional norm theorem would require

There is a valid conditional number-field statement. Suppose:

1. \(\pi:X\to S\) is finite of degree \(\delta\), defined over a number
   field \(F\);
2. \(s_0\in S(\overline{\mathbf Q})\), so every point of
   \(\pi^{-1}(s_0)\) is algebraic;
3. a regular jet determinant \(r\) has controlled algebraic height on that
   fibre;
4. the analytic anchored smallness estimate is available on every branch
   entering the norm, or a comparison theorem transports it from the
   selected branch to all the others.

Then

\[
 \operatorname{N}_{X/S}(r)(s_0)
   =\prod_{x\in\pi^{-1}(s_0)}r(x)^{m_x}\in\overline{\mathbf Q}  \tag{5.1}
\]

has an effective height bound. The product formula can contradict a
sufficiently strong simultaneous upper bound.

Clauses 2 and 4 are exactly what the generic anchored problem lacks.
Algebraic specialization supplies clause 2 but replaces the standard graph
by translated exponential leaves. The other algebraic branches in a
Noether-normalization fibre do not satisfy \(b=e^a\), so the selected
analytic estimate does not propagate through the product (5.1).

Requiring an entire positive-dimensional algebraic family to satisfy the
anchor would be even stronger: it would place a positive-dimensional
algebraic variety inside the exponential graph.  Ruling this out uses a
functional-transcendence statement (equivalently here, the fact that the
standard exponential graph contains no positive-dimensional algebraic
subvariety), not mere Zariski density.  In particular it is extra analytic
input, not a consequence of ordinary algebraic elimination.

## 6. Verdict and remaining interface

Computational algebra does give:

- effective function-field jet coefficients;
- effective resultants, Chow forms, traces, and norms over a normalization
  base;
- exact descent of generic vanishing to a function-field identity.

It does not give:

- a scalar algebraic value from a nonconstant generic jet coefficient;
- an algebraic equation encoding \(b=e^a\);
- branchwise anchored estimates on the conjugates entering a norm.

The missing input is therefore an **anchor-compatible arithmetic
realization**: a finite algebraic cycle or comparison packet whose branches
carry both the jet determinant and the standard exponential anchor. This is
the same specialization-sensitive content demanded by the AJR/APR interfaces
elsewhere in the route; it is not supplied by a larger resultant.

The checker `tools/check-function-field-jet-norm-no-go.py` verifies the quadratic
finite-cover trace and norm, the zero elimination ideal for a nonconstant
jet value, the anchored curve model, and the fact that a scalar resultant
appears only after adding an unrelated algebraic specialization.
