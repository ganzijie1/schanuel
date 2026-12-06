import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Ring
import Lean.Elab.Tactic.Omega

/-!
Coefficient form of the two-channel Pascal transfer used for adjacent
amplitude faces.  `evenCoeff m h` and `oddCoeff m h` are the coefficients
of `Z⁻ʰ` in the two Laurent--Pascal symbols.
-/

def evenCoeff (m h : ℕ) : ℕ := Nat.choose m (2 * h)
def oddCoeff (m h : ℕ) : ℕ := Nat.choose m (2 * h + 1)

theorem oddCoeff_succ (m h : ℕ) :
    oddCoeff (m + 1) h = evenCoeff m h + oddCoeff m h := by
  unfold oddCoeff evenCoeff
  convert Nat.choose_succ_succ m (2 * h) using 1

theorem evenCoeff_succ_zero (m : ℕ) : evenCoeff (m + 1) 0 = 1 := by
  simp [evenCoeff]

theorem evenCoeff_succ_next (m h : ℕ) :
    evenCoeff (m + 1) (h + 1) =
      evenCoeff m (h + 1) + oddCoeff m h := by
  unfold evenCoeff oddCoeff
  rw [Nat.add_comm (Nat.choose m (2 * (h + 1)))]
  convert Nat.choose_succ_succ m (2 * h + 1) using 1

theorem transfer_second_channel_is_difference
    {R : Type*} [CommRing R] (w a b : R) :
    (a + b) - (a + w * b) = (1 - w) * b := by
  ring

theorem transfer_input_shear_is_unimodular
    {R : Type*} [CommRing R] (w a b : R) :
    (a - w * b) + w * b = a := by
  ring

theorem transfer_norm_step
    {R : Type*} [CommRing R] (w e o : R) :
    (e + w * o) ^ 2 - w * (o + e) ^ 2 =
      (1 - w) * (e ^ 2 - w * o ^ 2) := by
  ring

theorem adjacent_channel_casoratian
    {R : Type*} [CommRing R] (w e o : R) :
    e * (o + e) - o * (e + w * o) = e ^ 2 - w * o ^ 2 := by
  ring
