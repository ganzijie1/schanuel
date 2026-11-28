# T4 six-term prime-three unit-symbol dlog saturation audit

## 0. Verdict

The index-three naive divided-power defect found at `p=r=3` is real for a
general PD generator.  For the coordinate symbol, its logarithmic
differential obstruction in the mod-three Gersten complex vanishes.

Every irreducible component of the special fibre is a surface over a finite
perfect field.  Its function field has p-rank two, hence

```text
Omega^3=0.
```

Bloch--Gabber--Kato identifies `K_3^M/3` with logarithmic de Rham--Witt
three-forms.  Therefore the reduction of every triple of ordinary units,
and in particular `{X,Y,Z}`, is zero at every component generic point.  Its
Gersten residues on the new exceptional and crossing strata are already
zero; the toric-facet residues have exponent dividing two and hence also
have no 3-primary part.

This does not prove that the symbol has zero coordinate in the specific
source-side `F_3` quotient created by the naive third-PD direction.  A
Bockstein or extension coordinate can map to zero logarithmic differential.
What is removed is the generic/residue obstruction; identifying the
source-side quotient still requires a chain-level prismatic symbol map.

```text
SPECIAL_FIBRE_COMPONENT_P_RANK: 2
LOGARITHMIC_THREE_FORM_OF_UNIT_TRIPLE: ZERO
COORDINATE_SYMBOL_MOD3_BGK_CLASS: ZERO
NODE_AND_CROSSING_3_PRIMARY_RESIDUES: ZERO
TORIC_FACET_3_PRIMARY_RESIDUES: ZERO
NAIVE_PD_F3_QUOTIENT_COORDINATE_OF_XYZ: NOT_COMPUTED
FULL_GLOBAL_PRISMATIC_RETURN: NOT_COMPUTED
SCHANUEL_PROVED: FALSE
```

## 1. Differential-symbol calculation

Let `K` be the function field of any two-dimensional special-fibre
component after the unramified quadratic splitting used in the weight
complex.  The constant field is perfect of characteristic three and

```text
trdeg(K/F_9)=2.
```

Thus the absolute p-basis dimension of `K` is two and `Omega^3_K=0`.  The
Bloch--Gabber--Kato theorem gives

```text
dlog: K_3^M(K)/3 -> W_1 Omega^3_(K,log)
```

as an isomorphism.  The target vanishes, so `K_3^M(K)/3=0`.  Explicitly the
image of the coordinate symbol is

```text
dlog X wedge dlog Y wedge dlog Z=0.
```

This is stronger than merely saying the coordinates are units at the node:
it eliminates the mod-three generic symbol on every surface component.

## 2. Gersten compatibility

At the exceptional quadric, the resolved old component and their crossing
conic, `X,Y,Z` are units and all tame boundaries are zero.  On the proper
toric facets the previous audit gives only exponent-two residual symbols.
Since two is invertible modulo three, those residues have zero 3-primary
class.  Hence the vanishing generic differential symbols glue to zero in
the mod-three logarithmic Gersten complex; no hidden codimension-one
3-primary residue remains.

## 3. What this says about the `[3]` saturation matrix

The preceding weight-spectral audit exhibited a general naive-PD source
whose saturation inclusion is `[3]` with cokernel `F_3`.  Compatibility of
integral syntomic Chern/symbol classes with logarithmic de Rham--Witt
symbols proves that the image of any such quotient coordinate in the
logarithmic Gersten target is zero.  It does not prove injectivity on the
source-side saturation quotient.  A chain-level calculation must decide
whether the coordinate is zero or is a nontrivial Bockstein class killed by
the differential-symbol map.

Thus this does not prove that the global syntomic class is primitive or that
the first or higher Bocksteins vanish.  A complete return must calculate the full
global prismatic Nygaard complex, the lift beyond the first mod-three layer,
and the comparison with the chosen integral period and height lattices.

Primary framework references:

- Bloch--Gabber--Kato differential-symbol statement as recalled in
  Bloch--Esnault--Kerz, <https://math.uchicago.edu/~bloch/padic_cycle_final.pdf>.
- Ertl--Niziol, logarithmic syntomic Chern classes,
  <https://arxiv.org/abs/1607.04975>.

Run:

```text
python computations/check_t4_sixterm_p3_unit_symbol_dlog_saturation.py
```
