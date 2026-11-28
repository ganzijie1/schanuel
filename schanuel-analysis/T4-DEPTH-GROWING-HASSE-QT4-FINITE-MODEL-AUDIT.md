# Depth-growing Hasse `q_T4` finite-model audit

Date: 2026-11-27

## 1. Verdict

Let `R=Z[1/c,V]`, let `f in R[U]` be monic of degree `d`, and put

```text
Q_H=R[U]/(f^H).
```

Regard `Q_H` as a coefficient module concentrated in chain degree zero and
form the proposed production complex

```text
P_1(q) tensor Q_H --Phi_q tensor id--> P_0(q) tensor Q_H.       (1.1)
```

Totalizing (1.1) with the existing split four-face complex gives, at every
fixed `q,H`,

```text
H_0 = Q_H^2 direct-sum Q_H/2Q_H.                              (1.2)
```

Thus this finite model really has depth-growing homology.  Since `Q_H` is
free of rank `dH` over `R`, its free rank is `2dH`, and the nonunit Smith
presentation part consists of `dH` copies of `2` over the original integer
base.  If the fixed monic localization already inverts `2`, that torsion
summand vanishes after localization; the two free summands are unchanged.
This differs essentially from the
evaluated Hasse--Koszul model, whose free rank remains two.

Moreover, the two copies of `Q_H` in (1.2) are not merely abstract Smith
summands.  They are represented by the literal target rows

```text
(q+1,0,0), (q+1,1,0),                                    (1.3)
```

in the constant four-face coordinate.  These are zero rows of the complete
degree-one total boundary.  Hence either row admits a based primitive
injection of the monic Roy--Hasse flag

```text
Theta_a(P)=sum_(h<a) f^h (D^hP)(V,3),       a<=H.          (1.4)
```

The injection preserves every prefix and adds no Smith content.

This does **not** construct the missing actual `q_T4`.  The production map
has identically zero projection to both rows (1.3), so it cannot induce the
nonzero map (1.4).  Placing (1.4) in a zero row is a new augmentation from
the raw Roy object, not a consequence of `Phi_q tensor id_QH`.  In addition,
the row `(q+1,j,0)` ceases to be zero in `Phi_(q+1)` when the new multiplier
columns are admitted.  Therefore these free channels are not an
adjacent-window prefix object.

The candidate proves that the proposed endpoint has enough homological
capacity; it also locates the first type error before any weighted T2 or
arithmetic estimate is attempted.

```text
DEPTH_GROWING_TENSOR_ENDPOINT_H0: PROVED_FIXED_Q
DEPTH_GROWING_TENSOR_ENDPOINT_SMITH: PROVED_FIXED_Q
TWO_LITERAL_FREE_QH_CHANNELS: PROVED_FIXED_Q
THETA_H_BASED_H0_INJECTION: PROVED_AS_NEW_AUGMENTATION
PRODUCTION_INDUCES_THETA_H_INJECTION: FALSE
TOP_ZERO_ROW_PREFIX_NATURALITY: FALSE
ACTUAL_T4_LABEL_MAP: NOT_CONSTRUCTED
EARLIEST_TYPE_GAP: MISSING_RAW_TO_TOP_ZERO_ROW_AUGMENTATION
TOTALIZED_MONIC_MOVING_ROY_FLAG: OPEN
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not used.

## 2. Homology and Smith form

The literal production matrix has

```text
SNF(Phi_q)=diag(1^(4q+5),2,0,0).                          (2.1)
```

Because `f` is monic, polynomial division gives the based free `R`-module

```text
Q_H=R<1,U,...,U^(dH-1)>.                                 (2.2)
```

Tensoring the integral Smith transformations in (2.1) with `id_QH` is still
based and invertible.  Therefore

```text
coker(Phi_q tensor id_QH)
 =Q_H^2 direct-sum Q_H/2Q_H.                              (2.3)
```

This formula is valid over `R`; in particular `Q_H/2Q_H=0` if `2` is a unit
in the chosen fixed localization.

Let `K_face` be the complete split four-face complex.  Its degree-one map
has Smith form `diag(1^8,0)`, and its displayed integral contraction retracts
it onto the constant coordinate.  Tensoring that contraction with (1.1)
gives a based chain deformation retract

```text
Tot(K_face tensor (1.1)) -> (1.1).                        (2.4)
```

Equations (2.3)--(2.4) prove (1.2), including the integral Smith assertion,
without a field-extension or Kunneth shortcut.

If the target rank of `Phi_q` is `p_0=4q+8` and `n=dH`, the degree-one total
boundary has

```text
unit Smith factors: (9p_0-3)n,
factor 2:             n,
zero target factors:  2n.                                (2.5)
```

Thus no positive normal layer is killed by this totalization.  This is
precisely because `Q_H` has been kept as a coefficient module with zero
internal differential; multiplication by `f` is not reintroduced as a
boundary.

## 3. Literal free channels

For the global target labels `(t,j,r)`, support of an ordinary-order-zero
row requires `t=s`.  Since the source has `s<=q`, both rows in (1.3) vanish
on every production column.  The constant row of the split four-face
differential is also zero.  Consequently, for every based element `x` of
`Q_H`,

```text
iota_j(x)=e_constant tensor e_(q+1,j,0) tensor x          (3.1)
```

is a literal coordinate cycle, and the corresponding coordinate functional
annihilates every boundary.  Hence `iota_j` is a split based injection into
`H_0`; no Smith calculation is needed to infer its nonvanishing.

For the monic flag `W_a=<1,f,...,f^(a-1)>_R`, the rows
`1,U^d,...,U^(d(a-1))` give a triangular minor with diagonal one.  Therefore

```text
iota_j(W_1) subset ... subset iota_j(W_H)                 (3.2)
```

is a primitive prefix flag in one fixed endpoint.  If the bounded
coefficient readout has basis `1,V,...,V^A`, the same minor tensored with
`I_(A+1)` proves rank `a(A+1)` and content one.  Combining this with the
already proved operator--Vandermonde rank gives an injective fixed-window
map on the restricted `Theta_a` image.

There are only two such production-cokernel channels.  Their `Q_H` content
grows with `H`; no claim of more than two independent production colours is
being made.

## 4. Why this is not the actual T4 map

The distinction is visible in one equation.  Let `pi_j` extract row
`(q+1,j,0)`.  Then

```text
pi_j (Phi_q tensor id_QH)=0,                              (4.1)
```

whereas the proposed attachment requires

```text
pi_j q_T4(P)=Theta_H(P),                                  (4.2)
```

which is nonzero on the selected Roy family.  Equation (4.2) is compatible
with the boundary only because its target row is free, but it is additional
incidence data.  Neither `Phi_q`, the coefficient-Toeplitz formula, nor the
split four-face differential emits it.

Calling (3.1) a "literal based injection" is therefore correct only as a
map into the newly defined endpoint.  Calling it the actual T4 label map
would silently replace the missing comparison map by an arbitrary choice of
free-cokernel section.

There is a second failure of naturality.  Under the global target-label
inclusion from window `q` to `q+1`, the old top row keeps its label
`(q+1,j,0)`, but the new source now contains columns with `s=q+1`; that row
is active.  Explicitly,

```text
row_(q+1,j,0)(Phi_q)=0,
row_(q+1,j,0)(Phi_(q+1)) != 0.                            (4.3)
```

Thus selecting the moving top zero row does not define a prefix-compatible
family across production windows.  One may fix a single maximal `q_*` and
use its top row, but then a separately typed raw-to-top-row augmentation and
its Spencer/returned-face compatibility must be constructed.

## 5. Earliest missing object

The next theorem is not another rank or Smith assertion.  It must emit a
map

```text
A_(q,H): RawRoy_(q,H) ->
         e_constant tensor e_(q+1,j,0) tensor Q_H          (5.1)
```

such that all of the following hold:

1. `A_(q,H)(P)=iota_j(Theta_H(P))` on the selected raw vectors;
2. it is a chain/augmentation map for the literal production, relation and
   returned-face incidence, rather than an arbitrary section of `H_0`;
3. after fixing one maximal endpoint, all Roy and Hasse prefixes use the
   same target label and commute with the moving translation return;
4. its adjacent-window defect is an emitted boundary with controlled
   integral height;
5. the same coordinates carry the actual weighted T2 exterior form and the
   arithmetic evaluation row.

Condition 1 alone is supplied by (3.1).  Condition 2 is the earliest open
type obligation.  Until it is proved, the construction is a new
depth-growing coefficient endpoint with an external augmentation, not
`TotalizedMonicMovingRoyFlag` and not the actual `q_T4`.

## 6. Reproduction

Run

```powershell
python computations/check_t4_depth_growing_hasse_qt4_finite_model.py
```

The checker reconstructs the actual `Phi_q` matrices, verifies their Smith
forms and top zero rows, checks the monic prefix minors, builds small literal
split-four-face total boundaries, verifies all displayed free coordinate
rows, and proves directly that the old top row becomes active in the next
window.  The general formulas follow from the displayed integral Smith and
contraction arguments; no large matrix is formed.
