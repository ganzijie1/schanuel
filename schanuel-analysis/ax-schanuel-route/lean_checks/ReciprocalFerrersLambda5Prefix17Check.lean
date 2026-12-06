import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

section ReciprocalFerrersLambda5Prefix17

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

theorem reciprocalPrefix17_positive
    {x y p17 : K} (hx : 0 < x) (hy : 0 < y) (hxy : x < y)
    (hp17 : 0 < p17) :
    0 < (-14089640214528) * x ^ 25 * y ^ 25 * (x - y) ^ 3 * p17 := by
  have hdiag : x - y < 0 := sub_neg.mpr hxy
  have hsquare : 0 < (x - y) ^ 2 := sq_pos_of_neg hdiag
  have hcube : (x - y) ^ 3 < 0 := by
    rw [show (x - y) ^ 3 = (x - y) * (x - y) ^ 2 by ring]
    exact mul_neg_of_neg_of_pos hdiag hsquare
  have hcoefficient : (-14089640214528 : K) < 0 := by norm_num
  have hnegative :
      0 < (-14089640214528 : K) * ((x - y) ^ 3) :=
    mul_pos_of_neg_of_neg hcoefficient hcube
  have hpowers : 0 < x ^ 25 * y ^ 25 := by positivity
  convert mul_pos (mul_pos hnegative hpowers) hp17 using 1 <;> ring

end ReciprocalFerrersLambda5Prefix17
