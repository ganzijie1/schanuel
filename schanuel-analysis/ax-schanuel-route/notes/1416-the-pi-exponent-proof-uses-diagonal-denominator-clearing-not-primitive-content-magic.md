# Note 1416: the pi-exponent proof uses diagonal denominator clearing, not primitive-content magic

## 1. Source and verification boundary

The local source is OpenAI's September 24, 2026 preprint
`openai-math/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026`.
Its editable proof is in `build/main.tex` and
`build/sections/{interpolation,determinant,conclusion}.tex`.  The workspace
also contains the release PDF, a reasoning-trace PDF, and earlier route
audits in root Notes 03, 270 and 401.

The repository itself says that its results are at different stages of
verification.  The present note audits the exact arithmetic mechanism in
the displayed proof.  It does not independently reprove the long
separated-weight interpolation theorem, and it does not treat the headline
as an input to Schanuel.

## 2. One determinant carries all three budgets

Fix a hypothetical approximation exponent `nu>2` and rational
approximations

\[
 \left|\pi-{p_i\over q_i}\right|\le q_i^{-\nu},\qquad
 r_i={2\mathrm i p_i\over q_i},\qquad
 w_i=\lceil\log q_i\rceil.                              \tag{2.1}
\]

The polynomial columns are full weighted-simplex monomials

\[
 P(Y,X)=Y^hX^\alpha,\qquad w_0h+w\alpha\le H,            \tag{2.2}
\]

and rows are triples

\[
 \rho=(j,s,\beta),\qquad
 v_0s+{w\beta\over\theta}<H.                            \tag{2.3}
\]

Put

\[
 T_i=\left\lceil{F_0w_i\over v_0}\right\rceil,
 \qquad
 G_i(t)=\sum_{1\le k<T_i}{(-1)^{k+1}t^k\over k}.        \tag{2.4}
\]

The matrix entry is

\[
 A_{(j,s,\beta),(h,\alpha)}
 =[t^su^\beta](1+t)^h
 \prod_i(jr_i+G_i(t)+u_i)^{\alpha_i}.                   \tag{2.5}
\]

The interpolation theorem says that, for sufficiently large divisible
`H`, this matrix has full row rank.  A square minor `Delta_H` using every
row is therefore nonzero.  This same minor supports three logically
separate estimates:

1. the simplex and row cutoffs give `M=Theta(H^(m+1))` prescribed jets;
2. rational centers and the coefficients `1/k` in (2.4) give an arithmetic
   lower bound after clearing denominators;
3. translation to the exact periods `2 pi i j` gives an analytic upper
   bound from either approximation-error powers or repeated-degree
   determinant collisions.

There is no independently chosen small auxiliary coefficient vector whose
height must later be estimated.  The coefficient-height ledger is the
column/row scaling ledger of this determinant.

## 3. How high-order information remains exact

The tail

\[
 \tau_i(t)=G_i(t)-\log(1+t)                              \tag{3.1}
\]

starts in degree `T_i`.  Its first omitted weighted term lies beyond the
interpolation cutoff required for the filtration-preserving substitution.
Thus replacing the formal logarithm by `G_i` does not approximately
preserve the finite jet packet: it gives an invertible triangular change on
that packet.  This is the exact algebraic step that makes (2.5) rational.

Afterward the proof restores the full logarithm analytically.  A row with
transverse index `beta` becomes a finite sum of exact-period test rows
indexed by `a>=beta`.  The scalar of such a term satisfies

\[
 |\xi|\le
 \exp\{-\nu w(a-\beta)+H E_{tr}\}.                      \tag{3.2}
\]

For fixed `a`, all translated rows use the same coefficient vectors of the
entire functions

\[
 f_{a,P}(z)=[u^a]P(e^z,z+u).                             \tag{3.3}
\]

In the Taylor expansion of the determinant, two rows with the same pair
`(a,d)` are equal and their summand vanishes.  If `n_a` rows have the same
`a`, their Taylor degrees must therefore be distinct and cost at least

\[
                         0+1+\cdots+(n_a-1)
                         ={n_a\choose2}.                 \tag{3.4}
\]

This is the source of the quadratic collision saving.  It is determinant
antisymmetry, not high-order vanishing of each column separately.

## 4. The paper's arithmetic clearing

Let

\[
 L_i=\operatorname {lcm}(1,\ldots,T_i-1),qquad
 D_H=\prod_iL_i^{\lfloor H/w_i\rfloor}.                 \tag{4.1}
\]

Scale column `(h,alpha)` by `prod q_i^(alpha_i)` and row
`(j,s,beta)` by `prod q_i^(-beta_i)`.  A nonzero scaled entry is

\[
 \prod_i{\alpha_i\choose\beta_i}[t^s](1+t)^h
 \prod_i\bigl(q_i jr_i+q_iG_i(t)\bigr)^{\alpha_i-\beta_i}. 
                                                                  \tag{4.2}
\]

Here `q_i j r_i=2 i j p_i` is a Gaussian integer.  Since the denominator
in coordinate `i` divides `L_i^(alpha_i-beta_i)`, it divides the common
`D_H`.  Multiplying every matrix entry by `D_H` makes the determinant a
nonzero Gaussian integer after the row/column scalings.  Hence its modulus
is at least one.

The resulting lower-bound costs are:

* at most `H` per selected column from `sum alpha_i log q_i`;
* a recovery `MH bar b` from the row factors `beta`;
* `M log D_H` for the common entry denominator;
* small rounding errors because `w_i-log q_i` lies in `[0,1)`.

The elementary bound `log lcm(1,...,N)=O(N)` makes the last cost linear in
`H`.  This is how the proof controls denominators and coefficient height on
the same scale as the jet order.

## 5. A sharper shared-denominator factorization

The displayed entries have more structure than the proof uses.  Instead of
multiplying every entry by the same `D_H`, also scale column `(h,alpha)` by
`prod L_i^(alpha_i)` and row `(j,s,beta)` by
`prod L_i^(-beta_i)`.  Then every nonzero entry is multiplied by

\[
                         \prod_iL_i^{\alpha_i-\beta_i},  \tag{5.1}
\]

which clears it by (4.2).  Therefore the matrix is already over `Z[i]`
after the combined diagonal `(q_iL_i)` scaling.  For any nonzero square
minor,

\[
 \boxed{
 \log|\Delta_H|\ge
 -\sum_i\left(\sum_{c}\alpha_{c,i}-
               \sum_{r}\beta_{r,i}\right)
       (\log q_i+\log L_i).}                            \tag{5.2}
\]

The exponents in parentheses are nonnegative whenever the determinant is
nonzero: every nonzero permutation term pairs each row with a column
satisfying `beta<=alpha`, and summing gives the claim.

Formula (5.2) is a genuine shared-denominator cancellation.  It charges the
actual total exponent occurring in the determinant, rather than `M` copies
of the largest entry denominator.  In particular, the `L_i` contribution
recovers the row exponents just as the paper already recovers the `q_i`
contribution.  A crude per-column estimate changes the main truncation cost
from roughly

\[
                 M H\sum_i{\log L_i\over w_i}            \tag{5.3}
\]

to

\[
                 \sum_{c,i}\alpha_{c,i}\log L_i
                 -\sum_{r,i}\beta_{r,i}\log L_i.        \tag{5.4}

Because `log L_i=O(F_0w_i/v_0)`, (5.4) is bounded at the column level by
`O(MHF_0/v_0)`, rather than the universal `m`-fold charge in (5.3), before
the positive row recovery.  The checker below verifies the exact
integrality and determinant identity on a nontrivial Gaussian-rational
minor.

This is not an unexplained primitive-content miracle.  It is a diagonal
factorization forced by the triangular condition `beta<=alpha`.  Further
gcd/content cancellation of the integral determinant may occur, but the
paper proves no uniform formula for it.

## 6. What is and is not present

The proof contains:

* one nonzero interpolation determinant, selected abstractly by full row
  rank;
* a common LCM for every truncated logarithm;
* separable row and column powers of the center denominators;
* an exact row-translation identity;
* determinant collision from repeated Taylor degrees.

It does **not** contain:

* an explicit recurrence for `Delta_H`;
* a closed determinant evaluation or a sign formula;
* a primitive-content theorem beyond Gaussian integrality;
* a family of several auxiliary polynomials with a locally finite common
  zero set;
* an algebraic lower bound for values at an arbitrary transcendental point.

Nonvanishing comes from the geometric interpolation theorem, not from a
Hermite recurrence.  Smallness comes from the two-alternative analytic
argument, not from factorial decay of one remainder.

## 7. Transfer to the exp/Schanuel route

Three mechanisms are portable in principle.

1. **Diagonal denominator clearing.**  If a Ferrers jet packet has entries
   zero unless `beta<=alpha`, and each coordinate series has one controlled
   denominator `L_i`, then (5.1)--(5.2) should replace entrywise clearing.
   This is directly relevant to the primitive bordered matrices of Notes
   1403--1412.
2. **Grouped collision.**  If translation to several exact leaf centers
   makes rows with one transverse label share the same entire coefficient
   vectors, determinant antisymmetry gives the quadratic saving (3.4).
3. **Order of choices.**  Uniform interpolation thresholds must be fixed
   before choosing arithmetic centers; dimension and centers must be fixed
   before the degree tends to infinity.

The indispensable pi-specific anchors are not portable automatically:

\[
 e^{2\pi\mathrm i j}=1,qquad
 q_i jr_i=2\mathrm i j p_i\in\mathbf Z[\mathrm i],qquad
 |r_i-2\pi\mathrm i|\ll q_i^{-\nu}.                     \tag{7.1}
\]

The first makes translated rows share exact coefficient vectors, the second
places the cleared minor in a fixed number-field lattice, and the third
supplies the high-transverse-index small factor (3.2).  At a generic
Schanuel point the jet entries are generally transcendental, so no choice of
LCM turns the determinant into an algebraic integer.  The present route has
partial analogues of the low-index collision branch, but no analogue of
the `nu>2` translation-error branch; root Notes 270 and 401 identify the
resulting critical wall.

For algebraic exponential anchors such as `log 2` and `log 3`, diagonal
LCM clearing is more plausible, but one must still construct several
strictly nonzero small values and quantitative local isolation.  Formula
(5.2) improves a denominator ledger; it does not supply those missing
objects or prove Schanuel.

## 8. Verification

Run

```text
python tools/check-pi-arithmetic-clearing.py
```

The checker verifies the truncation-tail order, exact entrywise Gaussian
integrality under both the paper's common clearing and the sharper diagonal
clearing, a nonzero determinant scaling identity, the exponent saving over
entrywise clearing, and the repeated-degree collision count.
