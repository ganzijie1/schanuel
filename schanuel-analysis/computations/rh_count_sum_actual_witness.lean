import Development.AutomorphicArithmetic.AutomorphicVarieties.HeightAndVanishing.FinalLe
import Development.AutomorphicArithmetic.AutomorphicVarieties.HeightAndVanishing.SumOut

noncomputable section

open UpperTheory.V.Base UpperTheory.V.HV

namespace RHCountSumActualWitness

/-!
This file deliberately stores proofs of the existing RH Count/Sum propositions.
It does not replace their semantics with a finite model.  The certificate records
the exact inputs and the exact existing theorem application that produced the
output, so every projection below is checked by Lean's kernel.
-/

structure SumInCert where
  countII : CountII
  countV : CountV
  countVs : CountVs
  countIV : CountIV
  output : SumIn
  output_eq : output = UpperTheory.V.HV.sumIn countII countV countVs countIV

def assembleIn (hII : CountII) (hV : CountV) (hVs : CountVs) (hIV : CountIV) :
    SumInCert where
  countII := hII
  countV := hV
  countVs := hVs
  countIV := hIV
  output := UpperTheory.V.HV.sumIn hII hV hVs hIV
  output_eq := rfl

@[simp] theorem assembleIn_countII (hII : CountII) (hV : CountV)
    (hVs : CountVs) (hIV : CountIV) :
    (assembleIn hII hV hVs hIV).countII = hII := rfl

@[simp] theorem assembleIn_countV (hII : CountII) (hV : CountV)
    (hVs : CountVs) (hIV : CountIV) :
    (assembleIn hII hV hVs hIV).countV = hV := rfl

@[simp] theorem assembleIn_countVs (hII : CountII) (hV : CountV)
    (hVs : CountVs) (hIV : CountIV) :
    (assembleIn hII hV hVs hIV).countVs = hVs := rfl

@[simp] theorem assembleIn_countIV (hII : CountII) (hV : CountV)
    (hVs : CountVs) (hIV : CountIV) :
    (assembleIn hII hV hVs hIV).countIV = hIV := rfl

@[simp] theorem assembleIn_output (hII : CountII) (hV : CountV)
    (hVs : CountVs) (hIV : CountIV) :
    (assembleIn hII hV hVs hIV).output =
      UpperTheory.V.HV.sumIn hII hV hVs hIV := rfl

structure SumOutCert where
  countI : CountI
  countZ : CountZ
  countII : CountII
  countIII : CountIII
  output : SumOut
  output_eq : output = UpperTheory.V.HV.sumOut countI countZ countII countIII

def assembleOut (hI : CountI) (hZ : CountZ) (hII : CountII) (hIII : CountIII) :
    SumOutCert where
  countI := hI
  countZ := hZ
  countII := hII
  countIII := hIII
  output := UpperTheory.V.HV.sumOut hI hZ hII hIII
  output_eq := rfl

@[simp] theorem assembleOut_countI (hI : CountI) (hZ : CountZ)
    (hII : CountII) (hIII : CountIII) :
    (assembleOut hI hZ hII hIII).countI = hI := rfl

@[simp] theorem assembleOut_countZ (hI : CountI) (hZ : CountZ)
    (hII : CountII) (hIII : CountIII) :
    (assembleOut hI hZ hII hIII).countZ = hZ := rfl

@[simp] theorem assembleOut_countII (hI : CountI) (hZ : CountZ)
    (hII : CountII) (hIII : CountIII) :
    (assembleOut hI hZ hII hIII).countII = hII := rfl

@[simp] theorem assembleOut_countIII (hI : CountI) (hZ : CountZ)
    (hII : CountII) (hIII : CountIII) :
    (assembleOut hI hZ hII hIII).countIII = hIII := rfl

@[simp] theorem assembleOut_output (hI : CountI) (hZ : CountZ)
    (hII : CountII) (hIII : CountIII) :
    (assembleOut hI hZ hII hIII).output =
      UpperTheory.V.HV.sumOut hI hZ hII hIII := rfl

/- The chosen values below come from the real dependent existential statements. -/

def countIExponent (hI : CountI) (chi : PChar) : Nat :=
  Classical.choose (hI chi)

def countIR1 (hI : CountI) (chi : PChar) : Nat :=
  Classical.choose (Classical.choose_spec (hI chi))

def countIR2 (hI : CountI) (chi : PChar) : Nat :=
  Classical.choose (Classical.choose_spec (Classical.choose_spec (hI chi)))

theorem countIR1_prime (hI : CountI) (chi : PChar) :
    (countIR1 hI chi).Prime := by
  exact (Classical.choose_spec
    (Classical.choose_spec (Classical.choose_spec (hI chi)))).1

theorem countIR2_prime (hI : CountI) (chi : PChar) :
    (countIR2 hI chi).Prime := by
  exact (Classical.choose_spec
    (Classical.choose_spec (Classical.choose_spec (hI chi)))).2.1

def countShapeExponent {P :
    forall (h : UpperTheory.V.Base.Host) (l : Nat) [Fact l.Prime]
      (c : UpperTheory.V.Base.Coef l) (_ : Nat),
      DirichletCharacter c.O h.N -> Prop}
    (h : CountShape P) (chi : PChar) : Nat :=
  Classical.choose (h chi)

def countIVExponent (hIV : CountIV) (chi : PChar) (l : Nat.Primes)
    (j : Nat) (hl : (l : Nat) ∈ Bchi chi) : Nat := by
  letI : Fact (l : Nat).Prime := ⟨l.2⟩
  exact Classical.choose (hIV chi l j hl)

def sumInExponent (h : SumIn) (chi : PChar) (l : Nat.Primes)
    (j : Nat) (hl : (l : Nat) ∈ Bchi chi) : Nat :=
  Classical.choose (h chi l j hl)

def sumOutExponent (h : SumOut) (chi : PChar) : Nat :=
  Classical.choose (h chi)

def sumOutR1 (h : SumOut) (chi : PChar) : Nat :=
  Classical.choose (Classical.choose_spec (h chi))

def sumOutR2 (h : SumOut) (chi : PChar) : Nat :=
  Classical.choose (Classical.choose_spec (Classical.choose_spec (h chi)))

theorem sumOutR1_prime (h : SumOut) (chi : PChar) :
    (sumOutR1 h chi).Prime := by
  exact (Classical.choose_spec
    (Classical.choose_spec (Classical.choose_spec (h chi)))).1

theorem sumOutR2_prime (h : SumOut) (chi : PChar) :
    (sumOutR2 h chi).Prime := by
  exact (Classical.choose_spec
    (Classical.choose_spec (Classical.choose_spec (h chi)))).2.1

end RHCountSumActualWitness
