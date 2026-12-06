import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

section ReciprocalFerrersLambda4

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

theorem reciprocalPrefix11_positive
    {x y p11 : K} (hx : 0 < x) (hy : 0 < y) (hxy : x < y)
    (hp11 : 0 < p11) :
    0 < (-36864) * x ^ 12 * y ^ 12 * (x - y) ^ 3 * p11 := by
  have hdiff : x - y < 0 := sub_neg.mpr hxy
  have hsq : 0 < (x - y) ^ 2 := sq_pos_of_neg hdiff
  have hcube : (x - y) ^ 3 < 0 := by
    rw [pow_succ]
    exact mul_neg_of_pos_of_neg hsq hdiff
  have hc : (-36864 : K) < 0 := by norm_num
  have hrest : 0 < x ^ 12 * y ^ 12 := by positivity
  have hleft : (-36864 : K) * x ^ 12 * y ^ 12 < 0 := by
    simpa [mul_assoc] using mul_neg_of_neg_of_pos hc hrest
  have hmid : 0 < (-36864 : K) * x ^ 12 * y ^ 12 * (x - y) ^ 3 :=
    mul_pos_of_neg_of_neg hleft hcube
  exact mul_pos hmid hp11

theorem reciprocalPrefix12_positive
    {x y p12 : K} (hx : 0 < x) (hy : 0 < y) (hxy : x < y)
    (hp12 : p12 < 0) :
    0 < 221184 * x ^ 13 * y ^ 15 * (x - y) * p12 := by
  have hdiff : x - y < 0 := sub_neg.mpr hxy
  have hleft : 0 < (221184 : K) * x ^ 13 * y ^ 15 := by positivity
  have hmid : 221184 * x ^ 13 * y ^ 15 * (x - y) < 0 :=
    mul_neg_of_pos_of_neg hleft hdiff
  exact mul_pos_of_neg_of_neg hmid hp12

theorem reciprocalPrefix13_positive
    {x y p13 : K} (hx : 0 < x) (hy : 0 < y) (hp13 : 0 < p13) :
    0 < 21233664 * x ^ 17 * y ^ 15 * p13 := by
  positivity

theorem reciprocalPrefix14_positive
    {x y p14 : K} (hx : 0 < x) (hy : 0 < y) (hxy : x < y)
    (hp14 : p14 < 0) :
    0 < 254803968 * x ^ 20 * y ^ 16 * (x - y) * p14 := by
  have hdiff : x - y < 0 := sub_neg.mpr hxy
  have hleft : 0 < (254803968 : K) * x ^ 20 * y ^ 16 := by positivity
  have hmid : 254803968 * x ^ 20 * y ^ 16 * (x - y) < 0 :=
    mul_neg_of_pos_of_neg hleft hdiff
  exact mul_pos_of_neg_of_neg hmid hp14

theorem reciprocalPrefix15_positive
    {x y p15 : K} (hx : 0 < x) (hy : 0 < y) (hxy : x < y)
    (hp15 : p15 < 0) :
    0 < 24461180928 * x ^ 20 * y ^ 20 * (x - y) ^ 3 * p15 := by
  have hdiff : x - y < 0 := sub_neg.mpr hxy
  have hsq : 0 < (x - y) ^ 2 := sq_pos_of_neg hdiff
  have hcube : (x - y) ^ 3 < 0 := by
    rw [pow_succ]
    exact mul_neg_of_pos_of_neg hsq hdiff
  have hleft : 0 < (24461180928 : K) * x ^ 20 * y ^ 20 := by positivity
  have hmid : 24461180928 * x ^ 20 * y ^ 20 * (x - y) ^ 3 < 0 :=
    mul_neg_of_pos_of_neg hleft hcube
  exact mul_pos_of_neg_of_neg hmid hp15

end ReciprocalFerrersLambda4
