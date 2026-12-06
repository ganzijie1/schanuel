import Lean.Elab.Tactic.Omega

/-!
Lean audit for the arithmetic core of Notes 1021--1022.

This formalizes injectivity and chart separation of the endpoint labels and
the `4,2` boundary-depth count.  It does not formalize the analytic Hermite
identity asserting that the displayed endpoint coefficient is nonzero, nor
the still-open central-minor nonvanishing statement.
-/

def endpointOrder (L q : Nat) (rho : Nat -> Nat) (H : Nat) : Nat :=
  q + (2 * L + 1) * rho H

def lowerAngular (L H R : Nat) : Int :=
  (H : Int) - (L : Int) - (R : Int)

def upperAngular (L H R : Nat) : Int :=
  (L : Int) + (R : Int) - (H : Int)

theorem lower_endpoint_injective
    (L : Nat) (rho : Nat -> Nat)
    (H q H' q' : Nat)
    (hR : endpointOrder L q rho H = endpointOrder L q' rho H')
    (hn : lowerAngular L H (endpointOrder L q rho H) =
          lowerAngular L H' (endpointOrder L q' rho H')) :
    H = H' ∧ q = q' := by
  have hH : H = H' := by
    dsimp [lowerAngular] at hn
    omega
  subst H'
  constructor
  · rfl
  · dsimp [endpointOrder] at hR
    omega

theorem reflected_endpoint_injective
    (L : Nat) (rho : Nat -> Nat)
    (H q H' q' : Nat)
    (hR : endpointOrder L q rho H = endpointOrder L q' rho H')
    (hn : upperAngular L H (endpointOrder L q rho H) =
          upperAngular L H' (endpointOrder L q' rho H')) :
    H = H' ∧ q = q' := by
  have hH : H = H' := by
    dsimp [upperAngular] at hn
    omega
  subst H'
  constructor
  · rfl
  · dsimp [endpointOrder] at hR
    omega

theorem lower_upper_are_separated
    (L H R : Nat) (hactive : H < L + R) :
    lowerAngular L H R < 0 ∧ 0 < upperAngular L H R := by
  dsimp [lowerAngular, upperAngular]
  omega

def boundaryDepth (r : Nat) : Nat := (3 * r + 1) / 2

theorem twice_boundaryDepth (r : Nat) :
    2 * boundaryDepth r = 3 * r + r % 2 := by
  dsimp [boundaryDepth]
  omega

theorem central_interval_length
    (B q r : Nat) :
    (B + 2 * q) - 2 * boundaryDepth r =
      (B + 2 * q) - (3 * r + r % 2) := by
  rw [twice_boundaryDepth]
