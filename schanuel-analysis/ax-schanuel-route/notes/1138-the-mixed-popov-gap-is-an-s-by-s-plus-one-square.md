# The mixed Popov gap is an `s x (s+1)` square

## 1. Exact count

Decompose the finite lower kernel by asking first for generators supported
in one Hermite block `v`.  These are the pure block Padé kernels of Note
1137, with the full Hermite factor retained.  Put

\[
 D_{s,v}=\dim\{Y\in\ker\mathcal T_B(D):
                   \operatorname {supp}Y\subset\{v\}\}.
\]

Exact slope-sector summation gives

\[
 D_{s,0}=3s(s+1),                                      \tag{1}
\]

and, for `v>0`, on writing `q=s-v`,

\[
 \boxed{D_{s,v}=2(2q+1)s-q(q-1).}                      \tag{2}
\]

Since `q=0,...,s-1`, one has

\[
 \sum_{q=0}^{s-1}(2q+1)=s^2,
 \qquad
 \sum_{q=0}^{s-1}q(q-1)={s(s-1)(s-2)\over3}.           \tag{3}
\]

Combining (1)--(3) gives the pure-block dimension

\[
 \boxed{D_s=\sum_{v=0}^sD_{s,v}
 ={s(s+1)(5s+7)\over3}.}                               \tag{4}
\]

The complete lower kernel has dimension

\[
 F_s={s(s+1)(3s^2+8s+7)\over3}.
\]

Therefore its quotient by the direct sum of the pure blocks has dimension

\[
 \boxed{M_s=F_s-D_s=s^2(s+1)^2.}                       \tag{5}
\]

This proves the observed sequence

\[
 4,36,144,400,\ldots                                   \tag{6}
\]

for all `s`.  These are exactly the mixed generators: every nonzero class
in this quotient necessarily uses at least two Hermite levels.

## 2. Candidate four-index board

Let

\[
 \mathcal R_s=\{(i,j):1\le i\le s,\ 0\le j\le s\}.
\]

Then `|R_s|=s(s+1)`, so (5) is the cardinality of

\[
 \boxed{\mathcal M_s^{\rm cand}=\mathcal R_s\times\mathcal R_s.} \tag{7}
\]

Equivalently, the candidate mixed labels are four indices
`(i,j;i',j')`.  Formula (5) proves that this board has the correct size.
It does **not** yet construct a canonical bijection from its cells to
Popov generators.  Establishing such a bijection requires identifying the
two rectangular cokernel flags whose pairing produces the mixed classes.

## 3. Four complete mixed generators on page one

Write `e_(u;a,r,v)` for an actual source column.  The following four
vectors lie in `ker T_5(D)`:

\[
\begin{aligned}
G_0={}&3e_{0;1,1,0}-6e_{1;2,0,0}-4e_{1;2,1,0}
      +2e_{1;1,1,0}\\
    &-4e_{2;2,0,0}-e_{2;3,0,0}-4e_{2;2,1,0}
      +2e_{2;1,0,1},                                    \tag{8}\\
G_1={}&6e_{1;1,1,0}-12e_{2;2,0,0}-9e_{2;2,1,0}
      -4e_{2;1,1,0}\\
    &+6e_{2;0,0,1}+2e_{3;2,0,0},                        \tag{9}\\
G_2={}&-e_{3;1,1,0}+2e_{3;0,0,1},                       \tag{10}\\
G_3={}&-2e_{1;1,1,0}+4e_{2;2,0,0}+3e_{2;2,1,0}
      +e_{2;1,1,0}\\
    &-2e_{2;0,0,1}+e_{3;1,0,1}.                         \tag{11}
\end{aligned}
\]

They are independent modulo the six pure `v=0` generators and the two
pure `v=1` generators.  Thus those eight pure vectors together with
(8)--(11) form a complete twelve-dimensional page-one lower kernel.

Their leading slope and first wall monomial are

\[
\begin{array}{c|c|c|c}
 &\lambda_{\max}&(q,d)&\text{coefficient}\\ \hline
G_0&0&(5,6)&2\\
G_1&1&(5,4)&2\\
G_2&2&(5,3)&1\\
G_3&1&(5,5)&-3/2.
\end{array}                                             \tag{12}
\]

Hence the page-one mixed leading-slope signature is

\[
 \boxed{1\cdot x^0+2\cdot x^1+1\cdot x^2.}             \tag{13}
\]

The four leading wall deficits are exactly `3,4,5,6`, one each after
sorting (12).

## 4. Exact page-two leading signature

Hermite excess `ell-v` in

\[
 (e^{tw^2}-1)^v
 =\sum_{\ell\ge v}{v!S(\ell,v)\over\ell!}
 t^{-\ell}z^{2\ell}                                    \tag{14}
\]

is an internal differential degree, not a source-column label.  Every
mixed class begins at excess zero and is then corrected through positive
excesses.  The invariant bidegree available on the completed finite
kernel is therefore:

1. the largest Hermite source level needed by the leading class; and
2. its largest leading slope `lambda=u-a-v`.

For `s=2`, the 36 mixed dimensions have the following exact bivariate
signature:

\[
\begin{array}{c|rrrrrrr|r}
\text{new Hermite height}&\lambda=2&3&4&5&6&7&8&\text{sum}\\ \hline
1&3&6&5&4&3&2&1&24\\
2&5&2&2&2&1&0&0&12\\ \hline
\text{total}&8&8&7&6&4&2&1&36.
\end{array}                                             \tag{15}
\]

Here “new height 2” means the quotient of the filtration using
`v<=2` by that using `v<=1`; it does not count radial translations.
The univariate slope signature is therefore

\[
 \boxed{8x^2+8x^3+7x^4+6x^5+4x^6+2x^7+x^8.}           \tag{16}
\]

This is a leading signature of the actual exact rational lower matrix,
not of the lowest Hermite symbol alone.

## 5. Generators versus radial translates

The vectors (8)--(11) are four finite-kernel basis elements.  They are not
four orbit representatives whose every radial translate should be counted
again in (5).  If a relation has first formal output at radial degree
`q_0`, translating every source by `j` preserves the lower-kernel property
only while all translated sources remain below `B`; its first output moves
to `q_0+j`.  Such translates may be nonzero, zero at the displayed wall,
or linear combinations of other finite-basis elements.

Thus there are two separate operations:

* **Popov generator count:** the quotient dimension `M_s` in (5);
* **radial translation:** a partial nilpotent action inside that fixed
  finite-dimensional space.

Conflating them would overcount the kernel and obscure which generator is
detected by the first wall.

## 6. Remaining closed-form problem

The count (5), page-one generators, and page-two signature strongly
support a rectangular-cokernel pairing.  The missing theorem is to build
two explicit flags of size `s(s+1)`, identify their pairing matrix under
the positive-excess terms of (14), and prove that its shifted-Popov pivots
are indexed by (7).  That would turn the candidate four-index board into a
closed all-`s` mixed basis and make its wall-leading coefficients explicit.

## 7. Verification

Run

```text
python tools/check-d2-mixed-popov-signatures.py 1 2
```

The checker uses exact rational matrices.  It verifies (1)--(6), all four
relations (8)--(11), their independence modulo pure blocks, their wall
terms (12), and the page-two bivariate signature (15).
