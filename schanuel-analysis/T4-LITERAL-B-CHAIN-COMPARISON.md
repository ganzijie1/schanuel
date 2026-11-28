# Literal B-face to actual chain comparison

Date: 2026-11-26

## Verdict

For the `q=1 -> q=2` B-face packet, all 38 extra literal production labels
and all 8 B-tail target rows admit an explicit, typed, adjacent-window natural
**rational** chain comparison into the current actual role-labelled complex.
No higher resolution degree is needed.  Its source map has denominator 6.

Correction from the combined B/R audit: `6` is the denominator of the
particular free-parameters-zero RREF section constructed here, not the
minimum among all shift-equivariant sections.  The integral local
interpolation table used in `T4-COMBINED-BR-CHAIN-COMPARISON.md` gives a
source map of denominator `3`.  The mod-3 obstruction below remains valid
and still forbids an integral primitive comparison; there is no additional
mod-2 lattice obstruction.

There is, however, no integral comparison that also preserves the primitive
evaluation row.  This is a rank-independent mod-3 obstruction, not a failure
of the selected rational section.  Consequently this result does not close
the post-common-bulk integral incidence gate.

## Rational comparison

Write `Phi_q` for the actual production matrix on the old colour rows.  Let
`J0` include those old rows into the constant four-face coordinate and kill
the B-tail rows (which have colour 2).  Exact elimination gives

```text
Phi_q X_q = J0 d_literal.
```

Every one of the 38 additional literal columns lies in this column space.
The chosen RREF section has denominator 2 and is compatible under the
`q=1 -> q=2` inclusion.  At the evaluated conormal point `(3,9,27)`, the
first role of each actual cell is `3 Phi_q`.  Putting `X_q/3` in that role
and zero in the other roles gives

```text
d_actual J1 = J0 d_literal,
lambda_actual J0 = lambda_literal.
```

Thus `J1` has denominator 6.  At `q=2`, its maximum row and column l1 norms
are respectively `187/2` and `232/3`; after multiplying by 6 they are 561
and 464.  Clearing the denominator also multiplies the evaluation identity
by 6, so it is not an integral primitive comparison.

## Integral obstruction

The raw projection of every actual boundary is divisible by 3.  The conormal
role coefficients are `(3,-9,0,0,-3,9)`, and the four-face extension columns
have zero raw projection.  If integral `J0,J1` satisfied both required
identities, then

```text
lambda_literal d_literal
  = lambda_actual J0 d_literal
  = lambda_actual d_actual J1
  = 0 mod 3.
```

But the literal source label `(0,0,0)` evaluates to 1.  Hence the displayed
row has value `1 mod 3` on that column, a contradiction.  Enlarging only the
higher resolution degrees cannot remove this obstruction; one must change
the degree-zero actual lattice/evaluation object or explicitly pay the
3-isogeny.

## Checker

`computations/t4_literal_b_chain_comparison.py` constructs both finite maps,
checks the chain and evaluation identities, verifies adjacent naturality,
records exact denominators and norms, and checks the mod-3 witness.
