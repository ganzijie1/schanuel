# Canonical saturated H0 versus the actual relation-prime coordinate lattice

Date: 2026-11-26

## Verdict

There is a canonical **comparison map**, but no existing all-window theorem
showing that it is an isomorphism on the complete actual endpoint.

Let

```text
d:C_1 -> C_0,             B=im(d),
B^sat=(B tensor Q) intersect C_0,
Q_can=C_0/B^sat,                                           (0.1)
```

and let `L_T` be the actual saturated filtered coordinate lattice of the
fixed relation prime.  If an integral coordinate augmentation

```text
rho:C_0 -> L_T,           rho d=0                         (0.2)
```

has been emitted, torsion-freeness of `L_T` forces `rho(B^sat)=0`.
Therefore there is a unique map

```text
bar(rho):Q_can -> L_T.                                    (0.3)
```

It is an isomorphism if and only if the following two independent integral
conditions hold:

```text
ker_Z(rho)=B^sat,              rho(C_0)=L_T.              (0.4)
```

The first is the kernel condition; the second is the coordinate-image
saturation condition.  Rational exactness proves the first but leaves a
finite-index defect in the second.  Matching ranks, primitive constants,
compatible evaluation, and even an abstract isomorphism of free groups do
not remove that defect.

The current files contain the type signature (0.2), conditional interfaces
which would imply (0.4), and special finite prototypes.  They do not emit and
verify (0.4) for every relation prime on the literal production/four-face
endpoint.  Thus `actual-coordinate SATURATED-H0 identification` remains open.

## 1. Two universal properties, not one

Fix the rational relation prime `p_Q` and put

```text
A_Z=Z[x_1,...,x_n]/(p_Q intersect Z[x_1,...,x_n]),
V_T=span_Q(image(Z[x]_(<=T) -> A_Z tensor Q)),
L_T=V_T intersect A_Z.                                  (1.1)
```

The two saturations in the problem have different universal properties.

### 1.1 Boundary saturation

`Q_can=C_0/B^sat` is the torsion-free reflection of `C_0/B`: every map
from `C_0/B` to a torsion-free abelian group factors uniquely through
`Q_can`.  Indeed, if `nx` is a boundary, then `n f(x)=0`, hence `f(x)=0`.

This is the theorem already proved in
`CRC1-CANONICAL-SATURATION-PRIMITIVE-ADJACENCY-THEOREM.md`.

### 1.2 Coordinate-image saturation

`L_T` is the saturation in the fixed ambient integral relation ring of the
raw filtered polynomial image.  Equivalently, if `L_raw` has rational span
`V_T`, then

```text
Sat_(A_Z)(L_raw)=V_T intersect A_Z=L_T.                (1.2)
```

Boundary saturation changes the kernel of a presentation.  Coordinate
saturation enlarges its image in an externally fixed ambient lattice.  No
formal property identifies them.  The map (0.3) can be injective with a
nontrivial finite cokernel.

## 2. Exact comparison theorem

Assume (0.1)--(0.2).  Since `L_T` is torsion-free, there are canonical exact
sequences

```text
0 -> ker(rho)/B^sat -> Q_can -> rho(C_0) -> 0,         (2.1)
0 -> rho(C_0) -> L_T -> L_T/rho(C_0) -> 0.            (2.2)
```

The two comparison defects are therefore

```text
K_rho=ker(rho)/B^sat,          I_rho=L_T/rho(C_0).    (2.3)
```

This proves the following equivalent conditions.

> **Actual-coordinate identification criterion.**  The canonical map
> `bar(rho):Q_can->L_T` is an isomorphism if and only if
> `K_rho=0=I_rho`, equivalently (0.4).

Suppose additionally that the rational augmented sequence is exact:

```text
C_1 tensor Q -> C_0 tensor Q -> V_T -> 0.             (2.4)
```

Then `ker_Z(rho)=C_0 intersect (B tensor Q)=B^sat`, so
`K_rho=0`; the only possible defect is the finite group `I_rho`.  In bases,
if `M_rho` is the matrix of the injective full-rank map (0.3), then

```text
I_rho=coker(M_rho),
bar(rho) is an isomorphism iff every Smith factor of M_rho is 1.  (2.5)
```

Thus rational exactness plus a primitive constant proves neither surjectivity
nor (2.5).  A sufficient formulation is:

```text
rational exactness (2.4)
+ rho(C_0) primitive/saturated in L_T
=> actual-coordinate identification.                  (2.6)
```

Since `rho(C_0)` has full rank under (2.4), a saturated inclusion into `L_T`
has finite torsion-free cokernel and must be equality.

The stronger BIR-2 hypothesis

```text
0 -> ... -> C_1 -> C_0 --rho--> L_T -> 0
```

exact over `Z` implies (0.4) immediately (and even gives `B=B^sat`).  It is
a valid sufficient supplier, not a theorem already established for the
complete actual endpoint.

## 3. Relation-prime counterexample preserving constant and evaluation

Take the genuine prime relation

```text
p_Q=(2X-Y) subset Q[X,Y].                              (3.1)
```

Its integral relation ring is

```text
A_Z=Z[X,Y]/(2X-Y) isomorphic to Z[X],       Y=2X.     (3.2)
```

At cutoff one the actual coordinate lattice is

```text
L_1=Z{1,X}.                                           (3.3)
```

The full integral presentation with target basis `(1,X,Y)`, boundary
`2X-Y`, and coordinate augmentation

```text
rho_full(1)=1,       rho_full(X)=X,       rho_full(Y)=2X
```

satisfies

```text
ker(rho_full)=Z(2X-Y)=B^sat,
rho_full(C_0)=L_1.                                    (3.4)
```

It therefore identifies the canonical quotient with the actual lattice.

Now use the monic normal form available after inverting two, with chosen
cleared target basis `(1,Y)`.  Its integral lattice maps as

```text
Z{1,Y} -> L_1=Z{1,X},        matrix diag(1,2).        (3.5)
```

This map is a rational isomorphism, sends the labelled constant primitively
to `1`, and is compatible with evaluation at every relation point.  For
example, at `(X,Y)=(1,2)`, the source evaluation row `(1,2)` is the pullback
of the actual row `(1,1)`.  Nevertheless

```text
coker(diag(1,2))=Z/2.                                 (3.6)
```

Hence constant/evaluation compatibility does not prove same-object lattice
identification.

At cutoff `T`, the cleared standard-monomial lattice

```text
Z{1,Y,...,Y^T}=Z{1,2X,...,2^T X^T}
```

has comparison matrix

```text
diag(1,2,2^2,...,2^T),                               (3.7)
```

largest Smith factor `2^T` and index

```text
2^(1+2+...+T)=2^(T(T+1)/2).                          (3.8)
```

This is the concrete version of the distinction already noted in
`T4-GLOBAL-SATURATED-RESOLUTION-DESCENT-AUDIT.md`: a monic package over
`Z[1/2]` and a cleared `Z` lattice give an isogeny, not primitive integral
descent to the actual coordinate lattice.

The example also shows why defining `L_T` after choosing the cleared basis
would be circular.  The actual lattice is fixed by (1.1) inside `A_Z`; the
chosen relation-side lattice must be compared to it and its index recorded.

## 4. What maps actually exist in the current workspace

### 4.1 Canonical factor map

Whenever the complete endpoint supplies an integral augmentation `rho_T`
with `rho_T d_1=0`, (0.3) exists automatically.  This is a proved universal
property, independent of Gröbner bases or Hasse prolongation.

### 4.2 Conditional actual augmentation

`T4-EVALUATED-ENDPOINT-DESCENT.md` says: **if** `rho_T:C_0->R_T^sat` is the
degree-zero augmentation of the based relation resolution, then evaluation
descends.  It proves the evaluation consequences of that map.  It does not
construct the complete literal production/four-face `C_0`, prove (2.4), or
prove `rho_T(C_0)=R_T^sat`.

### 4.3 Abstract localized relation-side map

`T4-GLOBAL-SATURATED-RESOLUTION-DESCENT-AUDIT.md` constructs a monic
Gröbner/Schreyer relation package over `Z[1/D]` and cleared relation-side
`Z` lattices.  It explicitly states that these are not yet the original
production-label lattices and that primitive descent at primes dividing `D`
is open.  The example (3.1)--(3.8) shows this is a genuine obstruction.

### 4.4 Sufficient interface and prototypes

`CRC-BASED-INTEGRAL-RELATION-CANCELLATION.md`, BIR-1--BIR-2, demands the
actual lattice and an exact augmented integral resolution.  If instantiated,
it closes (0.4).  The coordinate, principal, and Hilbert--Burch prototypes
instantiate it for their displayed finite models.  The interface and those
special cases do not establish the arbitrary-prime, jointly growing,
production-labelled theorem.

Consequently the current evidence status is:

```text
universal comparison map after an actual rho is supplied       PROVED;
necessary and sufficient kernel/image criterion                PROVED;
same-object identification in special exact prototypes         PROVED;
localized abstract relation-side isogeny                       PROVED;
complete actual rho for arbitrary p and all windows            OPEN;
kernel equality on that complete endpoint                      OPEN;
surjectivity/primitive image onto R_T^sat                       OPEN.
```

## 5. Minimal supplier and finite owner

The exact next supplier need not identify bases by inspection.  It may emit
the complete actual matrix of `rho_T` and prove:

```text
rho_T d_1=0;
ker_Q(rho_T)=im_Q(d_1);
SNF(bar(rho_T))=(1,...,1).                              (5.1)
```

The first line constructs the comparison, the second proves the kernel
condition after saturation, and the third proves primitive integral image.
Equivalently, replace the last line by a labelled integral section
`s_T:L_T->C_0/B^sat` with both composites equal to the identity.

If the last Smith factors are not all one, the honest output is a controlled
isogeny with finite defect `I_rho`, not `SATURATED-H0` identification.  Its
exponent and order are different invariants and must be assigned to the
same-object finite-owner ledger.  Saturation torsion `B^sat/B` and coordinate
index `L_T/rho(C_0)` are also different owners:

```text
boundary saturation defect:  B^sat/B;
coordinate-image defect:     L_T/rho(C_0).             (5.2)
```

They may share a prime without being charged or cancelled twice.

## Status

```text
torsion-free reflection universal property                  PROVED;
actual-coordinate lattice saturation universal property    PROVED;
canonical comparison map given rho d=0                      PROVED;
criterion ker rho=B^sat and im rho=L_T                      PROVED;
rational-exact reduction to one finite Smith cokernel        PROVED;
prime counterexample p=(2X-Y), index 2^(T(T+1)/2)           PROVED;
current all-window literal same-object identification        NOT PROVED;
CRC-1 / CommonRoyCertificate / Gate I / Schanuel             OPEN.
```

## Verification

Run

```text
python computations/t4_canonical_saturated_h0_actual_coordinate_identification.py
```

The checker verifies the two exact finite presentations of `(2X-Y)`, the
universal factorization on bounded test maps, the good and bad induced Smith
matrices, constant/evaluation compatibility of the bad lattice, and formulas
(3.7)--(3.8) through cutoff eight.  It does not claim to construct the missing
actual all-window endpoint.
