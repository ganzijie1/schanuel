# The `v=1` symbol is exactly a reciprocal-factorial Hankel tensor

The failure of the leading-Hermite truncation in Note 1207 does not destroy
the filtration approach.  Keeping all Hermite levels gives an exact tensor
formula whose scalar kernel is precisely the strictly sign-regular kernel of
Note 1106.

## 1. Laurent coordinates

Put

\[
                         x=tw^2,\qquad z=tw,
 \qquad t={z^2\over x}.                               \tag{1}
\]

For a rational chart type `(a,r)`, write

\[
 f_{a,r}(z)={z^{a+r}(2+z)^r\over(1+z)^a}.             \tag{2}
\]

At source position `u`, put

\[
                         \lambda=u-a.                 \tag{3}
\]

The `v=0` symbol is

\[
 t^{u-a}f_{a,r}(z)
 =x^{-\lambda}z^{2\lambda}f_{a,r}(z).                \tag{4}
\]

Thus it is concentrated in the single `x`-degree `alpha=-lambda`.

## 2. Exact `v=1` Hankel formula

Multiplying (4) by

\[
 e^x-1=\sum_{n\ge1}{x^n\over n!}                    \tag{5}
\]

gives

\[
 \boxed{
 t^{u-a}f_{a,r}(z)(e^x-1)
 =\sum_{\alpha+\lambda\ge1}
 {x^\alpha\over(\alpha+\lambda)!}
 z^{2\lambda}f_{a,r}(z).}                            \tag{6}
\]

Therefore, after fixing rational `z` coordinates, the matrix between source
shift `lambda` and Hermite/slope coordinate `alpha` is

\[
                         H_{\alpha,\lambda}
 ={1\over(\alpha+\lambda)!}.                         \tag{7}
\]

Translations of the finite index intervals make `alpha` and `lambda`
nonnegative without changing their sum except by a common offset.  Hence
every finite block is a row/column subsequence of the reciprocal-factorial
Hankel matrix.

## 3. Compatibility with the original rows

A target monomial `t^q w^d` corresponds bijectively to

\[
                         \alpha=d-q,
 \qquad                  \beta=2q-d,                 \tag{8}
\]

because `x^alpha z^beta=t^q w^d`.  Consequently the exact entry in a
`v=1` source column is

\[
 [t^q w^d]g_{u,a,r,1}
 =\begin{cases}
 \displaystyle {1\over(\alpha+\lambda)!}
 [z^{\beta-2\lambda}]f_{a,r}(z),
 &\alpha+\lambda\ge1,\\[2mm]
 0,&\alpha+\lambda<1.
 \end{cases}                                          \tag{9}
\]

This is an identity for the actual finite matrix, not an associated-graded
approximation.

## 4. Ferrers endpoints

The source condition `0<=u<B` becomes

\[
                         -a\le\lambda<B-a.            \tag{10}
\]

The permitted interval therefore depends monotonically on the chart depth
`a`.  Target truncation gives analogous order-ideal inequalities in
`(alpha,beta)`.  Hence the finite source/target masks cut (7) by Ferrers row
and column sets rather than arbitrary subsets.

Note 1106 proves for every increasing row and column selection that

\[
 (-1)^{h(h-1)/2}
 \det\left({1\over(r_i+c_j)!}\right)>0.              \tag{11}
\]

Thus all Hermite-direction minors required after a valid rational Popov
reduction are already nonzero with controlled sign.

## 5. Exact remaining identification

Equations (6)--(11), together with the arm parity unit minors of Note 1204,
reduce the tail-cut lemma to one statement:

> Perform the pure rational Padé Popov elimination in the `z` factor of
> (6).  Prove that its leading-coordinate projection is strict for the
> `(alpha,lambda)` Ferrers filtration, so the resulting Schur matrix differs
> from the tensor of the arm parity flags and (7) only by unitriangular row
> and column factors.

After this identification, every diagonal factor is either `1` from the arm
flags or a strictly signed determinant (11).  The armwise tail lengths in
Note 1205 are then the Ferrers endpoint counts, and the balanced Krylov
theorem follows.

This formulation incorporates all Hermite levels simultaneously and avoids
the false leading-level replacement of Note 1207.
