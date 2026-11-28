import Init

namespace RHCountSumWitnessPrototype

universe u

structure ProducerRef where
  declaration : String
  moduleName : String
  sourceSha256 : String
  artifactKey : String
  deriving DecidableEq, Repr

inductive CostOwner
  | countI
  | countIV
  | sumInMax
  | sumInSlack
  | sumInPrimeField
  | sumOutMax
  | sumOutSlack
  deriving DecidableEq, Repr

structure CostCharge where
  amount : Nat
  owner : CostOwner
  deriving DecidableEq, Repr

structure LocalCert (Key : Type u) (Body : Key -> Nat -> Prop) (key : Key) where
  exponent : Nat
  semantic : Body key exponent
  producer : ProducerRef

def certOfExists {Key : Type u} {Body : Key -> Nat -> Prop} {key : Key}
    (h : Exists (Body key)) (producer : ProducerRef) : LocalCert Key Body key := by
  obtain ⟨n, hn⟩ := h
  exact ⟨n, hn, producer⟩

theorem existsOfCert {Key : Type u} {Body : Key -> Nat -> Prop} {key : Key}
    (cert : LocalCert Key Body key) : Exists (Body key) :=
  ⟨cert.exponent, cert.semantic⟩

structure ObjectKey where
  chiId : String
  prime : Nat
  layer : Nat
  fieldDegree : Nat
  deriving DecidableEq, Repr

structure SumInInputs (Key : Type u)
    (BII BV BVs BIV : Key -> Nat -> Prop) (key : Key) where
  countII : LocalCert Key BII key
  countV : LocalCert Key BV key
  countVs : LocalCert Key BVs key
  countIV : LocalCert Key BIV key

def inMax {BII BV BVs BIV : ObjectKey -> Nat -> Prop} {key : ObjectKey}
    (inputs : SumInInputs ObjectKey BII BV BVs BIV key) : Nat :=
  Nat.max inputs.countII.exponent
    (Nat.max inputs.countV.exponent inputs.countVs.exponent)

def inExponent {BII BV BVs BIV : ObjectKey -> Nat -> Prop} {key : ObjectKey}
    (inputs : SumInInputs ObjectKey BII BV BVs BIV key) : Nat :=
  inputs.countIV.exponent + 2 * inMax inputs + 9 + key.prime * key.fieldDegree

def inCharges {BII BV BVs BIV : ObjectKey -> Nat -> Prop} {key : ObjectKey}
    (inputs : SumInInputs ObjectKey BII BV BVs BIV key) : List CostCharge :=
  [⟨inputs.countIV.exponent, .countIV⟩,
   ⟨2 * inMax inputs, .sumInMax⟩,
   ⟨9, .sumInSlack⟩,
   ⟨key.prime * key.fieldDegree, .sumInPrimeField⟩]

structure AssembledSumInCert
    (BII BV BVs BIV SumBody : ObjectKey -> Nat -> Prop) (key : ObjectKey) where
  inputs : SumInInputs ObjectKey BII BV BVs BIV key
  output : LocalCert ObjectKey SumBody key
  output_eq : output.exponent = inExponent inputs
  charges : List CostCharge
  charges_eq : charges = inCharges inputs

def assembleIn {BII BV BVs BIV SumBody : ObjectKey -> Nat -> Prop}
    (key : ObjectKey) (inputs : SumInInputs ObjectKey BII BV BVs BIV key)
    (semantic : SumBody key (inExponent inputs)) (producer : ProducerRef) :
    AssembledSumInCert BII BV BVs BIV SumBody key :=
  ⟨inputs, ⟨inExponent inputs, semantic, producer⟩, rfl, inCharges inputs, rfl⟩

@[simp] theorem assembleIn_project_countII
    {BII BV BVs BIV SumBody : ObjectKey -> Nat -> Prop}
    (key : ObjectKey) (inputs : SumInInputs ObjectKey BII BV BVs BIV key)
    (semantic : SumBody key (inExponent inputs)) (producer : ProducerRef) :
    (assembleIn key inputs semantic producer).inputs.countII = inputs.countII := rfl

@[simp] theorem assembleIn_forget
    {BII BV BVs BIV SumBody : ObjectKey -> Nat -> Prop}
    (key : ObjectKey) (inputs : SumInInputs ObjectKey BII BV BVs BIV key)
    (semantic : SumBody key (inExponent inputs)) (producer : ProducerRef) :
    (assembleIn key inputs semantic producer).output.semantic = semantic := rfl

structure CountIInput (Key : Type u) (Body : Key -> Nat -> Nat -> Nat -> Prop)
    (key : Key) where
  exponent : Nat
  r1 : Nat
  r2 : Nat
  semantic : Body key exponent r1 r2
  producer : ProducerRef

structure SumOutInputs (Key : Type u)
    (BI : Key -> Nat -> Nat -> Nat -> Prop)
    (BZ BII BIII : Key -> Nat -> Prop) (key : Key) where
  countI : CountIInput Key BI key
  countZ : LocalCert Key BZ key
  countII : LocalCert Key BII key
  countIII : LocalCert Key BIII key

def outMax {Key : Type u} {BI : Key -> Nat -> Nat -> Nat -> Prop}
    {BZ BII BIII : Key -> Nat -> Prop} {key : Key}
    (inputs : SumOutInputs Key BI BZ BII BIII key) : Nat :=
  Nat.max inputs.countZ.exponent
    (Nat.max inputs.countII.exponent inputs.countIII.exponent)

def outExponent {Key : Type u} {BI : Key -> Nat -> Nat -> Nat -> Prop}
    {BZ BII BIII : Key -> Nat -> Prop} {key : Key}
    (inputs : SumOutInputs Key BI BZ BII BIII key) : Nat :=
  inputs.countI.exponent + 3 * outMax inputs + 4

structure BareSumOutCert (Key : Type u)
    (Body : Key -> Nat -> Nat -> Nat -> Prop) (key : Key) where
  exponent : Nat
  r1 : Nat
  r2 : Nat
  semantic : Body key exponent r1 r2
  producer : ProducerRef

structure AssembledSumOutCert (Key : Type u)
    (BI SumBody : Key -> Nat -> Nat -> Nat -> Prop)
    (BZ BII BIII : Key -> Nat -> Prop) (key : Key) where
  inputs : SumOutInputs Key BI BZ BII BIII key
  output : BareSumOutCert Key SumBody key
  output_eq : output.exponent = outExponent inputs
  r1_eq : output.r1 = inputs.countI.r1
  r2_eq : output.r2 = inputs.countI.r2

def assembleOut {Key : Type u} {BI SumBody : Key -> Nat -> Nat -> Nat -> Prop}
    {BZ BII BIII : Key -> Nat -> Prop} (key : Key)
    (inputs : SumOutInputs Key BI BZ BII BIII key)
    (semantic : SumBody key (outExponent inputs) inputs.countI.r1 inputs.countI.r2)
    (producer : ProducerRef) : AssembledSumOutCert Key BI SumBody BZ BII BIII key :=
  ⟨inputs, ⟨outExponent inputs, inputs.countI.r1, inputs.countI.r2, semantic, producer⟩,
    rfl, rfl, rfl⟩

@[simp] theorem assembleOut_project_countI
    {Key : Type u} {BI SumBody : Key -> Nat -> Nat -> Nat -> Prop}
    {BZ BII BIII : Key -> Nat -> Prop} (key : Key)
    (inputs : SumOutInputs Key BI BZ BII BIII key)
    (semantic : SumBody key (outExponent inputs) inputs.countI.r1 inputs.countI.r2)
    (producer : ProducerRef) :
    (assembleOut key inputs semantic producer).inputs.countI = inputs.countI := rfl

@[simp] theorem assembleOut_retains_primes
    {Key : Type u} {BI SumBody : Key -> Nat -> Nat -> Nat -> Prop}
    {BZ BII BIII : Key -> Nat -> Prop} (key : Key)
    (inputs : SumOutInputs Key BI BZ BII BIII key)
    (semantic : SumBody key (outExponent inputs) inputs.countI.r1 inputs.countI.r2)
    (producer : ProducerRef) :
    (assembleOut key inputs semantic producer).output.r1 = inputs.countI.r1 /\
      (assembleOut key inputs semantic producer).output.r2 = inputs.countI.r2 :=
  ⟨rfl, rfl⟩

end RHCountSumWitnessPrototype
