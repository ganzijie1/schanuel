# Filtered strictness target for adjacent integral closure

## 1. Why strictness is the right local statement

Let a coefficient vector vary over a DVR and filter its coefficients by
valuation. The orbit-jet Macaulay matrix inherits this filtration. Equality
of the adjacent determinantal valuations follows if fraction-free elimination
is strict for the additive-degree filtration: every new boundary block split
from `M` must split identically from `B`.

For `P(Z,W)=sum_(i=0)^A p_i(W) Z^i`, the top additive coefficient of
`D^kP` is

```text
(W partial_W)^k p_A(W).                               (1)
```

At a nonzero orbit node, the values for `0<=k<=B` form an Euler--Vandermonde
matrix on the spectral coefficients of `p_A`. In characteristic zero it is
invertible, with structural determinant

```text
c^(0+...+B) product_(0<=i<j<=B)(j-i).                  (2)
```

Thus the valuation content of the top boundary block is the minimum
valuation of the top coefficient layer, up to structural constants.

## 2. Desired induction

There is an exact lattice lemma behind the target. Let `V` be a DVR,
`Phi:F->T` an integral map, `L=im Phi`, and `C=V e_0` the constant line. The
adjacent determinantal defect is

```text
length_V(C/(L intersect C)).                            (3)
```

Suppose the Rees filtration is strict at the constant line:

```text
gr(L intersect C)=gr(L) intersect gr(C).               (4)
```

If the associated-graded packet for the first nonzero coefficient layer has
a unit constant certificate, then the right side of (4) contains the
primitive initial class of `e_0`. Strictness lifts it to a primitive element
of `L intersect C`, so (3) is zero.

Thus the coefficient-dependent adjacent valuation vanishes once two facts
are proved:

1. every nonzero initial coefficient polynomial has a constant certificate
   in the graded orbit packet;
2. the filtered Krylov/Macaulay map is strict at `C`.

The exact rank-law scans support the first fact. The second is the genuine
mapping-cone theorem. The scalar cutoff counterexample in
`DVR-BEZOUT-CUTOFF-BARRIER.md` fails precisely at (4).

## 3. Desired mapping-cone induction

After splitting the top curve-boundary rows, the remaining presentation
should be stably equivalent to the degree-`A-1` presentation plus identical
contractible summands in `M` and `B`. Iterating would prove

```text
v(I_R(M))=v(m)+v(I_(R-1)(B))                           (5)
```

for every coefficient valuation trivial on the structural constants.

The proof must be fraction-free and compatible with equal-valuation leading
coefficients; choosing one pivot and dividing is insufficient. A Rees-module
or mapping-cone proof of strictness is the natural formulation.

## 4. Exact cancellation tests

`computations/degree_stratum_dvr_orders.py` proves zero adjacent defect for
all tested degree strata and weighted arcs. The stronger
`computations/adjacent_integral_closure_scan.py` varies valuations and
residue-field leading units:

```text
A=2: all 3968 nontrivial signed binary arcs, defect 0;
A=3: all 65024 nontrivial signed binary arcs, defect 0.
```

This tests leading-term cancellation, the mechanism that breaks generic
entrywise DVR estimates. It remains finite evidence, not the strictness
proof.

`computations/dvr_closeness_smith_scan.py` also specializes the coefficient
arcs to integers:

```text
P_n=1+2W+p^n Z^A W^j,
A=2,...,6, p=2,3,5, n=1,2,4,8, j=0,1.
```

In every case the exact adjacent Smith index is independent of `n`. Only the
fixed factors `1,2,3,6` occur; for `j=1` every index is one. Thus high-order
closeness to the rank-drop stratum does not create high-order torsion in the
model, unlike the general DVR cutoff counterexample.

## 5. Arithmetic boundary

At primes dividing (2), strictness can fail. Their contribution is of
spectral-factorial type and belongs in the structural budget. Ordinary
derivative factorials and orbit-node collisions supply the other nonunit
transition blocks. The target is to make each block occur once in the
adjacent mapping cone, rather than once per additive coefficient direction.

Extended-Hankel multi-Rees algebras provide a concrete possible proof tool:
known quadratic Groebner/Sagbi presentations are normal and make products of
adjacent determinantal ideals compatible with initial ideals. The unresolved
step is proving that the orbit/curve specialization retains enough of this
straightening law. See `HANKEL-REES-AICI-AUDIT.md`.

## 6. Stronger algebraic formulation

Laplace expansion supplies the unconditional containment

```text
I_R(M) subset m I_(R-1)(B).
```

The strictness problem is therefore precisely the reverse containment after
integral closure. In the exact `A=1` orbit model, the reverse containment
holds before integral closure and the two ideals are equal. This moves the
proof target from a comparison of two blowups to a concrete lifting problem
for boundary minors; see `ADJACENT-LAPLACE-REVERSAL-TARGET.md`.
