# Note 1728. The adjacent-star rank reduces to a low-side Schur--Pluecker determinant

## 1. Exact fixed-high-side reduction

For the appended row `(n,t)=(0,T)`, write an augmented column as

\[
 h_c=\binom{v_{T+1}(\beta_c)}{y_c v_T(\beta_c)},
 \qquad y_c=b^{i_c}\Theta^{j_c},                            \tag{1.1}
\]

where `v_m(z)=(1,z,...,z^{m-1})^t`.  Fix a high set `H` of `T+1`
columns and put

\[
 W_H=(v_{T+1}(\beta_h))_{h\in H}.                          \tag{1.2}
\]

For every other column define its Schur error column

\[
 s_c=y_c v_T(\beta_c)
 -(v_T(\beta_h)y_h)_{h\in H}W_H^{-1}v_{T+1}(\beta_c).      \tag{1.3}
\]

Eliminating the upper `T+1` rows proves, for every `T`-set `L`,

\[
 \boxed{
 \det(h_c)_{c\in H\cup L}
 =\pm\det(W_H)\det(s_c)_{c\in L}.}                         \tag{1.4}
\]

Equivalently, if `ell_h(z)` are the Lagrange polynomials on the high
frequencies, then

\[
 (s_c)_t=y_c\beta_c^t-
 \sum_{h\in H}\ell_h(\beta_c)y_h\beta_h^t,qquad0\le t<T. \tag{1.5}
\]

Thus all adjacent charts which keep `H` fixed are maximal minors of one
`T` by `(r^2-T-1)` Schur column matrix.  The coefficient-rank problem of
Note 1725 is a concrete Pluecker-coordinate problem on the **low** side; no
global kernel basis is involved.

## 2. The pivot charts seen in exact packets

Numerical RREF over `Q` at `(alpha,b)=(2/7,3)` selects the following swaps.
Indices use the column order with `j` first and `i` second.

| `(r,T)` | selected charts besides the base |
|:---:|:---|
| `(2,1)` | `0 -> 1` |
| `(3,1)` | `0 -> 1,3` |
| `(3,2)` | `0 -> 2,3,4,5` |
| `(3,3)` | `{3,6,7} x {4,5}` |
| `(4,3)` | `0 -> 3,4,...,11` |
| `(4,4)` | `{0,1,2} x {4,5,6,7}` |
| `(4,5)` | `{0,1,2,3} x {5,6,7}`, plus `4 -> 5` |

Here `R x E` means every exchange `c -> e` with `c in R`, `e in E`.
The high set remains fixed in every displayed pivot.  Far from the square
boundary a single moving low column can suffice; near the economic boundary
a rectangular block of removed and inserted columns is necessary.

This pattern suggests selecting a coefficient minor from a low-side exchange
rectangle.  It does not yet show that the minor is nonzero for arbitrary
`r,T`.

## 3. Three symbolic fixed-packet theorems

For the pivot sets above, form the square coefficient minor with rows
`[Theta^d]`, `0<=d<=D`.  Direct symbolic calculation gives

\[
 \begin{aligned}
 \mathcal D_{2,1}&=-\alpha(b-1)^2,\\
 \mathcal D_{3,1}&= 2\alpha(b-1)^2,\\
 \mathcal D_{3,2}&=-32\alpha^5b^5(2\alpha-1)^2
                   (2\alpha+1)^2(b-1)^{10}.                \tag{3.1}
 \end{aligned}
\]

Consequently the adjacent-star coefficient span is full for these three
packets whenever the displayed factors do not vanish.  In the last formula,
`alpha=0, +/-1/2` are frequency-collision values in the selected packet;
`b=0,1` are the expected orbit degeneracies.

This is genuine symbolic evidence for a confluent-Vandermonde factorization,
not merely a rational specialization.  However, symbolic factorization of
the `(3,3)` seven-by-seven coefficient minor did not finish within the
bounded computation.  No general product formula has been obtained.

## 4. The clean family `T=r-1`

Put `T=r-1`, take all `T+1` columns in the top layer, and take
`(0,0),...,(T-1,0)` in the bottom layer.  There are exactly `T^2`
outside columns.  The base together with all exchanges which remove `(0,0)`
therefore gives exactly `T^2+1` separated charts, the required number.

Fixing `(1,0),...,(T-1,0)` and writing `u=Theta^T`, contraction with their
cofactor row gives, for a moving column `(i,j)`,

\[
 p_{i,j}=b^i\Theta^j A(i+\alpha j,u)-uB(i+\alpha j,u).       \tag{4.1}
\]

Thus each middle layer occupies one nonzero residue class modulo `T`, plus
the zero residue class.  If the `u`-coefficient polynomials of `A` form a
basis of `K[z]_{<T}`, its nonzero-residue block has rank `T`; the unique
relation is the weighted finite difference

\[
 \lambda_i=(-1)^{T+i}{T\choose i}b^{T-i},\qquad0\le i\le T. \tag{4.2}
\]

After applying this relation, every middle layer contributes one
zero-residue column.  Together with the two bottom-layer candidates, these
form a final `(T+1)` by `(T+1)` determinant.  Full rank is therefore reduced
to two explicit nonvanishings: the basis determinant of `A`, and this final
zero-residue determinant.  This is a block-triangular reduction, not a proof
of either nonvanishing.  For `T=2` it is exactly the `(3,2)` determinant in
(3.1).  Note 1732 gives the exact product formula.

## 5. Why lowest-layer triangularity alone fails

After division by the common `Theta^kappa`, every layer-separated residual
has a nonzero constant term.  Hence all columns of the coefficient matrix
start in the same row.  Theta valuation supplies no triangular ordering
beyond proving that first row is nonzero.

For higher coefficients, formula (1.4) is the layer-sum formula

\[
 [\Theta^d]g_L=
 \sum_{\substack{Q\subset H\cup L,\ |Q|=T\\
                  \sum_{c\in Q}j_c=d+\kappa}}
 \epsilon_Q\Delta(\beta_Q)\Delta(\beta_{(H\cup L)\setminus Q})
 \prod_{c\in Q}b^{i_c}.                                    \tag{4.1}
\]

Only the lowest slice has a unique subset.  Middle slices contain many tied
subsets, and different exchange charts can have the same lowest and highest
layer sums.  A proof based only on ordering by `Theta` degree therefore
stops after one pivot.

There is also a dimension obstruction to a one-moving-column proof.  At
`(3,3)` only two columns lie outside the base, so the base plus swaps of one
fixed column has size at most three, while the coefficient space has
dimension seven.  The rectangular exchange block is essential, not an RREF
artifact.

## 6. A precise conditional general theorem

Choose a high set `H`, a low base `L`, and an exchange set
`P subset {base} union (L x E)` of size `D+1`.  Let

\[
 \mathcal D_{H,L,P}(\alpha,b)
 =\det\bigl([\Theta^d]g_J\bigr)_{0\le d\le D,J\in P}.      \tag{5.1}
\]

Then:

> If `D_{H,L,P}` is nonzero, the selected adjacent residuals span
> `K[Theta]_{<=D}` over `K(alpha,b)` and give a constant residual lift.
> If, in addition, the inverse of this coefficient matrix has logarithmic
> height `O(T log T+poly(r)log r)`, the final lift has the required additive
> height up to the normalized cofactor-vector cost.

The first implication is elementary linear algebra and (1.4); the second is
the exact height ledger of Note 1725.  What remains is not to restate (5.1),
but to factor it or identify a unique monomial uniformly.

The small factorizations (3.1) suggest a product of frequency differences,
powers of `b`, and powers of `b-1`.  The exchange rectangles in Section 2
suggest a Cauchy--Binet/confluent-Vandermonde proof.  At present, tied
layer-sum terms in (4.1) prevent isolating a unique `alpha,b` monomial in the
general determinant.

There is one particularly clean infinite candidate family.  Put `T=r-1`,
take as low columns `0,...,r-2`, and take the complete top layer as the high
set.  Then

\[
 D=(r-1)^2=r^2-(2T+1),                                   \tag{5.2}
\]

so the number of columns outside the base is exactly the residual degree.
The base together with all charts obtained by replacing low column `0` by
one outside column therefore gives exactly `D+1` separated charts.  For
`r=3` this is precisely the factorized `(3,2)` determinant in (3.1).  A
general factorization of this square family is the first uniform target;
it is not proved here, and it still lies below the economic window
`T` of order `r^2`.

## 7. Status

Proved here:

1. the fixed-high-side Schur--Lagrange reduction (1.3)--(1.5);
2. exact pivot patterns in the audited packets;
3. the symbolic factorization and full-rank theorem (3.1) for three packets;
4. the failure of a valuation-only or one-moving-column general proof.

Conjectural: a nonzero confluent-Vandermonde factorization of (5.1) for the
economic high--low exchange rectangle, and an additive entrywise inverse
height bound.

No general full-rank theorem, height theorem, or Schanuel consequence is
claimed.

## 8. Exact checks

`tools/check-symbolic-adjacent-star-minors.py` constructs the true symbolic
residuals and verifies all three factorizations in (3.1).
`tools/check-adjacent-star-constant-span.py` records the pivot exchange
patterns and verifies the numerical ranks from which Section 2 was inferred.
