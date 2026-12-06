# The intrinsic Fitting metric does not supply a small global selector

## Status

- **THEOREM:** Notes 848--850 correctly construct the high Fitting ideal,
  its quotient metric, its realization in the three-channel matrix, and a
  nonzero algebraic evaluation packet.
- **BARRIER:** a quotient norm is an adelic metric, not a global algebraic
  generator attaining that norm.  Selecting the high Smith direction can
  cost exactly `T/6` in archimedean height.
- **CORRECTION:** the determinantal-ideal identity of Note 849 does not by
  itself prove its displayed strict product-formula ledger (4.4).  That
  ledger is conditional on a global selector/trivialization of height
  `o(T)`.
- **TARGET:** construct such a selector from additional theta/Hodge geometry
  with a strict saving, or prove a metrized extension theorem which uses the
  primitive boundary class without trivializing the high quotient.

## 1. Ideal equality is weaker than a small generator

Let `M_T` be the Airy companion power.  Notes 848--849 prove

\[
 J_T=I_1(M_T),\qquad D_T=I_2(M_T),\qquad
 Q_T=D_TJ_T^{-1},                                      \tag{1.1}
\]

and the same identities after composition with the split three-channel
input.  At the selected finite place,

\[
 v(J_T)=T/3+O(1),\qquad v(Q_T)=2T/3+O(1).             \tag{1.2}
\]

The determinant/Fitting quotient metric has size

\[
 \|Q_T\|_{\rm fit}=q^{T/2}T^{O(1)}.                   \tag{1.3}
\]

But (1.3) is the norm in a Hermitian quotient line.  It does not assert the
existence of `s_T in Q_T` whose ordinary conjugate absolute values are all
bounded by the right side.  Such an assertion would already contradict the
product formula by (1.2), up to the missing compensating places.

## 2. Where the missing `1/6` is stored

In normalized logarithmic units the high quotient has finite weight `2/3`
and metric weight `1/2`.  Its Hermitian Arakelov degree therefore contains
the difference

\[
 \left(\frac23-\frac12\right)T\log q
 =\frac16T\log q.                                      \tag{2.1}
\]

This is a property of the metrized line, not free product-formula surplus.
To turn a quotient-valued Padé remainder into an ordinary algebraic scalar,
one must choose a rational trivialization of that line.  The height of such
a trivialization is bounded below, in aggregate, by (2.1), unless another
geometric line supplies the opposite degree.

Equivalently, a local Smith basis selects a vector on which the second
elementary divisor is visible.  Its denominators at the finite place and
its conjugate expansion at infinity are constrained by the product formula.
The fixed right inverse of the Padé input matrix preserves the ideals in
(1.1), but it does not select this `T`-dependent Smith vector with bounded
height.

## 3. A diagonal audit

Over a DVR, write a local Smith model

\[
 M_T\sim\operatorname{diag}(\varpi^{a_T},\varpi^{b_T}),
 \qquad a_T\sim T/3,\quad b_T\sim2T/3.                  \tag{3.1}
\]

The high quotient is generated locally by the second basis vector.  A
right-unimodular input `U=[I_2\mid u]` preserves `I_1` and `I_2`, exactly as
in Note 849.  Nevertheless it gives no global control of the change of
basis which produced (3.1).  If that change of basis had height `o(T)` at
all conjugates, the second column would be a global algebraic element with
finite order `2T/3` and archimedean size `T/2+o(T)`, contradicting the
product formula.  The missing height is at least `T/6-O(1)`.

This audit does not invalidate the Airy slope or the Fitting ideal.  It
invalidates only the inference from a quotient norm to a small ordinary
generator.

## 4. Effect on the three-channel construction

The following parts of Notes 848--850 remain unconditional:

1. the intrinsic ideal `Q_T` and its quotient metric;
2. preservation of `I_1` and `I_2` by the three-channel input;
3. the exact Padé cokernel/period identity;
4. algebraic centre avoidance and nonzero evaluation; and
5. the bounds `O_m(L log L)` for every cost not involving a Smith selector.

What remains conditional is the assertion that the *same nonzero algebraic
section* simultaneously realizes valuation `2T/3` and archimedean cost
`T/2+O(L log L)`.  Fitting-ideal membership gives the former only after a
local choice; the quotient metric gives the latter only before a global
trivialization.

## 5. Revised strictness target

A valid repair must provide one of the following.

### A. Strict theta/Hodge selector

Construct an algebraic map from a modular/theta line to the saturated first
return line such that, after all coefficient growth, its comparison cost is

\[
 \left(\frac16-\varepsilon\right)T\log q+o(T)            \tag{5.1}
\]

for some fixed `epsilon>0`.  Then the high quotient leaves the strict
surplus `epsilon T log q`.

### B. Metrized nonsplit extension theorem

Work without choosing a generator of `Q_T`.  Prove an arithmetic slope
inequality for the actual primitive boundary--Airy extension showing that
the Padé-small boundary section maps nontrivially to the high quotient and
that the negative degree of the first return line is cancelled by a
geometric boundary subline of the same extension.  The cancellation must be
proved in the exact category of metrized filtered modules; it cannot be
declared from the unit Yoneda entry alone.

Option B is now the sharper route because Notes 844--849 already place all
objects in one framed matrix.  Its missing assertion is a metrized
strictness theorem, not another ideal or nonvanishing calculation.

