# Global Pascal coupling makes a cross-sheet core, but loses the augmented sign and worsens primitive energy

Note 2305 identifies cross-sheet common content as the missing Catalan
feature.  The most direct implementation is a global rectangular Pascal
compression.  It succeeds at coupling the rational core, but fails both the
bordered sign test and the primitive-energy test.

## 1. Coupled core

On each of `L` rational sheets retain `r+q` raw Laurent columns and `r`
rows.  Their direct sum is a rectangular matrix
\[
 K_{\rm raw}\in M_{Lr,L(r+q)}(\mathbb Q).             \tag{1}
\]
Let
\[
 P_{ij}={i\choose j}\quad(i\ge j),\qquad P_{ij}=0\quad(i<j) \tag{2}
\]
be the `L(r+q) by Lr` rectangular Pascal matrix, and set
\[
 K_{\rm coup}=K_{\rm raw}P.                           \tag{3}
\]
Every final column now contains several sheet labels, so this is genuinely
different from the block-diagonal arrowhead of Note 2304.

The Pascal matrix is totally nonnegative.  Cauchy--Binet expands (3) into
products of a Pascal maximal minor and generalized Laurent minors on the
sheets.  With compatible exponent and sheet ordering, all nonzero terms in
the **core** have one sign; at least the block-selection term is nonzero.
Hence
\[
 \det K_{\rm coup}\ne0.                               \tag{4}
\]
Exact checks confirm (4) for the four-sheet packet through `r=3,q=2`.

## 2. The period-border sign is not preserved

The evaluated full determinant also contains a top period row and a left
border column.  Its raw maximal minors no longer have one orientation.
Already for `r=q=1`, exact augmented minors include
\[
 \det X_{\{0,1,2,6\}}={223\over165888}>0,
 \qquad
 \det X_{\{0,1,2,4\}}=-{223\over55296}<0.             \tag{5}
\]
Thus total positivity of `P` proves core nonvanishing but cannot prove
evaluated bordered nonvanishing: Cauchy--Binet permits cancellation between
the two signs.  A valid coupling needs a border-compatible oriented-matroid
condition, not merely a totally positive core transition.

## 3. Primitive energy is worse even before solving the sign problem

For the standard four rational sheets, consecutive local exponents, and
global Pascal compression, exact primitive linear forms were computed from
\[
 A=\det K_{\rm coup},\qquad
 B=-Aq^tP(K_{\rm coup})^{-1}p.                         \tag{6}
\]
For one redundant column per sheet,
\[
 {1\over r^2}\log|A'(\log2\log3)+B'|
 =17.02,15.88,15.12,14.32,14.41,13.76                 \tag{7}
\]
for `r=1,...,6`.  Two or three redundant columns are still worse.  Hence
this coupling does not create the required common content; it mixes the
sheet denominators without cancelling them.

## 4. Corrected CSCT target

The cross-sheet content theorem must require two simultaneous properties:

1. **bordered orientation:** every surviving augmented raw minor has one
   sign, so evaluated nonvanishing survives Cauchy--Binet;
2. **arithmetic saturation surplus:** the coupled evaluated maximal-minor
   ideal has a quadratic common divisor beyond all endpoint denominators.

A global Pascal matrix satisfies neither jointly.  The next viable module
must be sheet-local at its boundary but share an interior Fourier/Pascal
quotient.  This suggests a two-stage transition: block-diagonal unitriangular
boundary columns followed by a common interior augmentation quotient, rather
than one global compression acting on every column.

Checker: `tools/check-note2306-global-pascal-coupling.py`.
