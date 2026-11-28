# T4 complete signed differential: node-incidence audit

Date: 2026-11-26

## 1. Verdict

The repository does **not** emit a complete all-window signed integer
differential in one global basis carrying the production, Spencer,
relation-resolution, Hasse, four-face and evaluation labels. Consequently,
the assertion that the actual full differential is Roy-node preserving is
not verified. This is an interface omission, not evidence of impossibility.

Two distinctions prevent a false positive. The production source label `m`
and production target label `j` are different axes:

```text
source (s,m,k) --Phi--> target (t,j,r).
```

The matrix generally sends one fixed `m` to rows with several `j`. It does
not have a typed edge `m -> m`; conversely, this mixing does not by itself
prove that a new analytic orbit node was created. Node preservation must be
stated after the evaluation augmentation identifies the labelled functional
representing each analytic node.

The checked `144 x 1164` endpoint is a genuine signed differential for one
finite two-generator packet, but its four-face factor is an abstract split
`2 x 2` window. It is explicitly not an all-window or arbitrary-prime
construction and cannot be extrapolated to the missing global matrix.

## 2. Incidence ledger

### 2.1 Production map

Input `(s,m,k)` is multiplier degree, orbit mode and Euler/Roy jet. Output
`(t,j,r)` is coefficient degree, colour and ordinary jet. Put `v=t-s`. The
entry is

```text
2^(mj) binom(r,v) m^v (k)_(r-v) j^(k-r+v),
0<=v<=r, r-v<=k.                                      (2.1)
```

A column keeps `m` as a coefficient parameter, but the target has no `m`
field and can contain several colours `j`. Status: **node equality is not
typed at this block**. Ordinary-jet incidence satisfies
`0<=r-(t-s)<=k`; it is not a single fixed jet shift.

On cutoffs `(M,E,B,R)`, the proved per-column height bound is

```text
(R+1)(B+1)^E 2^((M-1)B) max(1,M+E-2)^R.              (2.2)
```

Evidence: `computations/t4_production_conormal_window_embedding.py:57-96`
and `T4-JOINT-GROWTH-HEIGHT-LEDGER.md:5-25`.

### 2.2 Spencer arrow

The displayed component is

```text
(s,m,k) -> (s-1,m,k-1), coefficient -sk.              (2.3)
```

It preserves orbit mode `m`, lowers multiplier degree and jet order by one,
and has logarithmic height `O(log(qE))`. This is verified by
`computations/t4_production_conormal_window_embedding.py:135-151`.

It is one operator-support component, not the complete signed chain
differential. `T4-ALL-ORDER-HASSE-TOTALIZATION-METHODOLOGY.md:174-205`
states this limitation. Status: **node preserving for the displayed
component; no inference to the full differential**.

### 2.3 Relation resolution

In the finite actual packet, each production label carries its own complete
six/four/one conormal complex. The maps `d2,d3` are direct-sum copies and do
not cross production labels. Endpoint `d1` is the corresponding production
column multiplied by the evaluated conormal row, so it inherits the
production map's `(s,m,k)->(t,j,r)` typing. Evidence:
`computations/t4_actual_labelled_multigenerator_four_face.py:72-93`.

An arbitrary based polynomial resolution has role labels `(homological
degree,basis index)` but no intrinsic orbit-node field. To assert node
preservation one must form a separate outer copy for every direction/node
key and prove every relation map is block diagonal in that key. The Hasse
theorem supplies within-copy matrices but not this outer all-window sum.

For fixed relation data, derivative matrices through order `h` have
logarithmic height

```text
O_p(h log(M+1)+h+log(h+1)).                           (2.4)
```

Status: **finite packet label-local before `d1`; arbitrary all-window outer
node incidence open**. Evidence:
`T4-ARBITRARY-RESOLUTION-HASSE-PROLONGATION-THEOREM.md:45-79`.

### 2.4 Hasse prolongation

For a fixed resolution matrix `A`,

```text
J_h(A)_(r,b)=binom(r,b) delta^(r-b)(A), 0<=b<=r<=h.   (2.5)
```

Input `(basis column,b)` maps to `(basis row,r)`. It raises Hasse level by
`r-b`, at most `h`, and changes roles according to `A`. If instantiated
separately for each fixed direction `delta_m`, it has no off-diagonal
`m -> m'` block and preserves that **outer copy key**. That conditional fact
is not the missing all-window assembly. Coefficients obey (2.4).

Functoriality proves square-zero, not strict finite truncation, augmentation
descent or outer-node block diagonality. Status: **within-fixed-direction
copy closed; actual global node-labelled assembly open**. Evidence:
`computations/t4_arbitrary_resolution_hasse_prolongation.py:22-29`.

### 2.5 Four-face split complex and signed totalization

The finite split prototype has

```text
K2=Z^4 -> K1=Z^12 -> K0=Z^9.
```

Its labels are `channel in {multiplier,jet}` and a cell `(a,b)` in a `2 x 2`
window. The window differential shifts the active coordinate by `+1`; lower
inclusions and upper killers have coefficient `1`. It has no orbit mode
`m`, colour `j`, or analytic node. Evidence:
`computations/crc_wmtt_four_face_totalization.py:42-103`.

The finite actual endpoint uses the signed totalization

```text
d_K tensor I + (-1)^degree I tensor d_A.              (2.6)
```

The `K` part preserves the full `A` label, and the `A` part preserves the
full `K` label. This proves finite tensor incidence and square-zero, but does
not identify the abstract channels with all components of the actual
multiplier/jet/mode/colour differential. Evidence:
`computations/t4_actual_labelled_multigenerator_four_face.py:96-135`.

Status: **finite split prototype closed; actual all-window four-face node
incidence open**.

### 2.6 Evaluation augmentation

For fixed `(u0,j0,r0)`, the target row is

```text
lambda[(t,j,r)] = u0^t if (j,r)=(j0,r0), else 0.      (2.7)
```

This maps coefficient rows to a scalar functional. It selects one colour
and ordinary-jet channel; it does not map one orbit mode to another. After
composition with `Phi`, its value depends on the original `m` through the
exact direct-column formula. This is where a semantic map from production
labels to analytic evaluation functionals must be declared.

The identity is checked on bounded finite packets, and on the finite actual
extension the row is zero on the nonconstant four-face summand. Its
coefficient height is `O((q+A) log max(1,|u0|))`. Arbitrary-relation descent
and all-window nonzero-coupling augmentation remain open. Evidence:
`computations/t4_actual_evaluation_row_intertwining.py:24-48` and `:55-129`.

## 3. Exact status by block

| Block | Orbit/evaluation-node verdict | Scope |
|---|---|---|
| production `Phi` | source `m` is not a target label; equality untyped until augmentation | exact formula, finite cutoffs |
| Spencer arrow | preserves `m` | displayed component, all labels |
| relation resolution | direct copies preserve production label; endpoint inherits `Phi` | one finite actual packet |
| Hasse prolongation | preserves a separately supplied outer direction key | arbitrary fixed resolution, conditional assembly |
| split four-face | no node label; tensor factor preserves other factor's labels | one finite prototype |
| evaluation augmentation | selects `(u0,j0,r0)` and maps to a scalar functional | finite identity and endpoint |

Literal node grading is a sufficient interface, not a necessary condition for
the raw Roy-smallness estimate.  `T4-EVALUATED-ENDPOINT-DESCENT.md` proves
directly that every raw source column evaluates at its declared Roy node, that
all such nodes and jet orders remain in the Roy box, and that the complete raw
linear-combination cost satisfies `B_raw(N)=o(N^u)`.  Hence
`CRC1-ROY-HALO-ABSORPTION.md` already applies to the raw folded packet despite
the absence of target node projectors.

What literal node grading would provide is a stronger, more transparent
construction of the missing augmented endpoint comparison.  The actual
remaining Roy-halo term is `H_change(N)`, not `B_raw(N)`.

## 4. Exact interface for literal nodewise globalization

For each object key `(ell,z,p,theta,N,P_N)`, the supplier must emit these data
on one finite based complex. Rank statements, support-name lists and
separately isomorphic prototypes are insufficient.

1. **Global basis schema.** List every cell as `(face_cell,
   production_label,relation_role,Hasse_level)` and give a total semantic map
   `EvalKey(cell)` to an analytic node identifier or `NONE`. Keep orbit mode
   `m`, colour `j` and evaluation node distinct.
2. **Complete sparse matrices.** Emit every nonzero tuple `(degree,
   input_cell,output_cell,integer_coefficient,block_owner)` for all six
   owners. Their sum must be the actual differential and satisfy
   `D_(i-1)D_i=0`.
3. **Evaluation compatibility.** Emit `epsilon_N`, prove
   `epsilon_N D_1=0`, and identify every evaluated input with a derivative of
   the same analytic function at a declared node.
4. **Path ledger.** For every edge record input/output `EvalKey`, derivative
   shift and coefficient-height bound. Prove along every forward path that
   node keys agree, positive derivative shift is `O_p(N^s0)`, and total
   log-height is `O_p(N^s0 log N)`.
5. **Scope witness.** State all quantifiers/cutoffs and prove the matrices are
   those used by saturation, primitive constant, adjacent cancellation and
   the T2 pullback metric.

Without items 1-3, literal node preservation is not a typed proposition;
without 4, that stronger nodewise route has no quantitative path premise;
without 5, a finite prototype can again be mistaken for the all-window
supplier.  These five items are not additional prerequisites for the already
proved raw ledger.  To finish the actual folded endpoint it is sufficient to
emit `P_N,C_N,R_N` and a subcritical-height augmented null-homotopy controlling
`H_change(N)`.

## 5. Status

```text
finite actual signed endpoint matrix                         CLOSED;
production and evaluation coefficient identities            CLOSED;
raw folded evaluation ledger B_raw=o(N^u)                    CLOSED;
displayed Spencer node incidence                             CLOSED;
fixed-resolution Hasse block formula                         CLOSED;
complete all-window signed global matrices                   OPEN;
semantic EvalKey on every actual cell                        OPEN;
all-path Roy-node/jet/height ledger                          OPEN;
actual full differential Roy-node preserving                 OPEN;
augmented endpoint change H_change=o(N^u)                    OPEN;
CRC-1 ROY-HALO / Gate I / Schanuel                           OPEN.
```

Run `python computations/t4_signed_differential_node_incidence_audit.py` to
validate the structured ledger, source anchors and finite counterchecks.
