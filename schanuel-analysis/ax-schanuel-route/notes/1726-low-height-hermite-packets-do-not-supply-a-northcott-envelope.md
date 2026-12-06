# Note 1726. Low-height Hermite packets do not supply a Northcott envelope

## 1. Verdict

The arithmetic package developed in Notes 1657--1723 does not currently
produce the rational-scalar envelope required by G3, and cannot be used to
deduce the algebraic projective direction G4.

There are two separate obstructions.

First, the package starts with

\[
 b\in\overline{\mathbf Q}^{*},\qquad
 \alpha\in\overline{\mathbf Q}\setminus\mathbf Q,\qquad
 \Theta=b^\alpha,                                         \tag{1.1}
\]

and studies the anchored direction \((1,\alpha)\).  Thus algebraicity of
the projective direction and existence of a nonzero algebraic exponential
character are inputs.  They are precisely G4 and G6 in Note 1724.  An
envelope constructed only after (1.1) cannot be used to prove G4 without
arguing in a circle.

Second, the proven height statements are asymptotic estimates, not uniform
Northcott bounds.  Typical auxiliary degrees tend to infinity and the
available logarithmic heights are \(O(T\log T)\).  Northcott recurrence for
Chow points requires all of the following simultaneously:

1. one fixed projective ambient space and a fixed dimension;
2. uniformly bounded geometric degree, hence one of finitely many Chow
   varieties;
3. uniformly bounded degree of the Chow point over \(\mathbf Q\);
4. uniformly bounded normalized Weil height.

The current constructions do not supply items 2--4 simultaneously for
envelopes of expanding rational-scalar samples.  The full rational-isogeny
packet is defined over the same fixed field as \(V\), so it does satisfy
item 3, but its degree and height grow.  Selecting one geometric component
can instead make the field degree grow with the denominator.  The
Hermite--Pluecker coefficient vectors are over a fixed number field, but
they are not themselves Chow points of exact scalar-sample envelopes.

## 2. The exact degree obstruction from scalar sampling

Let \(S_D\) be the finite rational scalar block constructed in Note 1605.
It detects every ambient polynomial of degree at most \(D\) on the radial
exponential curve.  Heintz's defining-equation theorem then gives

\[
 \boxed{\deg W>D}                                         \tag{2.1}
\]

for every algebraic \(W\) of dimension at most \(n\) containing \(S_D P\).

Concatenate the blocks as in Note 1605.  If \(W_M\) contains the first
\(M\) samples of that nested sequence and \(\dim W_M\le n\), then along an
unbounded subsequence

\[
 \deg W_M>D\longrightarrow\infty.                         \tag{2.2}
\]

Therefore the uniform-degree hypothesis needed by the Chow--Northcott
argument fails for *every* possible sequence of low-dimensional envelopes
of these samples, not only for the known rational-isogeny construction.
This is a lower bound, whereas Notes 1607, 1609, and 1613 give much larger
upper bounds for explicit packets.  A low-height auxiliary determinant
does not alter (2.1).

The conclusion is not that arithmetic compression is impossible.  A single
fixed envelope would contradict (2.1) and close G3.  Rather, (2.1) proves
that such an envelope cannot be extracted merely by applying Northcott to
a family whose degrees are allowed to grow.

## 3. Why low Chow height without fixed degree is insufficient

In \(\mathbf P^1\), consider the effective divisors

\[
 Z_D:\quad X^D-Y^D=0.                                     \tag{3.1}
\]

Their Chow forms have rational coefficients, field degree one, and
normalized projective height zero, but

\[
 \deg Z_D=D.                                               \tag{3.2}
\]

They are pairwise distinct.  Thus even height zero and a fixed field do not
give a finite set of Chow points when the geometric degree is unbounded:
the points lie in different degree components of the Chow parameter space.

Conversely, the hyperplanes

\[
 H_N:\quad X-NY=0                                         \tag{3.3}
\]

have fixed degree and field degree one, but height \(\log N\), and are again
pairwise distinct.  These two elementary families isolate why both degree
and height must be uniformly bounded.

Calling an estimate \(O(T\log T)\) “low height” is useful in the auxiliary
function ledger, but it is not a Northcott bound as \(T\to\infty\).
Likewise, an economical bidegree \(r\asymp\sqrt T\) is still unbounded.

## 4. Auxiliary coefficients are not Chow equations for the general orbit

The Hermite matrix produces coefficient vectors for an auxiliary
exponential polynomial after the anchored specialization (1.1).  Its
Pluecker residuals certify kernel membership and arithmetic noncancellation.
They do not, by themselves, give equations over \(\overline{\mathbf Q}\)
vanishing exactly at

\[
 [q]P=(qa,e^{qa})                                         \tag{4.1}
\]

for a general minimal counterexample \(P\).

There are only two evident ways to turn the scalar samples into exact
algebraic incidences:

* transport the original \(\overline{\mathbf Q}\)-locus \(V\) through the
  rational isogeny correspondence, as in Notes 1607 and 1613; its degree
  and height grow with denominators and sample count;
* interpolate equations through finitely many samples; then (2.1) forces
  the degree to grow on the designed sequence.

Small values, high-order zeros in an auxiliary scalar variable, and short
Bezout certificates are not exact Chow incidence statements.  Replacing
“small” by “zero” here would import the transcendence conclusion the
auxiliary-function argument is meant to prove.

There is also a dimensional warning.  A codimension-one hypersurface in the
ambient \(G_n\), of dimension \(2n-1\), is not the dimension-\(\le n\)
envelope required by Note 1603 when \(n>1\).  “Codimension-one compression”
there means cutting the natural radial closure from at least \(n+1\) down
to \(n\), not writing one arbitrary ambient equation.

## 5. Consequence for G3 and G4

The present implication graph is therefore

\[
 \text{G4 + G6 + real anchor}
 \Longrightarrow
 \text{Hermite--Pluecker arithmetic packet},               \tag{5.1}
\]

not the reverse implication.  The packet may eventually prove the anchored
algebraic-independence conclusion audited in Note 1724, but it does not
construct a fixed Chow point for a general minimal counterexample.

To obtain G3 by Northcott one still needs a genuinely new compression
theorem producing envelopes \(W_M\) with

\[
 \sup_M\deg W_M<\infty,\qquad
 \sup_M[\mathbf Q(\operatorname {Ch}(W_M)):\mathbf Q]<\infty,
 \qquad
 \sup_M h(\operatorname {Ch}(W_M))<\infty.                 \tag{5.2}
\]

For the designed sequence of Note 1605, the first inequality in (5.2)
already contradicts (2.2); proving it would therefore be the decisive new
theorem, not a consequence of the existing low-height packet.

No envelope theorem, algebraic-direction theorem, or case of Schanuel's
conjecture is claimed here.

## 6. Exact checker

tools/check-northcott-envelope-obstruction.py verifies the two independent
Northcott counterfamilies, the growth ledger for the economical Hermite
box, the designed-sampling degree lower bound, and the dependency direction
G4/G6 \(\to\) anchored packet rather than its converse.
