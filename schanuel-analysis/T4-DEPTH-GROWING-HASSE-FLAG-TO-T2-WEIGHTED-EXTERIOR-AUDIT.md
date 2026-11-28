# T4 depth-growing Hasse flag to the actual T2 weighted exterior

Date: 2026-11-27

## 1. Verdict

There is a clean block-diagonal weighted construction for a depth-growing
family of determinant lines, but it is an external direct sum of T2 chains,
not the metric of the single actual T2 chain.  Collapsing that direct sum to
the actual top determinant line and actual bottom scalar has rank at most
one.  Likewise, the two **unextended scalar** free-cokernel rows have rank at
most two.

This scalar rank bound must not be applied after coefficient thickening.  In
the fixed-window depth model the two literal rows are tensored with
`Q_H=R[U]/(f^H)`, so they form `Q_H^2`, of `R`-rank `2dH`.  One `Q_H`
channel already contains the complete monic flag primitively.  Thus there is
no fixed-window capacity obstruction; what is missing is the actual
raw-to-row augmentation and an actual T2 weighted metric on that extended
object.

The minimal rank-two correction to the first canonical `B=5 -> 7` defect
transport behaves in exactly the same way.  Tensoring it with an `H`-layer
flag gives a correction of rank `2H`, not rank two.  Factoring it through one
common two-dimensional residual necessarily kills at least `2H-2` source
directions.  On the other hand, `Q_H^2` contains the restricted residual
bundle `W_H^2=<1,f,...,f^(H-1)>^2` of exact rank `2H`; the full `Q_H^2` has
rank `2dH`.  This is an algebraically feasible first-step repair, but it is a growing
noncontractible residual object and has not been realized by the actual T2
regular chain.

There are therefore two different feasible subclasses.  At a fixed
production window, the entire flag embeds primitively in one literal `Q_H`
free channel, and a `Q_H^2` residual has the correct growing rank.  This is a
coefficient-extended algebraic endpoint, not an actual weighted T2 endpoint.
Inside the single actual T2 determinant-line chain, only one selected scalar
direction is feasible, conditional on the already open central and bottom
nonvanishing statements.

```text
BLOCK_DIAGONAL_H_COPY_LINE_GRAM                         PROVED ABSTRACTLY;
BLOCK_DIAGONAL_GRAM_IS_SINGLE_ACTUAL_T2_METRIC          FALSE;
ACTUAL_TOP_BOTTOM_COLLAPSE_RANK                         AT MOST 1;
UNEXTENDED_TWO_SCALAR_COKERNEL_ROWS_RANK                AT MOST 2;
COEFFICIENT_EXTENDED_TWO_QH_CHANNELS_RANK               2dH;
ONE_QH_CHANNEL_FLAG_INJECTION                           PROVED_FIXED_Q;
FULL_RESTRICTED_ROY_FLAG_RANK                           H(A+1);
RANK_TWO_CORRECTION_AFTER_H_LAYER_TENSOR                EXACTLY 2H;
RESTRICTED_WH2_RESIDUAL_RANK_MATCH                     EXACT_ALGEBRAIC;
FIXED_SCALAR_TWO_RESIDUAL_GROWING_PROVIDER              STRICT NO-GO;
SINGLE_SELECTED_LINE_SUBCLASS                           CONDITIONAL FEASIBLE;
ACTUAL_DEPTH_GROWING_T2_WEIGHTED_EXTERIOR               OPEN;
GATE_I / SCHANUEL                                       OPEN.
```

The no-go is deliberately narrow.  It rules out the proposed use of two
unextended scalar rows or one fixed scalar rank-two residual as the complete
growing carrier.  It does not rule out the proved fixed-window `Q_H^2`
capacity or a new growing linearized-exterior resolution with its own actual
source, endpoint maps and metric.

## 2. Rank of the Hasse flag and the actual T2 interfaces

Fix a coefficient cutoff `A` and thickening depth `H`.  The primitive monic
flag has finite rational rank

```text
R_H=H(A+1).                                             (2.1)
```

Over `Q(V)` it has rank `H`; retaining the Roy coefficient lattice gives
(2.1).  The operator--Vandermonde calculation proves that all these
directions are independent before the literal T4/T2 interface.

The actual exterior T2 chain begins with one determinant line and ends with
one scalar:

```text
L_top -> wedge^2 Q^10 -> ... -> wedge^2 Q^10 -> Q.     (2.2)
```

Consequently every linear map from the flag through (2.2), while preserving
the displayed actual top and bottom maps, factors at the top through a
one-dimensional space.  Its rank is at most one.  Pulling back the actual
positive line Gram therefore gives a positive semidefinite form of rank at
most one, with kernel dimension at least `R_H-1`.

Before coefficient extension, the free part of the actual finite T4 endpoint
cokernel has rank two.  Even granting an arbitrary map to those two scalar
classes, its rank is at most two and the pullback of any positive Gram there
has kernel dimension at least `R_H-2`.

After tensoring the fixed-window production endpoint with `Q_H`, however,
the exact homology is

```text
Q_H^2 direct-sum Q_H/2Q_H.                            (2.3)
```

The two literal top rows therefore have `R`-rank `2dH`, not two.  The monic
flag embeds primitively into either `Q_H` factor, and its bounded
coefficient readout has rank `H(A+1)`.  These are target homology channels,
not two already constructed weighted T2 source coordinates.  Their capacity
is proved, while the raw augmentation, adjacent naturality and weighted T2
identification remain open.

In particular, for the current depth exponent `H asymp N^(33/50)`, the
kernel of a collapse to the unextended scalar chain grows.  A top/bottom
preserving map through one actual line cannot be made injective by changing
bases, saturating lattices, or altering a Gram.  Retaining `Q_H` avoids that
rank loss only by changing the endpoint to a growing coefficient object.

## 3. What the block-diagonal Gram really proves

Suppose conditionally that the actual central line survives and the actual
bottom pairing is nonzero.  On the successive actual image lines write the
restricted squared norms as `q_k>0` and the scalar line transports as
`c_k`, so

```text
q_(k+1)=c_k^2 q_k.                                    (3.1)
```

For a free layer space `W=Q^R`, tensoring (2.2) with `W` gives

```text
W tensor L_top -> ... -> W tensor L_bottom.           (3.2)
```

In the layer basis its Gram and transfers are

```text
G_k=I_R tensor [q_k],       C_k=I_R tensor [c_k].     (3.3)
```

They are positive definite of rank `R`, and the determinant identity is

```text
det G_(k+1)=det(C_k)^2 det G_k=(c_k^2 q_k)^R.         (3.4)
```

Thus the line-metric telescope works independently on every copy.  However,
(3.2) is literally `R` external copies of the chain (2.2).  The map back to
the single actual top or bottom line is `ell tensor id` for a functional
`ell:W->Q`, hence has rank one and kernel `ker ell`.  Adding an identity Gram
on that kernel produces a positive abstract complement, but that identity
block is not pulled back from the actual T2 metric and is invisible to the
actual bottom arithmetic functional.

This separates two valid statements that must not be conflated:

```text
positive Gram on an externally stabilized direct sum       yes;
positive pullback of the single actual T2 weighted metric   no for R>1.
```

There is also a strict scalar-return obstruction that does not depend on a
basis.  Suppose one tries to turn the coefficient extension into a scalar
metric through a functional `lambda:Q_H->R` and the multiplication-compatible
pairing

```text
B_lambda(x,y)=lambda(xy).                              (3.5)
```

For `H>=2`, the class `v=f^(H-1)` is nonzero in `Q_H` but satisfies
`v^2=0`.  Hence

```text
B_lambda(v,v)=0                                       (3.6)
```

for every `lambda`.  No such Frobenius/trace-style scalar return is positive
definite on the depth flag.  Equivalently, multiplication by the nilpotent
class `f` is self-adjoint for (3.5), whereas a nonzero self-adjoint nilpotent
cannot exist in a positive-definite real space.  A coefficient Euclidean
Gram avoids (3.6), but it is new transverse metric data and is not induced by
the actual scalar bottom row.

## 4. Exact behavior of the rank-two defect repair

At `B=5 -> 7`, let `C` be the canonical four-coordinate connection and
`C_corr=C+D` the previously constructed minimal correction.  Exact corpus
arithmetic gives

```text
rank D=2,
M_7 C_corr=S M_5,
rank(M_7 C|ker M_5)=2.                                (4.1)
```

For an `H`-dimensional layer space the honest layerwise comparison is

```text
I_H tensor C_corr,
I_H tensor D.                                         (4.2)
```

The Kronecker rank formula gives

```text
rank(I_H tensor D)=H rank(D)=2H.                      (4.3)
```

The corresponding defect violation on the old layerwise kernel also has
rank `2H`.  Therefore every correction that repairs all layers has rank at
least `2H`, and (4.2) attains the lower bound.  If it factors through one
common scalar residual `Q^2`, its rank is at most two, so it cannot repair
(4.3) for `H>1`.  By contrast, the restricted bundle `W_H^2` inside
`Q_H^2` has exact rank `2H` and is the minimal coefficient-extended residual
capacity on the displayed flag.  At the first step, the map `I_H tensor D`
gives an exact algebraic comparison into this growing restricted bundle.

Thus the obstruction is to a **fixed-size** residual, not to the
coefficient-extended rank count.  The residual coordinates are
noncontractible in the known graph repair.  Supplying `2H` of them constructs
a growing new object; it does not identify the flag with the original actual
T2 complex or show that the rank-two correction is an actual T2 chain
homotopy.

## 5. Height audit

Block diagonal repetition does not increase the maximum entry height or the
least common entry denominator.  It does multiply determinant and covolume
charges by the number of copies:

```text
log |det(I_H tensor C_corr)|=H log |det C_corr|,
log det(I_H tensor G)=H log det G.                    (5.1)
```

If a future uniform local correction has logarithmic height `O(log N)`, and
`H=O(N^rho)` with `rho=33/50`, its block determinant charge is

```text
O(H log N)=O(N^(33/50) log N)=o(N^(27/20)).           (5.2)
```

Hence the present failure is not a height-budget obstruction.  The abstract
`Q_H^2` endpoint already contains the required rank-`2H` residual subbundle.
What is absent is its
realization by actual T2 residual coordinates and, more fundamentally, a
single actual T2 object whose top and bottom maps see all flag directions.
Formula (5.2) is conditional on a uniform correction; the
corpus currently constructs only the first rational corrected step and does
not supply an all-`B` integral family.

## 6. Exact feasible subclass and next theorem

Choose one primitive functional `lambda` on the restricted Roy--Hasse flag
and retain a vector `w` with `lambda(w)=1`.  Conditional on

```text
D_B tau_B !=0,       beta_B(v_n)!=0,                  (6.1)
```

the line `Qw` can be identified with the actual top determinant line and
transported through the actual chain (2.2).  This uses the actual restricted
Grams and the actual top/bottom rows.  It is the maximal unconditional rank
allowed by that chain.  It discards `R_H-1` flag directions, so it cannot
supply the multiplicity rank required by Gate I.

The smallest viable growing replacement must therefore be a genuinely new
record:

```text
DepthGrowingActualExteriorResolution:
  a based source of rank at least H(A+1);
  an injective map of the primitive Hasse flag;
  actual, not duplicated, top and bottom endpoint maps;
  a growing residual bundle of rank at least 2H if the canonical
    cross-cutoff connection is retained;
  a positive Gram whose transverse block is induced by the same actual T2
    source rather than appended by declaration;
  uniform central and bottom nonvanishing;
  integral content and joint metric height o(N^(27/20)).
```

The existing determinant-line telescope, the fixed-window `Q_H^2` free
channels and the abstract adjacent-window Gram can be components of this
record.  Neither the free channels without their missing augmentation nor
the fixed-step rank-two correction supplies the record by itself.

## 7. Reproduction

Run

```powershell
python computations/check_t4_depth_growing_hasse_to_t2_weighted_exterior.py
```

The checker recomputes the exact `B=5 -> 7` correction from the corpus,
verifies its rank and defect-complex factorization, checks Kronecker ranks
for depths `1,...,6`, verifies the block Gram determinant/telescope, and
checks the rank and exponent inequalities.  A pass certifies the interface
boundary above; it does not construct the missing actual growing T2 object.
