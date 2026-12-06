import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

section ReciprocalFerrersLambda5Prefix20

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

theorem reciprocalPrefix20_positive
    {x y p20 : K} (hx : 0 < x) (hy : 0 < y) (hxy : x < y)
    (hp20 : 0 < p20) :
    0 < (-62328059624203223040) * x ^ 35 * y ^ 30 * (x - y) * p20 := by
  have hdiag : x - y < 0 := sub_neg.mpr hxy
  have hcoefficient : (-62328059624203223040 : K) < 0 := by norm_num
  have hnegative :
      0 < (-62328059624203223040 : K) * (x - y) :=
    mul_pos_of_neg_of_neg hcoefficient hdiag
  have hpowers : 0 < x ^ 35 * y ^ 30 := by positivity
  convert mul_pos (mul_pos hnegative hpowers) hp20 using 1 <;> ring

end ReciprocalFerrersLambda5Prefix20
