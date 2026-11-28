# Minimal q=1 audit of `TwoNodeDiscreteRoyConsumer(3,6)`

Date: 2026-11-27

## 1. Verdict

The minimal two-node finite model exists and is completely explicit.  On the
rank-two target packet with basis `(E_0,E_1)`, coefficient evaluation at the
nodes `3` and `6` is

```text
V_(3,6) = [1  3]
          [1  6].                                      (1.1)
```

Its determinant is three, equal up to sign to
`Res(T-3,T-6)`, and its Smith form is `(1,3)`.  The literal actual `q=1`
endpoint contains primitive source vectors `(z_0,z_1)` satisfying

```text
M_1[z_0 z_1]=3[E_0 E_1].                               (1.2)
```

Consequently the two algebraic evaluation rows on the actual packet give

```text
A_(3,6)=V_(3,6) 3I_2
       =[3   9]
        [3  18].                                       (1.3)
```

Exactly:

```text
det A_(3,6)=27,
SNF(A_(3,6))=(3,9),
gcd(entries)=3,
gcd(maximal minors)=27.                                (1.4)
```

Thus the individual origin-collision primes two and five disappear from the
joint finite packet: (1.3) is invertible modulo both.  The sole residual
prime is three.  At three the raw nodes coalesce, `rank(V)=1`, while the
actual factor `3I_2` makes `rank(A)=0`; the actual cokernel is

```text
Z/3Z direct-sum Z/9Z.                                  (1.5)
```

Returning from node values to coefficient coordinates has exact minimum
denominator three.  Integrally,

```text
adj(V_(3,6)) A_(3,6)=9 I_2.                            (1.6)
```

Rational interpolation divides the determinant by the resultant factor
three and returns the underlying `3I_2`, whose determinant is nine.  Hence
the node-separation factor in `27` is a return index, not a free additional
multiplicity gain.

This closes the finite raw and literal-matrix parts of the `q=1` candidate.
It does not construct an actual two-node Common--Roy consumer.  The current
record declares analytic smallness, finite ownership, and the weighted
metric only for the scalar row at node `3`.  Although the row at `6` exists
on the literal coefficient endpoint and belongs to the same raw discrete
orbit, no theorem yet identifies it through arbitrary relation descent and
the same weighted product-formula object.

```text
RAW_SAME_ORBIT_NODES_3_6: EXACT
RAW_Q1_CRT_MATRIX: V_(3,6)
RAW_RESULTANT_AND_RETURN_INDEX: 3
LITERAL_ACTUAL_Q1_TWO_ROW_MATRIX: 3 V_(3,6)
LITERAL_ACTUAL_Q1_SMITH: (3,9)
JOINT_ORIGIN_PRIMES_2_AND_5: REMOVED
SOLE_FINITE_PACKET_PRIME: 3
MINIMAL_INTERPOLATION_DENOMINATOR: 3
SAME_RELATION_FORMAL_DESCENT: EXACT BEFORE ENDPOINT IDENTIFICATION
NODE_6_ACTUAL_COMMONROY_ANALYTIC_ROW: OPEN
TWO_NODE_WEIGHTED_PRODUCT_FORMULA_OWNER: OPEN
TWO_NODE_DISCRETE_ROY_CONSUMER_Q1: FINITE MODEL ONLY
GATE I: OPEN
SCHANUEL PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. Raw same-orbit and same-relation object

Let

```text
D=partial_Z+W partial_W,
T_U P(Z,W)=P(Z+U,2W).
```

Before specialization,

```text
D T_U = T_U D.                                         (2.1)
```

Starting at `(Z,W)=(V,3)` gives

```text
(T_U D^hP)(V,3)=(D^hP)(U+V,6).                         (2.2)
```

Therefore the two raw rows

```text
Q_(0,h)=(D^hP)(V,3),
Q_(1,h)=(D^hP)(U+V,6)                                  (2.3)
```

use the same auxiliary polynomial.  For any fixed relation `G(U,V)`, both
are then reduced in the same quotient

```text
A_G=Z[U,V]/(G).                                        (2.4)
```

No second relation, separately selected auxiliary polynomial, or continuous
derivation after specialization is introduced.  This is the correct raw
same-object meaning.

Equation (2.2) also identifies the second row with one legal discrete step
in the exponential grid.  It does **not** by itself prove the analytic bound
needed downstream: that bound must be attached to the selected `P_N`, the
allowed grid box, the arbitrary relation descent, and the exact endpoint
norm in one record.  This audit deliberately does not assert that missing
field.

## 3. Rank-two determinant and resultant

For a polynomial of coefficient degree at most one,

```text
R(T)=a_0+a_1T,
```

the two evaluations are (1.1).  Hence

```text
det V_(3,6)=6-3=3.                                     (3.1)
```

Equivalently, the two node ideals `(T-3)` and `(T-6)` have resultant

```text
|Res(T-3,T-6)|=3.                                      (3.2)
```

The raw determinantal contents are

```text
Delta_1(V)=gcd(entries)=1,
Delta_2(V)=|det V|=3,
SNF(V)=(1,3).                                          (3.3)
```

Thus two-node evaluation is injective over `Q` but not a unimodular integral
coordinate change.  The index is already present before the actual endpoint
factor is included.

The literal actual `q=1` production/four-face endpoint has the proved based
identity (1.2).  Stacking its two already defined algebraic coefficient rows
gives exactly (1.3), not merely a rank-equivalent model.  Multiplying the
Smith factors in (3.3) by the scalar three yields

```text
SNF(3V)=(3,9),                                         (3.4)
```

with determinantal contents `(Delta_1,Delta_2)=(3,27)`.

By contrast, the currently declared scalar Common--Roy row is only

```text
lambda_3 M_1[z_0 z_1]=[3,9],                           (3.5)
```

whose Smith list is `(3)` and whose rank is one.  Equation (1.3) is a real
rank-two enlargement of the finite endpoint consumer.

## 4. Complete finite-residue classification

The raw node ideals meet at a residual point over `F_p` exactly when

```text
3 congruent to 6 modulo p.                             (4.1)
```

Thus the complete closed-point classification of the degree-one CRT model is:

| Prime | `rank(V mod p)` | `rank(3V mod p)` | Meaning |
| --- | ---: | ---: | --- |
| `p=3` | 1 | 0 | nodes coalesce; actual scalar factor also vanishes |
| `p!=3` | 2 | 2 | raw and actual maps are invertible |

This statement remains true over every finite extension of `F_p`, because a
nonzero `2 x 2` determinant remains nonzero after scalar extension.  It
therefore covers all residual closed points of this finite degree-one node
scheme, not only rational residue values.

In particular:

```text
p=2: node 3 has the origin collision, but the joint matrix is invertible;
p=5: node 6 has the origin collision, but the joint matrix is invertible.
```

At `p=3`, the raw Smith factor `3` records the node collision.  The actual
Smith factors `(3,9)` give

```text
v_3(det A)=3,
coker A=(Z/3) direct-sum (Z/9).                        (4.2)
```

The first unit of valuation is the interpolation/resultant index; the other
two are the determinant valuation of `3I_2`.  These three units cannot all be
called simulated multiplicity if the construction later returns to the
coefficient endpoint.

This classification concerns the selected rank-two packet.  For a general
tuple of origin-filtered output polynomials, excluding all common residue
points still requires the row-inclusion/resultant test from
`T4-ORIGIN-FILTERED-MULTINODE-LOCAL-ADMISSIBILITY-AUDIT.md`.

## 5. Exact return cost

The inverse of (1.1) is

```text
V^(-1)=(1/3) [ 6  -3]
               [-1   1].                               (5.1)
```

Its minimum common denominator is three; no integral inverse exists because
`det V=3`.  Applying it rationally gives

```text
V^(-1)(3V)=3I_2.                                       (5.2)
```

On determinant lines, (5.2) changes `27` to `9`, paying exactly the factor
three in (3.2).  If division is forbidden, the integral adjugate identity is
(1.6), so the returned coefficient packet is `9I_2`, an additional
three-isogeny relative to `3I_2`.

Accordingly there are two honest consumer choices:

1. **Return to the coefficient packet.** Charge denominator/resultant `3`
   once and retain determinant `9`.  This is the already known rank-two
   determinant of `3I_2`, not a new factor `27`.
2. **Keep the node determinant.** Use `27` as a new resultant certificate,
   retain Smith type `(3,9)`, and build a product-formula/metric consumer that
   never silently divides by the return index.

Neither choice returns the old rank-one Common--Roy integer `a_1=3` while
preserving rank two.  Collapsing to (3.5) kills the second exterior power.

All costs in this fixed `q=1` model are constants (`log 3`, `log 6`, and
`log 27`).  This proves finite affordability only.  It cannot be extrapolated
to a growing-node or growing-rank family without a new height theorem.

## 6. Raw versus actual Common--Roy status

The exact ownership boundary is:

| Field | Raw same-orbit | Literal actual finite endpoint | Declared Common--Roy consumer |
| --- | --- | --- | --- |
| same `P_N` | yes by (2.2) | source packet is literal | only node `3` is attached analytically |
| same relation quotient | yes by (2.4) | not contradicted by finite rows | arbitrary-relation two-row intertwining open |
| two evaluation rows | analytic formulas `3,6` | both coefficient rows exist | only `lambda_3` declared |
| rank-two determinant | `det V=3` | `det(3V)=27` | no rank-two owner |
| joint Smith/content | `(1,3)` | `(3,9)` | current scalar content `3` |
| weighted metric | not supplied | not supplied by integer matrix | scalar node-3 metric only |
| product-formula integer | candidate resultant | finite integer `27` | no same-object certificate |

The missing minimal bridge is therefore not more finite linear algebra.  It
is a typed record proving that the node-6 row in (2.3):

1. survives the same arbitrary relation descent as node 3;
2. is Roy-small for the same selected `P_N` with the required norm;
3. maps to the literal row used in (1.3);
4. shares one finite owner with Smith type `(3,9)`;
5. carries a positive rank-two weighted metric and a nonzero determinant;
6. chooses one of the return alternatives in Section 5 and pays it once.

Until those fields are supplied, `TwoNodeDiscreteRoyConsumer(3,6)` is a
finite exact candidate, not an instantiated Common--Roy endpoint.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_two_node_discrete_roy_consumer_q1.py
```

The checker verifies `D T_U=T_U D` on the finite model, same-relation
specialization, the raw CRT/resultant and Smith form, every finite-prime rank
case, the minimum return denominator, and the literal actual `q=1` identity
`3V_(3,6)` rebuilt from the existing endpoint matrix.
