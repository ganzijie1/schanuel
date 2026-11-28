# Raw-to-top-row augmentation and minimal coupling audit

Date: 2026-11-27

## 1. Verdict

The missing raw-to-top-row augmentation has two sharply different answers.

At one fixed maximal production window, the naked product endpoint cannot
carry the actual source Spencer lowering: its relation kernel is not
invariant.  At `q_*=2` the exact obstruction has rank four and Smith type
`(1,2,2,2)`.  Consequently no target operator `T` can solve

```text
T Phi_2=Phi_2 D_S.                                         (1.1)
```

This is the earliest equation-level no-go, before the choice of `Theta_H`.

There is, however, an exact minimal non-product strictification at this
fixed window.  Add five typed target coupling rows and one unit source
collar.  The resulting boundary

```text
B: Z^19 -> Z^21                                           (1.2)
```

is primitive injective, has cokernel exactly `Z^2`, and its two literal zero
rows are still the production rows `(3,0,0)` and `(3,1,0)`.  It admits an
integral left inverse `L`, so

```text
S=diag(D_S,0),       T=B S L                              (1.3)
```

satisfies `TB=BS`.  The left inverse kills the two top rows, hence `T` kills
them.  After tensoring with `Q_H`, the map

```text
A_H(P)=e_(3,j,0) tensor Theta_H(P)                        (1.4)
```

is therefore a strict horizontal chain/augmentation map from the moving
coefficient frame, whose returned operator is zero.

This fixed-window repair does not accumulate across `q`.  When the next
multiplier collar is admitted, two universal integral combinations of its
six columns have boundaries exactly equal to the two old top rows.  Thus
each old free class dies after one filtration step:

```text
OLD_TOP_CLASS_PERSISTENCE_LENGTH: 1.
```

The new strictification is not the actual T4 endpoint.  Its five coupling
rows and unit source collar are newly emitted cells, and its target
connection (1.3) is a corrected non-product connection rather than the
currently declared product/four-face operator.  It is a finite sufficient
model and a lower bound for any actual repair.

```text
PRODUCT_SPENCER_CHAIN_EQUATION: IMPOSSIBLE
Q2_SPENCER_KERNEL_ESCAPE_RANK: 4
Q2_SPENCER_KERNEL_ESCAPE_SMITH: (1,2,2,2)
MINIMAL_PRIMITIVE_TARGET_COUPLING_ROWS: 5
MINIMAL_UNIT_SOURCE_COLLAR_ROWS: 1
FIXED_MAX_Q2_STRICT_COUPLED_CHAIN_MAP: PROVED
FIXED_MAX_Q2_TOP_THETA_AUGMENTATION: PROVED_ON_NEW_ENDPOINT
OLD_TOP_CLASS_PERSISTENCE_LENGTH: 1
CROSS_Q_TOP_CLASS_ACCUMULATION: IMPOSSIBLE
ACTUAL_T4_LABEL_MAP: NOT_CONSTRUCTED
TOTALIZED_MONIC_MOVING_ROY_FLAG: OPEN
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not used, cited, or mined.

## 2. The product Spencer equation fails first

Let

```text
Phi=Phi_2: Z^18 -> Z^16,
K:Z^4 -> Z^18
```

where the columns of `K` are a primitive saturated basis of `ker Phi`.
The source Spencer returned operator is

```text
D_S e_(s,m,k)=-sk e_(s-1,m,k-1).                         (2.1)
```

If a target operator `T` satisfied (1.1), then necessarily

```text
0=T Phi K=Phi D_S K.                                     (2.2)
```

The literal matrices give instead

```text
rank(Phi D_S K)=4,
SNF_nonzero(Phi D_S K)=(1,2,2,2).                        (2.3)
```

Therefore (1.1) is strictly impossible.  Choosing any map into a free top
row does not repair this equation: the production/Spencer complex already
fails to be a chain object before that map is tested.

This is a stronger diagnosis than saying that the top row is arbitrary.  It
identifies the exact returned-face module which a non-product coupling must
absorb.

## 3. Minimal primitive fixed-window coupling

The production matrix has

```text
rank_Z Phi=14,       rank_F2 Phi=13,
ker_Z Phi=Z^4.                                           (3.1)
```

Suppose `a` target rows are adjoined to make the new boundary injective.
Its restriction to `ker Phi` must be injective, so `a>=4`.  If the new
boundary is also primitive, it must have full column rank 18 modulo two.
Since `Phi mod 2` has rank 13, necessarily

```text
a>=18-13=5.                                             (3.2)
```

Thus five is the minimum for a denominator-free strictification.

In the source-label order `(s,m,k)`, the checker emits the following five
rows.  The first four have product `I_4` with the displayed saturated kernel
basis; the fifth raises the mod-two rank from 17 to 18:

```text
C_1=e_8,
C_2=e_11,
C_3=-e_2+e_11,
C_4=e_0+e_2+e_5,
C_5=e_1+e_2+e_3+e_6+e_7+e_12+e_17.                     (3.3)
```

For

```text
G=[Phi;C]:Z^18 -> Z^21                                  (3.4)
```

all eighteen Smith factors are one.  Hence `G` is primitive injective and
`coker G=Z^3`.  To retain exactly the two desired top channels, at least one
additional source cell is necessary by rank.  Add the unit column on the
old target row `(3,1,1)`, namely row 15.  The resulting `B` in (1.2) has

```text
SNF_nonzero(B)=1^19,
coker B=Z[e_(3,0,0)] direct-sum Z[e_(3,1,0)].             (3.5)
```

Deleting precisely rows 12 and 14 gives a `19 x 19` minor of determinant
`-1`.  Its inverse, followed by coordinate projection, is an explicit
integral left inverse `L`.  In particular

```text
LB=I_19,       L e_12=L e_14=0.                           (3.6)
```

Equations (1.3) and (3.6) prove both the strict chain equation and the
horizontality of (1.4).  Tensoring all matrices with `id_QH` preserves every
identity, primitivity, and prefix of the monic `Theta_H` flag.

The construction is minimal among repairs which simultaneously:

1. retain the actual 18 source production cells;
2. make the boundary primitive injective, so every source operator extends
   integrally without a denominator;
3. leave exactly the two top ordinary-order-zero quotient channels.

It is not claimed minimal under arbitrary derived equivalence or after
discarding actual source cells.

## 4. The window-connecting map has persistence length one

Put `s=q+1`.  Restrict the new collar to its six columns

```text
(s,m,k),       m=0,1,  k=0,1,2.                           (4.1)
```

and to the six rows

```text
(s,j,0), (s,j,1), (s+1,j,1),       j=0,1.                (4.2)
```

The universal local matrix, independent of `s`, is

```text
[1 0 0 1 0 0]
[1 1 1 2 2 2]
[0 1 0 0 1 0]
[0 1 2 0 2 4]
[0 0 0 1 0 0]
[0 0 0 2 2 2].                                          (4.3)
```

Although its determinant is `-2`, its first two coordinate vectors have the
integral preimages

```text
x_0=(1,2,-3,0,-2,2)^T,
x_1=(0,-2,3,0,2,-2)^T,                                  (4.4)
```

because

```text
(4.3)[x_0 x_1]=[I_2;0_4].                               (4.5)
```

All other production rows vanish on these local combinations.  Therefore,
inside `Phi_(q+1)`,

```text
Phi_(q+1)x_j=e_(q+1,j,0),       j=0,1.                   (4.6)
```

This is the exact window-filtration connecting calculation.  The two rows
are free in `coker Phi_q`, but their images are zero in
`coker Phi_(q+1)`.  They are bars of persistence length one, not a stable
rank-two bundle.

Consequently one may place all `Theta_H` prefixes in the top rows of one
fixed maximal window.  One may not sum or wedge contributions obtained from
the moving top rows of many different `q`: every earlier contribution is a
boundary in the next window.  The fixed-maximal-window and cross-window
claims are mathematically different.

## 5. What has and has not been constructed

At `q_*=2`, the new coupled endpoint supplies a complete finite answer to the
algebraic version of `MISSING_RAW_TO_TOP_ZERO_ROW_AUGMENTATION`:

```text
one fixed endpoint;
primitive depth-growing top channels after tensoring Q_H;
strict source-Spencer/target-connection chain equation;
zero returned operator on the moving coefficient flag;
integral quotient readout onto the two top channels.
```

But the five rows (3.3), the unit collar, and the target connection `BSL`
do not currently occur among the declared actual relation/four-face labels.
The next actual theorem must realize them, or a chain-equivalent minimal
coupling, as genuine conormal/returned-face cells and prove that its target
connection agrees with the moving `f_t` connection and the weighted T2
consumer.  Merely adjoining this abstract stabilization under a new name
would not prove `TotalizedMonicMovingRoyFlag`.

The all-`q` version also needs a uniform typed construction.  The same rank
count predicts `2q+1` primitive target coupling rows: `ker Phi_q` has rank
`2q`, while `Phi_q mod 2` has rank `4q+5` against `6q+6` source columns.
This count is a necessary lower bound; the present report constructs and
checks the full strictification only at `q=2`.

## 6. Reproduction

Run

```powershell
python computations/check_t4_raw_top_row_augmentation_coupling.py
```

The checker verifies the universal collar identities (4.3)--(4.6) through
eight windows, reconstructs the saturated kernel and rank-four Spencer
escape, proves the mod-two lower bound, checks every Smith factor of the
minimal coupling, constructs the integral left inverse, and verifies
`TB=BS` and `T A_H=0` before tensoring with `Q_H`.
