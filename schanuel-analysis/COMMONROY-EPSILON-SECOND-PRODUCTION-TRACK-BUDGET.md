# Common--Roy epsilon family: second production-track budget

Date: 2026-11-26

## 0. Scope and verdict

**Analytic target update.**  The budget calculation below remains correct,
but the proposed full-column max-type coherent-frame theorem is now known to
be false.  The divided-difference near-kernel in
`OM3-COHERENT-DIVIDED-DIFFERENCE-NEAR-KERNEL.md` has loss
`AB log(A/M)=N^(1+epsilon+o(1))`, even with all node rows retained.  The
coefficient-side relation quotient previously suggested here is type-invalid;
only the corrected certificate/resultant endpoint can still use the favorable
per-column budget.

This note substitutes the near-boundary Roy family

```text
t0=1,
t1=epsilon,
s0=1+epsilon/4,
s1=1/2+epsilon/8,
u =1+3epsilon/8,
e_aux=1+epsilon/8,       0<epsilon<8/29               (0.1)
```

into every currently explicit loss formula relevant to the coherent-kernel,
`MatrixHermiteMZ`, selector, Roy-halo, and actual production endpoint routes.
The interval in (0.1) is the one on which even the unconditional coarse
fixed-`A=1` selector loss `B^4` is subcritical.

The outcome is a sharp method split:

```text
maximum-like losses O(A polylog A+B^2 polylog B+J polylog N): feasible;
once-paid real spectral transform B^2:                         feasible;
any loss containing the full AB factor:                       infeasible;
spectral inversion repeated through A levels:                 infeasible;
raw determinant/ambient Gram endpoint:                        infeasible;
literal stable Schur recurrence:                              unavailable and supercritical;
relation-basis metric and growing-A selector:                 still unproved suppliers.
```

Thus the second track creates a quantitatively favorable chamber for a new
max-type coherent-kernel/frame theorem and for the proposed stable-frame
selector height.  It does not turn any currently open supplier into a
theorem and does not prove Schanuel's conjecture.

## 1. Basic scales and exact margins

Write

```text
A=N^(1+o(1)),
B=N^(epsilon+o(1)),
J=N^(1+epsilon/4+o(1)),
M=N^(1/2+epsilon/8+o(1)).                              (1.1)
```

The Roy margins are

```text
min(s0,2s1)-max(1,t0,2t1) = epsilon/4,
u-max(s0,s1+t1)           = epsilon/8,
(1+t0+t1)/2-u             = epsilon/8.                 (1.2)
```

The coefficient and sampling dimensions are

```text
L_col=(A+1)(B+1): exponent 1+epsilon,
R_full=(J+1)(M+1): exponent 3/2+3epsilon/8,
R_full/L_col:       exponent 1/2-5epsilon/8>0.         (1.3)
```

After the square spectral reduction, the coherent matrix `G` has

```text
rows (B+1)(J+1): exponent 1+5epsilon/4,
cols (B+1)(A+1): exponent 1+epsilon,
derivative row surplus:    epsilon/4.                  (1.4)
```

The origin packet alone still has only `J` rows and misses the coefficient
dimension by

```text
(1+epsilon)-(1+epsilon/4)=3epsilon/4.                  (1.5)
```

The transverse Waldschmidt budget is positive but small:

```text
h_J=1+t0+t1-2u=epsilon/4.                              (1.6)
```

## 2. General monomial cost test

A multiplicative loss of the form

```text
A^alpha B^beta J^gamma M^delta polylog(N)              (2.1)
```

has power exponent

```text
kappa(alpha,beta,gamma,delta)
 =alpha+gamma+delta/2
  +epsilon(beta+gamma/4+delta/8).                      (2.2)
```

It is subcritical exactly when

```text
alpha+gamma+delta/2-1
 +epsilon(beta+gamma/4+delta/8-3/8)<0.                (2.3)
```

Two useful rigid consequences are:

```text
A B^beta is subcritical iff beta<3/8;
J B^beta is subcritical iff beta<1/8.                  (2.4)
```

These conditions are independent of how small positive `epsilon` is.  In
particular, `AB`, `AB^2`, and `JB` cannot be repaired by moving farther down
the family.  The limit `epsilon->0` shrinks both their excess and every Roy
margin at the same rate.

## 3. Coherent-kernel and MatrixHermiteMZ ledger

The following table records actual proved formulas or precisely named
candidate formulas.  `margin` means `u-kappa`; a negative value is a no-go.

| candidate loss | exponent `kappa` | margin | status on (0.1) |
|---|---:|---:|---|
| once-paid real spectral transform `B^2` | `2epsilon` | `1-13epsilon/8` | proved subcritical |
| row-modulus term `BM` | `1/2+9epsilon/8` | `1/2-3epsilon/4` | proved subcritical |
| additive factorial/basis term `A log A` | `1` | `3epsilon/8` | subcritical |
| additive size `A+B` | `1` | `3epsilon/8` | subcritical |
| jet-scale term `J polylog N` | `1+epsilon/4` | `epsilon/8` | proved subcritical cost |
| maximum-like `A log A+B^2 log B` | `1` | `3epsilon/8` | feasible target, not a frame theorem |
| maximum-like `A+B+B^2+J` | `1+epsilon/4` | `epsilon/8` | feasible target, not a frame theorem |
| origin Hermite inverse `AB polylog N` | `1+epsilon` | `-5epsilon/8` | supercritical and dimensionally unavailable |
| raw-square geometric-mean singular loss `AB` | `1+epsilon` | `-5epsilon/8` | supercritical |
| raw-square determinant loss `(AB)^2` | `2+2epsilon` | `-1-13epsilon/8` | supercritical |
| repeated hypothetical `B log B` inverse through `A` levels | `1+epsilon` | `-5epsilon/8` | supercritical |
| repeated proved `B^2` inverse through `A` levels | `1+2epsilon` | `-13epsilon/8` | supercritical |

The fixed-additive-degree theorem with loss `B^2` does not apply: here
`A=N`, not a constant.  Loewner monotonicity of the coherent Gram under row
addition proves no least-eigenvalue exponent.  Therefore the two genuinely
available coherent-kernel facts remain the exact kernel identity and row
monotonicity, not a production lower frame bound.

The strongest quantitatively admissible new analytic target exposed by this
track is

```text
-log lambda_min(G^*G)
 <=O(A polylog A+B^2 polylog B+J polylog N),           (3.1)
```

or any sharper maximum-type variant.  Its exponent is `s0<u`.  Equation
(3.1) is not currently proved.  Any derivation which first pays an `AB`
Hermite inverse or repeats spectral inversion in `A` does not prove it.

For non-real or unit-modulus rays, distinctness alone still gives no
quantitative spectral phase bound.  The `B^2` entry in the table is a proved
supplier only for the fixed real nonzero ray (or under the separately stated
separation-product hypothesis).

## 4. Selector ledger

For the fixed `A=1` branch:

```text
strided rational archimedean loss B^2 log B: exponent 2epsilon<u;
fixed-ratio coarse loss B^4:                  exponent 4epsilon<u
                                               iff epsilon<8/29.  (4.1)
```

The first line is now a theorem and is the norm consumed by complex
smallness; clearing denominators leaves its ratio unchanged.  The second
line explains the conservative endpoint of the family interval.  Neither
solves the production selector because production has `A=N`, and neither
supplies the separate finite Smith/content owner of the integral endpoint.

The experimentally motivated growing-`A` stable-frame target is

```text
log ||R|| <=O(A log(A+2)+A log(B+2)+B^2 log(B+2)).     (4.2)
```

Its exponent on (0.1) is

```text
max(1,2epsilon)=1<u,                                  (4.3)
```

with margin `3epsilon/8`.  Thus the second track removes the exponent-budget
objection to (4.2), but the right-minimal-index, archimedean-height, and
primitive finite-place parts of (4.2) are all still open.

The only proved all-`A,B` polynomial-right-inverse theorem uses at least
`L=(A+1)(B+1)` multiplier nodes.  Its required node exponent is `1+epsilon`,
whereas the available Roy node exponent is

```text
s1=1/2+epsilon/8,
s1-(1+epsilon)=-1/2-7epsilon/8<0.                     (4.4)
```

Hence that theorem cannot be substituted for the open stable-frame target.

## 5. Relation basis and combined stable sampling

The relation-quotient coordinate map still requires

```text
sigma_min(Q_N^dp)>=exp(-N^(rho_Q+o(1))),   rho_Q<u.    (5.1)
```

No current theorem assigns a value to `rho_Q` on the actual all-window
relation quotient.  In particular, neither integral full rank nor a Smith
nonvanishing statement implies (5.1).

If a max-type relation-basis theorem had loss
`O(A polylog A+B^2 polylog B+J polylog N)`, its budget would be subcritical
by Section 3.  This sentence is only an acceptance test, not a supplier.
The combined stable-sampling exponent remains

```text
max(kappa_H,2epsilon,rho_Q,spectral_phase_exponent)<u. (5.2)
```

Both `kappa_H` for the full growing coherent frame and `rho_Q` remain open.

## 6. Roy halo and raw production endpoint

The explicit per-column production ledger has three power terms:

```text
MB:             s1+t1=1/2+9epsilon/8,
E log(B+1):     s0=1+epsilon/4,
R log(M+E):     t0=1.                                 (6.1)
```

For `epsilon<8/29`, their maximum is `s0`, so the column-height and analytic
halo margin is exactly

```text
u-s0=epsilon/8>0.                                     (6.2)
```

Thus entrywise CRC-6 Roy smallness, fixed-relation Hasse transfer, and the
raw evaluation ledger remain subcritical on the second track.

This cannot be promoted through a raw determinant.  The production source
and target rank exponents are

```text
source qME:       5/2+3epsilon/8,
target (q+R)BR:   2+epsilon,
raw rank bound:   2+epsilon.                           (6.3)
```

Multiplying the rank by the maximum column height gives

```text
kappa_raw-Hadamard=3+5epsilon/4,
u-kappa_raw-Hadamard=-2-7epsilon/8<0.                  (6.4)
```

Charging every forward-collar cell has exponent

```text
kappa_collar=t0+s0+s1=5/2+3epsilon/8,
u-kappa_collar=-3/2.                                  (6.5)
```

Therefore common-object quotient cancellation or a weighted T2 leverage
identity remains mandatory; the favorable per-column bound is not a Gram
bound.

## 7. Literal Schur endpoint remains unavailable

The proved colour and ordinary-jet recurrences have order

```text
ME: exponent s0+s1=3/2+3epsilon/8.                    (7.1)
```

Both actual cutoffs are smaller:

```text
B: exponent epsilon,
R: exponent 1.                                        (7.2)
```

Hence neither recurrence reaches its required threshold `ME-1`.  Even if
the windows were enlarged, the exact recurrence norms have exponents

```text
log ||Y_B||: s0+2s1=2+epsilon/2,
  margin u-(s0+2s1)=-1-epsilon/8;

log ||Y_R||: s0+s1=3/2+3epsilon/8,
  margin u-(s0+s1)=-1/2.                              (7.3)
```

Thus the literal Schur route fails for every positive `epsilon` twice: it is
not available on the actual cutoffs, and its eventual recurrence height is
supercritical.

The augmented endpoint change `H_change=o(N^u)` and weighted terminal/T2
loss remain unknown on the actual common object.  They are not assigned
favorable exponents in this audit.

## 8. Other exact diagnostics

The minimum auxiliary-height exponent in the direct rank-condenser route is

```text
delta_aux=2u-t0-t1=1-epsilon/4.                       (8.1)
```

It exceeds the available seed-separation exponent by

```text
delta_aux-s1=1/2-3epsilon/8>0.                        (8.2)
```

Therefore leading-seed dominance still cannot specialize a formal condenser.
The exceptional codimension exponent is `2u-1=1+3epsilon/4`, only
`epsilon/4` below the coefficient dimension `1+epsilon`; this is the same
small transverse budget recorded in (1.6).

## 9. Exact boundary

```text
SECOND_TRACK_ROY_REGION                         = PROVED NONEMPTY
ONCE_PAID_REAL_SPECTRAL_B2                     = SUBCRITICAL
RAW_COLUMN_AND_HALO_COSTS                      = SUBCRITICAL
FIXED_A1_COARSE_B4                             = SUBCRITICAL ON 0<epsilon<8/29
MAX_TYPE_COHERENT_KERNEL_BUDGET                = FEASIBLE BUT FULL FRAME FALSE
CURRENT_RELATION_QUOTIENT_ESCAPE               = TYPE-INVALID
CORRECTED_CERTIFICATE_RESULTANT_ENDPOINT        = OPEN
STABLE_FRAME_SELECTOR_BUDGET                   = FEASIBLE BUT THEOREM OPEN
ANY_FULL_AB_LOSS                               = SUPERCRITICAL
ORIGIN_HERMITE_PRODUCTION_THEOREM              = INAPPLICABLE
RELATION_BASIS_METRIC                          = OPEN
RAW_ENDPOINT_DETERMINANT                       = SUPERCRITICAL
LITERAL_STABLE_SCHUR_ENDPOINT                  = UNAVAILABLE AND SUPERCRITICAL
AUGMENTED_ENDPOINT_CHANGE_AND_WEIGHTED_T2      = OPEN
COMMONROY_GATE_I                               = OPEN
SCHANUEL                                       = NOT CLAIMED
```

## 10. Reproduction

Run

```powershell
python computations/check_commonroy_epsilon_second_track_budget.py
```

The checker uses exact rational affine expressions in `epsilon`, verifies
every table margin and threshold on the full interval, checks representative
rational points, and checks the status anchors.  It builds no matrices and
uses constant memory.
