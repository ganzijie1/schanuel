# Finite-window four-face interface for CommonRoyCertificate

Date: 2026-11-25

## 1. The returned-face problem

The based integral relation interface cancels a common relation bulk, but the
actual Roy complex is truncated in two directions: multiplier degree and jet
order.  Even when the infinite complex has a contraction `h_infty`, the
finite rectangle is not preserved by both `d` and `h_infty`.  The exact error
is

```text
epsilon_T
 =P_T[d(1-Q_T)h_infty+h_infty(1-Q_T)d]I_T,          (1.1)
Q_T=I_T P_T.                                        (1.2)
```

This note states sufficient finite-face realization hypotheses, denoted
FFR-1--FFR-7, under which (1.1) is a based integral endpoint map with exactly
the lower/upper multiplier and lower/upper jet faces.  It also specifies how
Smith and Gram data enter `CommonRoyCertificate` once, on one matrix.

The note does not assert that the currently localized `h_infty` already
satisfies these integral and metric hypotheses for every relation prime.

## 2. FFR hypotheses

### FFR-1. Based ambient contraction

There is a based integral chain complex `(K,d)`, a primitive homology
projection `pi`, and an integral degree-raising map `h` satisfying

```text
d h+h d=1-pi.                                       (2.1)
```

For the actual application `h` is the finite support relevant part of
`h_infty`.  A contraction existing only after localization does not satisfy
FFR-1; its denominators may be used to locate support, but not silently put
into the integral endpoint.

For finite-place cancellation there is a weaker admissible replacement:

```text
FFR-1alt:
  a localized contraction proves that no support survives outside a listed
  endpoint; in the original integral bases the forward-closed endpoints
  E_A,E_B have literally the same primitive based quotient N.              (2.1a)
```

Under FFR-1alt, the localized `h` is not inserted into Smith or Gram data.
The integral cancellation is instead the exact pair
`0 -> E_A -> K_A -> N -> 0`, `0 -> E_B -> K_B -> N -> 0`.  This replacement
is sufficient for the finite support and Smith conclusions below, but it
does not supply the same-object metric required by FFR-7.

### FFR-2. Primitive rectangular projection

For each chain degree, the finite multiplier/jet window has based inclusion
and projection

```text
I_T:K_T -> K,       P_T:K -> K_T,
P_T I_T=1,          Q_T=I_T P_T.                    (2.2)
```

The image is a primitive coordinate summand.  The constant class lies in the
window and

```text
P_T pi I_T=pi_T.                                    (2.3)
```

### FFR-3. Four-face locality

Every term of `d` and `h` that leaves the rectangle crosses exactly one of
four named faces:

```text
multiplier lower, multiplier upper,
jet lower,        jet upper.                        (2.4)
```

All intersections and multiple crossings are retained with the total-complex
signs.  Equivalently, the two operators in (1.1) factor through one based
face complex `E_face`, and no unlisted interior or corner support remains.
This is stronger than saying that a localized associated-graded complex is
acyclic.

### FFR-4. Constant and evaluation compatibility

The constant class is primitive and is not contained in `E_face`.
Evaluation at the selected relation point is a chain augmentation

```text
epsilon_z d=0,
epsilon_z pi=epsilon_z,
epsilon_z(1)=1,                                     (2.5)
```

and kills the returned-error operator `epsilon_T`.  Equivalently, it kills
every total-differential boundary, including forward-closed relation
boundaries.  This does **not** mean that every retained degree-zero face cell
has zero value: such a cell is a column of `Phi_T` and must evaluate to its
multiplier-weighted Roy jet.  Thus evaluation descends after the same finite
truncation; no second representative of the constant class is chosen.  See
`T4-EVALUATED-ENDPOINT-DESCENT.md` for this boundary/column distinction.
For the actual T4 construction, factorization through the saturated relation
target and compatibility with the transferred endpoint projector are proved.
The quantitative height of the final endpoint change `U_N` remains a
separate obligation.

### FFR-5. Compatibility with the relation resolution

The ambient complex is tensored or totalized with a
`BasedIntegralRelationResolution` satisfying BIR-1--BIR-7.  The chain lift of
`d`, the contraction used in (2.1), the relation differential, and the face
differential obey the signed total-complex identities.  Forward closure of
`E_face` includes every relation-resolution cell hit by its differential.

Consequently the common relation bulk still appears literally as the same
based quotient on the two adjacent sides.  A face identity proved only after
passing to `H_0` does not satisfy this hypothesis.

### FFR-6. One endpoint matrix and one Smith charge

The constant row, low strands, four face blocks, and relation endpoint are
assembled into one integral map

```text
Phi_T:F_T -> R_T^sat,
A_T=[B_T;c_T],                                       (2.6)
```

where `c_T` is the primitive constant coordinate.  The finite divisor is
computed from the adjacent determinantal divisors of this map:

```text
a_T=Delta_rank(A_T)(A_T)/Delta_rank(B_T)(B_T).       (2.7)
```

Any Smith computation on `E_face` is a diagnostic or a proof of a factor in
(2.7).  Once the face block is present in `A_T,B_T`, its determinant or
exponent must not be multiplied a second time.

### FFR-7. Same-object metric

The Euclidean/Hermitian metric used for the archimedean estimate is placed on
the same based source and rows of (2.6).  After quotienting source syzygies,
the rank-one norm is

```text
covol(Q_T)^2
 =a_T^2 e^T(A_T A_T^T)^(-1)e
 =a_T^2 det(B_T B_T^T)/det(A_T A_T^T).               (2.8)
```

Any comparison with the T2 structured matrix must be an explicit based map
whose pullback Gram distortion is proved subcritical.  Abstract isomorphism
of rank-one quotients is insufficient.

## 3. Exact finite-window identity

Define

```text
d_T=P_T d I_T,
h_T=P_T h I_T.                                      (3.1)
```

Insert `1=Q_T+(1-Q_T)` into `P_T(dh+hd)I_T` and use
(2.1).  Degree by degree this gives

```text
d_T h_T+h_T d_T=1-pi_T-epsilon_T,                   (3.2)
```

with `epsilon_T` exactly as in (1.1).  Thus the two escape terms have a plus
sign inside `epsilon_T`, while the complete returned-face operator is
subtracted in the truncated homotopy identity.  Changing either convention
breaks (3.2).

Under FFR-3, (1.1) factors through exactly the four faces (2.4).  Under
FFR-4, the constant survives (3.2), evaluation kills the returned-error
operator, and retained degree-zero face columns remain in the Roy column
ledger.  Under
FFR-5, this remains a chain identity before passing to the relation quotient.

## 4. Smith and Bockstein consequence

Combine FFR-1--FFR-6 with BIR-1--BIR-7.  The common interior relation bulk
cancels as `Cone(id_N)`.  The only finite relation contribution is the
forward-closed endpoint containing `E_face`.  If its relation filtration has
length `L_p` and structural divisor `D_p`, then

```text
a_T divides D_face D_0 D_p^L_p,                     (4.1)
```

where `D_face` is the exponent actually contributed by the face block in the
single adjacent Smith computation (2.7).  If the face complex is saturated
with unit nonzero Smith factors, `D_face=1`.

Equation (4.1) does not permit a separate multiplication by the determinant
of all face rows.  Nor does unit face Smith data imply `a_T=1`: the constant
row may still have nonprimitive image after all syzygies are removed.

## 5. CommonRoyCertificate consequence

If FFR-1--FFR-7 and BIR-1--BIR-7 hold for the actual orbit--jet complex, and
the induced constant preimage quotient has rank one, then the following data
are one object:

```text
Q_T=Phi_T^(-1)(Z*1)/ker(Phi_T),
im(Q_T -> Z*1)=a_T Z*1,
finite divisor D_face D_0 D_p^L_p,
archimedean norm (2.8),
descended evaluation epsilon_z Phi_T.                (5.1)
```

This closes the returned-face **interface** of CommonRoyCertificate.  Gate I
still additionally requires the actual T2 comparison satisfying FFR-7 and a
proof that every evaluated column in `Phi_T` lies in Roy's small-value box.

## 6. Minimal exact prototype

`computations/crc_four_face_finite_window_prototype.py` constructs a based
ambient complex

```text
C_1 --d--> C_0 --pi--> Z*1                          (6.1)
```

with two contractible channels, named multiplier and jet.  In each channel,
`d` shifts the active coordinate by `+1` and `h` is its integral inverse.
The ambient ranks are

```text
rank C_1=12, rank C_0=13, rank H_0=1,                (6.2)
```

and `dh+pi=1`, `hd=1` exactly.

Truncate both active coordinates to `{0,1}`.  In the multiplier channel,
`h` exits through `m=0` and `d` exits through `m=1`; in the jet channel they
exit through `j=0` and `j=1`.  Hence the window complex has ranks

```text
rank C_1,T=8, rank C_0,T=9, rank H_0,T=1,            (6.3)
```

and exactly two cells on each of the four faces.  The checker verifies (3.2)
as an integer matrix identity and verifies that reversing the second escape
sign fails.

The constant-coordinate evaluation kills `d_T` and all returned nonconstant
faces.  The combined endpoint map uses columns

```text
2*1, 3*1, and every column of d_T.                   (6.4)
```

Zero upper-face columns remain as source syzygies and are removed before the
metric is interpreted.  On the same matrix `A=[B;c]`, the checker obtains

```text
rank Q=1,
a=Delta(A)/Delta(B)=1,
all nonzero face Smith factors=1,
covol(Q)^2=1/13,
e^T(A A^T)^(-1)e=1/13.                              (6.5)
```

Thus constant, evaluation, finite Smith and Gram data are literally computed
on one endpoint presentation.  The prototype does not use a second
isomorphic quotient for (6.5).

## 7. What the prototype does not prove

The two translation channels are a minimal exact model, not the actual Roy
operator.  In particular it does not prove:

1. that localized `h_infty` is integral on the actual endpoint;
2. that the real multiplier/jet differential crosses only one face at a
   time after relation totalization;
3. that all corner signs and relation-resolution cells are forward closed in
   the real window;
4. that the real face Smith factors are units;
5. that T2's falling/color basis has subcritical pullback Gram distortion;
6. that all returned columns satisfy Roy smallness.

These are precisely the FFR hypotheses that must be checked on the actual
complex.  The prototype shows that the interface is algebraically coherent
and that all four faces can coexist with one primitive constant, one
evaluation, one Smith charge and one quotient metric.
