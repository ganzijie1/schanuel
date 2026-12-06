# The `4s-2` cross-depth obstruction shell

Status: finite exact audit over `F_1000003`, for `s=1,2,3,4`.  The audit
identifies the correct raw block and proves seed annihilation on these four
finite pages.  It does **not** yet prove an all-`s` Laurent normal form.  In
particular, the attempted saturated-chart Toeplitz coordinates become
inconsistent at `s=3`; that failed coordinate choice is recorded rather than
silently promoted to a theorem.

## 1. Intrinsic definition

Let `L_s` be the full lower-boundary matrix, `E_s` the current-depth matrix,
and

\[
 U_s=\ker L_s.
\]

The left cokernel of the restricted map `E_s|U_s` is canonically represented
by

\[
 \mathcal O_s=\operatorname{row}(E_s)\cap
                 \operatorname{row}(L_s).                 \tag{1}
\]

Indeed, a coefficient row `lambda` is in the left kernel of `E_s|U_s` iff
`lambda E_s` vanishes on `ker L_s`, equivalently iff
`lambda E_s` belongs to `row(L_s)`.  Thus

\[
 \dim \mathcal O_s
 =\operatorname{rank}E_s-\operatorname{rank}(E_s|U_s).
                                                               \tag{2}
\]

The exact modular ledger gives

| `s` | `rank L_s` | `rank E_s` | `rank(E_s|U_s)` | `dim O_s` |
|---:|---:|---:|---:|---:|
| 1 | 24 | 14 | 12 | 2 |
| 2 | 78 | 92 | 86 | 6 |
| 3 | 176 | 306 | 296 | 10 |
| 4 | 330 | 754 | 740 | 14 |

Hence the observed law is

\[
 \boxed{\dim\mathcal O_s=4s-2}.                            \tag{3}
\]

This is the intrinsic statement.  It is independent of a saturated chart or
of how a basis for the intersection is chosen.

## 2. Which `v` block sees the shell?

Project common source rows in (1) to each honest Taylor/Laurent `v` block.
The ranks are

| `s` | ranks at `v=0,1,...,s` |
|---:|:---|
| 1 | `2, 1` |
| 2 | `6, 4, 2` |
| 3 | `10, 7, 5, 3` |
| 4 | `14, 11, 8, 6, 4` |

Consequently:

1. projection to `v=0` is injective on `O_s` on all four pages;
2. projection to `v=1` is not injective, already for `s=1`;
3. therefore the proposed identification with the single canonical
   `v=1/q=s-1` block is false in its literal form;
4. the viable formulation is a codimension-four subspace inside the
   `4s+2` dimensional canonical `v=0` Laurent block.

The same calculation resolved by source shift begins

| `s` | `v=0` ranks by source shift |
|---:|:---|
| 1 | `2,1,0,...` |
| 2 | `6,4,2,1,0,...` |
| 3 | `10,7,5,3,2,1,0,...` |
| 4 | `14,11,8,6,4,3,2,1,0,...` |

Thus the obstruction is anchored at the first `v=0` block and has a
triangular tail across positive source shifts.  It is not supported only at
one Taylor coefficient.

## 3. Why the naive four-missing-directions calculation is incomplete

For fixed `v=0`, write the saturated Laurent columns as

\[
 F_{a,r}(p)=p^{2s+1-a}(p-1)^{a+r}(p+1)^r,          \tag{4}
\]

in the `4s+2` dimensional consecutive-monomial ambient space.  At `s=1`,
the first-shift shell has rank two and its annihilator is exactly the four
top displayed coordinate directions.  At `s=2`, retaining the full
Toeplitz correction again gives rank six and annihilator dimension four,
but two annihilators are nontrivial combinations rather than coordinate
axes.

For `s=3,4`, the attempted decreasing-`a` chart produces right-hand-side
pivots in the augmented Toeplitz system.  This means that the proposed
chart relations, with the chosen shift convention and truncation, do not
represent the computed honest common rows.  It does **not** mean that (3)
fails: the raw `v=0` projection remains full rank `4s-2`.  It means only
that the current coordinate resolution is invalid at those orders.

There are two operations here:

\[
 \text{truncate honest source shifts},\qquad
 \text{replace honest types by a saturated chart}.          \tag{5}
\]

They do not commute.  Rejected honest types can overflow into later shifts.
The `s=3` inconsistency is therefore a useful guardrail: one may conjecture
a codimension-four Laurent shell, but may not yet name its four missing
directions from the invalid chart.

## 4. The shell already comes from old lower layers

Let `L_s^old` denote `L_s` with the current `q=J` lower rows removed.  The
ledger gives

| `s` | `rank L_s^old` | `dim(row(E_s) intersect row(L_s^old))` | growth after current rows |
|---:|---:|---:|---:|
| 1 | 22 | 2 | 0 |
| 2 | 74 | 6 | 0 |
| 3 | 170 | 10 | 0 |
| 4 | 322 | 14 | 0 |

Thus, on every tested page,

\[
 \operatorname{row}(E_s)\cap\operatorname{row}(L_s)
 =\operatorname{row}(E_s)\cap\operatorname{row}(L_s^{old}). \tag{6}
\]

This is stronger than merely counting the cokernel: none of the `4s-2`
obstructions is created by the current lower layer.  Deterministic relation
bases likewise have empty support on the current-low labels.

## 5. Consequence for the Padé seeds

Let `S_s` be any seed matrix satisfying the old equations

\[
 L_s^{old}S_s=0.                                      \tag{7}
\]

Take an obstruction coefficient `lambda`.  By (6) there is a row `mu` with

\[
 \lambda E_s=\mu L_s^{old}.                           \tag{8}
\]

Multiplying by `S_s` gives

\[
 \boxed{\lambda E_sS_s=\mu L_s^{old}S_s=0}.           \tag{9}
\]

Therefore all genuine left-cokernel functionals annihilate the Padé seeds
on the four audited pages.  This is the precise finite-page meaning of
"the `4s-2` shell does not obstruct the seed lift."  No special-function
identity beyond the already verified old Padé equations is needed once
(6) is known.

## 6. The all-`s` target

The clean theorem still needed is:

> For every `s>=1`, the intersection `O_s` has dimension `4s-2`, its
> projection to the honest `v=0` block is injective, and
> `O_s` is contained in `row(L_s^old)`.

The third clause immediately yields (9).  A canonical Laurent description
would strengthen the theorem by identifying the four-dimensional quotient

\[
 \mathcal V_{s,v=0}/\pi_{v=0}(\mathcal O_s),           \tag{10}
\]

but it is not logically required for seed annihilation.  The shortest next
proof task is consequently to construct an all-`s` elimination of the
intersection into old rows.  Only after that elimination respects the full
honest-to-saturated Toeplitz overflow should one identify the four quotient
directions.

## 7. Reproduction

Run

```text
python tools/check-cross-depth-lift-ledger.py --supports 1 2 3 4
```

The checker reports the intrinsic ranks, raw `v`-block projection ranks,
source-shift ranks, old-layer intersection dimensions, and the explicit
coordinate-resolution failure at `s=3,4`.  All arithmetic in this note is
over `F_1000003`; an all-`s` characteristic-zero proof remains open.
