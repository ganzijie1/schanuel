import Mathlib.Data.Int.Basic
import Lean.Elab.Tactic.Omega

/-!
Lean audit for the finite arithmetic core of Note 1116.

The analytic input is isolated as `coefficientZero`: a chart coefficient of
deficit `d` and local `t`-degree `k` is zero when `d < k`.  The theorems below
verify that every path crossing the source window has `k >= B-m`, hence is
zero throughout the low-deficit strip.
-/

theorem chartCoefficientSlope
    (d k a ell : Int) (ha : 0 <= a) (hell : 0 <= ell)
    (hdegree : d = k + a + ell) :
    k <= d := by
  omega

theorem crossingDegreeLowerBound
    (q B c j h m : Int)
    (hcutoff : c = q - B + 1)
    (hleft : j < c)
    (hlevel : h <= m) :
    B - m <= q - j - h := by
  omega

theorem crossingCoefficientVanishes
    {R : Type*} [Zero R]
    (coefficient : Int -> Int -> R)
    (coefficientZero : forall d k, d < k -> coefficient d k = 0)
    (q B c j h m d : Int)
    (hcutoff : c = q - B + 1)
    (hleft : j < c)
    (hlevel : h <= m)
    (hlow : d < B - m) :
    coefficient d (q - j - h) = 0 := by
  apply coefficientZero
  have hk : B - m <= q - j - h :=
    crossingDegreeLowerBound q B c j h m hcutoff hleft hlevel
  omega

theorem commonConsecutiveStrip
    (B m d : Int) (hlow : d < B - (m + 1)) :
    d < B - m /\ d < B - (m + 1) := by
  omega
