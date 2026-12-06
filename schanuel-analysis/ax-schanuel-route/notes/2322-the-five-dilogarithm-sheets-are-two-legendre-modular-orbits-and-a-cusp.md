# The five dilogarithm sheets are two Legendre modular orbits and a cusp

The five-term identity used in Notes 2257--2264 is not an arbitrary list of
rational arguments.  It is organized by the `S_3` symmetry of the Legendre
family
\[
 E_\lambda:y^2=x(x-1)(x-\lambda).                    \tag{1}
\]

## 1. Exact orbit decomposition

The six cross-ratio transforms are
\[
 \lambda,\ 1-\lambda,\ 1/\lambda,\ 1/(1-\lambda),\
 \lambda/(\lambda-1),\ (\lambda-1)/\lambda.          \tag{2}
\]
They give
\[
 \mathcal O(2)=\{2,-1,1/2\},                         \tag{3}
\]
\[
 \mathcal O(3)=\{3,-2,1/3,-1/2,3/2,2/3\}.           \tag{4}
\]
Consequently the nontrivial sheets in
\[
 \log2\log3=2\operatorname {Li}_2(1)
 +\operatorname {Li}_2(1/3)-\operatorname {Li}_2(2/3)
 +2\operatorname {Li}_2(-1/2)-2\operatorname {Li}_2(1/2) \tag{5}
\]
split as follows:

* `1/3,2/3,-1/2` lie in the single orbit `O(3)`;
* `1/2` lies in `O(2)`;
* `1` is the degenerate cusp.

The corresponding `j`-invariants are
\[
 j(\mathcal O(2))=1728,
 \qquad j(\mathcal O(3))={21952\over9}.               \tag{6}
\]

## 2. Hasse factors are orbit-covariant

For `m=(p-1)/2`, the Hasse polynomial is
\[
 H_p(\lambda)=\sum_{k=0}^m{m\choose k}^2\lambda^k.   \tag{7}
\]
The transformations (2) multiply (7) by explicit nonzero powers of
`lambda`, `1-lambda`, and signs.  Therefore Hasse vanishing is constant on
each orbit.  This was checked for every prime below 200 on both orbits.

The CM orbit has an additional exact identity in the `lambda=-1` chart:
\[
 Q_n(-1)=\sum_{k=0}^n(-1)^k{n\choose k}^2
 =\begin{cases}
 0,&n\text{ odd},\\
 (-1)^{n/2}{n\choose n/2},&n\text{ even}.
 \end{cases}                                         \tag{8}
\]
For primes `p=3 mod 4`, the middle order `(p-1)/2` is odd, so the
supersingular zero is exact in this modular chart.  Transforming back to
`lambda=2` turns the exact zero into the half-slope divisibility observed in
Note 2320.

## 3. Consequence for the arithmetic-zero search

Note 2314 rules out finite rational confluence of four three-sheet cross
kernels.  It does **not** rule out an orbit-covariant Hasse--Witt coupling.
Equations (3)--(8) supply a different architecture:

1. couple the three `O(3)` dilogarithm sheets before specialization, using
   their common Hasse factor;
2. use the exact parity zero in the `O(2)` CM chart;
3. attach the `Li_2(1)` cusp only after the two modular blocks have been
   reduced;
4. descend through the `S_3` transition matrices while retaining their
   prime content.

This is the first modular explanation for why precisely the sheets in (5)
occur together.  The next determinant target is an `S_3`-equivariant
two-block Hermite matrix, rather than another scalar Padé or confluent cross
kernel.

Checker: `tools/check-note2322-legendre-orbits-of-five-dilog-sheets.py`.

