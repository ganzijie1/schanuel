# A=2, z=1: external-source uniform-bound audit

Date: 2026-11-26

## 0. Outcome

The simplest proposed all-order deletion lemma is false.  It is not true
that every edge which would create a source outside the 119 generalized
states has reduced cost at least four.  A concrete edge has reduced cost
three for the entire first three audited instances of one residue class.

This does not produce a degree-three external source.  Forcing the edge and
optimally completing the whole matching costs sixteen units above the full
optimum.  The completion always gives the same missing generalized state.
Thus the correct replacement invariant is a **complete-source gap**, not an
edgewise reduced-cost cutoff.

This audit does not prove the complete-source bound for every order and every
external source.  It isolates the exact obstruction any valid all-order
proof must handle.

## 1. The failed edgewise lemma

Take the target

```text
E_t={(2,2)},
H_t={(3,0),(3,1),(4,0),(5,0)}
```

and orders

```text
r=10,14,18.
```

In each full target assignment, the old-row edge

```text
(r-1,0) -> (4,1)
```

has reduced cost exactly three under a valid optimal Hungarian dual.  Since
the old row consumes column level four, shifting its old-column set down by
four creates a level-zero low column, outside the 119-state family.

Therefore a proof which deletes every external edge separately at reduced
cost four is invalid.  The counterexample already occurs at `r=10`, the
first audited order in this residue class.

## 2. Exact forced completion

Force that edge, remove its row and column, and solve the residual exact
assignment.  At all three audited orders the induced source is

```text
E_s={(0,1)},
H_s={(3,0),(3,2),(4,0),(4,1)}.
```

The full target optimum and forced optimum are

```text
r=10: 2172, 2188;
r=14: 4259, 4275;
r=18: 7354, 7370.
```

Thus the complete-source gap is exactly sixteen in every audited instance.
This is much stronger than the misleading single-edge reduced cost three.

The factor bases independently reproduce the same totals.  Put
`n=(r-10)/4`.  At `n=0,1,2` they agree with

```text
target = 32n^3 + 408n^2 + 1647n + 2172,
source = 32n^3 + 312n^2 +  923n +  870,
bottom = 268n + 778.
```

Adding the four-step row shift `6r(r-1)` gives

```text
source + 6r(r-1) + bottom = target + 16.
```

These formulas are exact on the three checked instances.  Polynomial
interpolation is not an all-order proof; the checker deliberately does not
claim that it is.

## 3. Correct replacement invariant

For a target `tau` and an external generalized source `sigma`, define

```text
Gamma_r(tau,sigma)
 = assignment(G_r(sigma))
   + 6r(r-1)
   + assignment(H_r(tau,sigma))
   - assignment(G_(r+4)(tau)).
```

The degree-three deletion statement actually required by the cocycle is

```text
Gamma_r(tau,sigma) >= 4
```

for every external source, possibly weakened by a coefficient-cancellation
certificate when `Gamma<=3`.  This quantity includes the alternating-path
cost needed to complete a forced edge.  A single reduced cost does not.

For the counterexample to the edgewise lemma,

```text
Gamma_r(tau,sigma)=16
```

at `r=10,14,18`.  Hence no new degree-three state is needed there.  For a
higher truncation reaching degree sixteen, the correct additional state is
precisely the displayed level-zero source `(E_s,H_s)`.

## 4. Remaining all-order problem

The previous symbolic translation rule reduces the desired theorem to a
uniform bound on `Gamma`, but the source family is unbounded before the
degree filter.  An all-order proof still needs one of:

1. a parametric primal-dual certificate for every residue and every external
   corner type;
2. an alternating-path uncrossing theorem reducing all external corners to
   finitely many completion types;
3. a coefficient cancellation theorem for the finitely many types with
   `Gamma<=3`.

The matching lift visible here suggests a period-four parametric certificate:
top rows shift their three highest column levels by four, tail rows shift by
four while retaining their columns, and four middle row levels consume the
bridge columns.  Verifying all cross-region dual inequalities uniformly is
still open.  Finite agreement at `r=10,14,18` is evidence, not that proof.

## 5. Status

```text
edgewise external reduced-cost bound >=4                 FALSE;
first exact edge counterexample                            r=10;
induced external state                              EXPLICIT (E,H);
forced complete-source gap                                  16;
correct replacement invariant                 COMPLETION GAP;
three period-four instances                            VERIFIED;
polynomial continuation                              OBSERVED;
all-order external-source degree bound                       OPEN;
uniform alternating-path reduction                          OPEN;
PBH                                                    NOT CLAIMED;
Schanuel                                               NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_external_source_uniform_bound_audit.py
```

to verify the dual reduced cost, forced residual assignments, induced source
state, factor bases, and exact gap sixteen certificates.
