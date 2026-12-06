import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

section ReciprocalFerrersLambda5Prefix21

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

theorem reciprocalPrefix21_positive
    {x y p21 : K} (hx : 0 < x) (hy : 0 < y) (hxy : x < y)
    (hp21 : 0 < p21) :
    0 < (-29917468619617547059200) * x ^ 35 * y ^ 35 *
        (x - y) ^ 3 * p21 := by
  have hdiag : x - y < 0 := sub_neg.mpr hxy
  have hsquare : 0 < (x - y) ^ 2 := sq_pos_of_neg hdiag
  have hcube : (x - y) ^ 3 < 0 := by
    rw [show (x - y) ^ 3 = (x - y) * (x - y) ^ 2 by ring]
    exact mul_neg_of_neg_of_pos hdiag hsquare
  have hcoefficient : (-29917468619617547059200 : K) < 0 := by norm_num
  have hnegative :
      0 < (-29917468619617547059200 : K) * ((x - y) ^ 3) :=
    mul_pos_of_neg_of_neg hcoefficient hcube
  have hpowers : 0 < x ^ 35 * y ^ 35 := by positivity
  convert mul_pos (mul_pos hnegative hpowers) hp21 using 1 <;> ring

end ReciprocalFerrersLambda5Prefix21
