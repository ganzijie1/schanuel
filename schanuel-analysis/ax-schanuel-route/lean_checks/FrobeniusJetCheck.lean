import Mathlib.FieldTheory.Finite.Basic
import Mathlib.Algebra.Polynomial.Div
import Mathlib.Tactic.Ring

open Polynomial

/-!
The local characteristic-p identity used in Note 1553.

After translating a node `k : ZMod p` to the local coordinate `X`, the
Fermat polynomial becomes exactly `X^p-X`.  If the Hermite multiplicity is
at most `p`, its `X^p` term vanishes in the truncated local ring, leaving
the linear parameter `-X`.
-/

theorem fermatPolynomial_translate
    (p : ℕ) [Fact p.Prime] (k : ZMod p) :
    ((X + C k) ^ p - (X + C k) : (ZMod p)[X]) = X ^ p - X := by
  have hk : (C k : (ZMod p)[X]) ^ p = C k := by
    rw [← map_pow, ZMod.pow_card]
  rw [add_pow_char, hk]
  ring

theorem fermatPolynomial_linear_mod
    (p m : ℕ) (hmp : m ≤ p) :
    (X ^ m : (ZMod p)[X]) ∣ (X ^ p - X) - (-X) := by
  simpa only [sub_neg_eq_add, sub_add_cancel] using
    (pow_dvd_pow (X : (ZMod p)[X]) hmp)

theorem fermatJetPower_linear_mod
    (p m r : ℕ) (hmp : m ≤ p) :
    (X ^ m : (ZMod p)[X]) ∣
      ((X ^ p - X) ^ r - (-X) ^ r) := by
  have hbase : (X ^ m : (ZMod p)[X]) ∣ (X ^ p - X) - (-X) :=
    fermatPolynomial_linear_mod p m hmp
  exact hbase.trans (sub_dvd_pow_sub_pow (X ^ p - X) (-X) r)
