# T4 metric--Poisson quotient invariance audit

Date: 2026-11-27

## 0. Verdict

The positive weighted period-frame certificate and the quotient-Poisson
criterion cannot be multiplied as two independent gains.  Let `S` be an
invertible real change of coordinates and transport all owned objects by

```text
K'=S K,   Lambda'=S Lambda,   Gamma'=S Gamma,
f'(x')=f(S^(-1)x').                                      (0.1)
```

Then the primal escape radius, the quotient dual distance, and the exact
outside-kernel Poisson mass are invariant (up to the elementary Jacobian in
the Fourier transform, which cancels against the transformed covolume):

```text
lambda_esc(K';Lambda',Gamma')=lambda_esc(K;Lambda,Gamma),
delta_quot(K';Lambda',Gamma')=delta_quot(K;Lambda,Gamma),
sum_(x' in Lambda'\Gamma') f'(x')
 =sum_(x in Lambda\Gamma) f(x).                         (0.2)
```

Consequently a label-compatible period scaling can make a frame easier to
estimate, but it cannot manufacture `TopSmithShortBodyEscape`.  If the
metric comparison is only `exp(o(N^u))`, it changes logarithmic dual norms
by only `o(N^u)` and cannot turn the known critical analytic-conormal cost
`N^u-o(N^u)` into the required `o(N^u)` cost.  A scaling large enough to do
that has inverse comparison cost `N^u-o(N^u)` and pays the gain back.

```text
FULL_OWNED_LINEAR_TRANSPORT_ESCAPE_INVARIANCE:          PROVED
FULL_OWNED_LINEAR_TRANSPORT_DUAL_DISTANCE_INVARIANCE:   PROVED
FULL_OWNED_LINEAR_TRANSPORT_POISSON_MASS_INVARIANCE:    PROVED
SUBCRITICAL_METRIC_CAN_REMOVE_CRITICAL_CONORMAL_COST:   FALSE
WEIGHTED_FRAME_PLUS_POISSON_GAINS_ADD_INDEPENDENTLY:    FALSE
LABEL_COMPATIBLE_SCALING_STILL_USEFUL_FOR_ESTIMATES:    TRUE
QUOTIENT_CONORMAL_SUBCRITICALITY:                       OPEN
SCHANUEL_PROVED:                                        FALSE
```

## 1. Exact primal and polar transport

For a centrally symmetric convex body `K`, its gauge obeys

```text
||Sx||_(SK)=||x||_K.                                    (1.1)
```

The map `x -> Sx` is a bijection
`Lambda\Gamma -> S Lambda\S Gamma`; taking the minimum proves the first
identity in (0.2).

Polarity and lattice duality transform contragrediently:

```text
(S K) polar=S^(-T)(K polar),
(S Lambda)*=S^(-T)Lambda*,
(S Gamma)*=S^(-T)Gamma*.                                (1.2)
```

Thus `y -> S^(-T)y` is a bijection of the nontrivial dual quotient classes,
and

```text
||S^(-T)y||_((S K) polar)=||y||_(K polar).              (1.3)
```

This proves exact invariance of `delta_quot`.  It also shows why whitening a
Gram matrix without transporting the integral owner is not a harmless
coordinate choice: it is then a different arithmetic problem and its
denominators and comparison maps must be charged.

## 2. Exact Poisson transport

With the Fourier convention used in the quotient-Poisson audit,

```text
fhat'(y')=|det S| fhat(S^T y'),
covol(S Lambda)=|det S| covol(Lambda).                  (2.1)
```

Substitution of `y'=S^(-T)y` into every term of the exact formula

```text
W_f=1/covol(Lambda)[
 (1-1/q) sum_(Lambda*) fhat
 -(1/q) sum_(Gamma*\Lambda*) fhat]
```

cancels `|det S|` term by term.  Hence `W_(f')=W_f`, in agreement with the
direct lattice-sum bijection.  The compact-bump sufficient condition is
therefore coordinate invariant when its body and all lattices are honestly
transported.

For a Gaussian `g_D(x)=exp(-pi||D^(-1)x||^2)`, the transported Gaussian has
`D'=S D`.  Its exact theta formula and its outside-`K` tail are separately
preserved after the same covolume cancellation.  Choosing a convenient `D`
is useful for bounding the theta tails, but a mere reparametrization supplies
no new inequality.

## 3. The exponent ledger under a controlled metric

Suppose two owned norms satisfy

```text
exp(-a_N)||v||_0 <= ||v||_1 <= exp(a_N)||v||_0.         (3.1)
```

Their dual norms satisfy the same comparison.  Therefore every logarithmic
dual distance changes by at most `a_N`.  If

```text
a_N=o(N^u)
```

as required by `LabelCompatiblePeriodScaling`, a conormal whose proved
ordinary ownership cost is

```text
N^u-o(N^u)                                             (3.2)
```

still has cost `N^u-o(N^u)` after scaling.  To reduce (3.2) to `o(N^u)`,
one needs `a_N=N^u-o(N^u)` in the favourable direction.  The reverse
comparison, determinant ledger, or endpoint dual norm then contains the same
critical charge.  This is the metric version of the exact transport
invariance, not a condition-number estimate artefact.

In particular, the finite rational weights
`(1,1/100000,1/292)` may reveal a structured near-tight family.  They can
remove the previously observed finite conditioning defect.  They do not
alter the exact quotient class, its pairing with the selected integer Roy
vector, or the analytic strip factor `epsilon^(-1)`.

## 4. What can still combine positively

The invariance result does not make `LabelCompatiblePeriodScaling` useless.
It can provide a common coordinate system in which one proves a genuinely
new structural statement, for example:

1. cancellation of the analytic vertices for a nontrivial Smith character;
2. a uniform lower bound for the shifted-dual distance already present in
   the original owned body;
3. a block theta-tail estimate using correlations among several characters;
4. a nonzero pairing theorem on the actual Roy short lattice.

Any such result is new information about the explicit return maps.  Once
proved in the scaled coordinates it transports back exactly.  The remaining
combined target is therefore not "good conditioning plus large index", but

```text
LabelCompatibleQuotientConormalFrame:
  LabelCompatiblePeriodScaling
  + QuotientConormalSubcriticality
  on the same predeclared owner and the same nonzero Roy class.            (4.1)
```

The two clauses may share estimates, but their gains may not be counted
twice.

## 5. Reproduction

Run:

```powershell
python computations/check_t4_metric_poisson_quotient_invariance.py
```

The checker verifies exact transport of gauges, dual lattices, quotient
classes, Fourier Jacobians, and the exponent comparison ledger on rational
test data.

