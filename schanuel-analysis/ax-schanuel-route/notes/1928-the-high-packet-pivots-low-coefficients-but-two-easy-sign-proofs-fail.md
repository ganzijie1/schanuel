# Note 1928. The high packet pivots low coefficients, but two easy sign proofs fail

## 1. Stable low-coefficient pivots

Use the scalar beta-image basis of Note 1923,

\[
 c_r={P(r)\over(r+7N+1)_{52N}},
 \qquad P(r)=\sum_{j=0}^{48N-1}p_jr^j.                \tag{1.1}
\]

Restrict the endpoint equations to the high \(4N\)-row factorial packet.
Exact row reduction over each of

\[
 1000003,qquad1000033,qquad1000037                 \tag{1.2}
\]

gives, at \(N=1,2,3\), the pivot columns

\[
 \boxed{0,1,\ldots,4N-1.}                            \tag{1.3}
\]

Thus the high packet consistently solves for the lowest \(4N\)
coefficients of \(P\), leaving \(44N\) free coefficients for the low
endpoint packet.  This is compatible with the four-channel Gosper
decomposition of Note 1926 and identifies the desired all-scale lemma:

> The high factorial functionals are injective on
> \(\operatorname {Pol}_{<4N}\).

The modular scans are evidence for this lemma, not its proof.

## 2. A single last Cauchy--Binet term is not an all-scale proof

For \(N=1\), the last consecutive Cauchy--Binet configuration contributes
more in absolute value than the sum of all other configurations; this
explains the first-scale nonvanishing.  The phenomenon does not persist in
the stronger form needed for an all-scale argument.

At \(N=4\), let

\[
 R_*=(L-g+1,\ldots,L),\qquad
 R'= (L-g,R_{*,2},\ldots,R_{*,g}).                    \tag{2.1}
\]

Using the exact factorial--Vandermonde determinant of Note 1911 and the
beta denominators, direct integer comparison gives

\[
 \boxed{|T(R')|>|T(R_*)|.}                            \tag{2.2}
\]

So the last configuration is not even the largest term from \(N=4\)
onward.  Any proof must use cancellation or structured elimination, not
one-term domination.

## 3. The naive Chebyshev-system shortcut is also false

A tempting sign-change proof would assert that

\[
 f_j(t)=\sum_{r=1}^{59N}{r^jt^r\over(r+7N+1)_{52N}},
 \qquad0\le j<4N,                                    \tag{3.1}
\]

forms an extended Chebyshev system on \(( -\infty,0)\).  In logarithmic
coordinate \(t=-e^x\), its order-four Wronskian at \(N=1\) is the Hankel
determinant

\[
 W_4(x)=\det\left(
 \sum_{r=1}^{59}{(-1)^rr^{i+j}e^{rx}\over(r+8)_{52}}
 \right)_{0\le i,j<4}.                               \tag{3.2}
\]

Exact rational evaluation gives

\[
 \boxed{W_4(0)>0,qquad W_4(\log2)<0.}                \tag{3.3}
\]

Hence this family is not an ECT-system on the whole negative half-line.
The positive-measure sign-change theorem cannot by itself prove the high
pivot lemma.

## 4. Revised target

The remaining viable mechanisms are now narrower:

1. use the four-channel Gosper formula to prove the high pivot lemma by a
   finite boundary-state resultant;
2. eliminate those \(4N\) low coefficients and prove the residual
   \(44N\)-square nested Cauchy determinant nonzero;
3. equivalently, prove the scalar pivots of the six-state displacement
   elimination from Note 1927.

The last-term and global-ECT shortcuts are rigorously excluded, preventing
another return to already failed positivity arguments.

Run

    python tools/check-note1928-high-pivot-obstructions.py

