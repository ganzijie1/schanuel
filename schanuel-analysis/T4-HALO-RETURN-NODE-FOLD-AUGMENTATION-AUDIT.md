# T4 halo-return and node-fold augmentation audit

Date: 2026-11-28

## 0. Verdict

Let `m` be the number of selected node labels and let the node-unfolded halo
have rank

```text
q=m h,       h=2r.                                    (0.1)
```

The relative high-precision map constructed in the preceding audit is

```text
J=(R I_m,H)^t: Z^m -> Z^m direct-sum Z^q,             (0.2)
```

where `R=F_L/F_T` and `H` is block diagonal by node.  There are two exact
conclusions.

First, no one-step augmentation to the old scalar Common--Roy endpoint can
make (0.2) exact.  Since `J` is injective, exactness at its target requires a
second differential of rank `q`.  A scalar target has rank at most one, while
`q=2rm>1` on every active packet.

Second, the natural Koszul/matrix-factor candidate

```text
K=(-H, R I_q): Z^m direct-sum Z^q -> Z^q             (0.3)
```

satisfies `KJ=0`, but is not exact.  Modulo every prime `ell|R`, both `J`
and `K` have rank at most `m`; consequently the middle homology has dimension
at least `q-m`.  The factorial ratio cannot be converted into a hidden
contractible pair by this construction.

The node fold itself **can** be resolved integrally.  The standard augmented
Cech complex

```text
0 -> Z^(h(m-1)) -> Z^(hm) -> Z^h -> 0                (0.4)
```

uses node differences `e_i-e_m` and the sum fold.  It is based exact, has
unit maximal-minor content, and adds no finite determinant factor.  But it
mixes node labels.  If it is applied directly to the diagonal selected-prime
owners, the scalar folded image sees their gcd, not their product.  For
distinct selected primes the gcd is one.  Therefore the labelled top
exterior owner must be extracted **before** the Cech fold.

After this extraction, (0.4) reduces the free halo from rank `2rm` to a
shared rank `2r`, but it cannot remove that last `2r`-dimensional object.
A legal return requires a rank-`2r` shared-halo consumer, its primitive
evaluation/finite-difference lattice, and its weighted Gram.  Hence the
minimal viable replacement is an enlarged determinant-valued Common--Roy
object, not the old scalar certificate.

```text
SCALAR_SECOND_DIFFERENTIAL_CAN_CLOSE_RELATIVE_CONE: FALSE
KOSZUL_MATRIX_FACTOR_AUGMENTATION_IS_EXACT:         FALSE
UNIT_CECH_NODE_FOLD_COMPLEX:                        CONSTRUCTED
DIRECT_FOLD_PRESERVES_PRODUCT_OF_p_OWNERS:          FALSE
FOLD_AFTER_LABELLED_EXTERIOR_EXTRACTION:            NECESSARY
SHARED_HALO_RETURN_RANK:                            AT_LEAST_2r
OLD_SCALAR_COMMONROY_RETURN:                        IMPOSSIBLE_WITH_ONE_AUGMENTATION
MINIMAL_ENHANCED_COMMONROY_OBJECT:                  SPECIFIED
ACTUAL_FOUR_FACE_CECH_NATURALITY:                   OPEN
SHARED_HALO_WEIGHTED_T2_GRAM:                       OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Euler-characteristic and rank obstruction

Put

```text
C_1=Z^m,
C_0=Z^m direct-sum Z^q,
d_1=J.                                                (1.1)
```

The visible block `R I_m` makes `J` injective.  Therefore

```text
rank coker J=q.                                       (1.2)
```

If a second differential `d_0:C_0->E` makes the complex exact at `C_0`,
then

```text
rank d_0=rank C_0-rank im J=q.                        (1.3)
```

Thus `rank E>=q`.  In particular, a single scalar line can work only when
`q<=1`.  The active value `q=2rm` rules this out independently of heights,
Smith factors, or choice of bases.

Equivalently, the relative Euler characteristic contributed by (1.1) is
`q`.  It can only be cancelled by adding total target rank at least `q` in
the next degree.  Adding a scalar augmentation and arbitrarily many
relations in still lower degrees does not repair exactness at `C_0`.

This is the first precise sense in which the old rank-one product formula is
too small for the high-precision halo.

## 2. The natural Koszul candidate fails modulo `R`

The most economical formula compatible with (0.2) is (0.3), because

```text
(-H,R I_q)(R I_m,H)^t=-RH+RH=0.                      (2.1)
```

Over `Q`, it is tempting to regard this as a graph-resolution.  Integral
reduction shows the missing information.  For every `ell|R`,

```text
J mod ell=(0,H)^t,
K mod ell=(-H,0).                                    (2.2)
```

Both ranks are at most `m`.  Hence

```text
dim_Fell H_middle
 >=(m+q)-rank(J mod ell)-rank(K mod ell)
 >=q-m.                                               (2.3)
```

Since `q=2rm`, (2.3) is positive.  Moreover

```text
coker K mod ell = coker(H mod ell)                    (2.4)
```

has dimension at least `q-m`.  Thus (0.3) leaves a large small-prime Smith
defect at every prime dividing the relative factorial ratio.

One may saturate `im J` and choose an abstract free quotient basis.  That
does produce some rank-`q` second differential, but it is precisely an HNF
or Smith completion.  Its finite index is `Delta_m(J)`, its multiplier
height is uncontrolled by the invariant factors, it is not functorial in
the node labels, and it has no declared T2 Gram.  Abstract saturation is
therefore not the requested transport.

A full Koszul complex on the entries of each primitive graph column can
resolve a unit ideal when that column is unimodular.  It has exponentially
many based cells in the halo width and still resolves only the torsion: its
free quotient has rank `q`.  It cannot restore the old scalar endpoint.

## 3. Exact unit Cech resolution of the node fold

Let `E=Z^h` be one halo fibre.  Define

```text
d_C:E^(m-1)->E^m,
d_C(x_1,...,x_(m-1))
 =(x_1,...,x_(m-1),-sum_i x_i),

epsilon:E^m->E,
epsilon(y_1,...,y_m)=sum_i y_i.                      (3.1)
```

Then

```text
0 -> E^(m-1) --d_C--> E^m --epsilon--> E -> 0        (3.2)
```

is split exact over `Z`.  In the displayed bases, `d_C` contains a unit
maximal minor and `epsilon` contains identity blocks.  Thus its finite
torsion and Reidemeister determinant are one.

This is a genuine constructive improvement: the node-fold kernel of rank
`h(m-1)` can be carried by a low-height based complex.  It is the minimal
Cech augmentation for a complete node cover; no high-order Cech cells are
needed for this direct-sum-to-shared fold.

However, (3.2) is natural only for the unweighted node direct sum.  The
literal production map has node-dependent coefficients and an unlabelled
shared target.  To tensor (3.2) into the production/four-face totalization,
one must prove that every production, conormal, relation and face block
commutes with `d_C` and `epsilon`.  The existing fold counterexample shows
that this is not currently emitted.

## 4. Why folding first destroys the selected-prime product

Let the labelled finite owner be

```text
D_p=diag(p_1^a,...,p_m^a),                            (4.1)
```

where the `p_i` are distinct selected primes and `a` is `T-h` or `T`.
Before folding,

```text
det D_p=product_i p_i^a.                              (4.2)
```

After the scalar sum fold,

```text
epsilon D_p=(p_1^a,...,p_m^a),
Delta_1(epsilon D_p)=gcd_i(p_i^a)=1.                 (4.3)
```

Every selected-prime factor has disappeared from the Smith content.  No
unit Cech contraction can recover (4.2) after (4.3), because determinant
functoriality only sees the based map actually supplied.

The same conclusion follows from naturality.  A map to an unlabelled scalar
cannot commute with all mutually orthogonal node projectors unless all but
one node component vanish.  A nonzero symmetric fold necessarily forgets
the individual idempotents.

Therefore the order of operations is forced:

```text
labelled node rows
 -> take their rank-m primitive exterior / determinant owner
 -> record product_i p_i^a and its labelled metric
 -> only then apply the unit Cech fold to the residual halo. (4.4)
```

This is exactly analogous to the RH prefix rule that keeps the terminal
object high-dimensional until after its Gram/covolume comparison.

## 5. Finite differences do not remove the last shared halo

After (3.2), one shared halo `E=Poly_(<h)` remains, with `h=2r`.  Evaluation
at `h` distinct integer nodes gives the square Vandermonde map

```text
V:E->Z^h,
|det V|=product_(i<j)|p_j-p_i|.                       (5.1)
```

It is rationally invertible but not an integral based isomorphism.  The
inverse pays precisely the Vandermonde Smith/height cost.

On consecutive nodes, using the binomial basis

```text
1, binom(X,1),...,binom(X,h-1)                       (5.2)
```

makes the finite-difference evaluation matrix unitriangular.  But the change
from (5.2) to the literal monomial polynomial lattice has determinant

```text
product_(k=0)^(h-1) k!.                              (5.3)
```

Thus finite differences move the factorial owner; they do not erase it.
For irregular selected-prime nodes the divided-difference denominators also
contain the pairwise node differences.

More importantly, either basis still has rank `h`.  A single scalar return
functional leaves an `(h-1)`-dimensional kernel.  To make the shared halo
exact one needs a rank-`h` return object, not another scalar evaluation.

## 6. Smallest viable enhanced object

The preceding obstructions determine the minimum replacement for the old
endpoint.  A `HaloEnhancedCommonRoy(P,nu,I)` must contain:

```text
HECR-1 Labelled owner line:
  L_I=det(Z^I), with the diagonal map D_p and finite owner
  product_(p in I)p^(T-h_p).  This is formed before every node fold.

HECR-2 Relative graph complex:
  the actual J=(R I,H)^t, its saturation index Delta_m(J), and the old
  F_T owner.  The incremental R cost is kept separate.

HECR-3 Unit Cech fold:
  the based exact complex (3.2), tensored with every compatible
  production/relation/four-face degree.

HECR-4 Shared halo return:
  a rank-h=2r based lattice E, an integral evaluation or finite-difference
  map, and all Vandermonde/factorial Smith factors.

HECR-5 Determinant-valued consumer:
  the terminal line is old CommonRoy tensor L_I tensor det(E), modulo the
  explicitly displayed exact complexes.  It is not identified with the
  old scalar line.

HECR-6 Metric:
  the labelled exterior Gram, the Cech quotient metric, the shared-halo
  Schur Gram, and based maps pulling all of them back from the actual
  weighted T2 source.

HECR-7 Quantifier and labels:
  the object key retains the selected seed P, exact order nu, T, L and the
  node set I through the product-formula comparison.
```

This enhancement is minimal in rank: (1.3) requires rank `q` before folding,
(3.2) removes exactly `h(m-1)`, and the residual rank is exactly `h=2r`.
It is also minimal in finite ownership: omitting `L_I` causes the loss in
(4.3).

Constructing HECR-1--HECR-4 as abstract lattices is possible.  What remains
open is the same-object theorem: the Cech maps must commute with the literal
production/four-face differential, the rank-`2r` return must be an actual
Common--Roy analytic consumer, and HECR-6 must use the weighted T2 Gram.
Until those are supplied, halo return is not a proof step.

## 7. Consequences for the active route

The search has ruled out the two cheapest repairs:

1. one scalar second differential cannot close the relative cone by rank;
2. `(-H,R I)` cannot close it integrally by the mod-`R` Smith obstruction.

It has also isolated one valid tool: the node-fold kernel admits the unit
Cech resolution (3.2).  This tool should be used only after labelled
exterior extraction.  It reduces the remaining problem from a `2rm`-rank
unfolded halo to one `2r`-rank shared halo, a meaningful reduction, but not
to the old scalar endpoint.

The next constructive target is therefore the rank-`2r`
`SharedHaloReturn` in HECR-4 together with the weighted metric in HECR-6.
Attempting another rank-one return necessarily repeats the obstruction in
Section 1.

## 8. Reproduction

Run

```powershell
python schanuel-analysis/computations/check_t4_halo_return_node_fold_augmentation.py
```

The checker verifies the Euler/rank obstruction, the mod-`R` homology of the
Koszul matrix-factor candidate, the unit based Cech fold, loss of distinct
prime products under scalar folding, exact exterior retention of that
product, the Vandermonde return cost, and the factorial index hidden by the
binomial finite-difference basis.
