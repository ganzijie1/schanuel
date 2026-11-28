# Mod-16 scale-translation code spectral audit

Date: 2026-11-28

## 0. Verdict

The Roy scale-translation operator does not furnish the missing targeted
character gap on the origin-filtered coefficient quotient.  There are two
stable obstructions.

First, for

```text
S P(Z,W)=P(Z+1,2W),       L=partial_Z+W partial_W,
F_T=ker(P |-> ((L^hP)(0,1))_(h<T)),                  (0.1)
```

`S` is not an endomorphism of `F_T`, modulo 16 or integrally.  For every
`A>=T`, `P=Z^T` lies in `F_T`, while `(SP)(0,1)=1`.  No finite increase of
the origin-jet depth repairs a translation to the different point `(1,2)`.

Second, the `W`-degree filtration is stable under `S`, `L`, and multiplication
by `Z`.  On its `j`th graded block,

```text
S^m = 2^(mj) tau_m,       tau_m f(Z)=f(Z+m).         (0.2)
```

Consequently every positive-`W` block is killed modulo 2 after one scale,
and modulo 16 after four scales.  Lowering and `Z`-coordinate multiples do
not restore it.  A character reading an odd positive-`W` coefficient of the
filtered seed therefore annihilates all scale labels `m>=4`.

For a balanced window `m=0,...,R`, this gives

```text
c_chi/t >= (R-3)/(R+1) -> 1.                         (0.3)
```

Thus no constant `rho<1` can follow from this orbit family.  The high-moment
TLS route would need order at least `Omega(R log|A_N|)` in the weakest case,
before the previously audited trace-word costs are charged.

The minimum algebraic repair is a genuine `W`-block mixer.  Multiplication
by `W` preserves the origin filtration and is necessary to leave the
`W`-degree blocks; together, multiplication by `Z` and `W` cyclically
generate the full truncated monomial module from `1`.  But these nilpotent
coordinate shifts are not an expander and do not themselves give a uniform
character gap.  A positive theorem needs a block-code/dual-distance input
for literal theta-small images.

```text
S1_ACTS_ON_FIXED_ORIGIN_FILTERED_QUOTIENT:            FALSE
W_ADIC_GRADED_SCALE_FORMULA:                          PROVED
MOD2_POSITIVE_W_BLOCK_KILLED_AFTER_ONE_SCALE:         TRUE
MOD16_POSITIVE_W_BLOCK_KILLED_AFTER_FOUR_SCALES:      TRUE
ORBIT_LOWERING_ZMULT_CONSTANT_CHARACTER_GAP:          FALSE
EXPLICIT_FILTERED_SEED_OBSTRUCTION_CHARACTER:         CONSTRUCTED
MINIMUM_MISSING_OPERATOR_TYPE:                        W_BLOCK_MIXER
UNIFORM_ACTUAL_TLS_INPUT_FROM_CURRENT_LABELS:         FALSE
SCHANUEL_PROVED:                                      FALSE
```

## 1. Filter and operator typing

Write `J_h(P)=(L^hP)(0,1)`.  Direct commutator calculations give

```text
J_h(ZP)=h J_(h-1)(P),
J_h(WP)=sum_(r=0)^h binom(h,r)J_r(P),
J_h(LP)=J_(h+1)(P).                                  (1.1)
```

Hence multiplication by `Z` and by `W` preserve `F_T`.  Lowering has the
typed map

```text
L:F_(T+1)->F_T,                                      (1.2)
```

not an endomorphism of `F_T`.  Scale-translation is worse: it moves the
base point and has no map `F_(T+C)->F_T` for any fixed finite `C`.  Indeed
`Z^(T+C)` supplies the same counterexample.

Therefore the notation “finite representation of `S,L` on `A_N`” is not
literally valid.  The actual family must instead be defined by typed
intersections

```text
Gamma_(m,k,a)=
 {P in F_(T+k): Z^a S^m L^kP lies in F_T and is Roy-small},
H_(m,k,a)=image(Z^a S^m L^k Gamma_(m,k,a) -> A_N).   (1.3)
```

Any spectral statement must concern these literal images.  It cannot take
the spectrum of an endomorphism that does not exist.

## 2. Stable finite-truncation invariants

Let `Lambda_(A,B)` have basis `Z^iW^j`, `0<=i<=A`, `0<=j<=B`.  The exact
operator formulas are

```text
S(Z^iW^j)=2^j sum_(r=0)^i binom(i,r)Z^rW^j,
L(Z^iW^j)=i Z^(i-1)W^j+j Z^iW^j.                    (2.1)
```

They prove that the filtration by `W` degree is invariant.  Formula (0.2)
follows by iteration.  Three invariants stabilize in every tested and every
theoretical truncation.

1. Modulo 2, `S^m` for `m>=1` factors through the `W=0` block.  Its rank on
   the full coefficient module is exactly `A+1`, independent of `B`.
2. Modulo 2 there are only two positive orbit states, according to the
   parity of `m`, since `tau_(m+2)=tau_m`.
3. Modulo 16 the `j`th positive block vanishes once `mj>=4`; in particular
   every positive block vanishes for `m>=4`.

These are identities, not numerical extrapolations.  Increasing `A`, `B`,
or the theta multiplicity does not remove them.

## 3. Explicit filtered-seed obstruction

Use the proved depth-six filtered seed

```text
P_dag=
 -4W^2Z^3+6W^2Z^2+15W^2Z-9W^2
 -10WZ^3-15WZ^2-12W
 +Z^3+3Z^2+15Z+21.                                  (3.1)
```

It satisfies `J_h(P_dag)=0` for `0<=h<6`.  Its coefficient of `WZ^2` is
`-15`, hence odd.  Let

```text
chi(P)=coefficient_(WZ^2)(P) mod 2.                  (3.2)
```

Then `chi(P_dag)=1`.  For all `m>=4`, all `k,a>=0` for which the expression
is in the truncation,

```text
chi(Z^a S^m L^kP)=0                                  (3.3)
```

for every integral `P`, because the complete `W` block is divisible by 16.
Thus `chi` annihilates every image (1.3) at the late scale labels, while it
is nontrivial on the target seed.

If the number of lowering and `Z`-multiple labels per scale is constant,
(0.3) follows exactly.  More generally, if at most an `eta_R` fraction of
the family mass is placed at `m<4`, then

```text
c_chi/t >= 1-eta_R.                                  (3.4)
```

Any balanced growing orbit window has `eta_R=O(1/R)`.  Reweighting almost
the whole family onto the first four scales avoids this estimate but also
abandons the claimed growing orbit supply; it needs an independent rank and
smallness theorem.

Already modulo 2 the same obstruction applies to every `m>=1`, so it cannot
be repaired by a more delicate mod-16 Smith calculation.

## 4. Minimum mixing set

The operators `S`, `L`, and `M_Z:P|->ZP` preserve each `W`-degree block.
No algebra generated by them can create a missing positive-`W` component
from the `W=0` block.  Therefore an operator changing `W` degree is
necessary.  The smallest natural candidate is

```text
M_W:P|->WP.                                          (4.1)
```

It preserves every `F_T` by (1.1).  On a rectangular truncation, the two
coordinate shifts `M_Z,M_W` generate all monomials from `1`; omitting either
leaves one coordinate direction inaccessible.  This is the minimal robust
algebraic generating set for the full coefficient grid.

It is not a spectral-gap theorem.  With hard truncation, the coordinate
shifts are nilpotent and their graph is a rectangular grid with boundary.
A family containing one separate label for each `W` shift can still have,
for a character concentrated on one block,

```text
c_chi/t >= 1-1/(B+1).                                (4.2)
```

as `B` grows.  Formal availability of `M_W` therefore removes the absolute
invariant-block obstruction but not the uniform TLS gap.

## 5. Positive replacement: theta block code

Let `V_N=A_N/2A_N`, and let `V_(N,w)` be the mod-2 image of the literal
theta-small group `H_(N,w)`.  Define the dual block weight

```text
d_dual(N)=min_(0!=chi in V_N^*, chi(gbar_N)!=0)
          #{w: chi|V_(N,w) is nonzero}.              (5.1)
```

Then the targeted annihilator count satisfies the exact bound

```text
c_chi/t <= 1-d_dual(N)/t.                            (5.2)
```

Consequently a uniform code theorem

```text
d_dual(N)>=epsilon t                                 (5.3)
```

supplies the desired `rho=1-epsilon<1`.  This is the minimum meaningful
orbit/code spectral input: every character relevant to the seed must be
detected by a positive fraction of the same small image blocks.

The scale/lowering/`Z`-multiple family has `d_dual(N)<=O(1)` by Section 3,
so `d_dual/t->0`.  A successful theta construction must use genuinely
dense `W`-block mixing images, not merely append isolated coordinate shifts.
It must also prove (5.3) on the origin-filtered quotient and retain the
common norm/halo owner.

If (5.3) holds and `|A_N|<=16^d`, the previous TLS estimate needs only

```text
k > d log(16)/(-2log(1-epsilon)).                    (5.4)
```

The resulting `2kr_N` trace-word cost remains to be paid.  Thus even a
constant code gap does not make the moment free.

```text
TARGETED_DUAL_BLOCK_DISTANCE_TOOL:                    DEFINED
CURRENT_ORBIT_DUAL_RELATIVE_DISTANCE:                 O(1/t)
UNIFORM_THETA_BLOCK_CODE_DISTANCE:                    OPEN
```

## 6. H12 window consequence

The required window theorem must now include the block code, not only a
large collection of labels:

```text
for every sufficiently large Z, some N in [Z,Z^(3/2)] has
  a filtered good seed g_N,
  literal same-owner theta images V_(N,w),
  d_dual(N)>=epsilon t with one uniform epsilon>0,
  and the full k, generator, projector, and halo costs paid.             (6.1)
```

The current scale-translation family cannot satisfy (6.1), because its
relative distance tends to zero by (3.4).  Isolated early-scale exceptions
do not change the window quantifier.

```text
H12_ORBIT_ONLY_WINDOW_SUPPLY:                         IMPOSSIBLE_FOR_W_SEED
H12_BLOCK_MIXING_CODE_SUPPLY:                         OPEN
```

## 7. Reproduction

Run

```powershell
python computations/check_rembt_mod16_scale_translation_code_spectral.py
```

The checker verifies the filter identities, the failure of `S` to preserve
`F_T`, the exact mod-2 ranks and two-state orbit over growing truncations,
the mod-16 block-killing threshold, the explicit `P_dag` obstruction, and
the minimal coordinate-generation claims.

