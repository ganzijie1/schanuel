# Note 1734. The `T=r-1` rank theorem does not black-box lift to the economic window

## 1. Question and verdict

Assume the clean candidate theorem left open in Note 1728:

> For `T_0=r-1`, the selected adjacent-star residuals have full coefficient
> rank `D_0+1`, where
> \[
> D_0=(r-1)^2.                                             \tag{1.1}
> \]

Can compounds, Cauchy--Binet, or a decomposition into jet blocks promote
this theorem to the economic range

\[
 T\asymp r^2,\qquad 2T+1\le r^2?                         \tag{1.2}
\]

The `T=r-1` statement alone is insufficient.  Its degree ledger has the
right scale for iteration, but three missing compatibility properties are
not consequences of local full rank:

1. shifted jet blocks must satisfy a **hereditary** version of the theorem
   after columns used by earlier blocks have been removed;
2. Cauchy--Binet must have a distinguished nonzero column allocation, or a
   sign/valuation rule preventing cancellation among allocations;
3. separate block-layer variables must survive the diagonal specialization
   `Theta_1=...=Theta_s=Theta`.

All three fail for general block matrices.  In the Hermite residual formula,
every normalized layer-separated residual has a nonzero constant term and
middle coefficients are sums over many subsets with the same layer sum.
Thus the currently available `Theta` filtration does not make the desired
block matrix triangular.

Section 6 gives a strict block-induction statement which would work.  It is
a new hereditary associated-graded theorem, not a consequence of the
conjectural `T=r-1` full-rank result.  No economic-window rank theorem is
proved here.

## 2. Why the numerical scales look promising

Write

\[
 T=s(r-1)+\tau,\qquad0\le\tau<r-1.                       \tag{2.1}
\]

Ignoring the last partial block, the product of `s` local residual degrees
has maximum degree

\[
 sD_0=s(r-1)^2\sim T(r-1),                                \tag{2.2}
\]

which is exactly the cubic scale of the economic residual coefficient
space when `T` has order `r^2`.  Likewise, allocating `2r-1` completely
disjoint columns to each full jet block asks for

\[
 s(2r-1)=2T+s\le r^2.                                     \tag{2.3}
\]

The global row condition is only `2T+1<=r^2`.  Literal disjoint blocks
therefore demand exactly `s-1` additional columns.  They are impossible in
the thin boundary strip

\[
 0\le r^2-(2T+1)<s-1.                                    \tag{2.4}
\]

For every fixed density `T<=(1/2-epsilon)r^2`, the quadratic slack
eventually dominates this linear tax, so a crude count does not rule out
block induction in the interior economic window.  At the sharp boundary it
does rule out completely disjoint replication; shared pivots or a coupled
construction would be necessary.

Away from (2.4), feasibility is still only a ledger.  It supplies neither
the required disjoint local pivots nor a noncancelling determinant.

## 3. The local theorem consumes the whole column universe

At `T_0=r-1`, the clean base has `2r-1` columns and exactly

\[
 r^2-(2r-1)=(r-1)^2=D_0                                  \tag{3.1}
\]

outside columns.  The candidate coefficient matrix consists of the base
and all `D_0` replacements of one low column.  Hence the black-box theorem
uses all `r^2` columns of the box, not merely its `2r-1` base columns.

Replicating this black box `s` times with disjoint inputs would require
`s r^2` columns.  The actual economic packet still has only `r^2` columns.
For every `s>1`, literal disjoint replication is impossible.

One may try to reuse the outside columns.  But then the local selected
minors are not independent resources.  A full-rank minor for one row block
can use exactly the same pivot columns as every other block.  Individual
row-block ranks do not imply that their stacked row spaces are independent.
The scalar-block matrix

\[
 \begin{pmatrix}1&1\\1&1\end{pmatrix}                    \tag{3.2}
\]

has both one-row blocks of full row rank and both diagonal blocks nonzero,
but its full determinant is zero.

Therefore an induction needs a theorem which remains true after prescribed
column deletions or Schur complementation.  The unqualified `T=r-1`
theorem has no such hereditary clause.

## 4. Compounds do not supply the missing transversality

For a linear map `A` of rank `rho`, the `k`th compound has rank
`binom(rho,k)`.  This faithfully transports rank already present in one
map.  It does not prove that several row-block maps have independent row
spaces, nor does it choose disjoint pivot sets for them.

At the coefficient level, `s` local theorems would first give a tensor
product

\[
 \bigotimes_{u=1}^s K[\Theta_u]_{\le D_0}.                \tag{4.1}
\]

This space has dimension `(D_0+1)^s`.  Actual Hermite residuals use one
variable, so multiplication and diagonal specialization map (4.1) to

\[
 K[\Theta]_{\le sD_0},\qquad
 p_1\otimes\cdots\otimes p_s\longmapsto
 \prod_u p_u(\Theta),                                    \tag{4.2}
\]

whose dimension is only `sD_0+1`.  The kernel has dimension

\[
 (D_0+1)^s-(sD_0+1)>0\qquad(s,D_0\ge2).                 \tag{4.3}
\]

Consequently tensor/compound full rank can disappear after total-layer
collapse.  The elementary polynomial

\[
 \Theta_1-\Theta_2                                       \tag{4.4}
\]

is nonzero before specialization and vanishes identically when
`Theta_1=Theta_2`.

This is the algebraic version of the layer-sum problem in Note 1728:
different exponent vectors `(d_1,...,d_s)` with the same total degree
contribute to the same coefficient row.

## 5. Cauchy--Binet terms can cancel exactly

Suppose two local scalar diagonal blocks are nonzero.  Even then the
off-diagonal blocks can cancel their determinant product:

\[
 B(X_1,X_2)=
 \begin{pmatrix}1&X_1\\1&X_2\end{pmatrix},\qquad
 \det B=X_2-X_1.                                         \tag{5.1}
\]

Over separate layer variables the determinant is nonzero.  On the actual
diagonal `X_1=X_2=Theta`, it vanishes.  In Cauchy--Binet language the two
nonzero column allocations have equal layer weight and opposite signs.

The genuine residual coefficient formula has the same shape:

\[
 [\Theta^d]g_J=
 \sum_{\substack{Q\subset J,\ |Q|=T\\
                  \sum_{c\in Q}j_c=d+\kappa}}
 \epsilon_Q\Delta(\beta_Q)\Delta(\beta_{J\setminus Q})
 \prod_{c\in Q}b^{i_c}.                                  \tag{5.2}
\]

Only the lowest layer-separated slice has a unique subset.  Middle slices
have many tied layer sums.  A local theorem for `T=r-1` says that a certain
sum is nonzero after all cancellations at that one size.  It gives no
unique term or common sign which remains valid when several such sums are
convolved.

Nor does raw `Theta` valuation give block echelon form.  After removal of
the common `Theta^kappa`, every selected layer-separated residual has a
nonzero constant coefficient.  Hence all proposed block columns meet the
first coefficient row; later blocks are not shifted into disjoint degree
windows.

## 6. A strict block-induction statement that would suffice

The following is the precise usable target.

### Proposition 6.1 (filtered hereditary block induction)

Let `C_T=([Theta^d]g_J)` be a selected global residual coefficient matrix.
Partition a square row minor into consecutive degree windows
`I_1,...,I_s` and its selected columns into sets `P_1,...,P_s`, with
`|I_u|=|P_u|`.  Suppose:

1. **heredity:** after deleting `P_1,...,P_{u-1}` and taking the Schur
   quotient by the preceding row windows, the block on `I_u x P_u` is a
   monomial shift and invertible row/column transform of a `T_0=r-1`
   coefficient minor (or of a stated final partial-block theorem);
2. **filtration separation:**
   \[
   C_T[I_u,P_v]=0\qquad(u<v);                              \tag{6.1}
   \]
   equivalently, the associated-graded coefficient map is block lower
   triangular;
3. **diagonal survival:** the diagonal determinants in (1) remain nonzero
   after every block-layer variable is specialized to the single actual
   variable `Theta`.

Then

\[
 \det C_T[\cup I_u,\cup P_u]
   =\pm\prod_{u=1}^s\det C_u\ne0,                         \tag{6.2}
\]

so the selected global residuals have full coefficient rank.

The proof is ordinary block-triangular determinant expansion.  An
equivalent Cauchy--Binet formulation replaces (6.1) by a weight filtration
for which exactly one minimal column allocation survives and its local
minor product is nonzero.

This proposition is deliberately stronger than local full rank.  Each
extra clause is necessary:

* without heredity, all blocks may demand the same pivots as in (3.2);
* without filtration separation, off-diagonal allocations cancel as in
  (5.1);
* without diagonal survival, a nonzero multigraded determinant can lie in
  the ideal `(Theta_u-Theta_v)` and vanish in the actual packet.

For height applications, one would additionally need the block transforms
and Schur complements to have additive total height.  That issue is
separate from the existence-rank statement audited here.

## 7. What a Hermite proof must newly establish

There are three plausible, but presently unproved, ways to verify
Proposition 6.1 for the economical grid.

1. **Hereditary shifted-jet theorem.**  Prove the `r-1` factorization for
   arbitrary consecutive jet intervals and after an admissible set of
   columns has been removed, with a Hall/Rado condition guaranteeing
   disjoint pivots for every union of blocks.
2. **A refined multigrading.**  Introduce block variables, identify a
   unique exponent vector in the global determinant, and prove that its
   coefficient survives diagonal specialization.  Total `Theta` degree
   alone is too coarse.
3. **Sign-regular Cauchy--Binet.**  Find a real ordering and normalization
   for which all tied column allocations have the same sign.  Existing
   HCIZ positivity controls evaluated raw minors, not the signed
   coefficient slices (5.2), so it does not yet provide this.

A theorem only saying that each shifted `r-1` row block has full rank is
not enough.  The needed assertion is simultaneous and matroidal: the block
row spaces must admit compatible disjoint pivots, and their associated-
graded determinant must not cancel.

## 8. Exact boundary

The conditional `T=r-1` theorem remains a useful base case.  The matching
degree identity (2.2) explains why block induction is worth pursuing.
Equation (2.4) gives a strict dimension obstruction to completely disjoint
blocks in the last linear-width strip below the half-density boundary, but
not in a fixed-density interior window.

But the implication

\[
 \text{full rank at }T=r-1
 \quad\Longrightarrow\quad
 \text{full rank for }T\asymp r^2                         \tag{8.1}
\]

is false as an abstract compound/Cauchy--Binet principle.  It becomes valid
only after adding the hereditary filtered hypotheses of Proposition 6.1 or
an equivalent noncancellation theorem specialized to the Hermite grid.

No such theorem, economic-window rank result, or height result is claimed.

## 9. Checker

`tools/check-r-minus-one-block-induction-obstruction.py` verifies the
resource counts, tensor-to-total-degree kernel, full local-block/singular-
global counterexamples, diagonal-specialization cancellation, layer-sum
collisions, and the block-triangular determinant identity.  It is a finite
linear-algebra audit, not a proof for the Hermite matrix.
