# RH I1 one-sided Landau and pole isolation: seven-asset package

Date: 2026-11-26

## 1. Status and evidence boundary

The abstract windowed theorem has a complete local-source audit: 16 modules,
1,194 lines and 44 explicit declarations.  Its concrete `Level` route has a
fixed 11-file source reconciliation through `formB` and `zeroFreeOn_of_core`.
Together they close the theorem-specific semantic source route.  They do not
provide the compiled proof-term edge table, exact axiom slice, minimal import
closure, or the separate construction of the final uniform `VWin`.

The name "Landau" receives no independent proof credit.  The mechanism below,
its hypotheses and its active consumer are the audited object.

## 2. Asset 1: causal supplier--consumer graph

```text
finite positive-weight `CharFamily F`
 -> symmetrized Mellin/Laplace function Phi, pole set Z, g(u)=Gm F(exp u)
 -> seven-field `PoleData g Phi Z`

full multiplicative windows
 -> logarithmic change of variables
 -> `WindowHypU g theta delta`

gamma kernel + differentiated Laplace identity
 -> one-sided window inequality + two tail bounds

finite local pole set + exceptional-ordinate avoidance
 -> unique nearest pole
 -> principal-part lower bound without cross-pole cancellation

strict exponential-base separation
 -> `landau_window`
 -> `lemmaL`
 -> `zeroFree_of_rpow_window`
 -> `formB`
 -> `zeroFreeOn_of_core` / `zeroFreeOn_of_chainTied`
```

`LandauZeroFreeCriterion` is not the active edge merely because its name matches.
The source body of `formB` calls `zeroFree_of_rpow_window` directly.

## 3. Asset 2: object and normalization graph

```text
Level Lambda
 -> `level_family Lambda = (F,hG,hZ)`
 -> `Gm F y = Lambda.Gm y`
 -> `ZeroFree F theta <-> Lambda.ZeroFreeAbove theta`

multiplicative variable y
 -> u=log y, Y=exp U
 -> [Y,Y^(1+delta)] = exp([U,(1+delta)U])

local factors chi and chi^-1/conjugate
 -> symmetrized Phi
 -> matching union of zeros `zeroSet F`
```

The concrete family uses weight one for the trivial character and `Lambda.wt`
otherwise; every weight is positive.  Dropping inverse/conjugate zeros while
keeping the symmetrized function changes the pole object.  The logarithmic
adapter preserves `theta`, `delta`, `eta`, the full interval and the Jacobian.

The final `VWin` is a different object:

```text
VWin = forall psi, VWinAt psi 401.
```

I1 supplies a zero-free consequence from a supplied full-window majorant.  It
does not construct the height/count/prime-set estimates that establish `VWinAt`.

## 4. Asset 3: quantifier and constant-flow ledger

The concrete quantifier order is

```text
forall Lambda, forall la>1, forall theta in (0,1),
  (forall y0, exists Y>=y0,
    forall y in [Y,Y^la], Lambda.Gm y <= y^theta)
  -> Lambda.ZeroFreeAbove theta.
```

No isolated good point replaces a full interval, and `Y` may depend on the lower
scale.  The three constant families remain separate:

| Budget | Flow | Scope |
|---|---|---|
| analytic growth | `C_i -> sum_i a_i C_i` | fixed finite family; tail domination |
| window conversion | `C=1`, `delta=la-1` | chosen late window; depends on `eta,la` |
| Landau comparison | `sigma,k,c,d,e,M,eta` with `0<d<e<=sigma-theta`, `k>=U` | internal contradiction only |

The gamma kernel `u^k exp(-sigma u)/k!` concentrates in the selected window.
Outside, global `exp(2u)` growth is charged to the two tails; inside,
`g<=R` and `R>=0` give `|g|+g<=2R`.  The factor two belongs to this algebraic
combination and must not be silently removed or charged again downstream.

## 5. Asset 4: reusable interfaces

```text
OneSidedPoleData
  measurable; growth; laplace
  positiveHalfPlane; holomorphicOffZ; isolated; simplePoleWithRealSign

SparseFullWindowMajorant
  theta; delta; forall eta U0, exists U>=U0 and R
  integrable; nonnegative; upperMajorant; weightedIntegral

UniqueNearestPoleCertificate
  finiteLocalSet; avoidedEquidistance; uniquePoleBall
  realPositiveResidue | nonrealNormLowerBound

LandauBudgetCertificate
  kernelOrder; windowScale; tailBase
  principalDistance; remainderDistance; exponentialLoss

ConcreteWindowTransport
  levelFamily; multiplicativeToAdditive; zeroSetEquivalence; activeConsumer
```

These interfaces expose the reusable paradigm: sparse one-sided windows suffice
when a positive gamma kernel, unique nearest singularity and strict base gap are
available.  They do not assert a generic theorem for arbitrary L-functions.

## 6. Asset 5: cancellation and failure certificates

Reject a transfer if it:

1. bounds `|g|` by `R` when only `g<=R` was supplied, without the `|g|+g` trick;
2. uses an isolated good point instead of a full selected window;
3. allows `la<=1` or `theta` outside `(0,1)`;
4. permits zero/negative weights and still claims positive real residue;
5. changes the symmetrized function without changing its pole set;
6. takes a nearest radius containing multiple equidistant poles;
7. sums several complex principal parts and assumes their leading terms cannot cancel;
8. applies real-part positivity to a nonreal pole, or a norm-only argument to the
   real branch without the positive-residue correction;
9. loses the strict gap `d<e` or chooses `eta` before that gap is known;
10. identifies an import, classical theorem name or `LandauZeroFreeCriterion` as
    the active source edge;
11. reports source reconciliation as compiled/axiom closure;
12. reports `formB` as the construction of `VWin`.

The unique-nearest step is the cancellation certificate.  Exceptional ordinates
where two poles are equidistant form a finite forbidden set; moving the vertical
center outside it gives one pole in the controlling ball.  Only then can the
principal part `c/(s-rho)` dominate the holomorphic remainder with bases `d<e`.

## 7. Asset 6: applicability boundary

Reusable are kernel concentration, sparse full-window transport, finite
exceptional-parameter avoidance, real/nonreal pole branching and exponential-base
comparison.  Proof-specific are the corrected Riesz means, finite positive-weight
Dirichlet family, symmetrized local factors, simple-pole residue computation,
nonvanishing at `Re>=1`, and the later `Level`/`ChainTied` consumer.

The theorem assumes simple isolated poles, holomorphy off `Z`, global growth and
the complete window majorant.  Multiple poles, branch singularities, signed family
weights or only average window control require a new pole-asymptotic interface.

## 8. Asset 7: low-memory formalization boundary

`computations/rh_i1_seven_asset_audit.py` checks fixed source files for the kernel,
window, unique-nearest, principal-part, contradiction and active consumer anchors,
as well as the distinct `VWin` definition/assembler.  The existing concrete checker
continues to verify all seven `PoleData` fields and the exact adapters.

Neither checker invokes Lean or reconstructs `.olean` files.  I1 exits the remaining
queue only after the compiled
`formB -> zeroFree_of_rpow_window -> lemmaL -> landau_window` edge/axiom slice and
minimal import closure are recovered.  End-to-end analytic exit additionally needs
the theorem-specific bridge from this zero-free supplier to the independently
constructed `VWin` consumer with one unified quantifier and error-charge ledger.
