# Multiradius Cauchy is still blocked by the alternant support function

## 1. What extra freedom is being tested

Keep the notation of Notes 1431 and 1435.  The coefficient rows are
distinct nonnegative integers `s_r`, the tail order is `T=D+2`, and a
terminal term chooses labels `a_r`.  In the group

\[
 I_a=\{r:a_r=a\},\qquad n_a=|I_a|,
\]

the exterior Taylor collision is the alternant with exponents
`0,...,n_a-1`.  Its formal order is

\[
 W=\sum_a\left(Tan_a+{n_a\choose2}\right).             \tag{1.1}
\]

Note 1435 used one radius.  Here we allow either one radius `rho_a` for
each terminal group or a separate radius `rho_r` for every row.  Put
`lambda_r=log(1/rho_r)>=0`.

This note audits norm estimates only.  An exact cancellation or a theorem
that the dangerous terminal summands vanish could change the conclusion,
but neither follows from Cauchy bounds.

## 2. The individual-radius alternant is a convex support function

On row-dependent circles the leading collision factor in group `a` is

\[
 \det(t_r^k)_{r\in I_a,\ 0\leq k<n_a}.
\]

After the triangle inequality, its least-decaying monomial is governed by

\[
 \Phi_a(\boldsymbol\lambda)
   =\min_{\pi\in S_{n_a}}\sum_{r\in I_a}\pi(r)\lambda_r. \tag{2.1}
\]

Thus, before the cofactor `h_T^a` and source norms are charged, the best
gross logarithmic credit of the group is

\[
 Ta\sum_{r\in I_a}\lambda_r+\Phi_a(\boldsymbol\lambda), \tag{2.2}
\]

whereas coefficient extraction costs

\[
 \sum_{r\in I_a}s_r\lambda_r.                         \tag{2.3}
\]

Equation (2.1) is the relevant convex-dual restriction.  Collision order
cannot be allocated independently to whichever rows have the cheapest
coefficient extraction.  The alternant contains every permutation, and
the least-decaying one controls a triangle-norm estimate.

For a common group radius, (2.1) reduces to
`binom(n_a,2) lambda_a`, recovering the formal order in (1.1).

## 3. A universal adverse assignment

List the `N` smallest lattice costs

\[
                         d=Ta+k,\qquad a,k\geq0,        \tag{3.1}
\]

with multiplicity, as `d_1<=...<=d_N`.  List the distinct coefficient
rows as `s_1<...<s_N`.  Since (3.1) contains every integer through the
axis `a=0`, while distinct nonnegative rows satisfy `s_i>=i-1`,

\[
                         \boxed{s_i\geq d_i}            \tag{3.2}
\]

for every `i`.  Pair the lattice point `(a_i,k_i)` producing `d_i` with
row `s_i`.  For each group this gives a fixed permutation with

\[
                         s_r\geq Ta+k_r.                \tag{3.3}
\]

By the definition of the minimum in (2.1), for every nonnegative radius
vector,

\[
 \Phi_a(\boldsymbol\lambda)
 \leq\sum_{r\in I_a}k_r\lambda_r
 \leq\sum_{r\in I_a}(s_r-Ta)\lambda_r.                \tag{3.4}
\]

Consequently

\[
 \boxed{Ta\sum_r\lambda_r+\Phi_a(\boldsymbol\lambda)
        -\sum_rs_r\lambda_r\leq0.}                    \tag{3.5}
\]

This is stronger than the one-radius comparison `W<S`: for this admissible
minimal-cost terminal profile, **no choice of a radius for every group or
even every row produces positive radius credit**.

The statement is a limitation of a uniform Cauchy/triangle proof.  The
corresponding determinant coefficient might cancel, but proving that is a
new signed-minor theorem; formal collision order alone cannot discard it.

## 4. The tail cofactor is too small to rescue the estimate

From Note 1435,

\[
 |h_T(t)|\leq[T(1-\rho)]^{-1}.                         \tag{4.1}
\]

Even granting the optimistically best possible gain from (4.1), each tail
power saves at most `log T`, because `1-rho<=1`.  If

\[
 A_N=\sum_{i=1}^N a_i                                  \tag{4.2}
\]

for the `N` smallest lattice points (3.1), lattice summation gives

\[
 A_N=\Theta\left({N^{3/2}\over\sqrt T}\right).         \tag{4.3}
\]

For `T=D+2` and `N=binom(D+2,2)`, this is `Theta(D^(5/2))`.  Therefore the
entire cofactor credit is at most

\[
                         A_N\log T=O(D^{5/2}\log D),   \tag{4.4}
\]

whereas the arithmetic height to beat is

\[
 H_D={D+2\choose3}\log(D+1)=\Theta(D^3\log D).        \tag{4.5}
\]

The ratio in (4.4)/(4.5) is `O(D^(-1/2))`.  Source polynomial norms and
Hadamard factors are nonnegative costs in the same optimistic ledger:
discarding them can only make the attempted estimate easier.  In
particular, the factors `(1+rho_r)^j` and
`1+|x|+||G_T||_{rho_r}` cannot supply a missing contraction.

## 5. Group-radius formulation

If all rows in `I_a` use `rho_a`, write

\[
 S_a=\sum_{r\in I_a}s_r,\quad
 W_a=Tan_a+{n_a\choose2},\quad A_a=an_a.
\]

The optimistic logarithmic bound, omitting source growth, is

\[
 (S_a-W_a)\lambda_a-A_a\log(T(1-e^{-\lambda_a})).      \tag{5.1}
\]

The adverse assignment above has `S_a>=W_a` for every group.  Since
`log(T(1-e^{-lambda_a}))<=log T`, minimizing (5.1) over all group radii
can save at most `A_a log T`.  Summing reproduces (4.4).  Thus grouping
radii does not recover the missing `sqrt D` either.

## 6. Verdict

Multiradius Cauchy does not repair Note 1435 within the same norm-only
architecture:

1. row-dependent radii replace collision order by the alternant support
   function (2.1);
2. the minimal marginal-cost profile admits the exact dual certificate
   (3.2)--(3.5), so its radius credit is never positive;
3. the most optimistic residual `h_T^a` saving is only
   `O(D^(5/2) log D)`, a factor `sqrt D` below the cubic-logarithmic height;
4. source growth and wedge/Hadamard constants only worsen this ledger.

A viable continuation must prove an exact cancellation/nonoccurrence of
all adverse assignments, or use a non-Cauchy interpolation functional that
couples coefficient extraction to the determinant before taking absolute
values.  Merely assigning more radii cannot do it.

## 7. Verification

`tools/check-multiradius-cauchy-dual-obstruction.py` verifies the sorted
dual certificate, every group inequality, the convex support-function
inequality for random radius vectors, and the `D^(-1/2)` cofactor ratio.

