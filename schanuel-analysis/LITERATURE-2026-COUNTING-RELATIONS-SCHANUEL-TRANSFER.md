# 2026 counting-relations / D-property transfer audit

Date: 2026-11-25

## 1. Sources and exact strength

The primary sources are:

- Binyamini--Salant, *Sharp zero estimates for trajectories of polynomial
  vector fields*, arXiv:2609.24148;
- Binyamini--Hirata-Kohno--Kawashima--Salant, *Counting Theorems for
  Algebraic Relations*, arXiv:2604.15189.

The first paper proves essentially optimal global order bounds under an
arithmetic/global D-property.  The second proves a weak counting theorem for
a compact polynomial-vector-field trajectory in `C^n`, again under an
arithmetic D-property, for relation varieties of dimension

```text
k < sqrt(n)-1.                                            (1.1)
```

It explicitly labels the unrestricted polynomial counting statement as a
conjecture and notes that it implies open algebraic-independence problems.
Therefore the conjectural full counting theorem cannot be inserted as a
supplier for Schanuel.

## 2. The transferable paradigm

These papers supply a useful replacement for the false assertion that every
relation prime must be tangent to the Roy vector field:

```text
invariant prime branch
  -> arithmetic D-property controls its distance/order;
non-invariant prime branch
  -> differentiate/intersect and descend the relation dimension;
repeat through a height-controlled cycle ledger;
finish with a Philippon algebraic-independence criterion.
```

This is structurally close to the RH methodology of turning a failed lift
into a lower-dimensional obstruction rather than forcing a nonexistent
connection.  For T4 it suggests a tangent/escape package: tangent components
use the S-local Rees connection, while normal components are returned as
labelled faces and charged through a dimension-descending ideal cycle.

The useful new tools are the arithmetic D-property, Bernstein-index lower
bounds outside controlled exceptional discs, height-aware intersections,
and a modified Philippon criterion requiring matching upper and lower small
values across a range of scales.

## 3. Why the published theorem does not prove Schanuel

For arbitrary `y_1,...,y_ell`, the natural exponential curve is

```text
t |-> (t, exp(t y_1),...,exp(t y_ell)).               (3.1)
```

Its polynomial vector field has coefficients `y_j`, which need not lie in a
number field.  Adding constant coordinates gives a Q-defined universal field,

```text
delta(t)=1, delta(Y_j)=0, delta(Z_j)=Y_j Z_j,          (3.2)
```

but the chosen trajectory then lies in the proper complex algebraic fiber
`Y_j=y_j`.  Thus it fails the Zariski-dense ambient-trajectory hypothesis;
restricting to that fiber restores coefficients `y_j` and loses the
number-field hypothesis.  This is an exact coefficient/fiber obstruction,
not a notational issue.

Even ignoring this obstruction, the worst Schanuel counterexample has
relation dimension `k=ell-1`.  In the universal ambient space of dimension
`n=2ell+1`, condition (1.1) becomes

```text
ell < sqrt(2ell+1),                                    (3.3)
```

which holds only for `ell<=2`.  In the intrinsic exponential-curve ambient
space `n=ell+1`, it already fails for every `ell>=2` in the worst relation
dimension.  The theorem consequently does not cover arbitrary `ell` and
`k<ell`.

Adding derivative or repeated jet coordinates does not repair (3.3).  Those
coordinates satisfy fixed algebraic graph equations over the old state, so
the trajectory lies in a proper invariant graph.  The intrinsic ambient
dimension and relation codimension do not improve; treating the redundant
coordinates as independent would count the algebraic graph as new
transcendence.

Finally, the weak counting theorem covers relation points by polynomially
many exponentially small balls.  It does not exclude a prescribed point
such as `t=1`, which may lie in an exceptional ball at every scale.  Roy's
multi-node box might eventually provide enough separated samples to escape
all exceptional balls, but no separation/count comparison with the paper's
exceptional-disc exponent has been proved.

## 4. Concrete interface for the current program

The paper can be used without circularity only through the following new
conditional interface:

```text
DCR-1  a number-field-defined polynomial vector field on the actual state;
DCR-2  an arithmetic D-property for the selected trajectory;
DCR-3  a tangent/normal prime decomposition with height-controlled descent;
DCR-4  enough separated Roy nodes to avoid every exceptional disc;
DCR-5  evaluation columns and lower-bound polynomials on the same endpoint;
DCR-6  exponents compatible with u=27/20 and the fixed Roy tuple.
```

None of DCR-1--DCR-5 is automatic for arbitrary complex logarithms.  In
particular Ax--Schanuel can help classify invariant varieties of a functional
exponential trajectory, but it does not turn the constants `y_j` into
number-field coefficients or prove the arithmetic D-property at the fixed
Schanuel point.

Canonical status:

```text
TANGENT_OR_ESCAPE_METHODOLOGY          TRANSFERRED
PUBLISHED_WEAK_COUNTING_THEOREM        NOT_APPLICABLE_TO_FULL_SCHANUEL
FULL_COUNTING_CONJECTURE               CIRCULAR/OPEN_INPUT
JET_DIMENSION_AMPLIFICATION            INVALID
ROY_NODE_EXCEPTIONAL_DISC_BRIDGE       OPEN
```

## 5. Checker

`computations/counting_relations_schanuel_dimension_audit.py` checks the
dimension inequalities in the intrinsic and universal ambient models and
verifies that redundant algebraic graph coordinates do not change intrinsic
dimension.
