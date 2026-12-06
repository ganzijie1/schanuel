import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

section ReciprocalFerrersLambda5Prefix19

variable {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]

theorem reciprocalPrefix19_positive
    {x y p19 : K} (hx : 0 < x) (hy : 0 < y) (hp19 : p19 < 0) :
    0 < (-649250621085450240) * x ^ 31 * y ^ 29 * p19 := by
  have hcoefficient : (-649250621085450240 : K) < 0 := by norm_num
  have hnegative : 0 < (-649250621085450240 : K) * p19 :=
    mul_pos_of_neg_of_neg hcoefficient hp19
  have hpowers : 0 < x ^ 31 * y ^ 29 := by positivity
  convert mul_pos hnegative hpowers using 1 <;> ring

end ReciprocalFerrersLambda5Prefix19
