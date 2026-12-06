# Confluence and Ferrers multiplicity alone cannot reverse the Cauchy deficit

The `log(6)/6` loss in Note 2348 is not an artifact of using one jet at each
node.  The full confluent Cauchy determinant has the same sign for every
nonzero multiplicity profile.

Let the `x`-nodes have multiplicities `r_i` and the `z`-nodes multiplicities
`s_j`, with equal total size.  For the normalized derivative matrix of the
kernel `(x-z)^(-1)`, the exact double-alternant formula is
\[
 |\det C_{\rm conf}|=
 {\displaystyle
  \prod_{i<k}|x_k-x_i|^{r_ir_k}
  \prod_{j<\ell}|z_\ell-z_j|^{s_js_\ell}
  \over\displaystyle
  \prod_{i,j}|x_i-z_j|^{r_is_j}}.                   \tag{1}
\]
The binomial factors produced by the normalized mixed derivatives cancel
inside this determinant formula.

## 1. Positive tail-energy form

For exponential nodes, retain only the leading logarithmic exponents.  If
`L=sum r_i=sum s_j`, the base-2 part of denominator minus Vandermonde energy
is
\[
 L\sum_k k r_k-\sum_{i<k}k r_ir_k
 =\boxed{\sum_k k r_k\sum_{i\ge k}r_i}.             \tag{2}
\]
The base-3 part is similarly
\[
 \boxed{\sum_\ell \ell s_\ell\sum_{j\ge\ell}s_j}. \tag{3}
\]
Both are strictly positive for every nonempty multiplicity profile.
For the uniform square `r_i=s_i=1`, each equals
\[
 {M(M+1)(M+2)\over6},                               \tag{4}
\]
recovering the cubic coefficient in Note 2348.

## 2. Consequence

Ordinary Hermite confluence, repeated nodes, or a different positive Ferrers
multiplicity profile can redistribute the Cauchy loss but cannot reverse its
sign.  Concentrating multiplicity at fewer nodes reduces the geometric
node cost only by replacing it with the factorial/divided-power cost of high
jets; Note 2338 already shows why that cost must be included.

Therefore the needed improvement cannot come from a bare confluent Cauchy
determinant.  It must use a genuine chain-level quotient.  In the present
route that quotient is specified by Notes 2341--2342:

- retain the two single-period edge columns;
- identify their mixed boundary with the cusp Tate-square column;
- remove the resulting contractible square before taking the Fitting minor.

Only such a quotient changes the denominator incidence in (1); multiplicity
changes alone leave the positive tail forms (2)--(3).

The next finite calculation is therefore the Schur complement of one
Legendre/flattening square inside a confluent Cauchy block, followed by an
exact comparison of its Fitting minor with (1).

Checker: `tools/check-note2349-confluent-cauchy-positive-deficit.py`.
