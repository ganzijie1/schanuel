# T4 weight-two regulator no-go and weight-three pivot

## 0. Result

The dilogarithmic period at `z=1/3` gives a genuine primitive cobracket, but
it cannot provide the missing nonlinear global regulator terminal over `Q`.
There are three independent reasons.

1. The symbol `{1/3}_2` has nonzero boundary and is not itself a Bloch-group
   or global `K3` class.
2. Every rational boundary-zero completion lies in a rational Bloch group of
   rank zero, equivalently `K3(Q)^ind tensor Q=0`.
3. The archimedean Bloch--Wigner regulator vanishes on every real argument,
   including `1/3`.

Thus the positive Heisenberg cobracket is extension/bracket data, not a
nonzero weight-two Borel regulator.  The first Borel-regulator weight over
`Q` with positive rational rank is weight three, corresponding to `K5(Q)`.

## 1. Nonzero boundary of the path symbol

For a dilogarithmic symbol, the boundary is

    delta {z}_2 = z wedge (1-z).

In the `S`-unit exponent basis `(2,3)`,

    1/3 -> (0,-1),
    2/3 -> (1,-1).

Their determinant is one.  Hence

    delta {1/3}_2 != 0

and is primitive.  This is exactly the motivic certificate for the bracket
of the two weight-one Kummer directions.  It also means that the single
symbol is not in the kernel defining the Bloch group.  Applying a global
`K3` regulator directly to it would omit its boundary terms.

## 2. Boundary-zero completions have rational rank zero

For a number field `F`, the indecomposable `K3`/Bloch-group rational rank is
`r_2`, the number of complex places.  For `F=Q`, `r_2=0`, so

    B_2(Q) tensor Q = 0,
    K3(Q)^ind tensor Q = 0.

Localizing from `Z` to `Z[1/6]` does not create a rational weight-two
primitive: the localization terms at finite residue fields are torsion.
Equivalently,

    Ext^1_MT(Z[1/6])(Q(0),Q(2)) = 0

rationally, as already recorded in the geometrization audit.

Therefore a rational combination of dilogarithmic symbols that cancels the
primitive boundary cannot produce a new rational weight-two regulator
direction over this base.

## 3. Archimedean regulator vanishes on the real locus

The Borel regulator on the Bloch group is represented by the Bloch--Wigner
dilogarithm

    D(z)=Im Li_2(z)+arg(1-z) log|z|.

For `0<z<1`, both terms are zero because `Li_2(z)` is real and
`arg(1-z)=0`.  Hence

    D(1/3)=0.

This does not contradict positivity of the ordered antisymmetric period

    A36=2 Li_2(1/3)+log(3)log(3/2)>0.

`A36` is a real extension coordinate with nonzero cobracket; it is not the
single-valued imaginary Borel regulator of a boundary-zero `K3` class.

## 4. p-adic and height variants

A p-adic dilogarithm evaluated on `{1/3}_2` may be nonzero.  Before it can be
used as a global regulator terminal, its nonzero boundary must be included.
Those boundary terms are precisely products and local heights of the two
Kummer labels.  Omitting them changes the owner; including them returns to a
global decomposable/extension ledger rather than a new primitive weight-two
direction.

This report does not prove that every conceivable nonlinear height pairing
is zero.  It proves that the standard weight-two Bloch/Borel regulator route
cannot supply the missing strict terminal on this rational real path.

## 5. Minimal regulator pivot

Borel's rank formula for `Q` gives

    rank K_(4m+1)(Q) = 1,
    rank K_(4m+3)(Q) = 0

for positive degrees in the stable range.  Thus

    rank K3(Q)^ind = 0,
    rank K5(Q) = 1.

The first possible nonzero rational Borel regulator beyond logarithmic units
is therefore weight three.  A viable next candidate must use a trilogarithmic
or weight-three mixed-Tate class and pass the nonlinear design gate:

- it must couple to both `log(3)` and `log(6)`, not merely add an unrelated
  `zeta(3)` direction;
- its coproduct and all lower-weight boundary terms must be retained;
- its integral good-prime return and support normalization must be charged;
- the resulting strict gain must attach to the theta/Roy smallness packet.

No such weight-three terminal is constructed here.  This is a justified
pivot, not a positive proof step.

## 6. References

- Suslin/Bloch identification of the rational Bloch group with
  indecomposable `K3`, and the Borel rank/regulator description.
- Neumann, *The extended Bloch group and algebraic K-theory*:
  https://arxiv.org/abs/0910.4005
- Deligne--Goncharov, mixed Tate motives over rings of S-integers:
  https://arxiv.org/abs/math/0302267

## 7. Machine-readable status

    SYMBOL_ONE_THIRD_BLOCH_BOUNDARY_DETERMINANT: 1
    SYMBOL_ONE_THIRD_IS_GLOBAL_K3_CLASS: FALSE
    K3_Q_INDECOMPOSABLE_RATIONAL_RANK: 0
    WEIGHT2_PRIMITIVE_EXT_OVER_Z_ONE_SIXTH: 0
    BLOCH_WIGNER_ONE_THIRD: 0
    WEIGHT2_BOREL_REGULATOR_STRICT_TERMINAL: IMPOSSIBLE_IN_THIS_OWNER
    FIRST_POSITIVE_BOREL_RANK_WEIGHT_OVER_Q: 3
    K5_Q_RATIONAL_RANK: 1
    WEIGHT3_NONLINEAR_TERMINAL: NOT_CONSTRUCTED
    SCHANUEL_PROVED: FALSE

## 8. Reproduction

Run

    python computations/check_t4_weight2_regulator_nogo.py

The checker verifies the primitive boundary determinant, the real
Bloch--Wigner value, Borel ranks in the first relevant degrees and the
distinction between the positive ordered commutator coordinate and the zero
Bloch--Wigner regulator.
