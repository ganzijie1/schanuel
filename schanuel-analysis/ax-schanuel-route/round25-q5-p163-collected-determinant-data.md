# Round 25: collected `Q=5,p=163` vertical determinant

## Result

Let `t=q^(1/10)`.  For the normalized Eisenstein--Kronecker entries used in
Note 485, the exact 24 by 24 determinant over `F_163^4[[t]]` satisfies

\[
 \begin{aligned}
 K=6:&\quad \det M=147t^{620}+O(t^{621}),\\
 K=48:&\quad \det M=130t^{620}+O(t^{621}).
 \end{aligned}                                                   \tag{1.1}
\]

Both leading units lie in `F_163^*`, not merely in the degree-four
extension.  Thus the actual, fully collected determinant has

\[
 v_t(\det M)=620,\qquad v_q(\det M)=62                           \tag{1.2}
\]

for both weights.  This is a computation of matrix entries followed by the
determinant; it is not an assertion about an isolated Cauchy--Binet summand.

## Matrix and normalization

The calculation uses exactly the row-normalized series (3.1) of Note 485:

\[
 \mathcal F_k(u,q)=\sum_{m\geq1}m^{k-1}
       \frac{u^m+q^mu^{-m}}{1-q^m}.                              \tag{2.1}
\]

The omitted row scalars are the same explicit nonzero characteristic-zero
scalars already removed in that note; no further determinant division or
Bockstein normalization is performed here.  Rows are `k=K+6i`,
`0<=i<24`.  With `z` a root of

\[
 \Phi_{10}(z)=z^4-z^3+z^2-z+1
\]

over `F_163`, the ordered columns are

\[
 u=z^jt\ (0\leq j<10),\qquad
 u=z^jt^3\ (0\leq j<10),\qquad
 u=z^jt^5\ (1\leq j\leq4).                                    \tag{2.2}
\]

The last four are the terminal inversion classes.  Formula (2.1) itself
combines their equal-valuation branches into `z^(jm)+z^(-jm)`, so there is
no duplicate terminal column.

Because `ord_10(163)=4`, `Phi_10` is irreducible and (2.2) is computed in
the exact field `F_163^4`; no floating-point roots of unity are used.

## Collected DVR elimination

Every entry is first expanded modulo `t^N`, including all terms

\[
 (z^{jm}t^{am}+z^{-jm}t^{(10-a)m})
       \sum_{r\geq0}t^{10mr}.                                   \tag{3.1}
\]

Only after equal powers of `t` have been added in every matrix entry is DVR
Gaussian elimination applied.  At each stage the minimum-valuation entry in
the remaining submatrix is selected.  The pivot valuations are

```text
1,2,3,4,5,6,7,8,9,10,16,19,23,25,28,32,34,37,41,50,55,60,70,75
```

and sum to `620` for both weights.  The individual leading pivot units are
multiplied, including row/column swap signs, to obtain `147` and `130` in
(1.1).

## Why the truncation certifies the answer

The production run uses `N=630`.  All entries lie in the nonnegative DVR
`F_163^4[[t]]`, so entrywise reduction modulo `t^N` determines the
determinant modulo `t^N`: the determinant is a polynomial in the entries and
introduces no negative powers.  During elimination a pivot `t^v u` is
divided only into entries of valuation at least `v`; `u` is inverted to
precision `N-v`, which determines every row subtraction modulo `t^N`.

The resulting valuation `620` is strictly below `N=630`, and its coefficient
is nonzero.  Therefore terms omitted from (3.1) cannot change either the
valuation or leading unit.  Independent runs at `N=700` and `N=760` produced
the identical pivot list and leading units.  A preliminary `N=600` run was
correctly treated as uncertified because `600<620`.

## Consequence and limit

Equation (1.1) rigorously excludes `163` from the content of this normalized
global Tate-cusp determinant for both `K=6` and `K=48`.  In particular, the
fixed-fiber `lambda=-1/2` residual at `(p,K)=(163,48)` is not inherited from
global `163`-content of the two-vertical-sheet determinant.

This does not by itself identify the local equation or irreducible component
of the fixed-fiber specialization divisor.  It supplies the previously
missing collected-coefficient exclusion.

## Reproduction

```text
python ax-schanuel-route/check-q5-p163-collected-determinant.py
```

The default exact run at `N=630` takes roughly 20 seconds on the current
machine.  Higher precision can be requested with `--precision 700`.
