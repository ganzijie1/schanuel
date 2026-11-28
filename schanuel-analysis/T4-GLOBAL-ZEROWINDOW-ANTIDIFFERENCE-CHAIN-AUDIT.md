# T4 global zero-window antidifference-chain audit

## 0. Outcome

For the first requested nontrivial family

```text
(q,B,T,p)=(9,7,23,2),                              (0.1)
```

there is an explicit global chain model that includes every high difference
`k>=B` and recovers the terminal residual.  The correct owner is not one
cyclic quotient for every shortened window.  It is the quotient of the sum
of all difference-image lattices.  In (0.1) this common quotient is

```text
S=(Z/2)^8,                                         (0.2)
```

exactly the `q-1`-coordinate antidifference boundary-state dimension.

An explicit character `psi:S->Z/2` recovers the terminal class from the
first difference and kills the cleared logarithm.  It keeps only difference
orders `k=1,3` and kills all other orders, including the unique coefficient-
primitive high term `k=16`.

Thus the global model succeeds for this family, but it also confirms the
previous no-go: one must assemble the image lattices before projecting.
Compatible nonzero projections from every separate image quotient cannot
replace the common sum.

This is an exact finite model for (0.1), not a proof of the general one-lcm
annihilator.

## 1. Zero-window difference images

Let

```text
P_-=I_7^9(23),             P_+=I_8^9(23),
M_k^-=Delta^k P_-,         M_k^+=Delta^k P_+,       (1.1)
```

where every image is padded into the common coefficient space
`Q_2[x]_(<=22)`.  No node condition is imposed on that ambient space, so
(1.1) remains defined for all `1<=k<=23`, including `k>=B`.

For a rational full-rank image matrix `A`, clear one common denominator and
take the column HNF.  This gives an exact basis of `M_k^+ subset M_k^-` and
hence the Smith presentation

```text
Q_k=M_k^-/M_k^+.                                  (1.2)
```

In family (0.1), exact computation gives

```text
Q_k=Z/2 for every 0<=k<=23.                        (1.3)
```

The maps induced by `Delta:Q_k->Q_(k+1)` are surjective and therefore are
isomorphisms.  So the high differences do carry the terminal class; it is not
lost when the finite node window becomes empty.

At the informative high order `k=16`, both images are already very deep
inside the raw coefficient lattice.  Their relative 2-adic Smith exponents
are

```text
M_16^- relative to Z_2^8: [10,11,12,12,14,14,15,15],
M_16^+ relative to Z_2^8: [11,11,12,12,14,14,15,15]. (1.4)
```

Their quotient is nevertheless one copy of `Z/2`.

## 2. Why identifying all individual quotients still fails

If all isomorphisms (1.3) are used to identify every `Q_k` with the terminal
`C_T=Z/2`, then every `Delta^k` carries the same nonzero class.  But for
`L=L_23=lcm(1,...,23)`,

```text
L/k is odd exactly when k=16.                       (2.1)
```

Consequently the cleared logarithm would induce the nonzero scalar `1` on
`C_T`.  Thus the chain of separate cyclic quotients cannot be the additive
target on which the polynomial identity is evaluated.  The obstruction is
that addition among different difference images creates extra relations not
visible in any one `Q_k`.

## 3. Assemble first, then quotient

Define the global zero-window lattices

```text
W^- = sum_(k=1)^23 M_k^-,
W^+ = sum_(k=1)^23 M_k^+,
S   = W^-/W^+.                                     (3.1)
```

The first-difference image has full rank 23, so (3.1) is a finite quotient.
Exact Smith forms for partial sums give

```text
orders included     p-primary Smith exponents
1                   [1]
1,...,2             [1,1]
1,...,4             [1,1,1,1]
1,...,8             [1,1,1,1,1,1,1,1]
1,...,16            [1,1,1,1,1,1,1,1]
1,...,23            [1,1,1,1,1,1,1,1].            (3.2)
```

Thus (0.2) is exact.  The stabilization at eight coordinates identifies the
global zero-window quotient with the same finite dimension as the
antidifference boundary state, rather than with one copy of the terminal
cyclic group.

## 4. Explicit terminal character

Choose the HNF basis of `W^-` produced by the checker.  The inclusion
`W^+ subset W^-` has presentation matrix `X`.  A character of `S` is a row
`w` satisfying

```text
wX=0 mod 2.                                        (4.1)
```

Let `A_k` be the coordinate matrix of `Delta^k:P_->W^-`, and let `r` be the
canonical terminal leading-coefficient row

```text
rho_T:P_->C_T=Z/2.                                 (4.2)
```

The exact global bridge equations are

```text
wX=0,
wA_1=r,
w sum_(k=1)^23 (-1)^(k-1)(L/k) A_k=0       mod 2. (4.3)
```

Gaussian elimination gives the particularly simple solution

```text
w=e_10.                                            (4.4)
```

Its complete action on the individual difference maps is

```text
wA_k = r for k=1,3,
wA_k = 0 for every other 1<=k<=23.                 (4.5)
```

Since the only odd cleared-log coefficient occurs at `k=16`, equations
(4.3)-(4.5) prove

```text
psi(Delta f)=rho_T(f),
psi(L_23 D f)=0                                    (4.6)
```

for every `f in P_-`.  The checker also verifies the exact integer matrix
identity

```text
L_23 D=sum_(k=1)^23 (-1)^(k-1)(L_23/k) Delta^k     (4.7)
```

inside the common coefficient space before reducing modulo two.

## 5. Interpretation

The separate quotients `Q_k` all see the same moving top-degree class, but
they do not remember the additive relations among different orders.  The
common sum `S` records those relations.  Its extra seven coordinates allow a
character to retain the first-difference terminal class while killing the
high-order primitive logarithmic term.

This explains both earlier observations:

```text
- projecting every shortened window to the same cyclic group is too rigid;
- discarding k>=B misses the only primitive cleared-log coefficient.
```

The corrected candidate is therefore a global `q-1`-dimensional boundary
state followed by a moving cyclic character, not a family of independent
cyclic projections.

## 6. Remaining gap

For (0.1), the terminal residual length `eta=1` was already known from exact
Smith data.  The construction (4.3) is a genuine compatibility certificate,
but it does not by itself prove the bound `eta<=v_p(L_T)` without first
knowing that `C_T` exists with that modulus.

A general theorem would have to construct the analogue of `w` over
`Z/p^eta` and prove solvability using only the half-rank hypothesis.  It must
also identify the Newton-paid subgroup before forming the residual modulus.

## 7. Status

```text
GLOBAL_ZERO_WINDOW_IMAGE_CHAIN: CONSTRUCTED_FOR_q9_B7_T23_p2
EVERY_INDIVIDUAL_IMAGE_QUOTIENT: Z/2
GLOBAL_SUM_QUOTIENT: (Z/2)^8
GLOBAL_TERMINAL_CHARACTER: w=e_10
TERMINAL_RECOVERY_FROM_DELTA: PROVED_FOR_SAMPLE
CLEARED_LOG_KILLED_BY_GLOBAL_CHARACTER: PROVED_FOR_SAMPLE
GENERAL_GLOBAL_ANTIDIFFERENCE_BRIDGE: OPEN
GENERAL_ONE_LCM_ANNIHILATOR: OPEN
SCHANUEL_PROVED: FALSE
```

## 8. Reproduction

Run:

```powershell
python computations/check_t4_global_zerowindow_antidifference_chain.py
```

