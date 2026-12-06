import Mathlib.RingTheory.HopkinsLevitzki

/-!
The formally checked local-algebra core of Note 992.

For a commutative Noetherian local ring, Artinianness is equivalent to
nilpotence of the maximal ideal.  Hence nonzero powers in unbounded degree
exclude the isolated Artinian branch.  The analytic identification of the
completed exponential-circuit local ring and the construction of the
Macaulay dual certificates remain external hypotheses.
-/

namespace SchanuelRoute

theorem artinian_local_maximalIdeal_power_vanishes
    (R : Type*) [CommRing R] [IsNoetherianRing R] [IsLocalRing R]
    (hArt : IsArtinianRing R) :
    ∃ N : ℕ, (IsLocalRing.maximalIdeal R) ^ N = ⊥ := by
  have hnil : IsNilpotent (IsLocalRing.maximalIdeal R) :=
    (isArtinianRing_iff_isNilpotent_maximalIdeal R).mp hArt
  simpa only [IsNilpotent, Ideal.zero_eq_bot] using hnil

theorem unbounded_top_symbols_exclude_artinian_branch
    (R : Type*) [CommRing R] [IsNoetherianRing R] [IsLocalRing R]
    (hTop : ∀ N : ℕ, (IsLocalRing.maximalIdeal R) ^ N ≠ ⊥) :
    ¬ IsArtinianRing R := by
  intro hArt
  obtain ⟨N, hN⟩ :=
    artinian_local_maximalIdeal_power_vanishes R hArt
  exact hTop N hN

end SchanuelRoute
