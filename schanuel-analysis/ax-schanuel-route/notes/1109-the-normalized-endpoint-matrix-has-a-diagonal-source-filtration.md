# The normalized endpoint matrix has a diagonal source filtration

Status: an all-page support theorem is proved for the actual finite-source
endpoint matrix after the exact source normalization used in the shell
computations.  It gives the first non-circular block-triangular mechanism
behind the Pascal-component lemma.  On shell `n=s-m`, the half component
indexed by `b` can meet only chart types satisfying `a+v<=2b`; equality is
the associated-graded diagonal.  It remains to prove that the equality
block is the weighted-Pascal block and has the required rank after the old
row quotient.

## 1. Coefficient support before source normalization

For a chart type `c=(a,r,v)`, recall

\[
 g_c(t,w)=t^r w^{a+r}(2+tw)^r(1+tw)^{-a}
                 (e^{tw^2}-1)^v.
\]

If

\[
 [t^j w^d]g_c\ne0,
\]

then the indices in the coefficient formula satisfy

\[
 j=r+\alpha+\beta+\ell,
 \qquad d=a+r+\alpha+\beta+2\ell,
 \qquad \ell\ge v.
\]

Consequently

\[
 \boxed{d-j=a+\ell\ge a+v.}                 \tag{1}
\]

At Stirling level `m`, the source multiplier contributes a term of degree
`h`, with `0<=h<=m`.  In source column `u`, a row `(q,d)` has
`j=q-u-h`.  Hence every nonzero entry of the unnormalized page matrix
obeys

\[
 \boxed{d-q\ge a+v-u-m.}                     \tag{2}
\]

This is a statement about the entries of the actual coefficient matrix,
not about deleting row labels.

## 2. The finite source normalization

Let `B=s^2+3s+1`.  The exact source matrix used on page `m` is the lower
unitriangular matrix

\[
 Q_m(u+h,u)=[t^h]\left({e^t-1\over t}\right)^u,
 \qquad 0\le h\le m,\quad u+h<B.              \tag{3}
\]

The normalized page matrix is

\[
 \widetilde A_m=A_mQ_m^{-1}.                  \tag{4}
\]

Both `Q_m` and its inverse are lower triangular.  Thus normalized source
column `u_0` is a combination only of unnormalized source columns
`u' >= u_0`, and always `u'<=B-1`.  Applying (2) to every summand gives
the uniform bound

\[
 \boxed{
 (\widetilde A_m)_{(q,d),(u_0,a,r,v)}\ne0
 \Longrightarrow
 d-q\ge a+v-B-m+1.}                           \tag{5}
\]

This proves (5) for every `s,m`; no rank or Smith assumption is used.

Equality in (5) is rigid.  Every inequality used above must be equality,
so any contributing summand has

\[
 \boxed{u'=B-1,\qquad h=m,\qquad \ell=v.}     \tag{6}
\]

Therefore the associated-graded diagonal of (5) is entirely an endpoint
term: the last source node, the highest retained Stirling lift, and the
lowest exponential term.  All `\ell>v`, `h<m`, or `u'<B-1` terms lie
strictly above it.

## 3. Consequence for half components

On shell distance `n=s-m`, every vertex of the quadratic component with
half index `b` satisfies

\[
 d-q=n+1+2b-J,
 \qquad J=B+s.
\]

Substituting `n=s-m` gives

\[
 \boxed{d-q=1+2b-B-m.}                        \tag{7}
\]

Combining (5) and (7), a source type can occur on this diagonal only if

\[
 1+2b-B-m\ge a+v-B-m+1,
\]

or equivalently

\[
 \boxed{a+v\le2b.}                            \tag{8}
\]

Thus, ordering half-component diagonals by increasing `b` and source types
by increasing `a+v`, the normalized **coefficient matrix** is block lower
triangular.  Its diagonal block for component `b` is supported on

\[
 \boxed{a+v=2b,}                               \tag{9}
\]

and by (6) is an endpoint/minimal-exponential block.

This is stronger than the observation that the raw label supports are
disjoint: it constrains the actual normalized coefficient matrix from
which the old-row Schur quotient is formed.  It does **not** say that the
same filtration is separated after quotienting the old image.  Note 1109
(`the-component-diagonal-is-a-filtration-not-a-separation`) gives the
sharp warning: lower `d=0` rows already generate unit vectors in every
relevant grade, and at `s=2,m=1` the old image meets a filtered piece even
though no old physical row lies in that prefix.  Schur elimination may
therefore create an earlier representative through a same-grade old
combination without violating (5).

## 4. Remaining diagonal-block lemma

The support theorem does not alone prove `PCL(s,n)`.  Row elimination can
preserve the matrix filtration while the embedded old image saturates or
kills a diagonal graded block.  One must first take the actual
same-grade quotient.  The exact remaining assertion is now smaller:

> **Endpoint graded Pascal lemma `EGP(s,n,b)`.**  Form the associated
> graded of the **actual old-row quotient** for (5).  Restrict the shell
> map to component `b` and source types `a+v=2b`.  After the already-proved
> triangular-chain elimination, this block is the Ferrers truncation of
> \[
> W_{\ell r}={\ell\choose r}3^{\ell-r}2^r
> \]
> times a nonzero diagonal endpoint factor.

The weighted-Pascal determinant is nonzero, and its inverse is explicit by
Note 1107.  Hence `EGP` would prove that old-row Schur elimination is
unitriangular across the `b` filtration.  The remaining pure branch then
reduces to the reciprocal-factorial Ferrers minor of Note 1106.

The prior target `PCL` has therefore split into a proved support part,
(5)--(9), and one same-grade old-quotient calculation `EGP`.  The support
part must not be used as a substitute for that quotient calculation.

## 5. Verification

Run

```text
python tools/check-normalized-diagonal-filtration.py 1 2 3
```

The checker constructs the complete normalized endpoint matrices over a
good prime, verifies (5) entry by entry on every page, records that the
bound is attained, and checks the shell substitution (7)--(9).  These
finite checks audit the matrix orientation; the proof of (5) is the
all-parameter triangular argument (1)--(4).
