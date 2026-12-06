# The pure-power Serre jet has unit residual

## Exact triangular determinant

Let (L=QH) be the weight-six section of Notes 385--386.  Under the
hypothetical algebraic relation,

\[
L(b)=0,\qquad c=\mathcal D_6L(b)=\frac58\log864\ne0.
\]

Form the square jet matrix

\[
J_n=\left(\mathcal D^{(i)}(L^j)(b)\right)_{0\le i,j\le n},
\]

where each iterated Serre derivative uses the current modular weight.  The
connection terms have derivative order below their principal part.  Since
(L^j) has exact order (j),

\[
\mathcal D^{(i)}(L^j)(b)=0\quad(i<j)
\]

and

\[
\mathcal D^{(j)}(L^j)(b)=j!c^j.
\]

Thus (J_n) is lower triangular and

\[
\boxed{
\det J_n
=\prod_{j=0}^n j!c^j
=\left(\prod_{j=0}^n j!\right)
\left(\frac58\log864\right)^{n(n+1)/2}.
}
\]

The identity is independent of every higher Taylor coefficient of (L).
It is checked symbolically through (n=5) in
`check-power-jet-determinant.py`; the triangular argument proves it for
all (n).

## No residual arithmetic gain

After dividing out the universal factorial and simple-zero factors, the
residual determinant is exactly (1).  Hence repeated powers of the
theta-assisted section reproduce the ordinary confluent Vandermonde
content and no more.

This is the one-variable analogue of the pure-Tate/unit-residual
phenomena in Notes 319, 326, and 362.  The exact nonzero Serre pivot is
useful for certifying rank, but its repetitions cannot supply a positive
adelic defect.

**THEOREM.** The Hermite jet of
(1,L,\ldots,L^n) has no curve-specific or theta-specific residual after
universal simple-zero content is removed.

**BARRIER.** The revised target at the end of Note 386 cannot be met by
the pure power packet alone.

## What a useful multilevel packet must change

Replace (L^j) by sections

\[
M_jL^j
\]

in distinct Eisenstein weights.  If every carrier (M_j) is nonzero at
(b), the diagonal merely becomes

\[
j!M_j(b)c^j;
\]

so scalar carriers only append their endpoint product.  A genuine gain
requires at least one of the following:

1. a non-split Rankin--Cohen/Serre transition mixing adjacent (j)'s;
2. an integral divided theta operator whose finite index is not matched by
   its endpoint norm;
3. a multi-place packet in which the carrier vanishes at different
   conjugate endpoints while the total jet remains full rank.

The first option is now the narrowest: compute the integral Smith form and
archimedean Gram determinant of Rankin--Cohen brackets between the
normalized Eisenstein directions of Note 378 and the ordered section
(L^j).  Any diagonal or tensor-product answer will again have unit
residual; only a genuinely off-diagonal bracket can advance the proof.
