# B/R matched-core distinguished-triangle audit

Date: 2026-11-26

## Verdict

There is a canonical **formal based distinguished triangle** at every fixed
window:

```text
Cone(F_B) -> Cone(F_R) -> Cone(3:Z{halo}->Z{halo})
          -> Cone(F_B)[1].                           (1.1)
```

It is label-defined, retains the R halo, and is natural for the repaired
window maps.  Its determinant relation is exactly

```text
det Cone(F_R) det Cone(F_B)^(-1)=det Cone(3),
v_3=1.                                               (1.2)
```

Thus the desired opposite determinant parity is not conjectural at the
matched-core level: it follows from the canonical inclusion of B into R.
However, (1.1) is the mapping-cone endpoint manufactured from that inclusion;
it is **not** an embedding of the two cones in the already emitted complete
Roy/four-face endpoint.  More importantly, its halo quotient cannot carry the
actual integral degree-zero evaluation.  Therefore it does not supply the
same evaluated global endpoint required by CommonRoyCertificate.

The exact status is:

```text
fixed-window based triangle                         PROVED;
opposite determinant parity and one halo factor     PROVED;
halo retention                                      PROVED;
chain-level q-window naturality                      PROVED;
integral evaluation descending to the halo quotient IMPOSSIBLE;
embedding in the emitted full four-face endpoint    OPEN;
Gate I / Schanuel                                    OPEN.
```

## 1. The canonical triangle

Write the matched cores as

```text
P_B=(Z^n --phi--> Z^m),
A_B=(Z^n --3phi--> Z^m),
F_B=(I_n,3I_m).
```

For R, the natural target halo is a zero row in both complexes:

```text
P_R=P_B direct-sum Z{halo}[0],
A_R=A_B direct-sum Z{halo}[0],
F_R=F_B direct-sum (3:Z{halo}->Z{halo}).             (1.3)
```

Consequently the common-label inclusion gives a degreewise split exact
sequence of based complexes

```text
0 -> Cone(F_B) -> Cone(F_R)
  -> [Z{halo} --3--> Z{halo}] -> 0.                  (1.4)
```

The associated distinguished triangle is (1.1).  The quotient has no
positive homology and has `H0=Z/3`.  No nullspace basis, rational section, or
Smith-basis choice occurs.  Equation (1.4) is also the precise source of the
previous conditional determinant ratio: the condition is now discharged for
the relative matched-core endpoint itself.

This does not cancel the direct-sum endpoint.  The ordinary object
`Cone(F_B) direct-sum Cone(F_R)` still has torsion order `3^(8q+17)`.
Replacing that object by the relative cone changes the differential by adding
the common-label identity incidence.  Such a change must be supplied by the
actual global construction; it is not a determinant bookkeeping convention.

## 2. Window naturality and the halo

The inclusion squares commute with the established `q -> q+1` maps.  The old
R halo `(q+2,0,0)` becomes an ordinary common target row at the next window.
Hence its induced map on the quotient in (1.4) is

```text
Z/3{halo_q} -> Z/3{halo_(q+1)},     x |-> 0.         (2.1)
```

Thus (1.1) is a natural triangle of complexes, but its quotient system is not
an inclusion system of persistent halo classes.  This is forced by the
label-faithful transition; making (2.1) the identity would duplicate the row
which has become common and would break the B/R inclusion square.

## 3. Minimal evaluation obstruction

Let `epsilon_B` and `epsilon_R` be the actual target evaluation rows.  On the
common block,

```text
epsilon_R i_0=epsilon_B.                            (3.1)
```

The row `epsilon_B` is primitive: its constant coordinate is `1`.  If an
integral row `epsilon_halo` on the quotient made the ordinary quotient map
evaluation-compatible, then

```text
epsilon_R=epsilon_halo pi,
epsilon_R i_0=epsilon_halo pi i_0=0,                 (3.2)
```

contradicting (3.1).  Therefore the actual evaluation does not descend to the
halo quotient, over `Z` or modulo `3`.  The fact that the isolated halo weight
`3^(q+2)` is zero modulo three is weaker: it is the restriction to a chosen
halo coordinate, not a quotient functional induced from `epsilon_R`.

There is an augmented workaround: keep both evaluators and cone the identity
map on the evaluation target as well.  That appends `Cone(id_Z)`, a based
contractible pair, and preserves a triangle in the category of augmented
objects.  But its quotient evaluation is contractible/zero; it is not the
ordinary degree-zero row used to define the final cyclic CommonRoy consumer.

This is the minimal obstruction.  Ordinary `K_0(Z)` does not detect it: all
three cone complexes have Euler rank zero.  The relative determinant category
detects the remaining factor `3`, while the degree-zero consumer detects the
primitive common evaluation which was shifted into inverse parity.

## 4. Why the current four-face totalization does not close the gap

The emitted four-face complex has unit lower/upper face pairs and contracts to
one constant in degree zero.  Tensor totalization preserves the degree of the
relation/production factor.  It contains no emitted incidence

```text
I_m : common B target in degree d+1
   -> common R target in degree d                    (4.1)
```

whose cone is (1.4).  The B and R matched comparison cones are not based
subcomplexes of the existing `144 x 1164` endpoint, and the four named
multiplier/jet face pivots do not identify them.  Alternating signs make the
total differential square to zero but do not create (4.1).

Hence the formal relative endpoint cannot be substituted for the actual
direct endpoint.  Doing so would change its homology from the full direct
3-primary kernel to one `Z/3`, and would remove the primitive evaluation row
from degree zero.

## 5. Next minimal supplier

The smallest supplier capable of promoting (1.1) is an **evaluated relative
face-incidence theorem** on the actual all-window endpoint.  It must emit:

1. based embeddings of `Cone(F_R)` in degree `d` and `Cone(F_B)` in degree
   `d+1` of one full endpoint;
2. the literal identity incidence (4.1) on every common label and no other
   unowned incidence;
3. the R halo as the sole quotient coordinate, with the zero quotient
   transition (2.1);
4. an explicit evaluation homotopy/augmented evaluator explaining where the
   primitive common row goes;
5. a theorem that the final finite consumer uses this relative augmented
   object, rather than the ordinary degree-zero evaluation quotient.

Without item 4, integral evaluation descent is impossible by (3.1)-(3.2).
Without item 5, the construction proves only a determinant-line ratio and
cannot replace the same-matrix Smith/evaluation consumer.  If the final
consumer must remain an ordinary degree-zero evaluation row, the admissible
route is instead to retain and pay the full direct kernel; its cost is already
subcritical.

## Verification

Run

```text
python computations/t4_br_distinguished_triangle_audit.py
```

The checker constructs (1.4) for `q=1,...,6`, checks all chain squares, the
one-factor determinant quotient, the repaired `q=1 -> q=2` naturality square,
the zero halo-quotient transition, and the primitive evaluation obstruction.
It emits `T4_BR_DISTINGUISHED_TRIANGLE_AUDIT=PASS` and does not claim the
missing full-endpoint embedding, Gate I, or Schanuel's conjecture.
