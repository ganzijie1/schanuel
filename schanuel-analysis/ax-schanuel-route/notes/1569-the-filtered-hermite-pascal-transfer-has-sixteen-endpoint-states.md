# Note 1569. A conditional sixteen-endpoint Hermite--Pascal transfer and its missing flag lemma

Note 1567 reduces the complete Newton--Morse defect to the exact causal
increment

\[
 c_a-c_{a-1}=\dim {Y_a\over H X_{a+1}+G\ker F}.                  \tag{0.1}
\]

This note formulates a deliberately nonoptimal candidate bound

\[
                         \boxed{c_a-c_{a-1}\le16.}               \tag{0.2}
\]

The proposed route uses the complete old kernel in (0.1), not only the explicit
packet of Note 1567.  The proof is a two-digit filtered Morse elimination.
Its critical cells are the endpoints of the four intervals
\(I_{a-1}^{(D)},I_a^{(D)},I_{a+1}^{(D)},J_a^{(D-1)}\) after they are split at
a multiple of \(p\).  The flagged augmentation assertion needed to justify
this endpoint charge is not proved below.  Consequently (0.2) and all of its
consequences are conditional.  The finite data give increments at most three.

## 1. The invariant Frobenius coordinate

Fix a prime \(p>D\) and put

\[
                              Z=K^p-K.
\]

Translation fixes \(Z\):

\[
 (K+1)^p-(K+1)=K^p-K,
 \qquad \Delta_K Z=0.                                  \tag{1.1}
\]

Every exponent in the Ferrers diagram is smaller than \(p^2\).  Thus every
monomial has two digits \(q=rp+b\), \(0\le r,b<p\), and

\[
 K^{rp+b}=K^b(K+Z)^r.
\]

Ordered first by \(r\) and then by \(b\), this is a unitriangular change
between the ordinary monomials and

\[
                         Z^iK^j,\qquad0\le i,j<p.       \tag{1.2}
\]

On (1.2), horizontal difference is \(\mathbf F_p[Z]\)-linear and

\[
 \Delta_K(Z^iK^j)
 =Z^i\bigl(jK^{j-1}+\text{terms of smaller }K\text{-degree}\bigr).\tag{1.3}
\]

For \(1\le j<p\), the displayed coefficient is a unit.  Hence a consecutive
run which does not cross \(j=0\) has the usual unitriangular horizontal
contraction.  A run can fail to contract only at one of its two endpoints.

## 2. Four intervals and their endpoint set

For an integer interval \(I\) of length less than \(p\), split it according
to the quotient in \(q=rp+b\).  It has at most two nonempty runs.  Define
\(\partial_p I\) to contain the first and last exponent in every run.  Then

\[
                         |\partial_p I|\le4.            \tag{2.1}
\]

Repeated endpoints are counted only once.  In particular, a multiple of
\(p\), where the leading coefficient in the ordinary \(K\)-basis vanishes,
is already a run endpoint; no extra critical cell is required.

At causal stage \(a\), put

\[
 \mathcal E_a=\partial_p I_{a-1}^{(D)}\cup
            \partial_p I_a^{(D)}\cup
            \partial_p I_{a+1}^{(D)}\cup
            \partial_p J_a^{(D-1)},                  \tag{2.2}
\]

omitting inactive intervals.  Note 1559 proves that every one of these
intervals has length less than \(p\).  Therefore

\[
                              |\mathcal E_a|\le16.        \tag{2.3}
\]

## 3. Flagged Pascal augmentation

The leading arrow (1.3) alone cannot bridge the displacement between the
degree-
\(D\) and degree-\(D-1\) cutoffs.  The required statement is instead a
flagged Pascal augmentation lemma.

> **Flagged Pascal augmentation conjecture.**  Split every consecutive exponent
> interval of length less than \(p\) into its at-most-two \(p\)-runs.  Take a
> causal prefix of the complete monic Newton matrix of \(\Delta_K\), retain
> a maximal minor for the old prefix, and adjoin one target layer and its
> permitted source layer.  That minor can be augmented to cover every new
> target row except rows indexed by the split endpoints of the four changed
> intervals.  The augmented minor is a unit modulo \(p\).

### Evidence and the exact gap

For source exponent \(Q=Rp+B\) and target exponent \(q=sp+b\), Lucas gives

\[
 {Q\choose q}={R\choose s}{B\choose b}\pmod p.                   \tag{3.1}
\]

On a fixed pair of runs, \(R,s\) are constant.  If the block is admissible,
the first factor is a unit and the second factor is an ordinary Pascal
matrix with indices strictly below \(p\).  Consecutive row minors selected
from its left or right boundary have the form

\[
 \det\left({B_i\choose b_0+j}\right)_{0\le i,j<m}
 ={\prod_i(B_i)_{b_0}\prod_{i<j}(B_j-B_i)
    \over\prod_{j=0}^{m-1}(b_0+j)!},                            \tag{3.2}
\]

where \((x)_r=x(x-1)\cdots(x-r+1)\).  Whenever the corresponding
noncrossing paths exist, every factor in (3.2) is nonzero
modulo \(p\).  Thus each boundary-greedy Pascal minor is a unit.  The same
calculation is the confluent Hermite determinant: repeated-node factors add
factorials of orders at most \(D<p\), which are also units.

The nonzero pattern is a convex Ferrers graph on every pair of runs.
Retain the old noncrossing path family supplied by the chosen old maximal
minor.  Add the new target rows in their interval order.  The usual
augmenting-path picture suggests that failure should be charged to an
endpoint.  What is missing is a Hall theorem for the actual four-interval
flag which proves both that every relevant Lucas block is admissible and
that distinct unmatched rows charge to distinct endpoints.  Convexity alone
does not imply this: an interval graph may have arbitrarily many unmatched
vertices at one endpoint when source capacity is too small.

There is a concrete warning at the first degree where the bare capacity jump
exceeds the proposed constant.  At \(D=4838\), the stage \(a=34\) prefix has
exactly 7105 target rows and 7105 permitted source columns, while stage
\(a=35\) has 7122 target rows and still only 7105 source columns.  Thus

\[
 c_{35}\ge17.                                                   \tag{3.3}
\]

This is not by itself a counterexample to (0.2), because the square stage may
already have \(c_{34}>0\).  It does show that (0.2) would force
\(c_{34}\ge1\), and that an endpoint proof cannot use interval capacity alone.
To turn this stress test into a counterexample it would suffice to prove that
the \(7105\times7105\) stage-34 block is nonsingular for one relevant prime.
Conversely, a proof of (0.2) must exhibit the old obstruction which is already
present in that square block.

More precisely, this is a counterexample to an endpoint-only proof strategy
which tries to bound the *bare* row-minus-column jump by sixteen.  It is not a
counterexample to the full-Newton endpoint support statement, because unused
old columns and the complete old kernel can absorb new rows.  This compensation
already occurs at the earlier capacity record degrees (using the least relevant
prime in each row):

| \(D\) | \(p\) | terminal \(a\) | bare deficit jump | old \(c_{a-1}\) | actual \(c_a-c_{a-1}\) |
|---:|---:|---:|---:|---:|---:|
| 8 | 11 | 5 | 1 | 4 | 1 |
| 14 | 17 | 7 | 2 | 3 | 0 |
| 16 | 17 | 7 | 3 | 3 | 2 |
| 48 | 53 | 9 | 4 | 3 | 1 |

This suggests replacing the local invariant.  If \(R_a,C_a\) are the row and
column counts of the causal prefix and \(r_a\) is its rank, define

\[
 d_a=(R_a-C_a)_+,
 \qquad
 \rho_a=c_a-d_a=\min(R_a,C_a)-r_a.                              \tag{3.4}
\]

Thus \(d_a\) is the unavoidable dimensional cokernel and \(\rho_a\) is the
rank defect beyond dimension.  The exact identity

\[
 c_a-c_{a-1}=(d_a-d_{a-1})+(\rho_a-\rho_{a-1})                 \tag{3.5}
\]

allows a large terminal capacity jump to be paid for by a decrease of the old
rank-defect potential.  A more natural filtered transfer theorem would bound
only the positive increments of \(\rho_a\), or directly prove
\(\rho_{L_D-1}=O(L_D)\).  In the three-prime-per-degree exact scan through
\(D=60\), the largest observed signed increment \(\rho_a-\rho_{a-1}\) is
three (the minimum is minus three).  This is evidence, not a proof, but it
survives the capacity obstruction above.

The corresponding corrected flag lemma is the rank-augmentation inequality

\[
 r_a-r_{a-1}\ge
 \bigl(\min(R_a,C_a)-\min(R_{a-1},C_{a-1})\bigr)-16,             \tag{3.6}
\]

equivalently \(\rho_a-\rho_{a-1}\le16\).  This asks an old maximal minor to
grow by the newly available *smaller-side capacity*, up to endpoint loss.  It
does not demand a pivot for every new target row when there are not enough
columns.  Summation would give \(\rho_{L_D-1}\le16L_D\).  Since the final
nullity has the exact decomposition

\[
 \operatorname{null}A=(S_D-S_{D-1})_++\rho_{L_D-1},             \tag{3.7}
\]

Note 1563's proved size bound would then directly yield
\(\epsilon(D,p)\le18L_D\).  Thus this corrected lemma is sufficient for the
compression goal even if the original pointwise bound (0.2) is false.

It remains to pass from the horizontal Pascal matrix to complete Newton
normal form.  The transition and relations are

\[
 N_v^{(D)}=\widetilde N_v+a_{D,v}\widetilde N_{v-1},              \tag{3.8}
\]
\[
 G_w=Q_{\sigma_w}(K)\widetilde N_w+
                  \sum_{u>w}c_{w,u}(K)\widetilde N_u.             \tag{3.9}
\]

All nonzero \(a_{D,v}\) and all Newton interpolation denominators are units
because \(p>D\).  Equations (3.8)--(3.9) are block unitriangular operations
in the causal layer flag.  Within one layer, monic division replaces a
nonstandard leading power only by smaller \(K\)-powers; hence its restriction
to the interior of a coefficient run is again unitriangular.  A truncated
triangular chain can lose a pivot only at its first or last retained
position, already included in (2.2).  Cross-layer terms have \(u>w\) and are
absorbed by the later vertices of the same augmenting path.  Therefore these
operations preserve every already chosen old prefix minor and transform
each new Pascal/Hermite diagonal block by unitriangular row and column
operations, modulo the charged endpoints, would prove the conjecture.
However, restriction to the high window need not preserve a unitriangular
operation: omitted low coordinates can return through a higher Newton
layer.  Proving that this commutator is endpoint-supported is exactly the
filtered comparison gap, not a consequence of monicity.  Likewise, an
explicit block diagram is still required to identify the new columns after
retaining the old minor with \(H X_{a+1}+G\ker F\) in (0.1).

This proof uses a whole Pascal/Hermite minor, not survival of an individual
raw leading coordinate.  The relocation examples of Note 1541 therefore do
not contradict it.

## 4. Conditional cokernel bound

Assume the flagged Pascal augmentation conjecture.  Then every class has
a representative supported on the endpoint set (2.2).  Hence

\[
 c_a-c_{a-1}\le |\mathcal E_a|\le16,                            \tag{4.1}
\]

which would prove (0.2).  Summing over the \(L_D\) active target layers gives

\[
                       \operatorname {coker}A_{D,p}\le16L_D.     \tag{4.2}
\]

Combining (4.2) with Note 1563's
\(\max(0,S_D-S_{D-1})\le2L_D\) yields

\[
 \boxed{\epsilon(D,p)\le18L_D=O(D^{1/3}).}                       \tag{4.3}
\]

Thus the conjecture would give the required asymptotic size.  This
does not prove the remaining \(p^2\)-saturated Schur block is nonsingular,
and therefore is not a proof of the saturated-prefix theorem or Schanuel.

## 5. Exact audit and the nonoptimal constant

The checker uses truncated monic relations only through the last active
target layer.  One-sided Hessenberg causality makes this exactly equal to
the full normal form; discarded later layers cannot return.  It agrees
entry by entry with the earlier dense implementation in the overlap range.

With three primes per degree through \(D=60\), every exact increment is at
most three.  At \(D=50\), all 105 relevant primes give the distribution

\[
 \#\{p:\max_a(c_a-c_{a-1})=1,2,3\}=94,7,4.                       \tag{5.1}
\]

No value four occurs.  These computations support a sharper theorem but are
not used in (4.1).

`tools/check-filtered-hermite-pascal-transfer.py` constructs the truncated
normal form over \(\mathbf F_p\), compares it with the dense implementation,
computes every causal prefix increment, verifies the bound sixteen, and
performs the all-prime \(D=50\) anchor scan.  Its separate prime-independent
capacity audit finds the first bare deficit jump greater than sixteen at
\((D,a)=(4838,35)\), exactly as above.  It checks the numerical statements,
not the unproved endpoint support, Hall injection, restricted unitriangular
assertions, or nonsingularity of the stage-34 stress block.
