# Anisotropic and small Ferrers Gram shapes do not reverse primitive growth

Note 2313 used only the diagonal functions with exponent pairs `(i,i)`.
Two broader exact scans test whether that symmetry was responsible for the
quadratic denominator loss.

## 1. Anisotropic paths

For exponent pairs `(a_i,b_i)`, use
\[
 F_i(t,u)=[1-(1-t)^{a_i}][1-(1-u)^{b_i}].             \tag{1}
\]
The same Gram argument gives a strictly positive Schur residual with a
unique `log2 log3` corner.  Exact reduced primitive forms were computed for
\[
 (a_i,b_i)=(i,\lceil si\rceil),\qquad
 s\in\{1/3,1/2,2/3,1,3/2,2,3\},                     \tag{2}
\]
through ten functions.  Small slopes delay the growth, but do not reverse
it.  For the best audited slope `s=1/3`,
\[
 \log|Q_nc-P_n|=-1.257,-0.106,2.559,15.363,\ldots,132.170. \tag{3}
\]

## 2. Complete small Ferrers audit in the monomial model

For every Ferrers partition `lambda` of size at most 15, take the monomials
\[
 t^a u^b,\qquad 1\le a\le\ell(\lambda),\quad
 1\le b\le\lambda_a.                                 \tag{4}
\]
Their Gram matrix for `dt du/(tu)` is positive, has the same unique target
corner, and is rational off that corner.  Every partition was enumerated,
with exact inversion, denominator reduction, and primitive evaluation.

The best values at sizes 6, 9, 12, and 15 are respectively
\[
\begin{array}{c|c|c}
 |\lambda|&\lambda&\log|Q_\lambda c-P_\lambda|\\\hline
 6&(3,3)&-1.2327\\
 9&(3,3,3)&-0.5353\\
 12&(3,3,3,3)&1.8744\\
 15&(5,5,5)&4.1499.
\end{array}                                           \tag{5}
\]
The best shape is not always rectangular, but no continuing negative
corridor appears.  The preferred aspect ratio gives more degree to the
`1/3` endpoint, as expected from its weaker real-place contraction.

This is a bounded exclusion only.  Its useful consequence is that the next
step should exploit the exact nested-space structure instead of enlarging
the catalog: Ferrers projections admit a Padé-increment decomposition, proved
in Note 2316.

Scanners:
`tools/scan-note2315-anisotropic-gram-paths.py` and
`tools/scan-note2315-ferrers-monomial-gram.py`.

