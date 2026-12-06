# Note 2129. Norm homogenization turns a polynomial log relation into a labelled Veronese hyperplane

## 1. Why the November 2026 conjugate-tuple determinant matters

Chudnovsky--Chudnovsky, arXiv:2611.39117, make every complex embedding
analytically good by replacing powers of one torus point with products of
independent conjugate tuples.  At every embedding their logarithm vectors
have the labelled form

\[
 Y_c=Y^0_{\mu(c)}+s_cL,\qquad s_c\in\mathbf Z,                \tag{1.1}
\]

with only (O(Q^{\rho-1})) labels among (Q^\rho) centers.  Their exact
linear forms vanish on (L), so within one label every row is reduced to
the same one-parameter logarithmic curve.  This repairs the field-norm
loss caused by having only one small embedding.

For Schanuel, however, the hypothetical relation is polynomial rather than
linear.  This note gives the exact algebraic operation that makes it linear
without losing the labelled-center collapse.

## 2. First descend the coefficients to (\mathbf Q)

Suppose

\[
 F(L_1,\ldots,L_n)=0,qquad F\in K[X_1,\ldots,X_n]\setminus0, \tag{2.1}
\]

where (K/\mathbf Q) is finite.  Define the coefficient norm

\[
 P(X)=\prod_{\sigma:K\hookrightarrow\overline{\mathbf Q}}
       \sigma(F)(X).                                         \tag{2.2}
\]

After passing to a normal closure if necessary, (P\in\mathbf Q[X]),
(P\ne0), and

\[
 P(L)=0                                                     \tag{2.3}
\]

because the identity factor vanishes.  Thus the weak Schanuel problem for
logarithms loses nothing by assuming that the relation has rational
coefficients.  This is essential: the same coefficient vector then survives
every number-field embedding of an interpolation determinant.

## 3. Homogenization supplies all integer returns

Let (d=\deg P) and put

\[
 \widetilde P(X_0,X_1,\ldots,X_n)
 =X_0^dP(X_1/X_0,\ldots,X_n/X_0).                            \tag{3.1}
\]

Then

\[
 \boxed{\widetilde P(s,sL_1,\ldots,sL_n)=0}                 \tag{3.2}
\]

for every (s\in\mathbf C), since the left side is
(s^dP(L)).  Let

\[
 v_d(Z)=(Z^\alpha)_{|\alpha|=d},qquad
 N_d=\binom{n+d}{d}.                                        \tag{3.3}
\]

If (p=(p_\alpha)in\mathbf Q^{N_d}\) is the coefficient vector of
\(\widetilde P\), then (3.2) is the exact linear relation

\[
 \boxed{p\cdot v_d(s,sL)=0\quad\text{for every }s.}          \tag{3.4}
\]

One polynomial relation has therefore become one rational hyperplane
containing the entire Veronese image of the dilation line through
((1,L)).

## 4. Compatibility with conjugate-tuple labels

Use the labelled decomposition (1.1).  Relative to its label representative,

\[
 Y_c-Y^0_{\mu(c)}=s_cL.                                     \tag{4.1}
\]

Consequently every center satisfies

\[
 \boxed{
 p\cdot v_d\bigl(s_c,Y_c-Y^0_{\mu(c)}\bigr)=0.}             \tag{4.2}
\]

This is exactly the nonlinear analogue of the cancellation
\(\ell_i^*(s_cL)=0\) used in Lemma 12.1 of arXiv:2611.39117.  Translation
by (Y^0_\mu) no longer destroys homogeneity because the Veronese coordinate
is taken on the *label-relative increment*.

Thus two former obstructions are removed simultaneously:

1. coefficient conjugation is removed by the norm (2.2);
2. affine label translations are removed by the relative coordinate (4.1).

## 5. The precise new interpolation theorem

What is not automatic is arithmeticity.  Absolute logarithmic monomials
((sL)^\alpha) are transcendental and cannot simply be placed as entries
of an algebraic determinant.  The linear-form construction avoids this by
using rational additive centers and truncated logarithms with rational
coefficients.

The required replacement is the following.

**Labelled Veronese logarithmic interpolation (LVLI).**  Construct a jet
matrix with algebraic entries at conjugate-tuple centers such that, after
analytic rewriting at every embedding, its row functions depend on

\[
 v_d\bigl(s_c,s_cL+\log(1+t)\bigr)                           \tag{5.1}
\]

only through label-relative coordinates; the coefficient vector (p)
must annihilate their constant terms by (3.4).  The matrix must retain:

1. uniform jet surjectivity/nonvanishing for separated torus characters;
2. finite-place denominator bounds for truncated logarithms;
3. a labelled collision estimate strong enough to beat the field norm;
4. no more than (O(Q^{\rho-1})) labels at every embedding.

The first item is geometrically plausible from the same function-field
curve inequality/Ax--Schanuel mechanism, but items 2 and 3 require a new
arithmetic chart: expanding (5.1) around (s_cL) introduces lower-degree
monomials in (L), which are not algebraic coefficients.

## 6. Exact status of the bridge

The conjugate-tuple determinant does not itself prove LGSL: its additive
coordinates are rational approximations to *linear* logarithmic forms.
Replacing those forms by Veronese monomials without rebuilding the
arithmetic chart would make the determinant transcendental and invalidate
the norm lower bound.

Nevertheless, (4.2) is a real advance over the single-center ideal packet
of Notes 2125--2126.  It produces exact returns at all labelled centers and
all embeddings, rather than one common zero at one complex place.  LVLI is
now a concrete interpolation theorem, not an unspecified propagation
principle.  If LVLI has a strict determinant margin, it supplies LGSL; the
Ax--Schanuel closure of Notes 2111--2121 then converts LGSL into the weak
Schanuel statement for logarithms.

Run: `python tools/check-note2129-norm-homogeneous-veronese.py`

## References

- G. V. Chudnovsky and D. V. Chudnovsky, *Linear forms in logarithms of
  algebraic numbers and the rank of conjugate tuples*, arXiv:2611.39117,
  especially Sections 10--13 and Lemma 12.1.
- G. V. Chudnovsky, *Linear forms in logarithms of rational numbers: an
  ineffective measure with the best possible exponent*, arXiv:2611.30820,
  especially Sections 3, 6--8.

