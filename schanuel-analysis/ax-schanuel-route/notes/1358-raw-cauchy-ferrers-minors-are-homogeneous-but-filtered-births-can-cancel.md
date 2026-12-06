# Raw Cauchy--Ferrers minors are homogeneous, but filtered births can cancel

## 1. The parameterized Cauchy gauge

Insert the deformation parameter into the logarithmic gauge of Notes
1298--1299:

\[
 a_\lambda(T)={\log(1+\lambda T)\over\lambda T}
 =\sum_{m\ge0}{(-1)^m\lambda^m\over m+1}T^m.              \tag{1.1}
\]

After the row and column sign changes of Note 1299, the two-arm entry for
row `(p,k)` and source cell `(u,v)` is

\[
 C^\pm_{(p,k),(u,v)}(\lambda)=
 \mathbf1_{p=u,\ k\ge v}{\lambda^{k-v}\over k-v+1}
 \ \pm\
 \mathbf1_{k=u-1,\ p\ge v+1}{\lambda^{p-v-1}\over p-v}. \tag{1.2}
\]

At the intersection of the two arms the two exponents agree.  In fact,
on either support,

\[
 k-v=(p+k)-(u+v),\qquad
 p-v-1=(p+k)-(u+v).                                      \tag{1.3}
\]

Consequently the entire raw matrix factors as

\[
 C^\pm(\lambda)=
 \operatorname {diag}(\lambda^{p+k})
 C^\pm(1)
 \operatorname {diag}(\lambda^{-(u+v)}).                 \tag{1.4}
\]

The apparent negative powers in the last diagonal cause no problem:
every supported entry in (1.2) has a nonnegative exponent.

## 2. What total positivity really proves

For arbitrary equally sized row and column sets `R,S`, (1.4) gives

\[
 \det C^\pm_{R,S}(\lambda)
 =\lambda^{\sum_{(p,k)\in R}(p+k)-
                 \sum_{(u,v)\in S}(u+v)}
  \det C^\pm_{R,S}(1).                                    \tag{2.1}
\]

Thus a nonzero raw Cauchy--Ferrers minor cannot cancel between zero and
one.  It is stronger than Bernstein sign-regularity: after removing the
forced power of `lambda`, its Bernstein expansion is constant.

The same conclusion holds for a Schur complement formed from compatible
graded row and column blocks, since either (1.4) can be applied before
elimination or the quotient determinant can be written as a ratio of two
homogeneous minors.  Hilbert--Cauchy total positivity or an LGV network is
still needed to prove that the determinant at one is nonzero and to fix
its sign, but it is not needed to prevent motion in `lambda`.

Therefore the following restricted statement is true:

> every legal Ferrers birth set in the **unprojected graded two-arm
> Cauchy board** has a monomial deformation and hence no cancellation.

This does not yet apply to the actual logarithmic border presentation.

## 3. Why the small actual minors are not one Cauchy product

The presentation used in Notes 1348--1353 is

\[
 M_L(\lambda)=A_L\log(1+\lambda S)\big|_{K_L}.            \tag{3.1}
\]

The subspace `K_L` and the old-row projection mix source monomials having
different weights `u+v`.  Such a column is a linear combination of
several columns carrying different right-diagonal powers in (1.4), so the
right factor can no longer be pulled through the restriction to `K_L`.
This is exactly where a sum of Cauchy--Binet terms, and hence cancellation,
enters.

The exact small birth minors visibly cannot be single homogeneous Cauchy
minors:

\[
 \lambda^{-2}D_{1,X}(\lambda)={6\lambda-7\over12},        \tag{3.2}
\]

\[
 \lambda^{-1}D_{2,X}(\lambda)
 =-{2(68\lambda^2-102\lambda-13)\over177}.                \tag{3.3}
\]

Their same-sign Bernstein coefficients from Note 1353 can potentially be
explained by a subtraction-free Cauchy--Binet/LGV expansion, but not by
one Cauchy determinant or by (1.4) alone.  No such subtraction-free
factorization of the actual `K_L` projection has yet been proved.

## 4. Minimal legal filtered-birth counterexample

There are two notions of `legal birth set` that must not be conflated.
The raw-board notion in Section 2 is homogeneous.  In the actual problem,
a birth label is normally a rank jump along nested total-degree row
prefixes.  Those prefixes are Ferrers lower sets, although the set of
boundary labels born at successive stages need not itself be a lower set.

For `L=1`, order the active rows by the natural `(q,n)` order.  The exact
presentation is

\[
 \begin{array}{c|cc}
 (3,2)&\lambda(\lambda-1)/2&0\\
 (4,1)&\lambda^2/2&-\lambda\\
 (4,2)&\lambda(\lambda-1)/2&0\\
 (4,3)&\lambda(6\lambda-7)/12&0.
 \end{array}                                               \tag{4.1}
\]

For the first jet at zero, the rank of the Ferrers prefix jumps from zero
to one at `q=3`, and from one to two at `q=4`.  Greedy pivoting in the
displayed natural order therefore selects the canonical filtered birth
labels

\[
                         (3,2),\quad(4,1).                  \tag{4.2}
\]

This is not an arbitrary subminor: it is the unique greedy birth basis for
the first-jet rank filtration.  Already its first, singleton birth has

\[
 M_{(3,2)}(\lambda)={\lambda(\lambda-1)\over2},             \tag{4.3}
\]

whose reduced Bernstein coefficients are `-1/2,0`; it vanishes at one.
This is the minimal legal counterexample by cardinality.  The determinant
of the full two-label local birth basis is

\[
 D_{\rm local}(\lambda)={\lambda^2(1-\lambda)\over2}.      \tag{4.4}
\]

After removing `lambda^2`, its degree-one Bernstein coefficients are

\[
                              {1\over2},\quad0.             \tag{4.5}
\]

It is nonzero to the predicted local order but vanishes at one.  At
`lambda=1`, greedy pivoting instead selects `(4,1),(4,3)`, whose determinant
is the nonzero actual birth minor of Note 1353.

Hence Ferrers-prefix legality plus first-jet birth is insufficient for
strict Bernstein sign-regularity.  The singleton `(3,2)` is the smallest
possible filtered-birth counterexample, and (4.4) shows that the failure
persists for the complete local birth basis of `K_1`.

## 5. The exact missing strengthening

An all-level no-cancellation theorem must add more than Ferrers support.
A sufficient strengthening is a weight-compatible realization

\[
 K_L\longrightarrow\text{graded Cauchy source space}      \tag{5.1}
\]

whose maximal birth wedge has a subtraction-free planar-network expansion.
Then every Cauchy--Binet term is a monomial as in (2.1), and common
orientation would make its Bernstein coefficients add with one sign.

Equivalently, one must prove both:

1. **graded strictness:** the old-row projection respects the weight
   filtration strongly enough that only admissible Ferrers allocations
   survive;
2. **orientation coherence:** all surviving Cauchy/LGV terms have the same
   normalized sign.

Notes 1290--1292 establish nonvanishing after a suitable Ferrers
realization.  Formula (1.4) now shows that such a realization would also
solve the `lambda` deformation.  Formula (4.4) proves that the realization
cannot be inferred from the first-jet birth filtration alone.

The checker
`tools/check-log-border-cauchy-homogeneity-and-filtered-birth.py` verifies
(1.2)--(2.1) on representative exact minors and proves (4.1)--(4.5) over
`Q`.
