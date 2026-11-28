# T4 period-return metric and operator-scaling audit

Date: 2026-11-27

## 0. Verdict

Let

```text
F_c=S_c M^(-1) S_c^t,
S_c=H_c^(-1)R_c: K -> Z[Z]_(<=A),
```

where `M` is the metric induced on the saturated origin-jet kernel and
`H_c` is the column-HNF basis of the return lattice.  There are three
different metric questions which must not be conflated.

1. If an arbitrary target metric is allowed after the maps have been seen,
   then

   ```text
   G=sum_c lambda_c F_c                                  (0.1)
   ```

   makes the family exactly tight by definition.  This is a tautology, not
   a `CommonRoyThetaTowerFrame`: the comparison of `G` with the coefficient
   metric, its determinant normalization, and its dual norm in the terminal
   product-formula estimate still have to be charged.
2. The canonical three-level counterexample from the preceding audit is not
   a no-go for weighted near-tightness.  At `(A,B,T)=(2,2,5)` and levels
   `3,9,81`, the positive rational weights

   ```text
   lambda_3=1, lambda_9=1/100000, lambda_81=1/292        (0.2)
   ```

   satisfy, in the standard labelled coefficient metric,

   ```text
   (1/2) I < sum_c lambda_c F_c < 20 I.                 (0.3)
   ```

   Thus the exact condition number is less than `40`.  Equal weights having
   condition number above `2500` did not exclude a rational weighted frame.
3. If label compatibility means that the monomials `1,Z,Z^2` remain
   orthogonal (a diagonal graded target metric), no positive level weights
   make the same packet exactly tight: all three `F_c` have signs
   `(-,+,-)` in the off-diagonal positions `(01,02,12)`.  Their positive
   cone therefore misses every diagonal matrix.

The finite witness is genuine progress, but it is not uniform in growing
`A,B,T`.  Generic John/Barthe/operator-scaling theorems permit arbitrary
real changes of basis and only control their complexity polynomially in the
full input dimension and bit size.  Here `rank K=N^(9/5+o(1))`, already
larger than the active budget `N^(27/20+o(1))`.  Those theorems therefore do
not supply the required subcritical, integral, label-compatible metric.

```text
ARBITRARY POST-HOC TARGET METRIC IS EXACTLY TIGHT:       TRUE_BUT_TAUTOLOGICAL
STANDARD-METRIC POSITIVE RATIONAL WEIGHTED WITNESS:      TRUE_SMALL_PACKET
WITNESS CONDITION NUMBER:                               LESS_THAN_40
DIAGONAL LABEL-METRIC EXACT TIGHTNESS:                   FALSE_SMALL_PACKET
UNIFORM SUBCRITICAL OPERATOR SCALING:                    NOT_CONSTRUCTED
COMMONROY_THETA_TOWER_FRAME:                             NOT_CONSTRUCTED
SCHANUEL_PROVED:                                         FALSE
```

## 1. Why an arbitrary `G` is empty without a comparison ledger

For any positive weights and any full-rank family, (0.1) is positive
definite and

```text
sum_c lambda_c S_c M^(-1) S_c^t = G.                   (1.1)
```

If the codomain is *defined* to have metric `G`, (1.1) is exact Parseval
normalization.  It says nothing about the old coefficient metric `I`.  Put

```text
G_0=(det G)^(-1/q)G,   q=A+1.                          (1.2)
```

Then `det G_0=1` and `kappa(G_0)=kappa(G)`, but terminal
coefficient/evaluation norms change by the extremal eigenvalues of `G_0`.
Equivalently, the Banach--Mazur comparison costs at least the anisotropy
recorded by `log kappa(G)`.  Scalar determinant normalization cannot erase
that cost.

This is precisely why (0.1) is useful only after one proves, uniformly,

```text
log kappa(G) + log height(G) + finite_denominator_cost
    = o(N^(27/20)).                                    (1.3)
```

The same `G` must also preserve the coefficient/relation/lowering labels
used by the terminal upper bound.  Choosing `G` after forgetting these
labels is ordinary whitening, not a period-frame theorem.

## 2. A positive exact rational certificate

Use the same saturated kernel and HNF-normalized maps as the common-return
audit.  With the weights (0.2), let

```text
G_rat=F_3 + F_9/100000 + F_81/292.                     (2.1)
```

Sylvester's criterion gives the leading principal minors of
`G_rat-(1/2)I`:

```text
705765481273/294540400000,
2553691758419698301627111/130131070848240000000000,
51345565627362483131704937489231401/
  11759990418430245684000000000000000.
```

They are all positive.  The three leading principal minors of
`20I-G_rat` are likewise positive; the checker verifies them exactly.
This proves (0.3), with no floating-point eigenvalue inference.

The denominator `29200000` implicit in the weights is constant in this
packet.  It is not evidence for a uniform denominator bound when
`A,B,T` grow.  What the example proves is narrower and important: the
canonical equal-weight defect is weight imbalance, not an intrinsic
finite-dimensional absence of a well-conditioned positive cone point.

## 3. A strict labelled-diagonal obstruction

For `c=3,9,81`, exact rational arithmetic gives

```text
sign((F_c)_(01),(F_c)_(02),(F_c)_(12))=(-,+,-).        (3.1)
```

For every `lambda_c>0`, the corresponding off-diagonal entries of
`sum lambda_c F_c` remain respectively negative, positive and negative.
Consequently this sum cannot equal `alpha diag(g_0,g_1,g_2)` for any
`alpha,g_i>0`.

This obstruction applies to the literal orthogonal monomial grading.  It
does not rule out a fixed dense metric derived independently from a
coefficient pairing, nor approximate diagonal tightness with a nonzero
defect.  Such a dense metric must be specified before the levels are chosen
and its use in both the lower and upper endpoints must be verified; otherwise
it collapses back to the tautology in Section 1.

## 4. What scalable frames and operator scaling do and do not give

The vector version of Barthe's radial-isotropic theorem characterizes
isotropic positions through the basis polytope.  Operator scaling and its
Brascamp--Lieb extensions give analogous capacity/rank criteria and
algorithms for arbitrary left and right positive-definite scalings.  These
are relevant templates, but they do not instantiate the present provider:

- their left/right `GL` scalings are allowed to mix the monomial, relation
  and lowering labels;
- positivity of capacity is a qualitative existence statement unless a
  quantitative lower bound for this structured family is proved;
- general rational-input bounds are polynomial in the matrix dimension and
  input bit length, not logarithmic in them;
- with `rank K=N^(9/5+o(1))` versus active budget
  `N^(27/20+o(1))`, even a linear charge in full dimension is supercritical.

More concretely, the general rational Brascamp--Lieb estimate in the cited
operator-scaling work has the form

```text
log BL(B,p) <= 12 n m log(nm) + n b,                  (4.1)
```

for source dimension `n`, number of maps `m` and input bit bound `b`.
With `n=rank K=N^(9/5+o(1))`, (4.1) is not an
`o(N^(27/20))` certificate even for bounded `m,b`.  This is an
applicability failure of the available *generic bound*, not a lower bound
saying that the structured return family must have such bad capacity.

John's ellipsoid has the same ownership problem.  It gives a canonical
ellipsoid up to contact data and a dimension-factor comparison for a chosen
convex body, but it neither preserves the integral coefficient filtration
nor bounds the arithmetic height of the required change of basis.  Its
`O(log q)` distortion is harmless only after the correct labelled body and
an integral/rational presentation of the ellipsoid have been supplied.

Primary references used for this applicability boundary are Garg--Gurvits--
Oliveira--Wigderson, *Operator scaling: theory and applications*
(`arXiv:1511.03730`), and their *Algorithmic and optimization aspects of
Brascamp--Lieb inequalities, via Operator Scaling* (`arXiv:1607.06711`).

## 5. Remaining uniform target

The small witness suggests a concrete, stronger next lemma rather than a
free metric choice:

```text
LabelCompatiblePeriodScaling(A,B,T,C):
  rational lambda_c>0 and one predeclared labelled metric G_(A,B,T),
  independent of the selected Roy vector, such that

  exp(-o(N^u)) G <= sum_c lambda_c F_c
                     <= exp(o(N^u)) G,

  and the total denominator, determinant, dual-norm and owner-transition
  costs are o(N^u), u=27/20.
```

The metric may be dense only if its coefficient pairing and all endpoint
maps are specified before the frame calculation.  Proving this statement
would remove the Archimedean frame obstruction, but it would still have to
be combined with the once-paid diagonal-image index and the actual Roy
nonzero exterior class.  The present audit therefore keeps
`CommonRoyThetaTowerFrame` open.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_period_return_metric_operator_scaling.py
```

The checker reconstructs the actual primitive maps, verifies the post-hoc
identity, proves (0.3) by exact Sylvester minors, and checks the
labelled-diagonal sign obstruction.
