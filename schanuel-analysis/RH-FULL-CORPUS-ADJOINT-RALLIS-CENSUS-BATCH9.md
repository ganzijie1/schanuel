# RH full-corpus semantic census, batch 9: adjoint and Rallis nonvanishing

Date: 2026-11-26

## Scope

This batch reads both modules in `src/New/Determinant/Norms`, totaling 1,253
physical UTF-8/LF lines:

```text
AdjointThetaLift.lean  1080
VectorKernel.lean       173
```

Declaration-level coverage is now `64/803` modules and
`35,580/477,124` lines.  Therefore `full_census=false`.  This batch isolates
the nonvanishing mechanism downstream of Exchange; it does not prove RH,
Gate I, or Schanuel.

## 1. Vector-valued kernel is a Riesz owner

`VectorKernel.lean` does not merely package scalar theta kernels.  It uses the
inverse of the positive-definite Weyl Gram matrix to define one vector-valued
kernel `vectorKernel`.  The identities

```text
gramForm zeta (vectorKernel g h) = thetaKernel(zeta;g,h),
normalizedDescent Phi(g) = <vectorKernelForm(g),Phi>
```

identify the descent as an actual Hilbert adjoint pairing.  Equivariance is
proved in the same Gram metric.  Thus the metric owner is fixed before any
norm or determinant is taken.

## 2. The adjoint is an exact map identity

`AdjointThetaLift.lean` first proves `inner_thetaLift`, then identifies the
adjoint of `singleLift` with `normalizedDescent`.  It also expresses the lift
as integration against `vectorKernelForm`.  These are same-object identities,
not dimension comparisons:

```text
singleLift^* = normalizedDescent,
singleLift(y) = integral y(g) vectorKernelForm(g) dg.
```

This is the adjoint field required by the batch-7 square-to-chain
propagation contract.

## 3. Injectivity is supplied by sharpness plus Rallis

`singleLift_injective` invokes the stable-range Rallis inner-product theorem
with the concrete sharp block datum.  The proof uses the implication

```text
lift(y)=0  =>  Rallis Gram(y,y)=0  =>  y=0.
```

Consequently injectivity is not supplied by the formal existence of a theta
kernel, by equivariance, or by the Exchange square.  It consumes:

```text
stable range;
an IsEdge datum;
sharp finite block data at the level;
the positive Rallis identity.
```

## 4. Where the nonzero norm constant comes from

The module separates the global constant from local finite factors.
`exists_hasSum_rallisTerm_inner_singleLift` obtains a nonzero archimedean
constant from Rallis.  `chosenFactor_ne_zero` proves every chosen-place
factor is nonzero because `q_w^i != 1` for `i>=1`.  The identity

```text
gramFactor / #matrices = chosenFactor * twistFactor
```

then yields a nonzero twist-independent constant in
`exists_hasSum_inner_singleLift`.  Finally
`exists_adjoint_singleLift_comp_eq` proves

```text
singleLift^* singleLift
  = c * twistFactor * rallisOperator,       c != 0.
```

This is the nonvanishing architecture missing from the possibly-zero
Exchange scalar `kappa/c_exchange`.

## 5. Transfer to the changed Roy owner

The finite `q=2` changed-owner construction already has a primitive integral
first edge

```text
F : Z^12 -> Z^42,       SNF(F)=(1^12),
```

and its Euclidean Gram `F^T F` is positive definite.  This supplies a finite
analogue of injectivity, but it does not identify the Exchange scalar
`kappa` with a Gram constant.

The required contract is a `ChangedOwnerRoyRallisWitness`:

```text
one saturated changed owner and one declared positive metric;
the primitive first edge F and its exact adjoint F^*;
a matched four-edge square on that same owner;
an identity identifying one square path with F^*F or a positive Rallis operator;
explicit nonzero local factors and their Smith/height owners;
the conclusion kappa != 0 before triangle propagation.
```

Arbitrary Euclidean positivity is insufficient if the matched square uses a
different metric or owner.  Conversely, once the square path is identified
with `F^*F` on the same positive owner, `kappa=0` is impossible because `F`
is injective and the owner is nonzero.

## 6. Supplier boundary

```text
RH VECTOR-KERNEL RIESZ IDENTIFICATION                    CLOSED
RH EXACT ADJOINT OF SINGLE LIFT                          CLOSED
RH SINGLE-LIFT INJECTIVITY FROM SHARP RALLIS DATA        CLOSED
RH NONZERO GRAM CONSTANT AND LOCAL FACTORS               CLOSED
COMMONROY PRIMITIVE FINITE FIRST EDGE                    CLOSED
COMMONROY MATCHED SQUARE = POSITIVE GRAM PATH            OPEN
COMMONROY kappa != 0                                     OPEN
COMMONROY UNIFORM RALLIS/SMITH/HEIGHT OWNER               OPEN
G1 / CRC-1 / GATE I / SCHANUEL                            OPEN
```

## Reproduction

```text
python computations/rh_full_corpus_adjoint_rallis_census_batch9.py
```

