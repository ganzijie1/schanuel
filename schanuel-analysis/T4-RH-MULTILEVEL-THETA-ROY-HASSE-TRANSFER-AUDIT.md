# RH multilevel-theta to Roy-Hasse transfer audit

Date: 2026-11-27

## Verdict

The RH corpus does **not** provide an operator that raises the zero
multiplicity of one Roy analytic function.  Its repeated theta construction
is a chain of automorphic integral transforms between different unitary
groups.  The claimed gain is additive finite-place divisibility: each stage
contributes another favorable valuation term, so `m` stages give a principal
factor proportional to `m`.  The accompanying dimensions, integral lattices
and Petersson norms grow as well; the displayed final optimization balances
terms of sizes `x/m` and `m` by taking `m` close to `sqrt(x)`.

This is a useful **budget paradigm**, but it is not a theta/Hasse operator
identity and cannot be attached directly to `RoyAnalyticHasseLift`.

The exact transferable operator package is instead the following.  Put

```text
A = partial_Z + E,                 E = W partial_W,
q_P(t) = P(Z_0+t,W_0 exp(t)),
H_r = A^r/r!,                     B_k = binom(E,k).
```

Then

```text
q_P^(r)(0) = (A^r P)(Z_0,W_0),                         (1)
H_n(fg) = sum_(i+j=n) H_i(f) H_j(g),                  (2)
H_a H_b = binom(a+b,a) H_(a+b),                       (3)
B_k(W^s) = binom(s,k) W^s,             s in Z,        (4)
E^r = sum_(k=0)^r S(r,k) k! B_k,                      (5)
A^r = sum_(b+k<=r) binom(r,b) S(r-b,k) k!
                    partial_Z^b B_k.                  (6)
```

Here `S(r,k)` is a Stirling number of the second kind.  Formula (4) is an
integral multiplicative Hasse operator on `Z[W,W^-1]`; (1) is the analytic
Roy flow.  Formula (6) is their exact comparison.  After division by `r!`,
its coefficients are generally rational, so it does not give an integral
identification of the two jet lattices.

For a characteristic-zero differential ring with `A Z=1`, one further has

```text
det(A^i(Z^j q))_(0<=i,j<r)
  = (product_(j=0)^(r-1) j!) q^r,                    (7)
det(H_i(Z^j q))_(0<=i,j<r) = q^r.                    (8)
```

Thus coordinate multiples of one nonzero Roy-small jet simulate an
`r`-fold confluent multiplicity in a determinant.  This is the rigorous
replacement for the phrase "theta raises multiplicity".  Integrally, (8)
costs the single factorial index `product j!`; it is not a free integral
Hasse normalization.

```text
RH_REPEATED_THETA_IS_ROY_DERIVATION:                 FALSE
RH_REPEATED_THETA_RAISES_ONE_ZERO_MULTIPLICITY:      NOT PROVED
TRANSFERABLE_GAIN_VS_COMPLEXITY_PARADIGM:            TRUE
NORMALIZED_Q_DERIVATIVE_COEFFICIENT_MULTIPLIER:      n
ROY_FLOW_TO_ORDINARY_JETS:                           EXACT
EULER_BINOMIAL_TO_ROY_FLOW:                          EXACT STIRLING COMPARISON
INTEGRAL_DIVIDED_COMPARISON:                         FALSE IN GENERAL
CONFLUENT_WRONSKIAN_MULTIPLICITY_SIMULATION:          PROVED
RELATION/CONORMAL DESCENT:                           STILL OPEN
SCHANUEL_PROVED:                                     FALSE
```

## What the local RH sources actually support

The preliminary GRH note says explicitly that the number `m` of theta lifts
"plays the part" of vanishing order only by analogy with Stepanov.  It then
identifies the actual mechanism: favorable lower bounds for finite
valuations are summed over the lifts.  Its parameter section balances
`x/m` against `m`.  These statements support the budget interpretation
above, not literal differentiation or preservation of a fixed function.

The Lean lemma `hasSum_normalizedDeriv` proves a different, genuine operator
identity.  For a Fourier expansion `F=sum c_n q^n`, the normalized derivative
has expansion

```text
(1/(2 pi i)) dF/dtau = sum n c_n q^n.                (9)
```

Iterating (9) gives `n^r c_n`, whereas an analytic divided row gives
`n^r c_n/r!`.  Therefore even this true theta-like differential operator is
ordinary Euler differentiation, not the integral binomial operator
`binom(E,r)`.

The local finite-field RH status file is only a methodological summary.  It
correctly recalls that Hasse derivatives encode high vanishing in Stepanov's
method, but it supplies no theorem connecting those derivatives to the
automorphic theta chain.  The local OpenAI mathematics catalog contains no
targeted result furnishing that missing bridge.

Finally, the mirrored RH repository's own README calls the result a claimed
proof pending independent build and review.  A static absence-of-`sorry` scan
is not an independent kernel replay or mathematical validation.  None of
the transfer conclusions here depends on accepting RH or GRH from that
repository.

## Safe use in the Schanuel program

The following design pattern is admissible:

```text
level count m
  -> prove an additive gain m*g on one fixed arithmetic determinant line
  -> prove all dimension, norm, denominator and return costs C(m)
  -> optimize m only after checking m*g-C(m)>0.
```

For the present Roy endpoint, the available gain supplier is (7), together
with same-column Roy smallness.  Any future automorphic theta supplier must
first prove a same-object comparison to that determinant line, including
relation/conormal descent and finite-prime lattice indices.  Similar ranks,
equal numbers of levels, or the Stepanov analogy are insufficient.

## Reproduction

Run

```text
python computations/check_t4_rh_multilevel_theta_roy_hasse_transfer.py
```

The checker verifies (2)--(8) in finite symbolic ranges and the first
nonintegral divided comparison.

