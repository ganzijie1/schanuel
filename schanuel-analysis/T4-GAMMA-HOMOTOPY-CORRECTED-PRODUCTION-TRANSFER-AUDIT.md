# Homotopy-corrected production-preserving Gamma transfer

Date: 2026-11-27

## 1. Verdict

Let `J_q=(J_(q,1),J_(q,0))` be the actual production cutoff chain map and
let `i_q,pi_q` be the integral top section and readout.  The simple sum

```text
S_q^+,_0=J_(q,0)+i_(q+1)pi_q,
S_q^+,_1=J_(q,1)                                      (1.1)
```

is already an integral chain map and induces `I_2` on `H_0`.  Both degree
maps are primitive full-column injections.  Unlike the pure renormalized
map `i_(q+1)pi_q`, it retains the actual production bulk.

Its grade-to-top square commutes only up to a uniformly local integral chain
homotopy.  There is a unique `h_q:Z^2->C_1(q+1)` with

```text
d_(q+1)h_q=J_(q,0)i_q.                                (1.2)
```

It has maximum coefficient four for every `q`.  Subtracting this boundary
on the old top quotient gives

```text
S_(q,0)=J_(q,0)+i_(q+1)pi_q-d_(q+1)h_qpi_q,
S_(q,1)=J_(q,1).                                      (1.3)
```

Then

```text
S_(q,0)i_q=i_(q+1)                                    (1.4)
```

as a literal equality.  The corrected transfers remain primitive, have
adjacent width one, preserve all production columns, compose to a growing
direct system, and extend by `g|->g` compatibly with the complete Kummer
period matrix.

The only iterative coefficient growth is inherited from the moving collar
in `J_(q,1)`: an `N`-step composite has maximum coefficient `2^N` and log
height `N log 2`.  Degree-zero composites retain coefficients in
`{0,+-1}`.  Thus the adjacent height is constant and the iterated height is
linear in the number of windows.

```text
SIMPLE_SUM_CHAIN_MAP: TRUE
SIMPLE_SUM_H0: I_2
UNIFORM_HOMOTOPY_MAX_COEFFICIENT: 4
CORRECTED_TRANSFER_EXACT_GRADE_NATURALITY: TRUE
CORRECTED_DEGREE_ZERO_SMITH: ALL_UNITS
CORRECTED_DEGREE_ONE_SMITH: ALL_UNITS
PRODUCTION_BULK_SURVIVES: TRUE
ADJACENT_LABEL_WIDTH: 1
ADJACENT_COEFFICIENT_HEIGHT: log(2)
N_STEP_DEGREE_ONE_MAX_COEFFICIENT: 2^N
N_STEP_LOG_HEIGHT: N*log(2)
COMMON_SOURCE_KUMMER_COMPATIBILITY: TRUE
GROWING_PRIMITIVE_DIRECT_SYSTEM: CONSTRUCTED
SCHANUEL_PROVED: FALSE
```

## 2. The simple sum has no chain conflict

The two summands in (1.1) are chain maps:

```text
J_(q,0)d_q=d_(q+1)J_(q,1),
pi_qd_q=0.                                             (2.1)
```

Consequently their sum satisfies the same chain equation.  On homology,
`J_q` sends the two old top classes to boundaries, while
`i_(q+1)pi_q` induces `I_2`.  Therefore

```text
H_0(S_q^+)=I_2.                                       (2.2)
```

There is no destructive interference.  In degree one, `S_q^+=J_(q,1)`.
In degree zero the two new top rows occur nowhere in `J_(q,0)`, so the
repair adds two independent unit pivots rather than cancelling an existing
entry.

The simple sum does not make the chosen sections strictly natural:

```text
S_(q,0)^+ i_q-i_(q+1)=J_(q,0)i_q.                    (2.3)
```

The right side is zero on homology but not zero as a chain.  Treating (2.3)
as equality would conflate naturality in homology with naturality of based
chain representatives.

## 3. Uniform integral homotopy correction

The next boundary is a primitive injection and its contraction gives

```text
h_q=L_(q+1)J_(q,0)i_q.                                (3.1)
```

Although the full `L_(q+1)` can have growing coefficients, the product in
(3.1) is the fixed boundary-layer formula

```text
h_q(t_3)=
 e_(q+1,0,0)+2e_(q+1,0,1)+e_(q+1,0,2)
 -2e_(q+1,1,1)+4a_(q+1),

h_q(t_6)=
 -2e_(q+1,0,1)-e_(q+1,0,2)
 +2e_(q+1,1,1)-4a_(q+1).                              (3.2)
```

Direct substitution in the Hasse production boundary proves (1.2) for all
`q`; no finite-range extrapolation is needed.  Since `d_(q+1)` is injective,
(3.2) is the unique integral or rational solution.  Thus coefficient four
is not an artifact of the chosen inverse and cannot be reduced by adding a
cycle.

Let `H_q=-h_qpi_q:C_0(q)->C_1(q+1)`.  Because `pi_qd_q=0`,

```text
S_q-S_q^+=d_(q+1)H_q       in degree zero,
0=H_qd_q                   in degree one.              (3.3)
```

Hence the correction is an actual chain homotopy and leaves (2.2)
unchanged.  Equation (1.4) follows immediately from (1.2).

An equivalent formula avoiding the visible coefficient-four homotopy is

```text
S_(q,0)=J_(q,0)(I-i_qpi_q)+i_(q+1)pi_q.               (3.4)
```

Thus the transfer itself still has only unit coefficients: it uses `J_0`
on the boundary complement and sends the old top section directly to the
new top section.

## 4. Rank, Smith data, width and height

For degree zero, choose the literal continuing rows for every old non-top
target and Gamma cell, and choose the two new top rows for the old top
columns.  Formula (3.4) restricts to an identity minor.  Therefore

```text
rank S_(q,0)=rank C_0(q),
SNF(S_(q,0))=1^(rank C_0(q)).                          (4.1)
```

For degree one, all old production source labels continue literally.  The
old collar column has coefficient one on the new source
`(q+1,0,1)`, a row unused by the old sources.  This gives another identity
minor:

```text
rank S_(q,1)=rank C_1(q),
SNF(S_(q,1))=1^(rank C_1(q)).                          (4.2)
```

This proves all-`q` primitivity, not only the exact checks through `q=10`.
In particular the production bulk survives as a primitive subcomplex.

Every nonliteral term lies in the next boundary layer.  The adjacent label
width is one.  The largest transfer coefficient is two, inherited from the
collar formula for `J_(q,1)`, so the adjacent logarithmic height is `log 2`.
The homotopy witness has height `log 4`, but its boundary cancellation has
already simplified to the unit formula (3.4); it is not paid again in the
transfer matrix.

## 5. Composition and growth

Using the corrected maps as adjacent arrows automatically gives an ordinary
direct system by matrix composition.  It is stronger than the pure
renormalized system because both degree maps are injective primitive.  For
every finite composite from `q` to `q+N`, the same continuing-row pivots
give unit maximal minors in both degrees.

The top sections are exactly stable under every composite:

```text
S_(q+N-1)...S_q i_q=i_(q+N).                          (5.1)
```

Degree-zero entries remain bounded by one.  In degree one, iterating the
collar coefficient two gives

```text
max |S_(q+N-1,1)...S_(q,1)|=2^N,
log height=N log 2.                                   (5.2)
```

The support width of the long composite is `N`; local width remains one.
Thus the system is locally bounded but no claim of constant-height direct
transport over arbitrarily many windows is made.

The ambient colimit chain groups now genuinely grow: six new production
source coordinates and their target/Gamma partners are added at each
window, and none of the old coordinates is killed by a transition.  Its
homology is still the stable rank-two toric lattice, because the added bulk
is contractible.  “Production bulk survives” therefore means chain-level
carrier capacity, not new homology classes or automatic theta gain.

## 6. Common source and periods

Extend (1.3) by the identity on the common-source cell:

```text
K_(q,0)=S_(q,0) direct-sum I_g,
K_(q,1)=S_(q,1).                                      (6.1)
```

The maps remain primitive injections and induce `I_3` on
`H_0(C_O(q))=Z<t_3,t_6,g>`.  Since the based realization readout is stable,

```text
F_(q+1)K_q=F_q.                                       (6.2)
```

For the constant period matrix

```text
P_O=
[2pii   0   log(3)]
[  0  2pii log(6)]
[  0    0      1  ],                                 (6.3)
```

equation (6.2) makes the full Betti/de Rham square commute.  Both logarithm
components and their common-source column are retained; no extension class
is turned into a boundary.

## 7. What this does not prove

The corrected system removes the earlier algebraic choice between
production continuation and stable Gamma/Kummer homology.  It does not by
itself type the growing contractible bulk as independent arithmetic theta
levels, prove Roy-small bounds on it, or identify its exterior Gram with one
actual weighted T2 consumer.  Those are realization and metric obligations,
not chain-map or Smith obstructions.

The result should therefore be used as the new adjacent carrier: it is
strictly stronger than both `J_q` alone and the bulk-killing transfer
`i_(q+1)pi_q`, while preserving the exact boundary between algebraic
transport and the still-missing analytic consumer.

## 8. Reproduction

Run:

```text
python computations/check_t4_gamma_homotopy_corrected_production_transfer.py
```

The checker verifies the explicit homotopy and transfers through `q=10`,
exact Smith data, long composites through ten windows, exact top naturality,
common-source realization and period compatibility.  It does not use the
excluded Masullo manuscript.
