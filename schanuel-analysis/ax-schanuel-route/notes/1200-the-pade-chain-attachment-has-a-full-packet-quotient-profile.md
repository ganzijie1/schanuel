# The Padé--chain attachment has a full-packet quotient profile

On the base page put `s=q+1`, `D=2s+1`, and perform the invertible column
change from Notes 1197--1199:

* retain every `v=0` column;
* retain the `2s-2` interior `v=1` spine types;
* replace each of the remaining `2s` `v=1` types by its upper or lower
  chain difference with the matching `v=0` arm.

Write `B_s` for the first two groups (the Padé base) and `C_s` for the
translated chain-residual block.

## 1. Rank decomposition

The actual finite matrices through `s=5` satisfy

\[
 \operatorname{rank}B_s=s(6s^2+9s-1),                \tag{1}
\]

\[
 \operatorname{rank}C_s=s(s+1)(2s+1),                \tag{2}
\]

\[
 \dim(\operatorname{im}B_s\cap\operatorname{im}C_s)
 =2s(2s-1).                                           \tag{3}
\]

Therefore

\[
\begin{aligned}
 \operatorname{rank}[B_s\ C_s]
 &=s(6s^2+9s-1)+s(s+1)(2s+1)-2s(2s-1)\\
 &=\boxed{2s(2s+1)^2}.                                \tag{4}
\end{aligned}

This is exactly the two-level rank needed in Note 1196.  Equations
(1)--(4) were checked over `Q` for `s=2,3`; the checks through `s=5` use
good finite characteristics.

## 2. Quotient prefix law

Order the residual columns first by source position `u=0,...,B-1`, with
all `2s` chain types at one `u` kept together.  Let `C_(<=U)` be the prefix
through source position `U`.  The striking stable formula is

\[
\boxed{
 \operatorname{rank}[B_s\ C_{\le U}]-operatorname{rank}B_s
 =\min\{2s(U+1),\ s(2s^2-s+3)\}.}                    \tag{5}

Thus every residual translation packet contributes its full `2s`
directions until one final saturation point (with a half packet when the
right-hand side is not divisible by `2s`).  After saturation, every later
residual column is already in the span of the Padé base and the preceding
chain packets.

The quotient total is

\[
 Q_s=s(2s^2-s+3).                                     \tag{6}

The residual block itself has total rank

\[
 R_s=s(s+1)(2s+1).                                    \tag{7}

Their difference is

\[
 R_s-Q_s=2s(2s-1),                                    \tag{8}

recovering the attachment intersection (3).  It is useful to view (8) as
`2s-1=D-2` complete residual packets in total, although the residual-only
prefix need not lose them as consecutive full packets.  For example, at
`s=3` its final nonzero increments are `...,6,6,4,2`; only the **quotient**
profile (5) has the simple full-packet form.

## 3. Exact theorem now required

The chain cofactor and every fixed source/arm diagonal are already
unimodular by Notes 1198--1199.  Consequently (5) is equivalent to the
following predictable-degree assertion:

> After reducing translated chain columns by the shifted Popov bases of
> the rational `v=0` block and the interior `v=1` spine block, the first
> unsaturated packet has `2s` distinct leading positions (or the declared
> final half packet), and all later packets reduce to zero.

This is a one-dimensional source-prefix statement.  It no longer involves
the original Ferrers page determinant.  The saturation index is explicitly

\[
 \left\lceil{2s^2-s+3\over2}\right\rceil             \tag{9}

source packets, and the only coefficients entering the reduction are the
unit chain cofactors and the pure Padé Popov leading coefficients from
Note 1137.

Proving (5) in characteristic zero gives (1)--(4) once the separate pure
rank formulas are inserted, hence proves the base total-overlap upper bound
of Note 1196.  Together with the terminal packets, this proves base RGL;
the peeling lemma of Note 1195 would then give RGL at every Hermite height.

## 4. Verification

`tools/check-pade-chain-attachment-profile-modp.py` constructs the actual
column transformation and checks (5)--(8).  It intentionally does not
assert a false uniform prefix formula for `C_s` before quotienting by
`B_s`.

