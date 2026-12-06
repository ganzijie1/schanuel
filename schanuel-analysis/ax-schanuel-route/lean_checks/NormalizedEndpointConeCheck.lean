import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.LinearAlgebra.Dimension.RankNullity
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-!
Lean certificate for the normalized endpoint cone of Note 1126.

For an arbitrary finite incoming set and a chosen base channel `b`, `dOne`
is weighted augmentation.  The map `dTwo` is the base-channel weighted
star/Koszul contraction

  z |-> z - (dOne z / w_b) e_b.

On a non-base coordinate vector this is, up to multiplication by the unit
`w_b`, the relation `w_b e_i - w_i e_b`.  Thus its range is exactly the
span of the base-channel degree-two relations.

The final section certifies the pure-`a` shift: it is injective, its range
is the coordinate-zero hyperplane, and its cokernel has finrank one.
-/

namespace NormalizedEndpointConeCheck

section WeightedSimplex

variable {K ι : Type*} [Field K] [Fintype ι] [DecidableEq ι]

def dOne (w : ι → K) : (ι → K) →ₗ[K] K where
  toFun x := ∑ i, w i * x i
  map_add' x y := by simp only [Pi.add_apply, mul_add, Finset.sum_add_distrib]
  map_smul' c x := by
    simp only [Pi.smul_apply, smul_eq_mul, RingHom.id_apply]
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i hi
    ring

def baseEmbed (b : ι) : K →ₗ[K] (ι → K) :=
  LinearMap.single K (fun _ : ι => K) b

theorem dOne_baseEmbed (b : ι) (w : ι → K) (z : K) :
    dOne w (baseEmbed b z) = w b * z := by
  classical
  simp only [dOne, baseEmbed, LinearMap.coe_mk, AddHom.coe_mk]
  rw [Finset.sum_eq_single b]
  · simp
  · intro i hi hib
    simp [Pi.single_eq_of_ne hib]
  · simp

/-- Projection onto the weighted augmentation kernel along the base
coordinate.  Its non-base columns are the normalized base-channel Koszul
relations. -/
def dTwo (b : ι) (w : ι → K) : (ι → K) →ₗ[K] (ι → K) :=
  LinearMap.id - (baseEmbed b).comp (((w b)⁻¹) • dOne w)

theorem dTwo_apply (b : ι) (w : ι → K) (z : ι → K) :
    dTwo b w z = z - baseEmbed b ((w b)⁻¹ * dOne w z) := by
  rfl

theorem dOne_dTwo (b : ι) (w : ι → K) (hw : w b ≠ 0) :
    (dOne w).comp (dTwo b w) = 0 := by
  apply LinearMap.ext
  intro z
  simp only [LinearMap.comp_apply, dTwo_apply, map_sub, dOne_baseEmbed,
    LinearMap.zero_apply]
  field_simp
  ring

theorem dOne_surjective (b : ι) (w : ι → K) (hw : w b ≠ 0) :
    Function.Surjective (dOne w) := by
  intro z
  refine ⟨baseEmbed b (z / w b), ?_⟩
  rw [dOne_baseEmbed]
  field_simp

theorem ker_dOne_eq_range_dTwo (b : ι) (w : ι → K) (hw : w b ≠ 0) :
    LinearMap.ker (dOne w) = LinearMap.range (dTwo b w) := by
  apply le_antisymm
  · intro z hz
    refine ⟨z, ?_⟩
    rw [LinearMap.mem_ker] at hz
    simp [dTwo_apply, hz]
  · intro z hz
    rcases hz with ⟨y, rfl⟩
    rw [LinearMap.mem_ker]
    have h := LinearMap.congr_fun (dOne_dTwo b w hw) y
    simpa using h

end WeightedSimplex

section PureAPath

variable {K : Type*} [Field K]

def pureAShift (D : ℕ) : (Fin D → K) →ₗ[K] (Fin (D + 1) → K) where
  toFun x j := Fin.cases 0 x j
  map_add' x y := by ext j; cases j using Fin.cases <;> simp
  map_smul' c x := by ext j; cases j using Fin.cases <;> simp

theorem pureAShift_injective (D : ℕ) :
    Function.Injective (pureAShift (K := K) D) := by
  intro x y h
  funext i
  have hi := congrFun h i.succ
  simpa [pureAShift] using hi

theorem mem_range_pureAShift_iff (D : ℕ) (y : Fin (D + 1) → K) :
    y ∈ LinearMap.range (pureAShift (K := K) D) ↔ y 0 = 0 := by
  constructor
  · rintro ⟨x, rfl⟩
    rfl
  · intro h
    let x : Fin D → K := fun i => y i.succ
    refine ⟨x, ?_⟩
    funext j
    refine Fin.cases ?_ (fun i => ?_) j
    · simpa [pureAShift] using h.symm
    · rfl

theorem finrank_coker_pureAShift (D : ℕ) :
    Module.finrank K ((Fin (D + 1) → K) ⧸
      LinearMap.range (pureAShift (K := K) D)) = 1 := by
  let f := pureAShift (K := K) D
  have hf : Function.Injective f := pureAShift_injective D
  have hker : LinearMap.ker f = ⊥ := LinearMap.ker_eq_bot.mpr hf
  have hrange := LinearMap.finrank_range_add_finrank_ker f
  rw [hker, Module.finrank_fin_fun] at hrange
  simp at hrange
  have hquot := (LinearMap.range f).finrank_quotient_add_finrank
  rw [hrange, Module.finrank_fin_fun] at hquot
  have h : Module.finrank K ((Fin (D + 1) → K) ⧸ LinearMap.range f) + D =
      1 + D := hquot.trans (Nat.add_comm D 1)
  simpa [f] using Nat.add_right_cancel h

end PureAPath

end NormalizedEndpointConeCheck
