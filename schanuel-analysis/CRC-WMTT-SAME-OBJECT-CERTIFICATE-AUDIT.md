# CommonRoyCertificate audit on one non-coordinate WMTT object

Date: 2026-11-25

## 1. Result and boundary

This note tests whether the proved WMTT relation machinery can be attached
to a CommonRoyCertificate without silently changing the integral map.  It
uses the non-coordinate weighted monic triangular prime

```text
p=(V-U^2) in Z[U,V],       wt(U,V)=(1,2).             (1.1)
```

On the existing finite one-axis Roy/Macaulay target, the checker constructs
one literal reduced matrix

```text
Phi_W=rho Phi_free : Z^8 -> Z^7                       (1.2)
```

and computes the primitive constant, rank-one quotient, finite Smith
generator, evaluation functional, and a prototype Euclidean Gram quotient
from (1.2).  Thus the WMTT relation layer and the algebraic
CommonRoyCertificate square coexist on one object in this example.

This is not a full Gate I certificate.  In particular, it proves neither
the all-parameter T2 metric estimate nor Roy smallness.  A finite evaluation
identity is not an asymptotic small-value bound.

## 2. One exact relation complex

The ambient target basis of the existing finite prototype is

```text
1,U,V,U^2,UV,V^2,U^2V,UV^2,V^3.
```

Normal form modulo (1.1) sends `U^a V^b` to `U^(a+2b)`.  Its image has the
basis `1,U,...,U^6`; the two relation columns are

```text
g=V-U^2,             Vg=V^2-U^2V.                   (2.1)
```

If `rho:Z^9->Z^7` is normal form and `sigma:Z^7->Z^9` chooses one monomial
above every normal degree, exact integer arithmetic gives

```text
rho d_rel=0,       rho sigma=1,
abs(det[sigma|d_rel])=1.                             (2.2)
```

Hence this finite relation sequence is split exact over `Z`, every nonzero
Smith factor is one, and the constant is a primitive direct summand.  This
is the concrete WMTT realization of IFA-1, IFA-2, IFA-4 and IFA-5 on the
chosen target.

The weighted Euler field

```text
E=U partial_U+2V partial_V
```

satisfies `E(g)=2g` and `E(Vg)=4Vg`.  Therefore its literal matrices obey

```text
rho E_P=E_R rho,       E_P d_rel=d_rel diag(2,4).    (2.3)
```

This is the explicit based polynomial connection required by WMTT/IFA-3
and by the quantitative lower-lift stencil audit.  In this example the
relation contribution to the finite divisor is exactly one.

## 3. CRC-1 through CRC-5 on the same matrix

Every calculation below uses `Phi_W` in (1.2).

Deleting its constant row gives a rank-six matrix `B`; adjoining the
constant row gives a rank-seven matrix `A`.  The exact ranks are

```text
rank Phi_W=7,       rank ker(Phi_W)=1,
rank Phi_W^(-1)(Q*1)=2,
rank_Q(Phi_W^(-1)(Q*1)/ker(Phi_W))=1.                (3.1)
```

The determinantal divisors are

```text
Delta_6(B)=1584,       Delta_7(A)=1584,
a=Delta_7(A)/Delta_6(B)=1.                           (3.2)
```

Two primitive integral constant-line vectors have images `-1319*1` and
`-3066*1`.  Their image gcd is one, and an explicit Bezout combination maps
to `1`.  Together with the primitive kernel vector it spans the two rational
directions in the constant-line preimage.  Thus (3.1)--(3.2) prove on this
one object:

```text
CRC-1  one based integral map                         closed in the instance;
CRC-2  primitive constant class                       closed in the instance;
CRC-3  rank-one quotient                              closed in the instance.
```

At the relation point `(U,V)=(2,4)`, ambient and normal-form evaluation
satisfy

```text
epsilon_R rho=epsilon_P,       epsilon_P d_rel=0,
epsilon_R(1)=1.                                      (3.3)
```

Putting `lambda=epsilon_R Phi_W`, the checker verifies that `lambda` kills
the source kernel and sends the oriented generator to `a=1`.  Consequently

```text
CRC-4  evaluation on the same saturated target       closed in the instance;
CRC-5  relation/boundary and source-kernel descent    closed in the instance.
```

## 4. Exact split between CRC-6 and CRC-7

The columns of `Phi_free` are the existing finite orbit-jet generators and
their displayed multipliers.  Because `Phi_W=rho Phi_free`, (3.3) proves
entrywise

```text
epsilon_R Phi_W=epsilon_P Phi_free.                  (4.1)
```

Thus the **column identification** part of CRC-6 survives this WMTT
relation quotient.  What is not proved is that these values, for the actual
large `(A,B,N)` construction and the required algebraic input, obey the T2
Roy-small estimate.  The present finite matrix was not constructed from
Waldschmidt's asymptotic `P_N`.  Therefore:

```text
CRC-6a evaluation equals the displayed column values     proved here;
CRC-6b all-parameter Roy smallness                        open (T2).
```

The relation Smith ledger in CRC-7 is exact: (2.2) gives `D_rel=1`, and
the positive generator in (3.2) comes from the same `Phi_W`.  For diagnostic
purposes the checker also computes, from the rows of that same matrix,

```text
covol_Euclidean(Q)^2=13288342/959402501.              (4.2)
```

Equation (4.2) proves same-object Gram bookkeeping for the finite prototype.
It does not identify the Euclidean row metric with the actual weighted T2
metric, nor prove a subcritical all-parameter pullback bound.  Hence:

```text
CRC-7a WMTT relation Smith / finite divisor              proved here;
CRC-7b prototype Gram computed on the same Phi_W          proved here;
CRC-7c actual T2 weighted metric and global height        open (T2/interface).
```

## 5. What WMTT genuinely removes

For this class the relation side no longer causes an ambiguity:

1. normal form is saturated and integral;
2. the constant has a unit lift;
3. the tangent connection is a literal bounded-stencil chain lift;
4. adjacent complete weight strands add no relation torsion;
5. evaluation is the same chain augmentation;
6. the relation finite divisor is one.

These facts rule out a relation-rank determinant, an extra saturation
denominator, or a second evaluation functional in this instance.  They are
relative stability facts: they preserve a relation-free endpoint package
but do not manufacture that package.

## 6. Remaining Gate I suppliers

The example isolates the unresolved obligations without attributing them to
the WMTT relation complex:

```text
relation-free actual four-face endpoint C_N              still required;
same-object comparison with the actual T2 metric          still required;
uniform rank-one/nonzero quotient for all large N         still required;
Roy-small column estimate in the same normalization       still required;
subcritical Gram distortion for the actual chain map      still required.
```

In the controlled-isogeny formulation, WMTT gives a unit relation factor
and a bounded local connection stencil, but the actual extension block
`C_N` and its evaluation-preserving null-homotopy must still be emitted by
the relation-free four-face/T2 comparison.  No finite calculation here can
replace that global construction.

Therefore the precise status is

```text
WMTT_RELATION_CRC_1_TO_5_INSTANCE=PROVED
WMTT_RELATION_FINITE_DIVISOR_INSTANCE=1
FINITE_COLUMN_EVALUATION_IDENTITY=PROVED
ACTUAL_T2_GLOBAL_METRIC=OPEN
ROY_SMALLNESS_ON_SAME_CERTIFICATE=OPEN
GATE_I=OPEN
SCHANUEL=NOT_CLAIMED
```

## 7. Checker

Run

```text
python computations/crc_wmtt_same_object_certificate.py
```

It uses exact integer/rational arithmetic and reports the two global T2
fields and Gate I as false rather than inferring them from the prototype.
