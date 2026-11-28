# T4-R2 conditional total-assembly sufficiency audit

Date: 2026-11-27

## 1. Question and verdict

Assume the following two missing quantitative inputs are granted uniformly:

```text
FC: every filtered Bockstein/Smith carry used by the endpoint has
    total logarithmic finite cost o(N^u);

GG: the global T2 weighted Gram on the actual same-object T2--T4
    assembly is well typed and its transition, inverse, cross loss and
    condition-number costs are o(N^u).
```

The phrase "global T2 Gram bound" is interpreted strongly in `GG`: the
based source/target maps and the actual pullback Gram already exist.  If one
only assumes a condition-number estimate for an abstract T2 Gram, the typed
endpoint-map obstruction in
`T2-T4-GROWING-WEIGHTED-SKI-ASSEMBLY-AUDIT.md` remains an additional gate.

Even under the strong interpretation, `FC+GG` do not close the Schanuel
assembly.  They remove the finite carry ledger and the Archimedean metric
ledger, but they do not create analytic transversality, a dual cocycle, or
the required all-relation quantifiers.

The remaining closure has the following exact disjunctive form:

```text
FC and GG and UAR and
(
  DROC
  or
  (FFB3 and AEO)
)
```

where

```text
UAR  = uniform actual-labelled realization for every admissible relation
       prime, every required dimension, and all sufficiently large windows;

DROC = a normalized actual dual cocycle whose scalar is attached to the
       same finite owner and is an o(N^u)-coefficient combination of the
       Roy-small halo rows;

FFB3 = the actual Taylor-short space has rank six under the prescribed B3
       projection (possibly proved by a Taylor covering theorem);

AEO  = the resulting small B3 exterior and the nonzero finite exterior are
       local realizations of one adelic/chain determinant owner, with every
       charge paid once.
```

Thus:

* `DROC` is a direct scalar route and eliminates the need for B3/Taylor
  covering altogether;
* on the exterior route, `FFB3` and `AEO` are genuinely independent;
* Taylor covering is not itself a logical gate.  It is one possible supplier
  for `FFB3`;
* the already proved abstract non-split extension is not `DROC`, because its
  new cells have not been realized by permitted actual labels and its row has
  not been attached to the actual Roy halo;
* `UAR` remains independent of all numerical carry and Gram bounds.

```text
FILTERED_CARRY_COST_AFTER_FC                         CLOSED_CONDITIONALLY
GLOBAL_WEIGHTED_GRAM_COST_AFTER_GG                   CLOSED_CONDITIONALLY
POLYDISC_ROY_HALO                                    ALREADY_PROVED
ADAPTIVE_INTEGRAL_QUOTIENT_OWNER                     ALREADY_PROVED
FIXED_B3_FROM_THESE_FACTS                            FALSE
SAME_OWNER_COCYCLE_FROM_THESE_FACTS                  FALSE
DIRECT_ROY_COCYCLE_BYPASSES_B3                       TRUE
EXTERIOR_ROUTE_NEEDS_B3_AND_OWNER                    TRUE
UNIFORM_ACTUAL_RELATION_REALIZATION                  OPEN_INDEPENDENT
SCHANUEL_FROM_FC_AND_GG_ALONE                        FALSE
```

## 2. What the two assumptions really remove

### 2.1 Filtered carry

`FC` closes the prime-by-prime cost of transporting primitive content through
the filtered endpoint.  It licenses the statement that all finite Smith,
Bockstein and saturation factors appearing in the declared chain diagram
have total logarithmic size `o(N^u)`.

It does not imply that a map has rank six on a chosen short space.  Smith
invariants concern a displayed integral map; they do not choose a favourable
subspace for a different analytic projection.  It also does not create a
left annihilator of a boundary matrix.  The equation

\[
 \epsilon d=0
\]

is an exact incidence equation, not a valuation estimate.

### 2.2 Global weighted Gram

Under the strong `GG` interpretation, the growing all-layer T2 object, the
actual T4 object, their based maps, and the pulled-back positive Gram are one
typed family.  The weighted condition number and SKI cross loss are then
subcritical.  This closes the metric portion of Gate I.

It does not imply nonvanishing of a fixed B3 minor: a positive Gram on the
full source can coexist with the entire Taylor-short space lying in the
kernel of a prescribed six-row map.  Nor does positivity imply the dual
cocycle equation.  A Gram changes norms, not boundary incidence.

If `GG` is weakened to

```text
there exists an abstract positive T2 Gram with log kappa=o(N^u),
```

then it closes nothing on the actual endpoint.  The based linearized exterior
lift, target map, evaluation diagram and pullback identity remain missing.

## 3. Existing positive inputs after conditioning

The following inputs need not be reopened:

1. The two-variable Taylor-box theorem gives an `exp(-N^{u+o(1)})` Roy halo
   on the full rank-two grid under the strict exponent margins.
2. The balanced-fibre theorem gives six quotient-independent Taylor-small
   integral directions and a nonzero adaptive integral minor of logarithmic
   size `N^{d+o(1)}`, with `d=1<u=17/15`.
3. The actual finite endpoint has the primitive SKI
   `M_q z_q=3E_q`, uniformly pointwise in the production window.
4. The rank-one non-split returned-conormal construction gives an abstract
   owner-preserving elementary expansion with torsion one and subcritical
   coefficient growth.

Items 1--2 do not imply fixed B3.  Item 3 does not identify its formal
six-term row with actual Roy-small rows.  Item 4 does not show that the
adapted cells occur in the permitted labelled totalization.  `FC` and `GG`
change none of these logical boundaries.

## 4. The actual analytic gate

Let `S_N` be the rational span of the Taylor-short coefficient differences
and let

\[
 \beta_{B3,N}:S_N\longrightarrow\mathbf C^6
\]

be the prescribed low-jet map at the declared actual node or labelled node
family.  The exterior-route analytic assertion is exactly

\[
 \operatorname{rank}(\beta_{B3,N}|_{S_N})=6.          \tag{4.1}
\]

This statement, `FFB3`, is the real gate.  An inhomogeneous Taylor-kernel
covering theorem with six prescribed residue classes would imply (4.1), but
covering is not necessary: restricted invertibility, an actual Wronskian
theorem, or a structured selector could also prove it.

The current entropy theorem only proves that `dim S_N` is large and supplies
an adaptive quotient minor.  The common-factor construction
`V_j=X_1^jH` shows that six quotient-independent halo-small columns can have
B3 rank at most three at every translated node.  Therefore neither `FC` nor
`GG`, separately or jointly, upgrades adaptive rank to (4.1).

## 5. The actual owner gate

Assume (4.1).  The B3 determinant is nonzero but has Archimedean size at most

\[
 6^3\exp(-6N^{u+o(1)}).
\]

It is generally transcendental.  The adaptive coefficient minor is a
nonzero integer, but it is a determinant of a different map.  A complex
interpolation inverse between the two costs at least `6N^u-o(N^u)` and is
not made subcritical by `FC` or `GG`.

Thus the exterior route needs `AEO`: a chain-level or adelic identity proving
that the small B3 determinant and the finite determinant factors belong to
one global determinant class.  This is not the statement that the reciprocal
of the small complex determinant has small norm.  The finite carry supplied
by `FC` can control the finite components only after the common owner has
been constructed.

There is a scalar alternative.  A `DROC` consists of an actual labelled row
`epsilon_N` satisfying

\[
 \epsilon_Nd_N=0,\qquad \epsilon_N(E_N)=1,            \tag{5.1}
\]

whose restriction is the declared Roy row, whose finite normalization is
the same primitive owner, and whose expansion in the already proved Roy halo
has coefficient cost `o(N^u)`.  Applying it directly to the SKI constant
produces the required nonzero arithmetic scalar and Roy-small upper bound.
No six-dimensional B3 exterior is needed.  Hence `DROC` strictly merges the
analytic and owner gates.

The abstract non-split matrix proves that (5.1) is algebraically soluble
after a row-adapted elementary expansion.  It does not prove `DROC`: actual
labels, the same-object Roy left-row identity, and the uniform relation
family are still absent.

## 6. Exact independence models

All models below may be equipped with identity Grams and unit Smith factors.
Thus they satisfy the strongest finite carry and condition-number bounds.

### 6.1 Carry and Gram do not imply fixed B3

Let `Q=Z^12`, let the collision space be

\[
 W=\langle e_7,\ldots,e_{12}\rangle,
\]

and let `beta_B3` project to the first six coordinates.  Then `beta_B3` has
global rank six but kills `W`.  Projection to the last six coordinates gives
an adaptive identity minor with owner one.  Therefore halo abundance,
adaptive owner, unit carry and identity Gram coexist with B3 rank zero.

### 6.2 Fixed B3 does not imply a cocycle

Let

\[
 d:\mathbf Z\longrightarrow\mathbf Z^2,
 \qquad d(1)=e_2,
 \qquad E=e_1.
\]

Take the desired normalized row `h=(1,1)`.  Then `h(E)=1` but

\[
 hd=1\ne0.
\]

Put an independent six-dimensional short packet beside this complex and let
its B3 map be the identity.  Fixed B3 has rank six, every Gram is the
identity and every Smith factor is a unit, but no row with the prescribed
restriction `h` is a cocycle on the actual complex.  An abstract elementary
expansion can repair it only by adding a new label; that does not prove the
label is permitted in the actual totalization.

### 6.3 A direct cocycle can bypass B3

For the same complex, the row `lambda=(1,0)` satisfies

\[
 \lambda d=0,\qquad\lambda(E)=1.
\]

Place beside it the B3 counterspace from Section 6.1.  Then an owner-normalized
scalar cocycle exists while fixed B3 is identically zero on the chosen short
space.  Once `lambda` is attached to the actual Roy halo, the scalar route is
complete without B3.  This proves that `FFB3` is route-dependent, not a
universal necessary condition.

### 6.4 B3 and an abstract cocycle do not imply uniform actual realization

The preceding constructions are finite.  They say nothing about whether the
needed return cells exist in every forward-closed production window and for
every admissible relation prime.  A family can equal the good model at one
window and omit the returned label at every later window while retaining
unit Smith factors, identity Grams and B3 rank six.  Consequently no finite
prototype, and no numerical bound on it, implies `UAR`.

## 7. Conditional closure theorem

**Conditional Total Assembly Theorem.**  Fix an arbitrary admissible
relation prime and a Schanuel input tuple.  Suppose uniformly for all large
`N`:

1. all previously proved Taylor-halo, finite SKI and parameter-margin
   hypotheses hold;
2. `FC` holds with one once-paid finite owner ledger;
3. strong typed `GG` holds on the same actual endpoint family;
4. `UAR` supplies that family for the fixed prime and is uniform in the
   relation data required by Roy's criterion;
5. either `DROC` holds, or both `FFB3` and `AEO` hold.

Then every finite and Archimedean transition outside the principal Roy gain
has logarithmic cost `o(N^u)`.  In the `DROC` branch, (5.1) applies the
normalized arithmetic owner directly to Roy-small rows.  In the exterior
branch, `FFB3` gives a nonzero small exterior and `AEO` places it in the same
adelic determinant class as the finite owner.  In either case the product
formula/Roy criterion gives the contradiction for the fixed relation prime.
If `UAR` has the required uniformity over all relation models and dimensions,
Roy's equivalence yields Schanuel's conjecture.

This is a conditional sufficiency theorem, not a proof that any of `UAR`,
`DROC`, `FFB3`, or `AEO` currently holds.

## 8. Minimal remaining research targets

The shortest route is now:

```text
actual-labelled DROC uniformly in the relation prime and window.
```

It simultaneously removes the B3 covering and exterior-owner problems.  The
existing non-split extension is the correct finite algebraic template, but it
must be compiled into permitted labels and identified with the Roy left row.

If that compilation fails, the fallback route is:

```text
actual fixed-frame rank theorem FFB3
  + adelic exterior owner AEO
  + uniform actual realization UAR.
```

Further entropy optimization, Smith carry improvement, or Gram conditioning
alone cannot close either branch.

Run the exact finite independence checker with:

```powershell
python computations/check_t4_r2_conditional_total_assembly_sufficiency.py
```
