# T4 theta/jet-lifted endpoint survival budget audit

Date: 2026-11-27

## 1. Verdict

The endpoint-survival obstruction for raw Roy-small columns has a precise
theta-style repair at the exponent level.  A single relation-descended curve
section has rank exponent `t0=6/5`, below the short-space exceptional
codimension exponent

```text
c_short=2u-1=17/10.
```

Repeating the same endpoint does not help.  However, if the actual divided-
Hasse/conormal jet lift of depth `r=N^(rho+o(1))` has the expected symbol
rank

```text
rank Q_jet >= c min(L,r R_curve),                    (1.1)
```

for a fixed `c>0`, then its rank exponent is

```text
min(t0+t1,t0+rho).
```

Consequently every

```text
1/2 < rho <= 33/50                                  (1.2)
```

forces the lifted endpoint rank above the exceptional codimension.  At the
current endpoint choice `rho=33/50`, the uncapped exponent is `93/50` and the
coefficient-space cap is `9/5=90/50`, still strictly above
`17/10=85/50`.  The elementary dimension inequality then forces many
independent Roy-small lifted endpoint columns.  In particular it forces far
more than the requested `N^(rho+o(1))` columns.

This is not yet a proof of survival, because (1.1) has not been proved for
the literal arbitrary-relation/four-face endpoint.  The formal graph-conormal
completion makes the Hasse rows into cocycles, but cocycle existence alone
does not prove independent principal symbols.  The exact new theorem is
`ActualThetaJetEndpointRank`, not generic restricted invertibility.

```text
SINGLE_LEVEL_ENDPOINT_RANK_BEATS_SHORT_CODIMENSION: FALSE
THETA_JET_RANK_THRESHOLD: rho>1/2
CURRENT_RHO_33_OVER_50_CLEARS_THRESHOLD: TRUE
LIFTED_DIMENSION_FORCES_R_SMALL_SURVIVORS_CONDITIONALLY: TRUE
FORMAL_REPEATED_SAME_ENDPOINT_GAINS_RANK: FALSE
GRAPH_CONORMAL_COCYCLES_IMPLY_SYMBOL_RANK: FALSE
ACTUAL_THETA_JET_ENDPOINT_RANK: OPEN
RESTRICTED_MULTI_AUXILIARY_ROY_SURVIVAL: OPEN
WEIGHTED_PRODUCT_FORMULA_CONSUMER: OPEN
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not used, cited or mined.

## 2. The exact survival lemma

Let `V` be a finite-dimensional rational coefficient space, `S` its raw
Roy-small span, and `Q:V->Y` any endpoint.  If

```text
codim_V S <= C,       rank Q=R,
```

then

```text
dim Q(S) >= R-C.                                      (2.1)
```

Indeed `dim(S intersect ker Q)<=dim ker Q`, so

```text
dim Q(S)=dim S-dim(S intersect ker Q)
        >= (dim V-C)-(dim V-R)=R-C.
```

The bound is sharp.  Thus the old single-level endpoint with
`R=N^(6/5+o(1))` cannot force survival against
`C=N^(17/10+o(1))`.

Now replace `Q` by the actual jet endpoint

```text
Q_jet=(Q_0,Q_1,...,Q_(r-1)),                         (2.2)
```

where the rows are the divided-Hasse/conormal completions on the same
relation and the same four-face object.  If (1.1) holds, then for
`rho>1/2`

```text
rank Q_jet >= N^(min(9/5,6/5+rho)+o(1))
             >> N^(17/10+o(1)).                      (2.3)
```

Equation (2.1) then supplies a lifted small image of the same leading rank.
Since `rho<17/10`, selecting `N^(rho+o(1))` independent columns from that
image has ample margin.

## 3. Why this is the theta mechanism rather than repetition

The direct sum `(Q,Q,...,Q)` has the same kernel and the same rank as `Q`.
It earns no multiplicity.  Rank growth requires distinct associated-graded
symbols.  On the production side these are the divided lowerings

```text
A_k e_(s,m,j)=binom(s,k)e_(s-k,m,j).
```

On the relation side they must be completed by the graph-conormal Hasse
cocycles

```text
H_k=(e_k,-e_k M_f).
```

The desired principal-symbol statement is that these completed levels are
independent modulo the previous levels until the coefficient dimension is
exhausted.  One sufficient integral formulation is a prefix minor theorem:
for every `h<r`, the first `h+1` completed levels contain a primitive minor
of rank at least

```text
c min(L,(h+1)R_curve),                               (3.1)
```

with logarithmic content and reciprocal angle `o((h+1)N^u)`.  This is the
literal analogue of multilevel theta multiplicity: new levels must contribute
new active symbols, not copies of a previous scalar certificate.

## 4. Compatibility of the exponent window

For the current parameters,

```text
t0=6/5,  t1=3/5,  u=27/20,
c_short=2u-1=17/10.
```

The rank threshold is

```text
t0+rho>c_short  iff  rho>1/2.                        (4.1)
```

The available production packet allows `rho<=33/50`, leaving the nonempty
window `(1/2,33/50]`.  All previously identified elementary costs remain
subcritical throughout this window:

```text
rho<u,
N^rho log N=o(N^u),
min(t0+t1,t0+rho)>c_short.
```

Thus there is no exponent obstruction to using theta/jet multiplicity to
solve the endpoint-survival problem.  The obstruction is structural: prove
the same-object rank and primitive-angle statement (3.1).

## 5. Interaction with the remaining Gate I fields

`ActualThetaJetEndpointRank` would close the purely linear-algebraic
survival field of `RestrictedMultiAuxiliaryRoySurvival`.  It would not by
itself close Gate I.  The following still need one typed construction:

1. realize the graph-conormal identity arrow in the literal endpoint;
2. prove the completed levels preserve the Roy-small analytic family;
3. control the saturation/Smith content and the primitive angle in (3.1);
4. identify the lifted Gram with the same-object rank-28 T2/Gamma-square
   weighted consumer;
5. return the top-exterior integer with every finite and archimedean cost
   charged once.

The important change is diagnostic: independent raw columns are already
available, and a rank-growing theta jet lift can force them to survive even
though a single endpoint cannot.  This gives a concrete reason to migrate
the RH multilevel multiplicity mechanism into the Schanuel endpoint.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_theta_jet_lifted_endpoint_survival_budget.py
```

The checker verifies all rational exponent inequalities, the sharp dimension
lemma on finite exact models, the failure of repeated identical endpoints,
and the conditional rank margin supplied by a genuine independent jet lift.
