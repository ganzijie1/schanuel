import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

section ReciprocalFerrersLambda5Prefix16

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

theorem reciprocalPrefix16_positive
    {x y p16 : K} (hx : 0 < x) (hy : 0 < y) (hxy : x < y)
    (hp16 : p16 < 0) :
    0 < 587068342272 * x ^ 22 * y ^ 23 * (x - y) * p16 := by
  have hdiag : x - y < 0 := sub_neg.mpr hxy
  have hfront : 0 < (587068342272 : K) * x ^ 22 * y ^ 23 := by
    positivity
  have htail : 0 < (x - y) * p16 := mul_pos_of_neg_of_neg hdiag hp16
  convert mul_pos hfront htail using 1 <;> ring

end ReciprocalFerrersLambda5Prefix16
