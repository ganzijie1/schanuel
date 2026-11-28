# Theta/infinitesimal-thickening parameter reoptimization audit

Date: 2026-11-27

## 1. Verdict

Consider

```text
(t0,t1,s0,s1,u)=(6/5,2/3,41/30,41/60,11/8),
rho=2/3.                                                (1.1)
```

This is a genuine Roy-2001-admissible tuple.  It removes a capacity objection
for a model that insists the theta depth be synchronized with the normal
monomial cutoff.  The later explicit invariant-jet map `Theta_H` is not
limited in this way after its first `B+1` rows have reached full coefficient
rank, so the old tuple is not invalidated by this audit.  With (1.1), a
theta/Hasse depth synchronized exactly with the normal cutoff has

```text
rho=t1,
c_short=2u-1=7/4,
min(t0+t1,t0+rho)=28/15,
28/15-7/4=7/60>0.                                    (1.2)
```

Thus the lifted endpoint has enough rank to beat the exceptional codimension
of the raw Roy-small space.  A separate exact operator-Vandermonde audit now
proves this rank for the explicit principal thickened map; the literal
all-prime/four-face same-object theorem remains open.

It is **not** a drop-in unconditional replacement for the old tuple.  The
equality `rho=t1` leaves no exponent room for an unspecified
`N^(rho+o(1))` thickening carrying a positive polylogarithmic factor.  The
admissible implementation must use one exact shared integer cutoff, for
example

```text
B_N=floor(N^(2/3)),       r_N=B_N+1,                 (1.3)
```

or take `rho<2/3`.  Moreover the actual theta endpoint-rank, conormal return,
Roy attachment and same-object weighted T2/T4 consumer remain open.  Several
old routes remain supercritical.  None becomes a proof merely by changing
the tuple.

```text
ROY_2001_FULL_EXPONENT_SYSTEM: PASS
RAW_WALDSCHMIDT_SHORT_SPACE: PASS
EXACT_NORMAL_DEPTH_SYNCHRONIZATION: REQUIRED
UNSPECIFIED_N^(RHO+o(1))_WITH_POSITIVE_POLYLOG: NOT_JUSTIFIED
CONDITIONAL_THETA_RANK_MARGIN: 7/60
ALL_PREVIOUSLY_CLOSED_PARAMETERIZED_BRANCHES: NUMERICALLY_COMPATIBLE
OLD_HARD_CODED_CHECKERS_CERTIFY_NEW_TUPLE: FALSE
PREVIOUSLY_OPEN_SUPERCRITICAL_BRANCHES_REPAIRED: FALSE
ACTUAL_THETA_JET_ENDPOINT_RANK: OPEN
FIRST_INFINITESIMAL_CONORMAL_RETURN: OPEN
SAME_OBJECT_WEIGHTED_CONSUMER: OPEN
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not used, cited or mined.

## 2. Roy 2001: complete exponent audit

Roy's criterion requires

```text
max(1,t0,2t1)<min(s0,2s1),
max(s0,s1+t1)<u<(1+t0+t1)/2.                         (2.1)
```

For (1.1),

```text
max(1,t0,2t1)=4/3,
min(s0,2s1)=41/30,
max(s0,s1+t1)=41/30,
(1+t0+t1)/2=43/30.                                  (2.2)
```

The three aggregate strict margins are

```text
41/30-4/3 = 1/30,
11/8-41/30 = 1/120,
43/30-11/8 = 7/120.                                 (2.3)
```

Expanding all maxima and minima gives the nine literal inequalities:

| condition | exact margin |
|---|---:|
| `1<s0` | `11/30` |
| `t0<s0` | `1/6` |
| `2t1<s0` | `1/30` |
| `1<2s1` | `11/30` |
| `t0<2s1` | `1/6` |
| `t1<s1` | `1/60` |
| `s0<u` | `1/120` |
| `s1+t1<u` | `1/40` |
| `2u<1+t0+t1` | `7/60` |

The equality `s0=2s1=41/30` is allowed: Roy asks that the left side be
strictly below their minimum, not that `s0` and `2s1` be distinct.

Roy's cited Waldschmidt input has the finite-parameter conditions

```text
log((T0+1)(T1+1))+Delta+T0 log(e r_node)+e r_node T1 <= U,
(8U)^2 <= Delta T0 T1.                               (2.4)
```

At `Delta=N`, `r_node=N^(s1+o(1))`, `T_i=N^(t_i+o(1))`
and `U=N^(u+o(1))`, the load-bearing powers are

```text
max(1,t0,s1+t1)=27/20 < 11/8,
2u=11/4 < 1+t0+t1=43/15.                             (2.5)
```

Their margins are `1/40` and `7/60`.  Hence logarithms and fixed constants
are eventually absorbed.  This checks the auxiliary-function direction as
well as the interpolation/criterion inequalities; it is not merely a check
of one displayed maximum.

## 3. Raw box, codimension and theta rank

The coefficient-box exponent becomes

```text
ell_box=t0+t1=28/15.                                 (3.1)
```

The affine-box multivector argument has exceptional codimension exponent

```text
c_short=2u-1=7/4.                                    (3.2)
```

Consequently

```text
dim S_short
 >= N^(28/15+o(1))-O(N^(7/4+o(1))),
ell_box-c_short=7/60.                                (3.3)
```

The same positive number is the Waldschmidt entropy slack

```text
1+t0+t1-2u=7/60.                                     (3.4)
```

For a genuine rank-growing theta lift of exact depth `r_N=B_N+1`, the
expected capped rank exponent is

```text
min(t0+t1,t0+rho)=28/15.                             (3.5)
```

It exceeds (3.2) by `7/60` and therefore conditionally forces many more
than `N^(2/3)` short endpoint images.  The old tuple had capped rank `9/5`
against codimension `17/10`, margin `1/10`; the new margin is `7/60`.
The improvement is not just numerical: (1.1) no longer asks a normal
thickening to have exponent larger than its declared normal degree.

The rank statement itself is still not proved.  Repetition of one endpoint
does not have rank (3.5), and graph-conormal cocycles do not imply independent
principal symbols.

### Exact capacity boundary

At `rho=t1`, exponent notation alone is insufficient.  For example

```text
r_N=N^(2/3) log N
```

has exponent `2/3+o(1)` but exceeds `B_N+1`.  In contrast, (1.3) satisfies
the literal finite inequality for every `N`.  Fixed additive halos can be
absorbed only if the production window is enlarged by the same fixed halo;
a growing multiplicative halo cannot.  Any theorem stated with an arbitrary
`r=N^(rho+o(1))` must therefore be weakened to `r<=B_N+O(1)` or use a
strictly smaller `rho`.

## 4. Analytic, Hasse and column-height costs

The following table tracks the actual powers used by the current raw/T4
chain.  `PASS` means only that the proved formula remains subcritical; it
does not close an open same-object identification.

| owner / operation | new exponent | comparison | status |
|---|---:|---:|---|
| coefficient height | `1` | `<u` by `3/8` | PASS |
| optional old `e_aux=49/40` | `49/40` | `<u` by `3/20` | PASS |
| relation/Spencer radius | `t0=6/5` | `<u` by `7/40` | PASS |
| Euler/Hadamard or selector | `2t1=4/3` | `<u` by `1/24` | PASS |
| Roy Cauchy derivative halo | `s0=41/30` | `<u` by `1/120` | PASS, narrow |
| node-times-spectral degree | `s1+t1=27/20` | `<u` by `1/40` | PASS |
| T4 maximum-column height | `max(s0,s1+t1,t0)=41/30` | `<u` by `1/120` | PASS |
| production-Hasse/factorial loss | `rho=2/3` | `<u` by `17/24` | PASS |
| same-node Hasse matrix log height | `rho=2/3` | `<u` | PASS |
| fixed-relation Hasse contraction | `max(t0,s0)=41/30` | `<u` by `1/120` | PASS |
| canonical matched-core full order | `t0=6/5` | `<u` by `7/40` | PASS |
| origin-jet block splitting | `max(s0,t1)=41/30` | `<u` by `1/120` | PASS |
| T2 falling/selector global allowance | `2t1=4/3` | `<u` by `1/24` | PASS |

The smallest surviving margin is `1/120`.  Thus all fixed powers and all
logarithmic factors are asymptotically absorbed, but the tuple has little
robustness against a newly discovered power loss.  Any missing supplier of
power `s0+eta` needs `eta<1/120`; a statement merely called “polynomial
height” is not enough.

For the exact production column bound, the terms are

```text
MB: s1+t1=27/20,
E log B: s0=41/30,
R log(M+E): t0=6/5.                                  (4.1)
```

Hence the existing per-column Roy-smallness transfer remains valid.  The
raw determinant remains invalid: using the target-rank upper exponent
`2t0+t1=46/15`, the available raw Hadamard upper bound has exponent

```text
46/15+41/30=133/30>u.                                (4.2)
```

Since this upper bound is supercritical, it proves no usable full determinant
estimate.  It is not asserted to be a lower bound on the actual determinant
cost.

## 5. Nodes, selector, UUN and Vandermonde branches

### Strided A=1 selector

The largest strided node has exponent `t1` plus a logarithmic factor.  Since

```text
t1=2/3<s1=41/60,        s1-t1=1/60,                 (5.1)
```

the node stays in the predeclared Roy rectangle.  Its projective
archimedean cost `B^2 log B` has exponent `2t1=4/3<u`.  The unconditional
coarse `B^4` estimate still fails because `4t1=8/3>u`; this branch already
failed for the old tuple and is not used after striding.

### Unramified unit nodes

For the selected UUN packet,

```text
2rho=4/3<u,           u-2rho=1/24.                   (5.2)
```

Thus its conditional Vandermonde/Gram norm allowance survives.  The
conservative single-`N^u` row-by-row condition fails:

```text
t0+rho=28/15>11/8.                                   (5.3)
```

That conservative branch also failed before.  More importantly, all-
conjugate Roy smallness, rational return and identification with the actual
T2 Gram remain open, so (5.2) is not a CommonRoy consumer.

### Ordinary geometric multinode Vandermonde

The full packet remains unusable:

```text
3rho=2>u,              t0+rho=28/15>u.               (5.4)
```

The raw acceptance bound would require

```text
rho<min(u/3,u-t0)=min(11/24,7/40)=7/40,              (5.5)
```

which is incompatible with the theta depth.  The same-node unimodular
Hasse return, rather than geometric multinode interpolation, remains the
only exponent-compatible proposed return.

## 6. Block, T2 and T4 capacity checks

The associated-graded block-Hermite resource inequalities remain strict:

```text
t0-t1=8/15<s1=41/60       margin 3/20,
t0<s0                     margin 1/6,
t0<u                      margin 7/40.               (6.1)
```

The full origin-Hermite production box remains impossible, as it must for
every Roy tuple:

```text
t0+t1-s0=1/2>0,
t0+t1-u=59/120>0.                                   (6.2)
```

Thus the parameter change does not repair `MatrixHermiteMZ` at the whole
production rectangle or a cost paid once per coefficient cell.

The T4 window cardinalities change to

```text
source qME:       t0+s1+s0=13/4,
target (q+R)BR:   2t0+t1=46/15,
forward collar:   13/4,
bulk Mq^2:        s1+2t0=37/12.                      (6.3)
```

These counts are not logarithmic height costs, but they show why raw
determinants and cell-by-cell charges remain forbidden.

The stable production Schur recurrences also remain outside the actual
window.  Their threshold has exponent

```text
s0+s1=41/20>max(t0,t1),                              (6.4)
```

and their coordinate costs have exponents

```text
s0+2s1=41/15>u,       s0+s1=41/20>u.                 (6.5)
```

T2's proved local primitive normalization and fixed rational-frame bounds
cost only `O(log(B+1))`.  The currently targeted global weighted allowance
`B^2 log B` has exponent `4/3<u`.  These numerical facts survive.  The
linearized-exterior assembly, rank-28 same-object attachment, weighted
cross-term bound and endpoint intertwining are structural open fields, so
no exponent substitution proves them.

## 7. Which established branches survive, and which do not

### Survive as parameterized theorems

The following proofs use formulas valid for general cutoffs and remain
valid after substituting (1.1), subject to changing their hard-coded
numerical corollaries:

```text
Roy/Waldschmidt outer quantifier and auxiliary construction;
raw affine-box independent-small-column theorem;
CRC Cauchy halo and fixed-relation Hasse-height estimate;
T4 per-column joint-growth height bound;
same-node production-Hasse unimodular exchange;
strided A=1 selector node and B^2-log-B budget;
origin-jet block splitting and associated-graded block capacity;
canonical matched-core O(N^t0) finite-order budget;
T2 fixed-dimensional primitive normalization and B^2-log-B allowance;
conditional selected UUN 2rho height allowance.
```

This does not mean their existing checkers certify the new tuple: those
checkers and several reports literally contain the old fractions.  A global
migration must update and rerun them before the main ledger can designate
(1.1) as canonical.

### Still fail or remain open

```text
arbitrary N^(rho+o(1)) depth under rho=t1;
actual independent theta principal-symbol rank;
first-infinitesimal conormal return to the old certificate;
production-Hasse attachment to the same Roy-small family;
ordinary geometric multinode Vandermonde at full rho;
conservative UUN row-by-row single-budget route;
whole-box origin Hermite/OM3 theorem;
raw T4 determinant or cellwise collar charge;
stable production Schur recurrence at the actual window;
rank-28 same-object T2/T4 weighted assembly and cross bound;
all structural supplier losses not yet assigned an exponent.
```

The first item is a new boundary caused by using equality.  The remaining
failures were already failures or open fields for the old tuple; (1.1) does
not regress a closed theorem into a false one.

## 8. Replacement decision

The candidate should be treated as a **strict synchronized theta candidate**,
not yet as the canonical CommonRoy tuple:

1. It is fully Roy-admissible and all currently proved parameterized raw,
   Hasse, selector, local T2 and per-column T4 costs stay subcritical.
2. It resolves the conceptual capacity mismatch only when the thickening
   depth is tied to the exact normal cutoff as in (1.3).
3. It improves the conditional theta survival margin from `1/10` to `7/60`
   while increasing the raw entropy slack from `1/10` to `7/60`.
4. Its analytic bottleneck margin shrinks to `1/120`, so every future
   supplier must expose its actual power rather than hide behind an `o(1)`
   or generic polynomial-height label.
5. It does not repair any structural Gate-I field.  Adoption before
   `ActualThetaJetEndpointRank` and `FirstInfinitesimalConormalReturn` are
   proved would change bookkeeping, not the theorem status.

Because the old tuple now also has an explicit principal invariant-jet rank
theorem, (1.1) is retained as a synchronized backup rather than adopted as
the canonical tuple.  Accordingly the rigorous status is

```text
NEW_TUPLE_AS_ROY_INPUT: VALID
NEW_TUPLE_AS_EXACT_SYNCHRONIZED_THETA_BUDGET: VALID CONDITIONALLY
NEW_TUPLE_AS_GLOBAL_DROP_IN_REPLACEMENT: NOT YET
```

## 9. Reproduction

Run

```powershell
python computations/check_theta_infinitesimal_thickening_parameter_reoptimization.py
```

The checker uses only exact `Fraction` arithmetic, tiny integer loops and
source-anchor reads.  It verifies the nine expanded Roy inequalities,
Waldschmidt powers, every displayed exponent and margin, exact finite cutoff
synchronization, the supercritical branches, and the report status anchors.
It allocates no growing matrices.
