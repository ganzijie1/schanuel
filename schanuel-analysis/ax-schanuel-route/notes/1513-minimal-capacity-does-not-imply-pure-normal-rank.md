# Note 1513. Minimal Ferrers capacity does not imply pure-normal rank

## 1. Question and fast exact reduction

For (T=\tau_D-h), put

\[
 R=\left\lfloor{T-1\over D+1}\right\rfloor,
 \qquad N_D(h)=\sum_v[\lambda_v+v-T]_+.
\]

Let (h_{\min}(D)) be the first depth for which (N_D(h)\ge R).
Note 1509 reduces pure-normal rank to

\[
 M_{D,h}=(U_1,\ldots,U_R)B_D^{-1}|_{q+v\ge T}.          \tag{1.1}
\]

Local periodic Hermite interpolation followed by central Newton
interpolation constructs only this (R\times N_D(h)) top matrix, without
forming the dense inverse.

## 2. Minimal capacity has rank failures

Computations at the unrelated good primes (1000003,1000033) give

\[
\begin{array}{c|c|c|c|c}
D&h_{\min}&R&N_D(h_{\min})&\operatorname {rank}M\\ \hline
7&0&2&2&1\\
9&0&2&2&1\\
20&1&5&5&4\\
23&1&6&6&5\\
25&1&6&6&5\\
39&2&10&11&9
\end{array}                                             \tag{2.1}
\]

Every other (3\le D\le40) has full rank at first capacity in both
reductions.  Thus total capacity alone is not sufficient.  This issue is
separate from Spencer row content: division by nonzero rational row factors
does not change characteristic-zero rank.

## 3. The null relations are parity-pure

The split problem has the involution

\[
 \iota(a,b,c)=(-a,c,b),\qquad
 (s,k,i)\mapsto(-1)^i(s,s-k,i),                         \tag{3.1}
\]

so (\iota U_r=(-1)^rU_r).  Every observed null relation respects this
decomposition:

* (D=7,9): the missing row is the even row (r=2);
* (D=20): the relation is supported on (r=1,3,5);
* (D=23,25): it is supported on (r=2,4,6);
* (D=39): it is supported on (r=2,4,6,8,10).

For even (D=2d) at depth one, the five-dimensional kernel consists of
the terminal line and four subterminal directions.  The terminal character
changes with (d).  This is the candidate explanation for the (D=20)
failure: three requested odd symbols meet only two odd subterminal
directions when the terminal line is even.  A proof requires the equivariant
Ferrers Hilbert functions, not just total dimension.

## 4. One extra depth removes every observed rational failure

At (h=h_{\min}(D)+1), the matrix has full row rank for every

\[
                         3\le D\le50                  \tag{4.1}
\]

at (1000003).  This repairs every failure in (2.1) while retaining
(h=O(D^{2/3})).  It suggests a parity-balanced all-degree target at first
capacity plus one.  This is finite evidence, not yet a theorem.

## 5. Canonical pivots and determinants

Order top columns first by (v), then by increasing (q), and greedily
take the first rank-increasing columns.  At depth one in even degree the
pivot staircase begins

\[
 (T,0),(T-1,1),(T-2,2),(T-1,2),(T-4,4),\ldots,        \tag{5.1}
\]

and at depth two it begins

\[
 (T,0),(T+1,0),(T-1,1),(T,1),(T-2,2),(T-1,2),\ldots. \tag{5.2}
\]

Exact determinants through (D=12) have neither a stable sign nor a
(D)-smooth numerator.  Residual numerator primes larger than (D) already
occur.  Hence the arithmetic invariant should be the first Bockstein minor
after removing the forced rowwise Spencer contents, not the raw determinant.

`tools/analyze-periodic-hermite-ferrers-minors.py` implements the fast
Newton--CRT construction, canonical pivots, two-prime scans, and optional
exact determinant signs and numerator factorizations.

## 6. The first Bockstein needs the deeper choice

Rational rank and Spencer-saturated rank must be separated.  Computing the
matrix modulo (p^2), dividing row (r) by (p) when (pr<T), and only
then reducing modulo (p), gives:

* at (h=h_{\min}+1), the case (D=4,p=5) still has rank zero; its first
  row has an additional factor (p);
* at (h=\lceil D^{2/3}\rceil+1), every prime (D<p<T) gives full row
  rank for all (5\le D\le20).

Thus (4.1) is a successful rational-rank rule but is not by itself a
uniform first-Bockstein rule.  The tested arithmetic depth must be stated
as (\lceil D^{2/3}\rceil+1).

Note 1514 identifies the divided rows modulo (p) with

\[
                 C,CQ,CQ^2,\ldots,CQ^{R-1}.            \tag{6.1}
\]

There is a useful local simplification behind a possible proof.  On the
factor at the integer node (k), write (K=k+N), where
(N^{D-s+1}=0).  Since (p>D), one has (N^p=0), and in characteristic
(p)

\[
              Q=K^p-K=(k^p-k)+(N^p-N)=-N.              \tag{6.2}
\]

Hence the Bockstein block is an ordinary nilpotent Jordan/Krylov ladder

\[
                    C,-CN,CN^2,\ldots.                 \tag{6.3}
\]

An all-degree proof would follow from a unit endpoint coefficient of (C)
on enough parity-balanced Ferrers Jordan chains: ordering those chains by
nilpotent depth would make (6.3) triangular, with unit diagonal up to the
row units (1,\ldots,R).  The remaining unresolved point is precisely
that endpoint-unit assertion after the high Ferrers cutoff, together with
transversality to the un-divided rows.  The (p^2) computations verify it
in the stated range but do not prove it uniformly.

`tools/check-periodic-hermite-first-bockstein-rank.py` performs this Hensel
row quotient directly from the Newton--CRT matrix over
\(\mathbf Z/p^2\mathbf Z\), and keeps the two depth choices separate.
