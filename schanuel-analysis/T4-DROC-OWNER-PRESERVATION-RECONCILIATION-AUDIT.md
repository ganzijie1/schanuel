# DROC owner-preservation reconciliation audit

Date: 2026-11-27

## 1. Reconciliation

There is no contradiction between the checked absolute DROC reduction and
the new Smith `(1,2)` counterexample.  The absolute theorem assumes an
integral normalized old augmentation

```text
lambda J=0,                 lambda(E)=1.              (1.1)
```

The counterexample has no such integral row.  The later unconditional use of
the DROC formula silently dropped (1.1).  That omission is the precise error.

For

```text
delta=hJ=d b,       b a=-1,
X=dE+Ja,
D=[ J   X ],
  [-b   0 ],                                        (1.2)
```

the cocycle equations always hold:

```text
epsilon=(h,d),
epsilon D=0,        epsilon(E,0)=1.                  (1.3)
```

But the unconditional integral normal form is

```text
D ~ diag(J_h,1),      J_h=(I-Eh)J=J-E delta.         (1.4)
```

It is not `diag(J,1)` in general.  Under (1.1), put `q=h-lambda`.  Then
`q(E)=0`,

```text
T=I-Eq,              T^(-1)=I+Eq,
T J=J_h,             T E=E.                          (1.5)
```

Thus (1.1) supplies exactly the missing owner-fixing unimodular shear, and
only then does (1.4) become `diag(J,1)`.

```text
UNCONDITIONAL DROC NORMAL FORM                         diag((I-Eh)J,1)
COCYCLE AND NORMALIZATION                              ALWAYS PROVED
SMITH OWNER PRESERVED FROM COCYCLE/BEZOUT ALONE        FALSE
PRIMITIVE INTEGRAL OWNER SPLIT                         NECESSARY_AND_SUFFICIENT
ABSOLUTE AUDIT UNDER ITS STATED lambda HYPOTHESIS      VALID
LATER lambda-FREE GENERALIZATION                       CORRECTED
RANK-ONE SMITH (1,2) COUNTEREXAMPLE                    RETAINED
ACTUAL r=2,H=3 PACKET UNIT EXTENSION                   VERIFIED_PACKETWISE
SCHANUEL PROVED                                        FALSE
```

## 2. Exact reduction and location of the algebra error

Starting from (1.2), perform only unimodular operations:

1. replace the new source column by `sigma-a`; it becomes `(dE,-1)`;
2. replace each old source column `x` by `x-b(x)sigma`; its lower coordinate
   becomes zero and its upper coordinate becomes `Jx-d b(x)E`;
3. use the lower unit entry to remove `dE` from the new column and flip its
   sign.

The result is exactly (1.4).

The old coordinate calculation was carried out in an adapted basis with

```text
lambda=e_0^T,       E=e_0,       first row of J=0.    (2.1)
```

Its target shear adds only the coordinates `h_i`, `i>0`, to the owner row.
That row is `h-lambda`, not `h`.  Because it vanishes on `E`, the shear is
unimodular and fixes `E`.  The invalid generalization replaces it by `h`,
even though `h(E)=1`; the matrix determinant lemma then gives
`det(I-Eh)=0` (or `det(I+Eh)=2` with the opposite sign), so it is not a
based automorphism.  Equivalently, the projected boundary `J_h` was simply
renamed `J` without proving the owner split.

## 3. Necessary and sufficient condition

Let `r=rank J`, `K=sat(im J)`, and let `Delta_s(M)` be the `s`-th
determinantal divisor, the gcd of the nonzero `s x s` minors.  The following
are equivalent:

```text
(A) exists lambda in Hom(B,Z): lambda J=0, lambda(E)=1;
(B) [E] is primitive and nonzero in the free lattice B/K;
(C) K+Z E is saturated in B and rank(K+Z E)=r+1;
(D) rank[J E]=r+1 and
    Delta_(r+1)([J E])=Delta_r(J).                    (3.1)
```

The equivalence `(A)<=>(B)` is primitive duality in the free quotient.
`(B)<=>(C)` is the definition of a primitive vector.  For `(C)<=>(D)`,
`im J` has index `Delta_r(J)` in `K`; adjoining `E` introduces no further
saturation index exactly when the two determinantal divisors in (3.1) are
equal.

Conditions (A)--(D) are necessary and sufficient for the **strong marked
owner statement**:

```text
there are unimodular U,V with
U D V=diag(J,1),
U(E,0)=(E,0),
epsilon U^(-1)=(lambda,0).                            (3.2)
```

Sufficiency is (1.4)--(1.5).  Necessity follows from (3.2): the stabilized
cocycle kills `J`, is integral, and takes `E` to one.

Unmarked equality of Smith factor multisets can occur accidentally and is
not a substitute for (3.1).  The product-formula consumer uses the marked
primitive owner, so (3.2), not merely abstract cokernel isomorphism, is the
correct contract.

## 4. Counterexample and checked actual packet

For

```text
J=(1,2)^T,       E=(1,0)^T,       h=(1,0),
d=b=1,           a=-1,                                (4.1)
```

the completed matrix is

```text
D=[ 1   0 ]
  [ 2  -2 ]
  [-1   0 ].                                          (4.2)
```

It satisfies (1.3), but

```text
Smith(D)=(1,2),             Smith(diag(J,1))=(1,1),
Delta_2([J E])=2,           Delta_1(J)=1.              (4.3)
```

The unique rational solution of `lambda J=0`, `lambda(E)=1` is
`lambda=(1,-1/2)`, exposing the missing denominator and the new `Z/2Z`
owner.  This counterexample is retained in every revised checker.

In the checked `r=2,H=3` packet, `E=e_0`, the first row of `J` is zero, and
`lambda=e_0^T` is integral.  Hence (3.1) holds and its computed Smith factors
really are

```text
Smith(J)=(1,1,3,18,18),
Smith(D)=(1,1,1,3,18,18).                              (4.4)
```

This packetwise result remains valid.  What has been removed is the
unconditional extrapolation to arbitrary relation endpoints.

The packet here is the relation-Hasse boundary subpacket, not the complete
SKI endpoint.  On the complete endpoint `M_qz_q=3E_q`, so no row can both
kill `M_q` and take `E_q` to one.  Extending the subpacket stabilization over
the complementary production columns is a separate relative DROC problem.

## 5. Consequence for the proof route

An actual arbitrary-relation DROC supplier must now emit, on the same based
window:

1. the relation boundary `J`, owner `E`, Roy row `h`, and Bezout data;
2. an integral normalized augmentation `lambda` satisfying (1.1), or the
   equivalent saturation certificate (3.1);
3. the actual-labelled comparison showing that this marked owner is the SKI
   consumer;
4. the Roy-small same-object identity and subcritical metric transport.

The reconciliation neither destroys the checked finite DROC packet nor
closes the arbitrary-relation route.  It restores the missing hypothesis and
prevents a rational owner split from being used as an integral one.

## 6. Exact checker

Run

```powershell
python computations/check_t4_droc_owner_preservation_reconciliation.py
```

The checker verifies the unconditional projected-boundary normal form, the
owner-split shear, the determinantal-divisor criterion on positive and
negative examples, the retained Smith counterexample, and the corrected
contracts of both prior DROC reports.
