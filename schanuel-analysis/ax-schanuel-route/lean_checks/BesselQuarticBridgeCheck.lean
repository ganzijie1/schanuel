import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Basic.Real.Basic

/-!
Algebraic audits for Notes 1983 and 1984.

This file does not formalize Bessel functions, the hypergeometric ODE, or
the Cauchy--Binet/Gessel theorem.  It checks the two exact polynomial exits
used after those analytic identities have been established:

* the Toeplitz and Euler--Hankel quartic square certificates agree after
  `x = t^2` and the monomial normalization;
* the polynomial controlling the ODE negative direction is positive after
  the shift `N = j + 1`.
-/

theorem note1984_quarticCertificates_agree
    (t A D x : ℝ) (hx : t ^ 2 = x) :
    x ^ 4 * (4 * (t * (A ^ 2 + D ^ 2) - A * D) ^ 2 + D ^ 4) =
      x ^ 2 *
        (4 * x * (x * A ^ 2 + A * (-t * D) + (-t * D) ^ 2) ^ 2 +
          (-t * D) ^ 4) := by
  subst x
  ring

def note1983P (N : ℝ) : ℝ :=
  305695862784 * N ^ 6 - 121091281536 * N ^ 5 +
    3702529664 * N ^ 4 - 78004444 * N ^ 3 +
    1298340 * N ^ 2 - 9923 * N + 4

theorem note1983_shiftedPolynomial (j : ℝ) :
    note1983P (j + 1) =
      305695862784 * j ^ 6 + 1713083895168 * j ^ 5 +
      3983684063744 * j ^ 4 + 4917736554532 * j ^ 3 +
      3396507589392 * j ^ 2 + 1243297461105 * j +
      188230394889 := by
  unfold note1983P
  ring

theorem note1983_polynomial_positive_after_shift
    (j : ℝ) (hj : 0 ≤ j) : 0 < note1983P (j + 1) := by
  rw [note1983_shiftedPolynomial]
  positivity
