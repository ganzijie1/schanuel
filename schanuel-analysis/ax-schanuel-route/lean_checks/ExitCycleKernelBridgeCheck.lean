import Mathlib.LinearAlgebra.Dimension.Finite

/-!
The formal linear-algebra core of the exit-cycle bridge.

If `A I + E = 0`, every `E`-cycle maps under `I` to `ker A`.  The quotient
by cycles also killed by `I` is therefore the correct injective exit object.
Surjectivity onto `ker A` is exactly the remaining lifting condition; it is
not a consequence of the complex identity alone.
-/

namespace SchanuelRoute

variable {K C1 C0 R : Type*}
variable [Field K]
variable [AddCommGroup C1] [Module K C1]
variable [AddCommGroup C0] [Module K C0]
variable [AddCommGroup R] [Module K R]

theorem exitCycle_maps_to_actualKernel
    (A : C0 →ₗ[K] R) (I : C1 →ₗ[K] C0) (E : C1 →ₗ[K] R)
    (hcomplex : ∀ c, A (I c) + E c = 0)
    {c : C1} (hc : c ∈ LinearMap.ker E) :
    I c ∈ LinearMap.ker A := by
  rw [LinearMap.mem_ker] at hc ⊢
  have h := hcomplex c
  rw [hc, add_zero] at h
  exact h

def exitCycleMap
    (A : C0 →ₗ[K] R) (I : C1 →ₗ[K] C0) (E : C1 →ₗ[K] R)
    (hcomplex : ∀ c, A (I c) + E c = 0) :
    LinearMap.ker E →ₗ[K] LinearMap.ker A where
  toFun c := ⟨I c.1, exitCycle_maps_to_actualKernel A I E hcomplex c.2⟩
  map_add' x y := by ext; simp
  map_smul' a x := by ext; simp

theorem exitCycleMap_eq_zero_iff
    (A : C0 →ₗ[K] R) (I : C1 →ₗ[K] C0) (E : C1 →ₗ[K] R)
    (hcomplex : ∀ c, A (I c) + E c = 0)
    (c : LinearMap.ker E) :
    exitCycleMap A I E hcomplex c = 0 ↔ I c.1 = 0 := by
  constructor
  · intro h
    exact congrArg Subtype.val h
  · intro h
    apply Subtype.ext
    exact h

theorem exitCycleMap_surjective_iff_lifting
    (A : C0 →ₗ[K] R) (I : C1 →ₗ[K] C0) (E : C1 →ₗ[K] R)
    (hcomplex : ∀ c, A (I c) + E c = 0) :
    Function.Surjective (exitCycleMap A I E hcomplex) ↔
      ∀ x : C0, x ∈ LinearMap.ker A →
        ∃ c : C1, c ∈ LinearMap.ker E ∧ I c = x := by
  constructor
  · intro hsurj x hx
    obtain ⟨c, hc⟩ := hsurj ⟨x, hx⟩
    refine ⟨c.1, c.2, ?_⟩
    exact congrArg Subtype.val hc
  · intro hlift x
    obtain ⟨c, hcE, hcI⟩ := hlift x.1 x.2
    refine ⟨⟨c, hcE⟩, ?_⟩
    apply Subtype.ext
    exact hcI

end SchanuelRoute
