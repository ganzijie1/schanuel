import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.Field.Basic

/-!
Lean audit for the two elementary algebra/index steps used in Notes
1309--1310.  Orthogonal-polynomial existence and Christoffel--Darboux
positivity remain mathematical inputs; the cancellation and clean-prefix
bounds below are checked without those analytic assumptions.
-/

namespace Face2ChristoffelCheck

theorem even_wronskian_cancellation
    {R : Type*} [CommRing R]
    (a0 bm wab wbc beta c0 : R)
    (hc0 : c0 = -beta * a0)
    (hwbc : wbc = bm^2 + beta * wab) :
    a0 * wbc + c0 * wab = a0 * bm^2 := by
  rw [hc0, hwbc]
  ring

theorem odd_endpoint_strict_sign
    {R : Type*} [Field R] [LinearOrder R] [IsStrictOrderedRing R]
    (a b w : R) (ha : a < 0) (hb : 0 < b) (hw : 0 < w) :
    a * b - w < 0 := by
  have hab : a * b < 0 := mul_neg_of_neg_of_pos ha hb
  linarith

theorem first_two_ferrers_rows_are_a_unit_shear
    {R : Type*} [CommRing R]
    (f1 p0 p1 r0 r1 : R)
    (hr0 : r0 = p0) (hr1 : r1 = p1 + f1 * p0) :
    p0 = r0 /\ p1 = r1 - f1 * r0 := by
  constructor
  · symm
    exact hr0
  · rw [hr0]
    rw [hr1]
    ring

theorem folded_first_two_tail_rows
    {R : Type*} [CommRing R]
    (epsilon f1 p0 p1 tail2 tail3 : R)
    (h0 : p0 = -epsilon * tail2)
    (h1 : p1 + f1 * p0 = -epsilon * tail3) :
    p0 = -epsilon * tail2 /\
      p1 = -epsilon * tail3 - f1 * p0 := by
  constructor
  · exact h0
  · calc
      p1 = (p1 + f1 * p0) - f1 * p0 := by ring
      _ = -epsilon * tail3 - f1 * p0 := by rw [h1]


/- For L=2h, the maximal clean prefix has excess at most h-2 after
   the first row of length 2h+1. -/
theorem even_clean_prefix_excess
    (h s r : Int) (hs : s <= 4 * h - 2)
    (hr : r + (2 * h + 1) = s - h + 1) :
    r <= h - 2 := by
  linarith

/- For L=2h+1, the maximal clean prefix has excess at most h-1 after
   the first row of length 2h+2. -/
theorem odd_clean_prefix_excess
    (h s r : Int) (hs : s <= 4 * h)
    (hr : r + (2 * h + 2) = s - h + 1) :
    r <= h - 1 := by
  linarith

theorem square_root_radial_dilation
    {R : Type*} [CommRing R]
    (beta s w : R) :
    (beta * s) * w = s * (beta * w) := by
  ring

theorem pointed_two_node_determinant
    {R : Type*} [CommRing R]
    (beta : R) :
    (1 : R) * 0 - 1 * beta = -beta := by
  ring

theorem rational_anchor_nodes_separate :
    (-1 / 2 : Rat) - (-2 / 3 : Rat) = 1 / 6 := by
  norm_num

end Face2ChristoffelCheck
