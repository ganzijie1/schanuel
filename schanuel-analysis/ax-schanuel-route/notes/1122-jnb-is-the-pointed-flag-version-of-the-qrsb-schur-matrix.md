# JNB is the pointed-flag version of the QRSB Schur matrix

> **Correction (Note 1131).**  The formal monomial/source-word bijection in
> Section 1 is retained.  The later identification with a common QRSB Schur
> matrix is retracted: it inherits Note 1118's false untransposed inclusion
> `row(E_m) subset row(E_(m+1))`.  Kernel nesting concerns
> `col(E_m) subset col(E_(m+1))`.  Therefore the row quotient `rho_A` used
> below is not presently a valid page quotient, and its pointed leakage
> conditions are only candidate formulas, not proved equivalents to JNB.

## 1. The explicit formal-shell/source-word bijection

The degree-`n` formal triangular shell is

\[
 \mathcal M_n=
 (Z^{n-k}\widehat Q^k)_{1\le k\le n},          \tag{1}
\]

ordered by decreasing radial exponent.  Put

\[
 c_n=\left\lfloor{n+3\over2}\right\rfloor.    \tag{2}
\]

Define `beta_n` on the `k`-th monomial in (1) by

\[
 \boxed{
 \beta_n(k)=
 \begin{cases}
 (1,c_n-k+1,0,0),&1\le k\le c_n,\\
 (1,1,0,v),&k-c_n=2v-1,\\
 (1,0,0,v),&k-c_n=2v.
 \end{cases}}                                  \tag{3}
\]

Then `beta_n` is a bijection from (1) to the first `n` letters of the
intrinsic word `Pi_n` of Note 1113.  Thus the formal order is exactly

\[
 (1,c_n,0,0),\ldots,(1,1,0,0),
 (1,1,0,1),(1,0,0,1),(1,1,0,2),(1,0,0,2),\ldots             \tag{4}
\]

truncated after `n` entries.

Formula (3) is the promised explicit associated-graded identification.  Its
recursion is the two-arm recursion of `Pi_n`: an odd extension prepends one
new diagonal cell, while successive even extensions expose the next entry
of the arm word

\[
 A_1,B_1,A_2,B_2,\ldots,qquad
 A_v=(1,1,0,v),\ B_v=(1,0,0,v).               \tag{5}
\]

## 2. Match with the activation index

For an arm label `(1,a,0,v)`, take its smallest honest cap

\[
 m=a+2v.                                      \tag{6}
\]

Note 1119 gives

\[
 \nu_m(1,a,0,v)=m-a+2=2v+2.                  \tag{7}
\]

Consequently `A_v` and `B_v` activate at the same Newton row.  This is the
activation-theoretic origin of the paired arms in (5).  Inside each
activation packet the Stirling leading vector of Note 1119 is nonzero, and
the saturated-chart local diagonal coefficient at every letter of (4) is
one by Note 1113.

The `v=0` diagonal cells are not covered by the positive-Hermite formula of
Note 1119; they are the separate unit diagonal packet already computed in
Note 1113.  This distinction is necessary: treating (7) as a formula for
the diagonal cells would be false.

Equations (3)--(7) prove the bijection and triangular transition on the
**raw associated graded**.  They do not yet control old-image reduction.

## 3. One Schur matrix controls both questions

Use the inverse-system notation of Note 1118.  Choose an old pivot minor

\[
 A=E_m[I,J]
\]

and reduce the new rows by

\[
 S=E_{m+1}[R,*]-E_{m+1}[R,J]A^{-1}E_m[I,*].   \tag{8}
\]

This is the same relative Schur matrix that occurs in QRSB.  Order its
source-probe columns by the complete source filtration, and let

\[
 p_1<\cdots<p_c,qquad c=n+\lceil n/2\rceil,  \tag{9}
\]

be the positions of `Pi_n`.

The exact pointed rank-profile condition is

\[
 \boxed{
 \operatorname {rank}S_{\le p}
 =\#\{i:p_i\le p\}\quad\hbox{for every source prefix }p.}   \tag{10}
\]

For the first `n` jumps, (3) identifies these pivots with the formal
`Z,Qhat` shell.  Condition (10), including the zero jumps at every
intermediate column, is precisely the old-image part of JNB.

Hence JNB is a statement about the same Schur matrix as QRSB, but about its
entire pointed flag rather than only its terminal rank.

## 4. The missing equations after every previous pivot

Suppose the first `i-1` prescribed columns have already been eliminated.
Let `bar S` be the resulting matrix.  Before the next prescribed column
`p_i`, JNB requires

\[
 \boxed{
 \bar S_{p_{i-1}<q<p_i}=0,\qquad
 \bar S_{p_i}\ne0.}                           \tag{11}
\]

For a paired arm the second condition is the nonvanishing of a `2 x 2`
border; for a single arm it is a scalar border.  These are exactly the
`det Sigma_(2k+1)` and `sigma_(2k+2)` factors isolated in Note 1118.

The first condition in (11) is additional.  Activation proves it before
old reduction, but (8) changes a raw zero column `q` into

\[
 -E_{m+1}[R,J]A^{-1}E_m[I,q],                 \tag{12}
\]

which need not vanish.  Thus the precise remaining no-crossing lemma is

\[
 \boxed{
 E_{m+1}[R,J]A^{-1}E_m[I,q]
 \text{ reduces into the preceding }Pi_n\text{ columns for every }q<p_i.}
                                                               \tag{13}
\]

This is a pointed old-image/flag statement.  Neither the raw activation
coefficient nor a terminal determinant proves (13).

## 5. QRSB and JNB do not merge without the flag condition

QRSB asks for some safe rows and probes such that the terminal relative
minor is nonzero:

\[
 \det S[:,T]\ne0.                              \tag{14}
\]

Even if `T=Pi_n` and the prescribed terminal minor is nonzero, (14) does
not force the zero statements in (11).  The smallest abstract example is

\[
 S_{\rm good}=(0\mid I_c),\qquad
 S_{\rm early}=(I_c\mid I_c).                 \tag{15}
\]

Both selected right-hand minors equal one and have the same scalar Schur
factors.  The first matrix pivots in the prescribed right block; the second
pivots entirely in the earlier block.  Therefore its JNB word is wrong.

The logical relation is consequently

\[
 \boxed{
 \text{JNB with the prescribed safe rows}
 \Longrightarrow\text{QRSB},
 \qquad
 \text{QRSB}\not\Longrightarrow\text{JNB}.}   \tag{16}
\]

They become equivalent only after adjoining (13), or equivalently all the
zero-jump equalities in (10).  It is useful to call this strengthened
statement **pointed QRSB**.  Pointed QRSB is JNB expressed in the
inverse-system Schur chart; it is not a new independent conjecture.

Thus the alternating `2 x 2`/scalar nonvanishing factors are shared, but
QRSB alone controls only the terminal factorization.  The remaining work is
the filtered vanishing of the leakage terms (12).

## 6. Verification

Run

```text
python tools/check-jnb-qrsb-flag-gap.py --maximum 40
```

The checker verifies (3) against the generated `Pi_n` words, verifies the
paired activation formula (7), and gives an exact rational matrix
certificate for the strict implication in (16).  The finite check confirms
the combinatorial identification; it is not an all-page proof of (13).
