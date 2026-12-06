# Local archimedean compression does not yet give a global pointed splitting

## 1. The distinguished norm is cheaper than arithmetic height

Fix the real embedding determined by

\[
                 \alpha=\log 2\,\log 3>0.
\]

The units occurring in the split Hermite--Koszul back substitution are

\[
 E(t)={t\over e^t-1},\qquad 1+tw,\qquad 2+tw,
 \qquad H_1(tw^2)={e^{tw^2}-1\over tw^2}.          \tag{1.1}
\]

On one fixed sufficiently small bidisk, all four functions and the
necessary inverses are bounded.  If a collected path uses powers at most
\(h=O(s^2)\) and is truncated at total order
\(M\le J_s=O(s^2)\), Cauchy's estimate gives

\[
 \log^+\|[\hbox{truncation}]\|_1=O(h+M)=O(s^2).   \tag{1.2}
\]

This estimate is for the actual complex coefficients.  The
\(O(s^2\log s)\) bound in Note 1286 also pays for a common rational
denominator and therefore is not the correct cost in the one-embedding
Jensen inequality.

The substitutions \(t=\log(1+T)\), the fixed radial changes, and the
Newton changes are compositions of analytic germs on a smaller fixed
polydisk.  Their powers and truncation orders are again \(O(s^2)\), so
the same Cauchy argument retains (1.2).  Powers of the fixed number
\(\alpha\) add only \(O_\alpha(s^2)\).

## 2. The terminal rational chart also has quadratic complex cost

The complete active chart has \(4s\) columns and degree at most \(4s+1\).
Every coefficient of

\[
 x^a(1+x)^{D-a},\qquad
 x^D((1+x)(2+x))^r,
 \qquad x^{D-1}((1+x)(2+x))^r                    \tag{2.1}
\]

is at most \(\exp(O(s))\).  Its determinant is \(\pm1\) by Note 1079.
Hence Hadamard's inequality applied to every \((4s-1)\)-minor gives

\[
                  \log\|A_s^{-1}\|_\infty=O(s^2). \tag{2.2}
\]

Low sparse sectors use Pascal unitriangular matrices of order \(O(s)\)
and obey the same (in fact smaller) estimate.  Thus one application of
the terminal sparse right inverse costs only \(\exp(O(s^2))\) at the
distinguished embedding.

At the separated critical width \(L=2s+1\), the current quotient has
\(a=0,b=1,c=2s-1\).  FACE-1 is absent, the FACE-2 part is the exceptional
unit, and the remaining tail has order \(O(s)\) with entries
\(\exp(O(s\log s))\).  Its inverse has logarithmic norm
\(O(s^2\log s)\) by a crude minor bound, and \(O(s^2)\) after the common
factorial/Stirling row normalizations used in the endpoint chart.  The
pointed amplitude factor is a power of the fixed nonzero
\(\beta=\sqrt\alpha\) of degree \(O(s)\), so anchor normalization itself
costs only \(O_\alpha(s)\).

Consequently every individual corrected local lift and every normalized
critical quotient operation admits distinguished norm

\[
                         \exp(O_\alpha(s^2)).      \tag{2.3}
\]

## 3. Why the 1/64 margin is not by itself a theorem

Let \(n\) be arbitrarily large and consider the one-row integral matrix

\[
 A=(1,0,\ldots,0,-M),\qquad \ell(x)=x_n.          \tag{3.1}
\]

The anchor is nonzero on \(\ker A\), the augmented maximal minors generate
the unit ideal, and the constraint/source ratio tends to zero.
Nevertheless every solution of

\[
                         Ax=0,\qquad\ell(x)=1       \tag{3.2}
\]

has \(x_1=M\).  Adding unused kernel coordinates does not divide the
pointed height by the kernel dimension.  Thus neither a primitive anchor
cofactor nor the asymptotic ratio \(1/64\) proves the desired leading
constant without a nonconcentration or splitting statement.

There is also a small counting correction.  The full box has

\[
 C_L=(L+1)^2(2L+1)^2,
\]

whereas the actual predeclared staircase has

\[
 |\Lambda_L|=C_L-\Delta_L,\qquad \Delta_L=O(L^2). \tag{3.3}
\]

Therefore the ratio in Note 1322 still tends to \(1/64\), but it must be
stated for \(\Lambda_L\), not for the untrimmed box.

## 4. The exact remaining operator theorem

Let \(A_s\) be the complete old/current divided-radial map on the actual
staircase \(\Lambda_{2s+1}\), and let \(\ell_s\) be the rational anchor.
The proved rank theorem says that

\[
 A_sP=0,\qquad \ell_s(P)=1                       \tag{4.1}
\]

is solvable over \(\mathbf Q(\alpha)\).  What is still needed is the
stronger constructive assertion:

> **POINTED ACYCLIC SPLITTING (PAS).**  The local acyclic right inverses of
> Notes 1273--1274, the critical quotient projection of Notes 1289--1314,
> and the anchor normalization can be chosen compatibly on the complete
> old-row filtration so that their composite produces a solution of (4.1)
> with
> \[
>                     \log\|P\|_1=O_\alpha(s^2). \tag{4.2}
> \]

Sections 1--2 prove the required norm bound for every named local factor.
The unproved content of PAS is that the factors form one global splitting:
no old-row correction is reintroduced by a later endpoint correction, and
no separate inverse is multiplied once per one of the
\(\Theta(s^2)\) Ferrers stages.

If PAS holds, Note 1322 gives

\[
 \log\|P_s\|_1=O_\alpha(s^2)=o(s^2\log s),        \tag{4.3}
\]

and its optimized Jensen inequality contradicts algebraicity of
\(\log 2\log 3\).  Until PAS is proved, the result is conditional in a
substantive sense: the remaining condition is a global compatible
right-inverse theorem, not routine denominator bookkeeping.
