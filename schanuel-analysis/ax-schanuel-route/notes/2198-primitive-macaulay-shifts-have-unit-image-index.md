# Note 2198. Primitive Macaulay shifts have unit image index

## 1. A general saturation theorem

Let

\[
 F\in\mathbf Z[X_1,\ldots,X_s]
\]

be primitive, and let \(A\subset\mathbf N^s\) be any finite set of
distinct monomial shifts.  Form the coefficient matrix whose rows are

\[
 X^\alpha F,\qquad\alpha\in A,                       \tag{1.1}
\]

and whose columns contain the union of their complete monomial supports.
Call this matrix \(M_A(F)\).

Then

\[
 \boxed{\Delta_{|A|}(M_A(F))=1.}                     \tag{1.2}
\]

Indeed, for every prime \(p\), primitivity gives
\(F\bmod p\ne0\).  If a linear combination of the rows vanished modulo
\(p\), then

\[
 \left(\sum_{\alpha\in A}c_\alpha X^\alpha\right)F=0
 \quad\text{in }\mathbf F_p[X_1,\ldots,X_s].         \tag{1.3}
\]

The polynomial ring is a domain, so all \(c_\alpha=0\).  Hence the row
rank is \(|A|\) modulo every prime.  No prime divides every maximal minor,
which proves (1.2).

This theorem is valid for arbitrary Ferrers shapes; no consecutivity or
positivity is required.  Keeping the complete support is essential.

## 2. Cleared Cayley numerator

Let \(L_N=\operatorname{lcm}(1,3,\ldots,2N-1)\).  Clearing the common
denominator \((E+1)^{2N-1}\) in the truncated Cayley logarithm gives

\[
 C_N(E)=2\sum_{k=0}^{N-1}\frac{L_N}{2k+1}
 (E-1)^{2k+1}(E+1)^{2N-2k-2}.                       \tag{2.1}
\]

Let \(c_N=\operatorname{cont}C_N\) and
\(\widetilde C_N=C_N/c_N\).  By definition
\(\widetilde C_N\) is primitive.  For a primitive theta pair
\((Q,p)\), form the directional two-channel commutator

\[
 F_{N,Q,p}(X,Y)
 =Q\widetilde C_N(Y)-p\widetilde C_N(X).              \tag{2.2}
\]

After division by its complete scalar content, this is again primitive.
Therefore every complete monomial-shift packet of (2.2) has unit maximal
determinantal divisor by (1.2).

## 3. Conditional resolution of the image index

Combine (1.2) with Note 2196.  If the actual paired beta/Cayley coefficient
channels satisfy, after their already declared scalar-content removal,

\[
 QH_1-pH_0=M_A(F_{N,Q,p})                            \tag{3.1}
\]

with the complete monomial support retained, then

\[
 \boxed{J=1.}                                        \tag{3.2}
\]

This would be much stronger than the required
\(\log J<0.262747\,\ell m^2+o(m^2)\): the nested realization would have
no image-lattice cost at all.

Equation (3.1) is not automatic.  The reference interpolation determinant
may project away support columns, impose a degree box, or mix the shift
operators with center-jet columns.  Any such projection can destroy the
domain argument by creating boundary syzygies.  Thus the remaining task
is now sharply stated:

> **Complete-support embedding (CSE).** Embed a positive-density Ferrers
> family of the primitive directional Cayley polynomial (2.2) into the
> available conjugate-tuple exponent columns without deleting any monomial
> in the union of the shifted supports, while leaving enough complementary
> columns for the reference collision determinant.

CSE is a combinatorial degree-box and column-budget theorem.  If it holds,
the prime-sum estimate for \(J\) disappears entirely.

## 4. Verification

Run

```text
python tools/scan-note2198-cayley-macaulay-primitivity.py
```

The checker constructs representative exact cleared Cayley numerators through
\(N=5\), removes their complete scalar content, and verifies unit maximal
divisors for representative two-channel Macaulay packets.
