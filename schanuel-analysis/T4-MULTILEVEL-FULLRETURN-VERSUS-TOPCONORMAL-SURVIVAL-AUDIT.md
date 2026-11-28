# T4 multilevel full-return versus top-conormal survival audit

Date: 2026-11-27

## 0. Verdict

There is a genuine multilevel survival theorem for the actual
Waldschmidt--Roy short span, but it stops one layer before the stable
top-conormal statement needed by the Smith/product-formula route.

Let

```text
V=Q[Z,W]_(deg_Z<=A,deg_W<=B),       q=A+1,
Lambda=ker_Q O_(A,B,T),
S_short subset Lambda,              codim_Lambda S_short<=C,
R_c(P)=P(Z,c).
```

For `K<=B+1` distinct rational levels `c_1,...,c_K`, stack the complete
returns

```text
E_C=(R_(c_1),...,R_(c_K)):Lambda -> Q[Z]_(<=A)^K.
```

Then

```text
rank E_C >= qK-T,
dim E_C(S_short)>=qK-T-C.                            (0.1)
```

Consequently `qK>T+C` forces one actual Roy-short polynomial to have a
nonzero return at at least one selected level.  At the active tuple, choose

```text
K=N^(kappa+o(1)),       1/2<kappa<=3/5.
```

Since `qK` has exponent `6/5+kappa>17/10`, while `T` has exponent `27/20`,
(0.1) proves multilevel full-return survival.  This is an unconditional
linear-algebraic use of multilevel multiplicity on the already constructed
short span.

It does **not** prove top-conormal survival.  If `g_c:Lambda->Q` is one
stable top-conormal source read per level, the stacked map

```text
G_C=(g_(c_1),...,g_(c_K))
```

has rank at most `K`, far below `C=N^(17/10+o(1))`.  More sharply, whenever

```text
(q-1)K>T,                                               (0.2)
```

there exists `P in Lambda` such that

```text
g_(c_j)(P)=0 for every j,       E_C(P)!=0.              (0.3)
```

Thus even simultaneous nonzero full return cannot be upgraded to a nonzero
top-conormal read by algebraic injectivity.  The `(W-3)Q` family is removed
by enough complete levels, but it is replaced by the much larger common
kernel of the scalar conormals.

```text
MULTILEVEL_COMPLETE_RETURN_RANK_LOWER_BOUND:       qK-T
ACTIVE_FULL_RETURN_SHORTBODY_SURVIVAL:             PROVED
ACTIVE_LEVEL_WINDOW:                               1/2<kappa<=3/5
FULL_RETURN_SURVIVAL_IMPLIES_TOP_CONORMAL_SURVIVAL: FALSE
COMMON_TOP_CONORMAL_KERNEL_WITH_NONZERO_RETURN:     PROVED
SCALAR_TOP_CONORMAL_STACK_RANK:                     <=K
REQUIRED_REPAIR:                                    LARGE_ORDER_CONORMAL_MULTIPLICITY
STABLE_TOP_CONORMAL_SHORTBODY_SURVIVAL:             OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact rank of the complete multilevel return

In the full coefficient space, the common kernel of all complete returns is

```text
J_C=prod_(j=1)^K(W-c_j) Q[Z,W]_(deg_Z<=A,deg_W<=B-K).
```

Indeed `R_(c_j)(P)=0` as a polynomial in `Z` exactly when `W-c_j` divides
`P`; the factors are pairwise coprime.  Hence

```text
dim V=q(B+1),             dim J_C=q(B-K+1).             (1.1)
```

The origin matrix has rank at most `T`, so

```text
dim Lambda>=q(B+1)-T.                                  (1.2)
```

Since `ker(E_C|Lambda)=Lambda intersect J_C` has dimension at most
`dim J_C`, (1.1)--(1.2) give

```text
rank(E_C|Lambda)
 =dim Lambda-dim(Lambda intersect J_C)
 >=qK-T.                                               (1.3)
```

For every linear map `E` and subspace `S` of codimension at most `C`,

```text
dim E(S)>=rank E-C.                                    (1.4)
```

Combining (1.3) and (1.4) proves (0.1).  No generic-position assumption,
Smith-basis compatibility, lattice-point equidistribution, or local central
limit theorem is used.

At the active exponents

```text
q=N^(6/5+o(1)),       B=N^(3/5+o(1)),
T=N^(27/20+o(1)),     C=N^(17/10+o(1)).               (1.5)
```

Taking `K=N^(kappa+o(1))` with `kappa>1/2` makes `qK` dominate both `T` and
`C`.  The upper restriction `kappa<=3/5` is exactly `K<=B+1`.  Therefore
some vector in the actual short span has `R_(c_j)(P)!=0` for some level.

This improves the single-level statement: the explicit large family
`(W-3)Q` cannot remain in the common kernel after more than its available
number of distinct linear `W` factors.

## 2. Why the large Smith direction still need not survive

For each level choose any one scalar functional `g_(c_j)` on `Lambda`; in
particular it may be the primitive source read of the stable truncated-log
top conormal.  Independently of its coefficient height and modulus,

```text
rank G_C<=K,       dim ker G_C>=dim Lambda-K.           (2.1)
```

If every vector in `ker G_C` had zero complete return, then

```text
ker G_C subset J_C.
```

But (1.1), (1.2), and (2.1) give

```text
dim ker G_C >=q(B+1)-T-K,
dim J_C       =q(B-K+1).
```

The first quantity is larger exactly under (0.2):

```text
q(B+1)-T-K > q(B-K+1)
 iff (q-1)K>T.                                        (2.2)
```

Thus (0.3) follows.  This argument is stronger than observing that a single
nonzero returned vector may lie in one conormal hyperplane: it shows that
even after stacking enough levels to force complete-return survival, the
common scalar-conormal kernel still contains vectors visible to the complete
return endpoint.

At the active scales, every `kappa>3/20` already makes (0.2) hold, whereas
full-return short-body survival needs `kappa>1/2`.  Hence throughout the
entire useful survival window there is a strict algebraic separation between
the two endpoints.

## 3. Consequences for proposed anti-concentration tools

The complete endpoint has `q` coordinates per level and therefore enough
rank to beat the `17/10` Waldschmidt loss.  One top Smith character has only
one coordinate per level.  Local central limits, discrete
Brunn--Minkowski, Blichfeldt discrepancy and shifted-coset Poisson summation
cannot replace this missing rank unless they use additional arithmetic
transversality: all their generic conclusions are compatible with the short
span lying in `ker G_C`.

The exact next interface is not another complete-return rank theorem.  It is

```text
LargeOrderConormalMultiplicity(N):
  construct, on the same Roy object, a stack H_N of scalar reads such that
  rank H_N>C_N;
  every credited independent row retains a named large Smith modulus;
  the rows are not repetitions after pullback to Lambda_N;
  saturation, angle and transition heights are o(the credited gain);
  one vector in H_N(S_short) owns all finite factors used later.
```

A theta/jet lift is relevant only if its new associated-graded rows satisfy
the second and third clauses.  Merely lifting the complete endpoint, or
adding rows that return to zero under the top conormal, proves the already
settled full-return survival and leaves the product-formula input unchanged.

## 4. Relation to the fixed-level `(W-3)Q` obstruction

At one level, `J_{3}=(W-3)V` has codimension `q=N^(6/5+o(1))`, below the
short-space loss, so the existing `(W-3)Q` construction remains a valid
counterexample to fixed-level selection.  With `K` levels the common
return-zero ideal has codimension `qK`; (0.1) shows why multilevel
multiplicity eventually defeats that particular ideal.

This does not retract the fixed-level audit.  It identifies precisely which
part multilevel theta multiplicity repairs:

```text
common complete-return zero ideal:       repaired for kappa>1/2;
common top-conormal scalar kernel:        not repaired;
finite source residue at a named modulus: not repaired.
```

## 5. Reproduction

Run:

```powershell
python computations/check_t4_multilevel_fullreturn_vs_topconormal_survival.py
```

The checker verifies the exact common-return kernel and rank formula on
small saturated origin lattices, constructs a vector with all selected
truncated-log conormal reads zero but a nonzero complete return, and checks
the full active exponent window.
