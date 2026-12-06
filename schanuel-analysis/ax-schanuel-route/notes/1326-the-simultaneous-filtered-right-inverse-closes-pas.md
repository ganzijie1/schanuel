# The simultaneous filtered right inverse closes PAS

> **CONDITIONAL ONLY (Note 1328).**  The operator-norm argument in this
> note is valid for a simultaneous right inverse once that inverse lies in
> the chosen global source staircase.  At \(L=2s+1\), however, the stable
> all-height inverse of Note 1274 needs source width
> \(B_s=s^2+3s+1\) and is not globally available.  Thus this note does not
> repair the false assembly in Note 1322 and does not prove PAS at critical
> width.

## 1. Do not multiply the norms of separately chosen lifts

The apparent remaining loss in Note 1323 came from imagining that one
first constructs \(2s-1\) corrected tail columns and then performs a
generic inverse on their quotient matrix.  That would multiply a local
\(\exp(O(s^2))\) bound by the tail length in the exponent.

This is not the construction of Note 1274.  Its decreasing-activation
back substitution is one linear right inverse

\[
                \mathcal R_s:Y_s\longrightarrow V_s               \tag{1.1}
\]

on the complete finite obstruction space.  Applying it to the different
standard basis vectors merely reads different columns of the same
operator.  The terminal rational-sector inverse is also applied once to
the complete obstruction board, as stressed in Notes 1282 and 1286.

The current endpoint tail is appended to this filtered system by
Note 1324.  Its first-depth flag is the activation flag, so its simultaneous
right inverse is the corresponding terminal block of (1.1).  Note 1325's
common Toeplitz unit is the matrix of this block in the selected tail
coordinates; it is not a second unrelated inverse.

## 2. Distinguished-embedding column bound

Use the coefficient \(\ell^1\)-norm at the real embedding
\(\alpha=\log2\log3\).  Every path entry in (1.1), before expansion, is a
word in

\[
 {t\over e^t-1},\quad {e^t-1\over t},\quad
 {e^{tw^2}-1\over tw^2},\quad 1+tw,\quad2+tw,     \tag{2.1}
\]

followed by the fixed radial, logarithmic, and Newton changes.
Note 1286 proves that the collected exponent and the truncation order are
both \(O(s^2)\); the number of formal branches contributes only
\(\exp(O(s))\).

Choose once and for all a sufficiently small complex polydisk on which
the units and the inverses required in (2.1) are holomorphic and bounded.
Cauchy's estimate, followed by conversion from the fixed weighted norm to
the ordinary coefficient norm through order \(O(s^2)\), gives uniformly
for every column

\[
              \log\|\mathcal R_s e_\lambda\|_1
              \le C_\alpha s^2.                  \tag{2.2}
\]

The denominator estimate \(O(s^2\log s)\) in Note 1286 is not present in
(2.2): rational denominators do not enlarge the actual complex
coefficient at the distinguished embedding.

The terminal active chart has only \(4s\) columns with entries
\(\exp(O(s))\) and determinant \(\pm1\).  Hadamard therefore gives
\(\exp(O(s^2))\) for its inverse, exactly as in Note 1323.  Thus it is
already included in (2.2).

## 3. Uniform columns give a uniform operator

For the coefficient \(\ell^1\)-norm,

\[
 \|\mathcal R_s y\|_1
 \le\left(\max_\lambda\|\mathcal R_s e_\lambda\|_1\right)\|y\|_1. \tag{3.1}
\]

Equivalently, one may use the sum of column norms; the dimension of every
old/current obstruction board is polynomial in \(s\), so this changes the
logarithmic bound only by \(O(\log s)\).  Combining with (2.2),

\[
                         \|\mathcal R_s\|_{1\to1}
                         \le\exp(C_\alpha s^2).     \tag{3.2}
\]

This is the point that removes the fictitious extra factor \(2s-1\):
one applies the simultaneous operator once to the complete endpoint
residual.

## 4. Pointed normalization

After the faithfully flat change \(\alpha=\beta^2\), Note 1314 changes the
depth basis to the translated amplitude coordinate
\(\eta=\xi-\beta\).  This source change is triangular with binomial
coefficients in a prefix of length \(O(s)\), hence has norm
\(\exp(O_\alpha(s))\).  Replacing one terminal coefficient functional by
the anchor at \(\eta=-\beta\) contributes the nonzero scalar
\((-\beta)^m\), with \(m=O(s)\); normalizing it to one again costs only
\(\exp(O_\alpha(s))\).

Feed this pointed terminal datum into the simultaneous filtered inverse
(1.1), including the old/current endpoint block of Note 1324.  Equations
(3.2) and the preceding normalization give an actual source vector
\(\widetilde P_s\) over
\(\mathbf Q(\beta)\).

Quantitative descent to \(\mathbf Q(\alpha)\) does not require a Bezout
cofactor estimate.  Conjugation \(\beta\mapsto-\beta\) preserves the
original old/current equations and the anchor value one.  Hence

\[
             P_s={\widetilde P_s(\beta)+
                        \widetilde P_s(-\beta)\over2}              \tag{4.1}
\]

has coefficients in \(\mathbf Q(\alpha)\), satisfies the same equations,
and still has anchor value one.  Every Laurent power of \(\beta\) occurring
in the construction has exponent \(O(s^2)\); at the fixed two embeddings
\(\pm\beta\), taking the trace changes the logarithmic norm by only
\(O_\alpha(s^2)\).  Thus

\[
 A_sP_s=0,\qquad P_s(0,0,1,1)=1,\qquad
                         \log\|P_s\|_1=O_\alpha(s^2).              \tag{4.2}
\]

All source changes used above preserve the predeclared lower staircase
\(\Lambda_{2s+1}\); this is the finite-prefix property used in
Notes 1274 and 1314.

Thus the POINTED ACYCLIC SPLITTING target of Note 1323 holds.

## 5. Relation to the common Toeplitz unit

In the selected separated-tail coordinates, (3.2) implies in particular

\[
 \log\|U_s\|_1+\log\|U_s^{-1}\|_1=O_\alpha(s^2).  \tag{5.1}
\]

An explicit scalar formula for \(U_s(z)\) remains useful for compression
and for extension to several centers, but it is no longer required for
the one-center Jensen contradiction.  The exact Toeplitz computations of
Note 1325 are an independent check that the simultaneous operator has not
silently been replaced by unrelated columnwise inverses.
