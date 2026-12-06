# The bivariate endpoint symbol separates the tail from the Padé remainder

## 1. One identity packages every depth

For a source column `c=(i,j,u,v)`, put

\[
 e=i-j,\quad r=\min(i,j),\quad
 A_{e,r}(x)=(1+x)^{|e|}(2+x)^r.
\]

Let `Phi_(q,D)(c)` be the positive endpoint functional of Note 1051 and
write

\[
 F_{c,D}(t)=\sum_{q\ge0}\Phi_{q,D}(c){t^q\over q!}.
\]

Then the generating series in depth is exactly

\[
 \boxed{\mathcal F_c(t,y)=\sum_DF_{c,D}(t)y^D
 =y^{L-e+r}t^r(1+ty)^{|e|}(2+ty)^r
 (e^{ty^2}-1)^v(e^t-1)^u.}                      \tag{1.1}
\]

Indeed, sum Note 1051(3.10) under the constraint
`L-e+r+h+2s=D`, and use

\[
 \sum_{s\ge0}{v!S(s,v)\over s!}(ty^2)^s=(e^{ty^2}-1)^v.
\]

Thus (1.1) is a formal-series identity, not a finite-rank extrapolation.
Reflection replaces `(e,u,v)` by `(-e,v,u)`.

## 2. The associated depth symbol is a Wronskian column

The first `y`-degree is `w_+(c)=L-e+r+2v`, and

\[
 \boxed{[y^{w_+(c)}]\mathcal F_c(t,y)
       =2^r t^{r+v}(e^t-1)^u.}                  \tag{2.1}
\]

The reflected first symbol is `2^r t^(r+u)(e^t-1)^v`.  Every
associated-graded depth block is therefore a family covered by the
confluent-Vandermonde theorem of Note 1290.  In particular, no new
analytic determinant is hidden in a depth-graded block.  For the tail
columns `(0,j,1,s)`, (2.1) recovers the triangular calculation of Note
1289.

## 3. The body is a genuine Padé remainder

Equation (2.1) does **not** prove the `j=1,2` quotient body.  Some body
coordinates vanish on the whole current endpoint band before old-row
elimination.  At `(s,L)=(5,4)`, for example, the plus witness contains

\[
                         c=(0,1,6,4).
\]

Its two first depths are `w_+(c)=13` and `w_-(c)=15`, while the current
band is `2<=D<=11`.  Its raw current restriction is zero, but its old-row
Schur representative is a nonzero quotient pivot in the exact finite
matrix.

Hence first-depth preservation can prove the tail but cannot explain the
body.  The body is the Padé phenomenon of Note 1051(3.13): a combination
kills all earlier Taylor coefficients and its first surviving current
coefficient is nonzero.  The remaining theorem must identify

\[
 \ker(\text{old Taylor rows})\longrightarrow
 \text{current Taylor coefficient}               \tag{3.1}
\]

with a triangular change of the Ferrers log-power Wronskian in Note 1290.
Wronskian normality applies after this identification; it does not replace
the identification.

## 4. Closed candidate coordinates

Put

\[
 a=\left\lfloor{2s-L+2\over2}\right\rfloor,
 \qquad b=\left\lceil{2s-L+2\over2}\right\rceil.
\]

In lexicographic order the plus `j=1` chain is

\[
 \boxed{(0,1,s+1,2L-s+k),\quad0\le k<a,}          \tag{4.1}
\]

and the minus chain is

\[
 \boxed{(0,1,s,2L-s+1+k),\quad0\le k<a.}          \tag{4.2}
\]

For `j=2`, order by increasing `v` and decreasing `u`, and take the first
`b` cells of

\[
 \boxed{0\le v\le\lfloor L/2\rfloor,
        \qquad L+2v\le u\le2L.}                  \tag{4.3}
\]

Its row lengths are `L+1,L-1,L-3,...`; the same cells work in both
parities.  The parameterized checker asserts (4.1)--(4.3) whenever
`--chain-scan` is used.  These remain finite certificates until the source
box and Padé remainder map derive them for all parameters.

## 5. Correct remaining statement

The critical-width proof has two different pieces:

1. a tail-filtered projection followed by Note 1289's triangular
   determinant;
2. a body Padé-remainder identification for (4.1)--(4.3), followed by
   Note 1290's Wronskian.

The second item, not Ferrers normality itself, is the remaining global
compatibility lemma.  This prevents the false shortcut of applying
first-depth preservation to body coordinates that are raw-zero in the
current band.
