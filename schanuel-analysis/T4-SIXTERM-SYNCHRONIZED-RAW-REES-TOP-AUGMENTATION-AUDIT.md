# T4 six-term synchronized raw-to-Rees top augmentation audit

Date: 2026-11-27

## 0. Verdict

Use the synchronized depth

```text
h=B_N,             H=nu=h+1=B_N+1,
Q_H=R[U]/(f^H).                                         (0.1)
```

At each fixed `N`, hence fixed `H`, the missing algebraic raw-to-top map can
be constructed on the homotopy-corrected Gamma production carrier.  Let
`C^Gamma(q)` have its literal two-colour top section and readout

```text
i_q:Z^2 -> C_0^Gamma(q),       pi_q i_q=I_2,
```

and fix one colour vector `e_j`.  For the raw monic Hasse readout

```text
Theta_H(P)=sum_(a=0)^(H-1) f^a (D^aP)(V,3) in Q_H,     (0.2)
```

define

```text
A_(q,H)(P)=i_q(e_j) tensor Theta_H(P).                  (0.3)
```

This is a based integral map into the literal row `(q+1,j,0)`.  On the
selected normal flag it is primitive of rank `H=h+1`; the quotient readout
is exactly `Theta_H`.

Let `S_q` be the already constructed homotopy-corrected adjacent transfer.
Its defining identity

```text
S_(q,0)i_q=i_(q+1)                                     (0.4)
```

implies the strict same-polynomial naturality square

```text
(S_(q,0) tensor id_QH) A_(q,H)
  =A_(q+1,H) raw_inc_q.                                (0.5)
```

Thus the earlier adjacent-window no-go is not absolute: it applies to the
uncorrected production cutoff `J_q`.  With `J_q`, the old top class dies in
one step and no nonzero square can commute.  With the explicitly corrected
carrier `S_q`, (0.5) is exact, primitive and width one.

This closes the **algebraic fixed-`N` raw-to-top augmentation on the
corrected Gamma/Rees coefficient carrier**.  It does not identify (0.3)
with an arrow already present in the uncorrected production, relation or
four-face differential.  Nor does it construct the comparison to the full
arbitrary-relation endpoint, the weighted T2 consumer, or the same-columns
Roy-small determinant.

```text
SYNCHRONIZED_DEPTH:                              H=h+1=B_N+1
LOCAL_NORMAL_LAYER_RANK:                        H
RAW_TO_LITERAL_TOP_A_QH:                        CONSTRUCTED_EXTERNAL_ARROW
FIXED_N_CORRECTED_ADJACENT_NATURALITY:           PROVED STRICT
UNCORRECTED_PRODUCTION_ADJACENT_NATURALITY:      IMPOSSIBLE NONZERO
CORRECTED_TRANSFER_PRIMITIVITY:                  ALL UNITS
CORRECTED_TRANSFER_ADJACENT_WIDTH:               1
CROSS_H_FORWARD_RING_NATURALITY:                 FALSE
CROSS_H_PROJECTIVE_TRUNCATION_COMPATIBILITY:     TRUE
ARBITRARY_RELATION_FOUR_FACE_COMPARISON:          OPEN
ACTUAL_WEIGHTED_T2_SAME_COLUMNS_CONSUMER:         OPEN
SCHANUEL_PROVED:                                 FALSE
```

## 1. The fixed-depth map and its quotient

Because `f` is monic, `Q_H` is based free over `R`.  The top coordinate is
a zero row of the Gamma boundary, so

```text
(pi_q(e_j)^T tensor id_QH)(d_q tensor id_QH)=0.         (1.1)
```

Consequently (0.3) defines a homology class and

```text
(pi_q tensor id_QH)A_(q,H)=e_j tensor Theta_H.          (1.2)
```

For a degree-one normal parameter, the selected raw flag

```text
1,f,...,f^(H-1)
```

is the complete based flag of `Q_H`; hence (0.3) has an `H` by `H` identity
minor.  For a fixed monic degree `d`, the same assertion uses the rows
`1,U^d,...,U^(d(H-1))` and their unit triangular minor.  Thus the map is
primitive on the selected `H` normal layers and realizes exactly the local
survival threshold `nu=H=h+1`.

The arrow is external in one precise sense.  Projection of the original
production boundary to `(q+1,j,0)` is zero.  Therefore `Phi_q` does not
induce (0.3); (0.3) is newly declared incidence from the raw Roy object to
the free quotient channel.  Writing it explicitly closes the algebraic type
gap, but does not prove analytic same-object ownership.

## 2. Corrected adjacent-window naturality

The corrected Gamma transfer is

```text
S_(q,0)=J_(q,0)(I-i_q pi_q)+i_(q+1)pi_q.               (2.1)
```

It is an integral chain map, is a primitive full-column injection, and has
entries in `{0,+-1}` in degree zero.  Equation (0.4) follows immediately.
The raw spaces are nested by the ordinary coefficient inclusion, and
`Theta_H` is independent of the declared production cutoff on every old
raw polynomial.  Hence

```text
Theta_H raw_inc_q=Theta_H,                              (2.2)
```

and (0.5) follows from (0.4) and (2.2).

Tensoring with the constant coordinate of the split four-face complex does
not change the equation.  Likewise, tensoring with any coefficient module
concentrated in degree zero repeats the same square.  This establishes the
map on the finite Rees coefficient model; it does not establish a comparison
with a nontrivial relation-resolution differential.

The distinction from the uncorrected continuation is exact:

```text
pi_(q+1) J_(q,0)i_q=0,
pi_(q+1) S_(q,0)i_q=I_2.                               (2.3)
```

Thus `J_q A_(q,H)` is a boundary class while `A_(q+1,H)` is primitive and
nonzero.  No synchronization of `H` can repair `J_q`; the correction of the
production carrier is essential.

## 3. Height and window budget

The degree-zero corrected transfer has height zero.  Its degree-one part
has adjacent maximum coefficient two, and a `Q`-window composite has

```text
log height <=Q log 2.                                  (3.1)
```

With the existing production cutoff `Q=O(N^(6/5))`, (3.1) has exponent
`6/5`, below `u=27/20` by `3/20`.  Tensoring with `id_QH` changes ranks but
not maximum coefficients.  The top inclusion in (0.3) also has height zero;
all nontrivial coefficient height belongs to the already separate
`Theta_H`/raw-polynomial ledger.

This proves that adjacent transport itself is subcritical.  It is not a
Roy-smallness theorem for the `H` selected raw columns and does not identify
their determinant with the actual weighted T2 exterior form.

## 4. Depth variance is projective, not a forward ring prefix

The synchronization (0.1) is made once for each `N`; production windows
then vary with `H` fixed.  This ordering is necessary.  The quotient rings
have canonical surjections

```text
tau_(H+1,H):Q_(H+1) -> Q_H,                            (4.1)
```

and the Hasse readouts obey

```text
tau_(H+1,H) Theta_(H+1)(P)=Theta_H(P).                 (4.2)
```

There is no canonical forward `R[U]`-linear or unital ring section sending
the class of `U` to the class of `U`.  Already for `f=U`, the source relation
`U^H=0` would map to the nonzero class `U^H` in `Q_(H+1)`.  A monic-remainder
basis gives a set-theoretic or `R`-module inclusion, and the selected flags
can be nested in one fixed maximal `Q_H`, but that is not a quotient-ring
map.

Therefore the exact naturality proved here is

```text
fixed N and H, forward in q:       strict via S_q;
varying H, backward by truncation: strict via tau;
varying H, canonical forward ring: impossible.
```

No proof step may silently treat the inverse system (4.1) as a forward Rees
direct system.

## 5. Remaining actual-endpoint obligations

The new map resolves the earliest algebraic arrow and its adjacent carrier,
but the following same-object fields remain open:

1. a based comparison from `C^Gamma(q) tensor Q_H` to the complete
   arbitrary-relation/conormal/four-face endpoint;
2. proof that (0.3) kills every relation and returned-face boundary after
   that comparison, including saturation at exceptional primes;
3. identification of `Theta_H` with the Hasse rows of the same selected
   Roy-small holomorphic functions and columns;
4. an actual weighted T2 exterior/Gram consumer on these `H` quotient
   coordinates;
5. nonzero scalar Common--Roy descent after taking the required determinant.

In particular, concentrating `Q_H` in chain degree zero deliberately keeps
all normal layers.  Reintroducing multiplication by `f` as the evaluated
Koszul boundary returns to the fixed-rank no-go.  A comparison theorem must
preserve the nonreduced layers rather than accidentally reducing them.

## 6. Reproduction

Run

```text
python computations/check_t4_sixterm_synchronized_raw_rees_top_augmentation.py
```

The checker builds the literal Gamma boundaries and corrected adjacent maps,
tensors them with depth modules through `H=6`, verifies the primitive raw
flag, quotient readout, strict square (0.5), failure for the uncorrected
continuation, truncation compatibility and the budget inequalities.
