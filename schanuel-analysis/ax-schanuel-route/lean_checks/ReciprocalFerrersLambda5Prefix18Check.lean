import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

section ReciprocalFerrersLambda5Prefix18

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

theorem reciprocalPrefix18_positive
    {x y p18 : K} (hx : 0 < x) (hy : 0 < y) (hxy : x < y)
    (hp18 : 0 < p18) :
    0 < (-1352605460594688) * x ^ 26 * y ^ 29 * (x - y) * p18 := by
  have hdiag : x - y < 0 := sub_neg.mpr hxy
  have hcoefficient : (-1352605460594688 : K) < 0 := by norm_num
  have hnegative :
      0 < (-1352605460594688 : K) * (x - y) :=
    mul_pos_of_neg_of_neg hcoefficient hdiag
  have hpowers : 0 < x ^ 26 * y ^ 29 := by positivity
  convert mul_pos (mul_pos hnegative hpowers) hp18 using 1 <;> ring

end ReciprocalFerrersLambda5Prefix18
