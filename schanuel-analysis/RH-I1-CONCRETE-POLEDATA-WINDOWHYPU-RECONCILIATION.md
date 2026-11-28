# I1 concrete-family to `PoleData`/`WindowHypU` reconciliation

Date: 2026-11-26

## 1. Verdict

The abstract one-sided Landau theorem has a real concrete-family consumer.
The active source chain is

```text
Level Λ
  -> level_family Λ = (F,hG,hZ)
  -> zeroFree_of_rpow_window F
  -> windowHyp_of_rpow
  -> lemmaL
       -> poleData F
       -> windowHypU_of_windowHyp
       -> landau_window
  -> ZeroFree F θ
  ->[hZ] Λ.ZeroFreeAbove θ
  -> formB Λ
  -> zeroFreeOn_of_core / zeroFreeOn_of_chainTied.          (1.1)
```

This is not an inference from imports.  The proof body of
`UpperTheory.Comparison2.formB` directly refines
`Deduction.zeroFree_of_rpow_window`; the proof body of
`zeroFreeOn_of_core` passes `formB Λ` to `zeroFreeOn_of_tiedWin`.

The source-level supplier--consumer reconciliation is therefore closed for
this route.  Compiled declaration edges, axiom closure and minimal import
closure remain open.  No claim about the entire RH proof being closed is
made.

## 2. Concrete family

For each `Λ : Level`, `level_family Λ` constructs a finite `CharFamily F`
whose index type is `Λ.KEPT`.  Its character is the primitive character of
the retained `PChar`; its weight is

```text
w_Λ(ψ)=1                 if ψ=PChar.one,
w_Λ(ψ)=Λ.wt ψ           otherwise.                         (2.1)
```

The proof establishes `w_Λ(ψ)>0` and the admissibility disjunction

```text
ψ.N=1 or ψ.χ != 1.                                       (2.2)
```

It returns exactly two comparison fields:

```text
hG : forall y, Deduction.Gm F y = Λ.Gm y,
hZ : forall θ, Deduction.ZeroFree F θ <-> Λ.ZeroFreeAbove θ. (2.3)
```

Thus the concrete level object is not silently replaced by an arbitrary
Dirichlet family.  The positive weights, retained index set and primitive
characters are the data later used by `poleData F`.

## 3. `PoleData` field ledger

`poleData F` constructs

```text
Phi(s)=sum_i (a_i/2)(Phi_i(s)+Phi_i^conj(s)),
Z=zeroSet F,
g(u)=gm F u=Gm F (exp u).                                 (3.1)
```

The seven fields are supplied as follows.

| `PoleData` field | Actual supplier | Constants and quantifiers | Boundary |
|---|---|---|---|
| `meas` | finite sum of measurable `Gchi_i(exp u).re` | no uniform constant | requires finite `F.ι` |
| `growth` | `Gchi_growth` for every character, triangle inequality and positive weights | if `|Gchi_i(y)|<=C_i y^2`, then `C_growth=sum_i a_i C_i`; valid for every `u>=0` | this is not the later window constant `C=1` |
| `laplace` | the two Mellin identities for `χ_i` and `χ_i^-1`, summed with `a_i/2` | every `s` with `2<Re(s)` | no continuation statement is inferred here |
| `pos` | first conjunct in the definition of `zeroSet F` | every `rho in Z` | `Z` deliberately excludes `Re(rho)<=0` |
| `diff` | analytic local factors away from zeros of both `L(χ_i,.)` and the conjugate factor | every point of `{Re>0}\Z` | needs all retained factors nonzero there |
| `iso` | punctured-neighbourhood isolation for each finite family factor | every `z` with `Re(z)>0` | finiteness of the family is used |
| `pole` | analytic-order expansions of every factor, then positive weighted summation | residue `c=S*(-1/(rho(rho-1)))`, where `S=sum_i a_i(m1_i+m2_i)/2>0` | real-residue positivity additionally uses `0<Re(rho)<1`; `Re(rho)>=1` is excluded by the separate nonvanishing theorem |

The pole residue is nonzero because membership in `zeroSet F` gives at least
one positive zero order and every `a_i` is positive.  On the real axis the
factor `-1/(rho(rho-1))` is positive only after the proof has established
`0<rho<1`.  This is an actual logical dependency, not a cosmetic sign check.

## 4. `WindowHypU` field ledger

The multiplicative hypothesis is

```text
forall eta>0, forall Y0, exists Y>=Y0, exists R,
  IntegrableOn (R(y)y^(-theta-1)) [Y,Y^(1+delta)],
  0<=R(y) and Gm F y<=R(y) on that interval,
  integral <=Y^eta.                                      (4.1)
```

`windowHypU_of_windowHyp` receives an arbitrary `eta>0` and `U0`, calls
(4.1) with the same `eta` and lower scale `exp U0`, and defines

```text
U=log Y,             R_U(u)=R(exp u).                     (4.2)
```

Every target field is exact:

| `WindowHypU` obligation | Transport |
|---|---|
| `U0<=U` | apply monotonicity of `exp` to `exp U0<=Y`, then `exp(log Y)=Y` |
| interval | `exp '' [log Y,(1+delta)log Y]=[Y,Y^(1+delta)]` |
| integrability | change variables `y=exp u`, including Jacobian `exp u` |
| nonnegative majorant | inherited pointwise from `R` |
| `gm F u<=R_U(u)` | `gm F u=Gm F(exp u)` by definition |
| integral bound | `Y^eta=exp(eta log Y)=exp(eta U)` |

The parameters `theta`, `delta` and `eta` are unchanged.  No factor is lost
in the logarithmic substitution.

## 5. Quantifier order at the concrete consumer

Unfolding `FormB`, `FormBAt` and `HasWindows`, the active theorem proves

```text
forall Λ,
 forall la, 1<la ->
  forall theta, 0<theta -> theta<1 ->
   (forall y0, exists Y>=y0,
      forall y in [Y,Y^la], Λ.Gm y<=y^theta) ->
   Λ.ZeroFreeAbove theta.                                (5.1)
```

Inside this quantifier order:

1. `level_family Λ` chooses `F`; it depends only on `Λ`;
2. `delta` is fixed to `la-1`, so `delta>0` follows from `1<la`;
3. the power-window wrapper fixes its coefficient to `C=1`;
4. for each requested lower scale, the witness `Y` is selected from the
   supplied `HasWindows` hypothesis;
5. `hG` rewrites `Gm F y` to `Λ.Gm y`, and
   `1+delta=la` aligns the two intervals;
6. after `ZeroFree F theta` is proved, `hZ` transports it back to
   `Λ.ZeroFreeAbove theta`.

No single `Y` is claimed to work for every lower scale.  Conversely, this
is stronger than existence of isolated good points: the chosen `Y` must
control every `y` in the full interval `[Y,Y^la]`.

## 6. Constant flow

There are three distinct constant families and they must not be merged.

```text
analytic growth:
  C_i from Gchi_growth
  -> C_growth=sum_i a_i C_i
  -> PoleData.growth and Landau tail domination;

window conversion:
  C_window=1, delta=la-1
  -> |C_window| delta log Y=(la-1)log Y
  -> choose a sufficiently late Y so this is <=Y^eta;

Landau comparison:
  sigma,k and local c,d,e,M plus a final exponential-loss eta
  -> contradiction inside landau_window
  -> none of these constants escapes in ZeroFree F theta.               (6.1)
```

`C_growth` is existential and depends on the finite family.  It is not
required to equal the concrete power-window coefficient `1`.  The window
threshold may depend on `eta`, `la` and the fixed coefficient, exactly in
the order allowed by `WindowHyp`.

## 7. Active downstream consumer

The result is not terminal library material.  In
`WindowInequalityOfArtinInputs.lean`, the theorem `zeroFreeOn_of_core`
constructs the tuple required by `zeroFreeOn_of_tiedWin` and inserts

```text
formB Λ                                                   (7.1)
```

as the zero-free supplier.  `zeroFreeOn_of_chainTied` then specializes this
route to the actual `ChainTied` family.  This is sufficient source evidence
that the concrete `PoleData`/`WindowHypU` adapter is an active proof path.

The separately declared proposition `LandauZeroFreeCriterion j` is not the
consumer used in (1.1).  Name similarity must not replace the direct call
to `zeroFree_of_rpow_window` found in `formB`.

## 8. Failure boundaries

The reconciliation does not justify any of the following changes:

1. allowing `la<=1`, because then `delta=la-1` is not positive;
2. allowing `theta<=0` or `theta>=1`, which violates `landau_window` and the
   real-residue sign branch;
3. replacing full-window control by one good point per scale;
4. allowing zero or negative family weights, which breaks the positive real
   residue argument;
5. dropping inverse/conjugate zeros from `zeroSet F` while retaining the
   symmetrized `Phi`;
6. identifying an import edge, `LandauZeroFreeCriterion`, or a theorem with
   a similar name as the active consumer;
7. claiming compiled dependency or axiom closure from this source audit.

## 9. Structural checker

Run

```text
python computations/rh_i1_concrete_landau_interface_audit.py
```

The checker reads only the eleven named source files in this ledger.  It
checks the seven `PoleData` fields, the exact `WindowHypU` quantifier order,
the two adapters, the direct `formB` call, the concrete `C=1` and
`delta=la-1`, the `level_family` rewrites, and the downstream use of
`formB`.  It does not scan the repository and does not claim compiled
proof-term closure.
