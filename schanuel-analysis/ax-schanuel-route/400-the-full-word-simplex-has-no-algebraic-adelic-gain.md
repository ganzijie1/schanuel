# The full word simplex has no algebraic adelic gain

## The apparent contraction is a rational rescaling

Note 399 found the target normalization

\[
 z=\frac{F^2}{Q^2}=\frac9{100},
 \qquad
 (zH)'(b)=\frac{3\log864}{50}<1.
\]

The inequality is useful for local complex analysis, but (z) is rational.
With the standard normalized absolute values,

\[
 \log|z|_\infty
 +\log|z|_2+\log|z|_3+\log|z|_5=0.
\]

Indeed,

\[
 v_2(z)=-2,\qquad v_3(z)=2,\qquad v_5(z)=-2.
\]

Therefore the factor (z^{E_m}) contributes exactly zero to an adelic
degree.  Its complex contraction is paid back at the finite places.  This
is the full-simplex version of the factor-(16) cancellation in Notes
395--396.

## The ordered-word flag is integrally saturated

Assume the test relation (q\in\mathbf Q), and write it in lowest terms as
(q=a/d), with (d>0).  Clearing denominators gives

\[
 h=d(2A^2-AB)-a\in\mathbf Z[A,B].
\]

Its coefficient content is

\[
 \gcd(2d,d,a)=1.
\]

Thus (h) is primitive.  Since (\mathbf Z[\lambda,A,B]) is a UFD, every
power ((h^s)) is saturated with respect to nonzero integers: if
(N P\in(h^s)) for (N\in\mathbf Z\setminus\{0\}), Gauss's lemma and
(\gcd(N,h)=1) imply (P\in(h^s)).

Consequently every quotient

\[
 \frac{(h^s)\cap R_{\le m}}{(h^{s+1})\cap R_{\le m}}
\]

is torsion-free over (\mathbf Z).  The full ordered-word (h)-adic flag
therefore has unit Smith content.  Its quartic exponent (E_m) creates
multiplicity but no hidden nonunit finite-place determinant.

The rational product formula and primitivity checks are recorded in
`check-ordered-word-adelic-neutrality.py`.

## Consequence for the Ax--Schanuel bridge

After removing the rational normalization, the length-lowering derivative
is

\[
 H'(b)=\frac23\log864,
\]

whose complex absolute value is greater than one.  The full ordered-word
simplex fixes the dimensional defect identified in Note 399, but its
principal (H)-adic lattice supplies no finite cofactor capable of paying
for this expansion.

**THEOREM.** Algebraic rescaling by (F^2/Q^2) and passage from the single
word to the full ordered-word simplex produce zero net algebraic adelic
gain: the former is product-formula neutral and the latter is integrally
saturated.

This does not rule out a determinant using genuinely p-adic logarithmic
periods, nontrivial Eisenstein extension lattices, or an analytic Green
kernel.  It rules out treating the local number (3\log864/50<1) as the
missing global contraction.

**REVISED LIVE TARGET.** The next packet must contribute a nontrivial
finite-place cofactor not arising from rational rescaling or from the
principal (H)-adic word filtration.  Concretely, one must couple the full
cubic Hilbert packet to an integral Eisenstein/syntomic extension whose
graded quotients have growing nonunit Smith content, and compare that
content with the archimedean (H')^{E_m} term.  Without such a cofactor,
the multiplicity can force no adelic determinant vanishing and hence no
formal curve to which Ax--Schanuel applies.
