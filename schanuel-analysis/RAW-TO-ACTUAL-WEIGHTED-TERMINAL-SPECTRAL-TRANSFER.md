# Raw-to-actual weighted terminal spectral transfer

Date: 2026-11-27

## 1. Purpose and verdict

The uniform raw terminal estimate

```text
9/2 <= mu_raw,N <= 198
```

cannot be inserted directly into the CommonRoy product-formula consumer.  The
consumer uses the actual saturated endpoint and its seven-layer/analytic
metric.  There is nevertheless an exact transfer theorem: the raw estimate
supplies both clauses of `WeightedTerminalEstimate` once a same-object based
comparison with subcritical spectral distortion is constructed.

```text
RAW BOUND ALONE -> WeightedTerminalEstimate                 FALSE;
RAW BOUND + SAME-OBJECT SPECTRAL COMPARISON                 TRUE;
MISSING MATHEMATICS                                         comparison map;
Masullo 940-page material                    EXCLUDED_FALSE_PROOF;
Gate I / Schanuel                                           OPEN.
```

## 2. Coordinate-free terminal energy

Let `D:F_R -> Y_R` be a linear map, let `G` be a positive definite Gram on
`F_R`, and let `e` be a nonzero element of `im D`.  Define

```text
mu(D,G,e)=min { x^T G x : D x=e }.                         (2.1)
```

The quotient norm of `e` induced by `(D,G)` is `sqrt(mu)`.  The dual terminal
functional on the one-dimensional line `R e`, normalized by `epsilon(e)=1`,
has norm `1/sqrt(mu)`.  Thus a two-sided estimate

```text
exp(-r_N) <= mu(D,G,e) <= exp(r_N)                         (2.2)
```

simultaneously controls the terminal norm and reciprocal transversality.
This is the precise reason that both sides of the raw estimate matter.

## 3. Exact same-object transfer theorem

Suppose the raw and actual records are connected by invertible maps

```text
T_N:F_raw,R -> F_act,R,
U_N:Y_raw,R -> Y_act,R
```

with exact commuting and terminal identities

```text
D_act T_N = U_N D_raw,
e_act = U_N e_raw.                                        (3.1)
```

Assume the source metrics satisfy, for every raw vector `x`,

```text
kappa_N^(-1) x^T G_raw x
 <= (T_N x)^T G_act(T_N x)
 <= kappa_N x^T G_raw x,                 kappa_N>=1.       (3.2)
```

Then the affine solution spaces correspond bijectively under `T_N`, and
minimizing (3.2) on them gives

```text
kappa_N^(-1) mu_raw,N <= mu_act,N <= kappa_N mu_raw,N.    (3.3)
```

For the proved raw bound this becomes

```text
9/(2 kappa_N) <= mu_act,N <= 198 kappa_N.                 (3.4)
```

Consequently, if `log kappa_N=o(N^u)`, both the actual terminal quotient norm
and its normalized dual reciprocal are `exp(o(N^u))`.  No determinant over
the whole boundary and no per-level inverse loss is introduced.

## 4. Integral and finite-place obligations

The real theorem above is not yet the full `MetrizedAugmentedEndpointBridge`.
To preserve the finite-place certificate, the comparison must additionally
be based integral, or a controlled isogeny whose cokernel exponent divides
the already charged `D_fin(N)`.  It must preserve:

```text
1. the saturated relation quotient;
2. the primitive constant line and its positive generator a_N;
3. the descended Roy evaluation functional;
4. every column used in the Roy small-value box;
5. returned faces and filtration maps.                               (4.1)
```

Without these identities, spectral comparability of unrelated matrices does
not give a product-formula certificate.

## 5. Reduced missing provider

The raw theorem therefore changes the remaining analytic task from proving a
terminal estimate from scratch to constructing the following record:

```text
RawActualTerminalComparison(N):
  actual based source and saturated target;
  T_N,U_N satisfying (3.1);
  primitive constant and evaluation preservation;
  finite cokernel exponent owned by D_fin(N);
  metric comparison (3.2) with log kappa_N=o(N^u);
  descent through relations, filtration and returned faces.          (5.1)
```

This record implies `WeightedTerminalEstimate` by (3.4), and its remaining
fields are exactly the endpoint-identification part of
`MetrizedAugmentedEndpointBridge`.  It does not by itself prove that such a
record exists.  In particular, equality of ranks, Smith exponents, or Schur
formulas is insufficient.

## 6. Product-formula consequence

If (5.1) is built on the same `Q_N` as the finite T4 certificate, then

```text
H_arch(N) <= log 198 + log kappa_N = o(N^u),              (6.1)
```

up to the fixed convention converting squared energy to logarithmic norm.
The already audited inequality

```text
B_eval(N)+log D_fin(N)+H_arch(N)/2=o(N^u)                 (6.2)
```

then follows from the existing subcritical finite and evaluation ledgers.
The unresolved part is therefore structural, not numerical: construct (5.1)
for the actual all-parameter endpoint and prove that the evaluation identity
survives it.

Run

```powershell
python computations/check_raw_to_actual_weighted_terminal_spectral_transfer.py
```

for exact rational finite-dimensional checks of (3.3), including nontrivial
source and target changes.
