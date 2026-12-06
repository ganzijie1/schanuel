import Init

/-!
This file checks the natural-number dimension ledger in Note 2268.
The transcendence-degree monotonicity and exponential-algebraic statements
are mathematical inputs, not formalized here.
-/

theorem deletion_trdeg_eq
    (n tFull tDel : Nat)
    (hFull : tFull = Nat.sub n (Nat.succ Nat.zero))
    (hMinimal : Nat.le (Nat.sub n (Nat.succ Nat.zero)) tDel)
    (hMonotone : Nat.le tDel tFull) :
    tDel = Nat.sub n (Nat.succ Nat.zero) := by
  apply Nat.le_antisymm
  · calc
      tDel ≤ tFull := hMonotone
      _ = n - 1 := hFull
  · exact hMinimal

theorem relative_trdeg_increment_zero
    (n tFull tDel : Nat)
    (hFull : tFull = Nat.sub n (Nat.succ Nat.zero))
    (hMinimal : Nat.le (Nat.sub n (Nat.succ Nat.zero)) tDel)
    (hMonotone : Nat.le tDel tFull) :
    Nat.sub tFull tDel = Nat.zero := by
  have hEq : tDel = Nat.sub n (Nat.succ Nat.zero) :=
    deletion_trdeg_eq n tFull tDel hFull hMinimal hMonotone
  rw [hFull, hEq]
  exact Nat.sub_self (Nat.sub n (Nat.succ Nat.zero))
