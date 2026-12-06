import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

section ReciprocalFerrersLambda3

theorem reciprocalRectangle_separated : (21 : ℚ) / 25 < 109 / 120 := by
  norm_num

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

theorem reciprocalPrefix7_positive
    {x y p7 : K} (hx : 0 < x) (hy : 0 < y) (hp7 : 0 < p7) :
    0 < 16 * x ^ 5 * y ^ 6 * p7 := by
  positivity

theorem reciprocalPrefix8_positive
    {x y p8 : K} (hx : 0 < x) (hy : 0 < y) (hxy : x < y) (hp8 : 0 < p8) :
    0 < (-32) * x ^ 7 * y ^ 7 * (x - y) * (x + y) * p8 := by
  have hdiff : x - y < 0 := sub_neg.mpr hxy
  have hc : (-32 : K) < 0 := by norm_num
  have hrest : 0 < x ^ 7 * y ^ 7 := by positivity
  have hnegative : (-32 : K) * x ^ 7 * y ^ 7 < 0 := by
    simpa [mul_assoc] using mul_neg_of_neg_of_pos hc hrest
  have hfirst : 0 < (-32 : K) * x ^ 7 * y ^ 7 * (x - y) :=
    mul_pos_of_neg_of_neg hnegative hdiff
  have hsum : 0 < x + y := by positivity
  have hsecond : 0 < (-32 : K) * x ^ 7 * y ^ 7 * (x - y) * (x + y) :=
    mul_pos hfirst hsum
  exact mul_pos hsecond hp8

theorem reciprocalPrefix9_positive
    {x y p9 : K} (hx : 0 < x) (hy : 0 < y) (hp9 : p9 < 0) :
    0 < (-384) * x ^ 10 * y ^ 7 * p9 := by
  have hc : (-384 : K) < 0 := by norm_num
  have hrest : 0 < x ^ 10 * y ^ 7 := by positivity
  have hleft : (-384 : K) * x ^ 10 * y ^ 7 < 0 := by
    simpa [mul_assoc] using mul_neg_of_neg_of_pos hc hrest
  exact mul_pos_of_neg_of_neg hleft hp9

theorem reciprocalPrefix10_negative
    {x y p10 : K} (hx : 0 < x) (hy : 0 < y) (hxy : x < y)
    (hp10 : 0 < p10) :
    4608 * x ^ 10 * y ^ 10 * (x - y) * p10 < 0 := by
  have hdiff : x - y < 0 := sub_neg.mpr hxy
  have hleft : 0 < (4608 : K) * x ^ 10 * y ^ 10 := by positivity
  have hmid : 4608 * x ^ 10 * y ^ 10 * (x - y) < 0 :=
    mul_neg_of_pos_of_neg hleft hdiff
  exact mul_neg_of_neg_of_pos hmid hp10

end ReciprocalFerrersLambda3
