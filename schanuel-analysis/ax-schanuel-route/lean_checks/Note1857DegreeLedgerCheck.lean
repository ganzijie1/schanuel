import Lean.Elab.Tactic.Omega
import Mathlib.Data.Nat.Basic

/-!
Arithmetic degree ledger for Note 1857.

This file deliberately does **not** formalize normalization of an algebraic
curve, extension of a rational self-map to the smooth projective model, or
multiplicativity of degrees of maps of projective curves.  Those geometric
statements enter below only through explicit numerical hypotheses.

What is checked here is the exact arithmetic exit used after those inputs:

* a positive coordinate degree satisfying `degX * degPhi = degX` forces
  `degPhi = 1`;
* once `degPhi = 1`, the zero-divisor ledger
  `degPhi * degY = r * degY`, with `r >= 2`, forces `degY = 0`.
-/

/-- If a nonconstant coordinate has the same degree before and after
composition, while composition multiplies degrees, the self-map has degree
one.  The hypotheses are the numerical shadows of
`deg (X o phi) = deg X * deg phi` and `X o phi = r X`. -/
theorem note1857_selfMapDegree_eq_one
    (degX degPhi : Nat)
    (hX : 0 < degX)
    (hDegree : degX * degPhi = degX) :
    degPhi = 1 := by
  apply Nat.eq_of_mul_eq_mul_left hX
  simpa using hDegree

/-- The divisor-degree part of the invariant-curve argument.  After the
self-map degree has become one, `Y o phi = Y^r` compares the same zero-divisor
degree with `r` times itself.  For `r >= 2` this degree must vanish. -/
theorem note1857_zeroDivisorDegree_eq_zero
    (r degPhi degY : Nat)
    (hr : 2 <= r)
    (hPhi : degPhi = 1)
    (hDegree : degPhi * degY = r * degY) :
    degY = 0 := by
  subst degPhi
  simp only [Nat.one_mul] at hDegree
  by_contra hY
  have hYpos : 0 < degY := Nat.pos_of_ne_zero hY
  have hrOne : r = 1 := by
    apply Nat.eq_of_mul_eq_mul_right hYpos
    simpa using hDegree.symm
  omega

/-- The two numerical ledgers composed exactly as in Note 1857. -/
theorem note1857_degreeLedger
    (r degX degPhi degY : Nat)
    (hr : 2 <= r)
    (hX : 0 < degX)
    (hXDegree : degX * degPhi = degX)
    (hYDegree : degPhi * degY = r * degY) :
    degPhi = 1 /\ degY = 0 := by
  have hPhi := note1857_selfMapDegree_eq_one degX degPhi hX hXDegree
  exact ⟨hPhi,
    note1857_zeroDivisorDegree_eq_zero r degPhi degY hr hPhi hYDegree⟩
