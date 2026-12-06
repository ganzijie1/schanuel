import Mathlib.Data.Nat.Choose.Basic
import Lean.Elab.Tactic.Omega

/-!
The tensor Newton evaluation `choose u a * choose v b` is unit triangular
when both labels and nodes are ordered by the encoded lexicographic index
`u * B + v`.  In particular, labels outside an initial lex prefix vanish
on every node in that prefix.
-/

theorem encoded_lt_gives_lex
    {B u v a b : ℕ}
    (_hv : v < B) (hb : b < B)
    (h : u * B + v < a * B + b) :
    u < a ∨ (u = a ∧ v < b) := by
  by_cases hua : u < a
  · exact Or.inl hua
  have hau : a ≤ u := Nat.le_of_not_gt hua
  by_cases heq : u = a
  · right
    constructor
    · exact heq
    · subst a
      omega
  have hsucc : a + 1 ≤ u := by omega
  have hmul : (a + 1) * B ≤ u * B := Nat.mul_le_mul_right B hsucc
  simp [Nat.add_mul] at hmul
  have hab : a * B + b < a * B + B := by omega
  have hcontra : a * B + b < u * B + v := by omega
  omega

theorem tensor_newton_zero_of_encoded_lt
    {B u v a b : ℕ}
    (hv : v < B) (hb : b < B)
    (h : u * B + v < a * B + b) :
    Nat.choose u a * Nat.choose v b = 0 := by
  rcases encoded_lt_gives_lex hv hb h with hua | ⟨heq, hvb⟩
  · simp [Nat.choose_eq_zero_of_lt hua]
  · subst a
    simp [Nat.choose_eq_zero_of_lt hvb]

theorem tensor_newton_outside_prefix_vanishes
    {B K u v a b : ℕ}
    (hv : v < B) (hb : b < B)
    (hnode : u * B + v < K)
    (hlabel : K ≤ a * B + b) :
    Nat.choose u a * Nat.choose v b = 0 := by
  apply tensor_newton_zero_of_encoded_lt hv hb
  exact lt_of_lt_of_le hnode hlabel

theorem tensor_newton_diagonal (u v : ℕ) :
    Nat.choose u u * Nat.choose v v = 1 := by
  simp

theorem encoded_lex_prefix_is_product_lower
    {B K u v a b : ℕ}
    (hau : a ≤ u) (hbv : b ≤ v)
    (hnode : u * B + v < K) :
    a * B + b < K := by
  have hmul : a * B ≤ u * B := Nat.mul_le_mul_right B hau
  omega
