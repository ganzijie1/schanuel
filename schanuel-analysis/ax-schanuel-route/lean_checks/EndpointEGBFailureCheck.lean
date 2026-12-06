import Mathlib.Tactic.Ring

/-!
Exact polynomial certificates for the first failure of the proposed full
endpoint EGB block at N = 4.  These are the two lower-group relations from
Note 1113; `ring` checks them over every commutative ring.
-/

section EndpointEGBFailure

variable {R : Type*} [CommRing R]

def endpointColumn (x : R) (t v : Nat) : R :=
  x ^ (t + v) * (1 + x) ^ (4 - t + v)

theorem endpoint_middle_one_eliminates (x : R) :
    endpointColumn x 4 1
      + 2 * endpointColumn x 1 1
      - 2 * endpointColumn x 2 0
      - 3 * endpointColumn x 2 1
      - endpointColumn x 3 0 = 0 := by
  simp [endpointColumn]
  ring

theorem endpoint_middle_two_eliminates (x : R) :
    endpointColumn x 4 2
      + endpointColumn x 1 1
      - endpointColumn x 2 0
      - 2 * endpointColumn x 2 1
      + endpointColumn x 2 2
      - 2 * endpointColumn x 3 2 = 0 := by
  simp [endpointColumn]
  ring

end EndpointEGBFailure
