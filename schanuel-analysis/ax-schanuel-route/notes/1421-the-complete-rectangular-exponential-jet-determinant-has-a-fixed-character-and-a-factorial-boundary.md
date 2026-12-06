# The complete rectangular exponential-jet determinant has a fixed character and a factorial boundary

## 1. A centre-free complete source frame

For one exponential coordinate, let

\[
 E_{A,B}(a,b)=\left\{(a+t)^i b^j e^{jt}:
          0\le i\le A,\ 0\le j\le B\right\},
 \qquad N=(A+1)(B+1).                                  \tag{1.1}
\]

Use the first `N` Hasse jets `[t^k]`, `0<=k<N`, as rows.  Write the columns
in blocks of fixed `j`, with increasing `i`.  Translation in `a` is unit
triangular inside each block, while multiplication by `b^j` scales all
`A+1` columns in that block.  Therefore

\[
 \det J_{A,B}(a,b)=b^{(A+1)B(B+1)/2}\det J_{A,B}(0,1). \tag{1.2}
\]

Thus complete consecutive jets realize exactly the exceptional centre
transport identified in Note 1419: the additive centre disappears, and the
torus centre contributes one explicit character.

## 2. Exact confluent determinant

At `(a,b)=(0,1)`, the entry in row `k`, column `(j,i)` is

\[
 [t^k]t^i e^{jt}=
 \begin{cases}j^{k-i}/(k-i)!,&k\ge i,\\0,&k<i.\end{cases}              \tag{2.1}
\]

The ordinary-derivative matrix is the confluent Vandermonde matrix for the
nodes `0,1,...,B`, each with multiplicity `A+1`.  Dividing row `k` by `k!`
gives the Hasse matrix.  Up to the sign fixed by the chosen ordering,

\[
 C_{A,B}:=\det J_{A,B}(0,1)
 = {\left(\prod_{i=0}^{A}i!\right)^{B+1}
       \left(\prod_{0\le j<\ell\le B}(\ell-j)\right)^{(A+1)^2}
    \over \prod_{k=0}^{N-1}k!}.                       \tag{2.2}
\]

In particular, the full source determinant is never an uncontrolled
rational function at the transcendental point:

\[
 \boxed{\det J_{A,B}(a,b)=\pm C_{A,B}
 b^{(A+1)B(B+1)/2}.}                                  \tag{2.3}
\]

For `n` independent coordinates and a rectangular tensor source, the jet
matrix is a Kronecker product.  If all factors have size `N`,

\[
 \det(J_1\otimes\cdots\otimes J_n)
       =\prod_{r=1}^n(\det J_r)^{N^{n-1}}.             \tag{2.4}
\]

Again, every centre dependence is a fixed torus character.

## 3. The arithmetic price is the Hasse factorial ledger

Formula (2.2) also explains why complete jets alone do not prove the desired
transcendence statement.  Put `A=B=D`.  The denominator contains

\[
                         \prod_{k=0}^{(D+1)^2-1}k!,    \tag{3.1}
\]

while the consecutive-node Vandermonde returns only part of that mass.
Using

\[
 \log\prod_{k=1}^{M}k!=\tfrac12M^2\log M-	frac34M^2+O(M\log M),       \tag{3.2}
\]

one obtains

\[
                  \log|C_{D,D}|
                    =-\tfrac12D^4\log D+O(D^4).       \tag{3.3}
\]

The precise leading loss is on the `N^2 log D` scale.  If ordinary
derivatives are used instead, the determinant becomes an integer
confluent Vandermonde, but the same row factorials reappear in the analytic
Cauchy estimates.  Changing jet normalization moves this cost; it does not
remove it.

This recovers, in a centre-free exact formula, the factorial boundary seen
in Notes 1389--1390.  The new information is that no transcendental-centre
minor remains hidden in that boundary.

## 4. Revised compression target

The complete rectangular frame solves two formerly separate problems:

* qualitative jet injectivity at the sharp quadratic order of Note 1417;
* exact transport and nonvanishing at every centre with `b!=0`.

It fails only quantitatively, through (3.3).  Therefore the next auxiliary
determinant should not use the whole consecutive jet interval.  It must
select a lower/Ferrers jet set whose confluent determinant retains the
fixed-character factorization but whose factorial valuation is
`o(N^2 log D)`, while the low-type collision saving remains of order
`N^2 log D` or larger.

This is precisely where the earlier Ferrers sign/nonvanishing theorems are
relevant.  The remaining acceptance statement is now:

\[
 \boxed{\text{fixed-character Ferrers minor}
 +\text{ strict collision surplus over its exact factorial valuation}.} \tag{4.1}
\]

It is narrower than arbitrary parameter-jet completion: additive-centre
transport and moving Pluecker values have been removed from the problem.

## 5. Verification

`tools/check-complete-exponential-jet-determinant.py` verifies (2.2)--(2.3)
with exact rational arithmetic, checks the Kronecker determinant law, and
numerically confirms the leading coefficient `-1/2` in (3.3).

