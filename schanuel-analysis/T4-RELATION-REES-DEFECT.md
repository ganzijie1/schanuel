# T4: relation-induced Rees defect after the axis cover

## 1. Fixed relation prime is not enough for a constant total defect

Let `z` be the Rees parameter.  Even with the fixed prime `p=(0)`, filtered
generators can have arbitrarily large saturation delay.  In `Q[x]`, take

```text
q_1=x^n,             q_2=x^n+1.
```

Their degree-`n` homogenizations are

```text
q_1^h=x^n,           q_2^h=x^n+z^n.                  (1)
```

Thus `z^n` belongs to `(q_1^h,q_2^h)`, while no smaller uniform power of `z`
does.  The dehomogenized ideal is the unit ideal, but its initial ideal is
only `(x^n)`.  Hence the Rees saturation defect grows with `n` although the
relation prime is fixed and trivial.

Therefore one cannot prove

```text
z^O_p(1) (im Rees(Phi):z^infinity) subset im Rees(Phi) (false in general) (2)
```

from fixed `p` alone.  The polynomial degree/finite-window delay must first
be separated from the extra defect caused by reduction modulo `p`.

## 2. Normalized axis--Koszul complex

Use the notation of `T4-ROY-DIRECTION-COVER-AUDIT.md`.  Fix an actual
additive-degree stratum

```text
P(Z,W)=sum_(i=0)^a p_i(W)Z^i,        p_a!=0,
deg p_a=b.                                             (3)
```

Choose a coefficient chart `a_r!=0` of `p_a`, and let

```text
e_b=b!                                                (4)
```

be the exponent of the Euler--Vandermonde cokernel.  Indeed its Smith
diagonal is `0!,1!,...,b!`; its much larger determinant need not be charged.
After inverting `a_r e_b`, the axis jets isolate `Y_j^a` for every `j`.
Denote by

```text
K_axis(a)
```

the resulting Koszul/Čech comparison complex on
`Y_1^a,...,Y_ell^a`, including the common `A/B` source blocks.  Its universal
degree shifts are at most `ell*a`.  These shifts are present already for
`p=0` and are finite-window cost, not relation Rees defect.

Let the localized coefficient ring be `B_p` (the torus variables have
additive degree zero), put

```text
S_p=B_p[Y_1,...,Y_ell],
G_p=gr_F(R_p)[D_p^(-1)],                              (5)
```

and regard `G_p` as a fixed finitely generated graded `S_p`-module.  Choose
a finite graded free `S_p`-resolution

```text
P_u=direct_sum_v S_p(-beta_(u,v)) -> G_p,             (6)
```

after enlarging the fixed structural integer `D_p` if necessary, and write

```text
beta_p=max_(u,v) beta_(u,v).                          (7)
```

This is available for the fixed quotient model over the regular Laurent
polynomial coefficient ring; clearing the finitely many resolution
denominators only changes `D_p`.  Assume in addition:

1. the resolution terms are coefficient-flat over `B_p`;
2. the symbols `Y_1,...,Y_ell` have no common point on the relevant relative
   `Proj(G_p)` after adjoining the axis symbols.

The second condition is the projective cover already proved from the Roy
axis packet.  The fixed finite resolution and coefficient-flatness are the
additional relation-model input.

## 3. Chain-level bounded-excess lemma

**Lemma (relation defect after normalization).**  Under the assumptions of
Section 2, the homology of

```text
K_axis(a) tensor G_p
```

is supported at the additive irrelevant ideal and vanishes in every graded
strand of degree

```text
E > beta_p+ell*(a-1).                                 (8)
```

Consequently, for the Macaulay window truncated at such an `E`, common
filtered elimination of `A` and `B` is exact outside a boundary band of width

```text
delta_total <= beta_p+ell*(a-1)+1.                    (9)
```

Equivalently, in Rees notation the saturation quotient of the normalized
axis-to-Koszul chain map is killed by

```text
z^(beta_p+ell*(a-1)+1).                              (10)
```

After declaring the universal Koszul/window width `ell*(a-1)+1` to be part of
the finite endpoint complex, the **additional relation-induced width** is at
most

```text
delta_p=beta_p=O_p(1).                               (11)
```

**Proof.**  Over `S_p`, the powers `Y_1^a,...,Y_ell^a` form a regular
sequence, so their Koszul complex resolves

```text
T_a=S_p/(Y_1^a,...,Y_ell^a).
```

Consequently the homology after imposing the fixed relation model is

```text
H_u(K(Y_1^a,...,Y_ell^a) tensor_(S_p) G_p)
   =Tor_u^(S_p)(T_a,G_p).                             (12)
```

Compute this `Tor` with the fixed resolution `P_bullet`.  As a graded
`B_p`-module, `T_a` has the monomial basis

```text
Y_1^e1 ... Y_ell^eell,       0<=e_j<a,
```

whose largest additive degree is `ell*(a-1)`.  Every term
`T_a tensor P_u` therefore vanishes above degree
`beta_p+ell*(a-1)`, and every homology subquotient does too.  This proves
(8) without a Cohen--Macaulay or filter-regular assumption.  The axis
normalization identifies its symbol complex with this Koszul complex; the
relative projective cover says that no further projective support remains.

For the standard nonnegative Rees convention, the strictness defect is the
`z`-torsion module `H^0_(z)(coker(Rees(Phi)))`.  Its graded strands are the
missing filtered strands just bounded above.  Since multiplication by `z`
raises the Rees degree by one, a module generated in nonnegative degree with
no strand above the bound in (8) is killed by the exponent in (10).  The
same Koszul terms and contraction occur for `A` and `B` away from the
constant row, so the elimination is common.  `square`

The bound is intentionally coarse.  A shorter minimal resolution or a
genuinely free chart can reduce `beta_p`, and a free relation model gives
zero relation-induced defect.  The important point is the decomposition

```text
growing universal endpoint ell*(a-1)+1 + fixed relation excess beta_p,     (13)
```

not the exact additive constant.

## 4. Integral version and structural support

Before localization, let

```text
D_rel=D_p e_b.                                        (14)
```

The integral chain map has three kinds of homology:

```text
D_p-primary relation-model homology,
e_b-primary Euler-selector homology,
z-primary finite-window homology bounded by (8).      (15)
```

They must be retained as one endpoint complex.  The chain-level statement is
not that each group separately has small determinant, but that the common
bulk contraction becomes integral after adjoining these three boundary
modules.  Since `p` is fixed, `log|D_p|` and `beta_p` are constants in the Roy
parameter.  This controls support and Rees width, but not automatically the
prime-power exponent of a nonsplit filtered extension.  In general that
finite-place contribution can be `O_p(A)`; see
`T4-RELATION-PRIME-POWER-BARRIER.md`.  The Euler exponent has logarithmic
size `O(B log(B+2))`, and the window term has degree
`O(ell*A+beta_p)`.

At every prime not dividing `D_rel`, and in every strand above (8), the
common bulk complex is integrally contractible.  Therefore it contributes
zero to the adjacent Smith length and determinant-line norm.

## 5. Necessary dependencies

The lemma cannot be applied before the following choices are fixed.

### Coefficient chart

One must choose `a_r!=0` to isolate `Y_j^a`.  Without this localization the
axis symbol ideal contains `a_rY_j^a`, and coefficient-base divisors are
indistinguishable from relation Rees torsion.  Globalization over coefficient
projective space still requires primitive-Pluecker cancellation of adjacent
chart transitions.

### Euler content

The inverse of the Euler matrix is integral after its largest Smith factor
`e_b=b!` (or the sharper selector exponent supplied by T3).  At primes
dividing this exponent the
axis-to-Koszul map need not be strict.  Those primes belong to the same
endpoint complex and may be charged only once.

### Finite windows

The multiplier cutoff must satisfy (8), and the jet window must contain
`0<=k<=b` plus the filtered conversions.  Truncating earlier can create
interior homology even when the infinite Rees map is strict.  The commutator
with truncation is a genuine endpoint, not relation defect.

### Fixed relation model

The constant `beta_p` is uniform only for a fixed prime and a fixed filtered
integral model.  If `p` varies with the Roy parameter, neither the shifts in
its resolution nor `D_p` are controlled by this lemma.  Likewise, a
nonstandard filtration whose associated graded presentation changes with
`A` invalidates (11).

## 6. Exact status

The counterexample (1) proves that fixed `p` alone does not give a constant
total Rees saturation exponent.  The bounded-excess lemma proves a usable
replacement conditional on a fixed standard graded relation model admitting
the coefficient-flat finite resolution above:

```text
Rees-degree defect
 =O(ell*A) finite-window width + O_p(1) relation width.                    (16)
```

This does not assert an `O_p(1)` integral Smith exponent.  Without a split
relation endpoint its logarithm is only bounded at the separate scale
`O_p(A)`.

This is compatible with the Roy budget because `ell` is fixed and `t_0<u`.
`T4-GLOBAL-COEFFICIENT-CECH-REES.md` globalizes the coefficient charts after
primitive specialization and proves that the Euler selector is charged by
one Smith exponent, not by a determinant power.
`T4-LOWER-ORDER-SPENCER-LIFT.md` proves the lower-order lift after one
structural localization and identifies its exact four-face truncation
commutator.  The remaining integral issue is whether the relation-derived
endpoint splits with one-copy exponent; it is false for an arbitrary fixed
relation without an extra condition.  No Schanuel conclusion is asserted.
