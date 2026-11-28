# T4 q=1 Gamma, two-node, and T2 rank-two consumer audit

Date: 2026-11-27

## 1. Verdict

At `q=1`, the fixed nodes `{3,6}` give an exact rank-two evaluation on the
actual grade coordinates `E_0,E_1`.  The two finite post-frame T2 Pluecker
lines at `B=5,6` also give an exact primitive rank-two lattice and a positive
standard Gram when placed in the common coordinate lattice
`Lambda^2 Z^10`.

These two facts do **not** compose into one actual T2 weighted consumer.
There are two independent type obstructions:

1. the two free generators of the `q=1` primitive Gamma cone are the top
   colour rows `(2,0,0),(2,1,0)`, not the actual grade labels `E_0,E_1`;
   no based chain map identifies these two rank-two lattices;
2. `p_5^prim` and `p_6^prim` belong to the distinct actual T2 packets
   `B=5` and `B=6`.  A fixed-`B` T2 exterior consumer has one Pluecker line
   and therefore rank one.  Putting the two lines in one ambient coordinate
   matrix is a cross-parameter construction, not an emitted same-object
   T2 chain or weighted metric.

The formal rank-two construction is nevertheless useful because it isolates
the exact remaining interface.  Its finite Smith cost is zero and its
standard Gram is positive.  The failure is ownership and weighted typing,
not finite-dimensional linear algebra.

```text
Q1_GAMMA_BOUNDARY_SMITH: ALL_UNITS
Q1_GAMMA_FREE_QUOTIENT_RANK: TWO
TWO_NODE_3_6_EVALUATION_SMITH: (1,3)
ACTUAL_3I2_THEN_TWO_NODE_SMITH: (3,9)
FORMAL_P5_P6_PLUCKER_MAP_SMITH: (1,1)
FORMAL_P5_P6_STANDARD_GRAM: POSITIVE_DEFINITE
FIXED_B_ACTUAL_T2_LINE_CONSUMER_RANK: ONE
Q1_GAMMA_TO_ACTUAL_GRADE_MAP: NOT_CONSTRUCTED
P5_P6_SAME_ACTUAL_T2_WEIGHTED_OBJECT: FALSE
TWO_NODE_TO_ACTUAL_T2_WEIGHTED_CONSUMER: NOT_CONSTRUCTED
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

## 2. The three rank-two lattices are not the same object

For the primitive Gamma cone at `q=1`, the augmented boundary

```text
d_1^Gamma: Z^13 -> Z^15
```

has thirteen unit Smith factors and cokernel

```text
coker d_1^Gamma
 =Z[(2,0,0)] direct-sum Z[(2,1,0)].                    (2.1)
```

These are two newly declared mapping-cone top-colour cells.

The actual growing T4 packet uses a different based lattice

```text
Y_2=Z<E_0,E_1>,       M_1|Z<z_0,z_1>=3I_2.            (2.2)
```

Here the labels distinguish production grades zero and one inside the
constant four-face component.  Equality of the ranks in (2.1) and (2.2)
does not identify them.  In particular, the primitive Gamma report emits no
map

```text
coker d_1^Gamma -> Y_2                              (2.3)
```

intertwining its adjacent chain continuation, the actual production map,
the constant orientation, and evaluation.

Finally, for each fixed actual T2 parameter `B`, the post-frame divided-square
map has image

```text
im L_B^sat=Z p_B^prim,                               (2.4)
```

a single Pluecker line.  Its exterior-chain consumer is line-to-line-to-
scalar.  Thus no fixed `B` can receive two independent columns from either
(2.1) or (2.2).

## 3. Exact two-node Smith calculation

On `Y_2`, evaluation at the two fixed nodes has matrix

```text
C_(3,6)= [1 3]
          [1 6].                                      (3.1)
```

It has determinant three and Smith form

```text
SNF(C_(3,6))=(1,3).                                   (3.2)
```

Combining (3.1) with (2.2) gives

```text
C_(3,6) M_1 = [3  9]
                [3 18],
SNF(C_(3,6)M_1)=(3,9),       det=27.                 (3.3)
```

Thus the two-node map really has rank two.  It is the smallest possible
linear-algebra repair of the rank-one node-3 evaluation.

Its determinant ledger is also exact.  The production block contributes
`v_3(det 3I_2)=2`, which is its own Smith index.  Returning from the two
node values to the grade coefficients uses

```text
C_(3,6)^(-1)=1/3 [ 6 -3]
                       [-1  1],                       (3.4)
```

so the Vandermonde return costs one further factor three, once.  Hence all
three units in `v_3(27)=3` are already owned:

```text
two by the production Smith block;
one by the two-node return determinant.
```

If the determinant 27 is retained rather than inverted, it defines a new
two-node resultant integer.  It is not the old rank-one certificate `a_1=3`
and needs its own nonzero, smallness, product-formula, and endpoint-return
theorems.

## 4. Minimal formal rank-two T2 map

Let `p_5^prim,p_6^prim` be the two exact saturated Pluecker vectors from the
finite post-frame packets and put

```text
P_56=[p_5^prim p_6^prim]:Z^2 -> Lambda^2 Z^10.        (4.1)
```

Exact integer reduction gives

```text
rank P_56=2,
SNF(P_56)=(1,1).                                      (4.2)
```

In particular its image is a primitive rank-two sublattice; adjoining the
second line creates no finite Smith cost.  The standard pullback Gram is

```text
G_56=P_56^T P_56
    =[a b]
     [b c],                                           (4.3)
```

where

```text
a=1970637420437202136216734377454772117045692705263878056519470987293350288801449836940935080622,
b=314642056294543790510727828552214107843688572730903352940337879622299301324093777243189728069610024824550258832,
c=51581069427454649781078189759899132651530955466648768926238531399248797291317537615544302848104903132101349547296080860569062285.
```

Since `P_56` has rank two,

```text
det G_56
 =sum_(i<j) det(P_56[{i,j},:])^2 >0.                  (4.4)
```

Thus (4.3) is an exact positive-definite rank-two Gram.  Equations
(3.1) and (4.1) give the formal outer map

```text
Y_2 --C_(3,6)--> Z^2 --P_56--> Lambda^2 Z^10.         (4.5)
```

The composite has rank two, and the second arrow has unit Smith data.

Equation (4.5) is deliberately called formal.  Its first output coordinate
is assigned to the `B=5` Pluecker line and its second to the `B=6` line.
There is no single value of the actual T2 parameter `B` for which both
columns are fibres of one chain.  Nor is (4.3) the all-parity weighted
falling/Birkhoff Gram: it is the standard Euclidean pullback on two finite
post-frame coordinate vectors.

## 5. Positivity, height, and once-paid ledger

The complete finite ledger is:

| Object | Smith/return cost | Positivity | Height |
|---|---:|---|---|
| `q=1` Gamma boundary | zero; all factors unit | not a T2 Gram | entries at most 2 in continuation |
| actual production `3I_2` | `3^2`, owned by production | nonzero determinant | constant |
| node matrix `C_(3,6)` | determinant/return `3`, once | full rank | entries at most 6 |
| `P_56` | zero; Smith `(1,1)` | `G_56>0` | fixed finite packet, hence `O(1)` |
| actual fixed-`B` T2 consumer | one line only | positive on that line | existing finite bound |

At `q=1`, every displayed coefficient and inverse denominator is fixed, so
the logarithmic height is `O(1)` in the Roy cutoff.  More generally, keeping
nodes `3,6` while evaluating grades through `q` gives `O(q)` logarithmic
height from the powers `6^s`; that fact alone does not supply the missing
weighted bridge.

The once-paid accounting is therefore unambiguous:

```text
production index 3^2: paid once;
two-node Vandermonde index 3: paid once if coefficients are recovered;
P_56 saturation: no charge;
standard Gram: archimedean size charged once, but not reusable as the
               missing actual weighted T2 Gram.
```

There is no positive post-Smith theta gain in (4.5).  Its value is that it
proves the finite rank, Smith, positivity, and height requirements can all be
met after forgetting the same-object parameter.  The sole remaining failure
cannot be repaired by another basis change.

## 6. Minimal missing provider

A successful replacement must emit one record

```text
TwoNodeGammaT2Consumer(q=1,nodes={3,6},B_*):
  gamma_to_grades   a based chain map from (2.1) to (2.2);
  one_t2_object     one actual T2 endpoint key B_*;
  rank_two_image    two independent Pluecker directions in that endpoint;
  weighted_gram     the actual weighted Gram, positive on those directions;
  node_return       (3.4), charged once, or a new resultant certificate;
  endpoint_return   one chain/evaluation/constant-compatible return;
  owner_ledger      production, node, saturation and metric charges disjoint.
```

The current T2 line consumer fails `rank_two_image`; the cross-packet
construction (4.5) fails `one_t2_object`; and the Gamma/two-node composition
fails `gamma_to_grades`.  Therefore the requested connection is not present
in the existing corpus.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_q1_gamma_two_node_t2_rank2_consumer.py
```

The checker constructs only the `q=1` Gamma matrix, two `45 x 1` Pluecker
vectors, and `2 x 2` Gram/evaluation matrices.  It verifies every Smith,
rank, positivity, height, and once-paid statement above without building a
large totalization.

The excluded Masullo manuscript is not used, cited, or mined.
