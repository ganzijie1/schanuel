# CRC-1 canonical saturation, primitive augmentation, and adjacent returned faces

Date: 2026-11-26

## 1. Scope and quantifiers

Fix the outer datum

```text
(ell,z,p,theta,N,P_N)
```

and one finite based forward-closed endpoint complex built from that same selected
`P_N`.  This note proves statements about its displayed integer boundary matrix.  It
does not identify that matrix with the still-missing universal actual filtered
coordinate lattice of `p`.

For the adjacent statement, additionally fix the same input polynomial, relation
model, ambient labelled differential, and two finite initial windows `U subset U'`.
No comparison is made between independently selected Waldschmidt polynomials
`P_N` and `P_(N+1)`.

## 2. Canonical saturated H0 theorem

Let `C_1,C_0` be finite free abelian groups with fixed bases and let

```text
d:C_1 -> C_0,                 B=im(d),
B^sat=(B tensor Q) intersect C_0,
H_0=C_0/B.                                                     (2.1)
```

Then there are canonical identifications

```text
tors(H_0)=B^sat/B,
H_0/tors(H_0)=C_0/B^sat.                                      (2.2)
```

The right side is a finite free abelian group.  Thus every fixed finite endpoint has
a canonical torsion-free reflection, obtained by saturating the boundary image in
the actual displayed target basis.

**Proof.**  A class `x+B` is torsion exactly when `n x` lies in `B` for some
nonzero integer `n`, which is exactly `x in B^sat`.  This proves the first identity
and the second follows by the third isomorphism theorem.  The quotient by a
saturated subgroup of a finite free abelian group is torsion-free and finitely
generated, hence free. `square`

This closes the algebraic construction called
`CANONICAL-TORSION-FREE-H0`.  It does not close CRC-1 `SATURATED-H0`, because the
latter also requires a same-object theorem identifying (2.2) with the actual
saturated filtered coordinate lattice of the relation prime.

## 3. Primitive constant from an integral augmentation

Assume the same endpoint carries an integral augmentation and a labelled constant

```text
epsilon:C_0 -> Z,       c in C_0,
epsilon d=0,            epsilon(c)=1.                         (3.1)
```

Because `Z` is torsion-free, `epsilon` kills `B^sat`: if `n x` lies in `B`, then
`n epsilon(x)=0`, so `epsilon(x)=0`.  It therefore descends to

```text
epsilon_sat:C_0/B^sat -> Z,       epsilon_sat([c])=1.         (3.2)
```

The map `n -> n[c]` is a section of (3.2).  Consequently

```text
C_0/B^sat = Z[c] direct-sum ker(epsilon_sat),                 (3.3)
```

and `[c]` is primitive and nonzero in the canonical saturated `H_0`.

This is a uniform theorem for every integer endpoint satisfying (3.1), not an
extrapolation from `Phi_actual`.  It closes the strict implication

```text
ACTUAL-INTEGRAL-AUGMENTATION => PRIMITIVE-CONSTANT.            (3.4)
```

The premise in capitals remains open for the complete actual signed differential:
the existing documents do not yet emit every differential block and verify
`epsilon d=0` on that one all-window object.

## 4. The unique local saturation owner

Let the nonzero Smith factors of `d` be

```text
s_1 | s_2 | ... | s_r.                                       (4.1)
```

In Smith coordinates,

```text
B^sat/B = direct-sum_(i=1)^r Z/s_i Z,
|B^sat/B|=product_i s_i,
exp(B^sat/B)=s_r                                               (4.2)
```

with exponent `1` when `r=0`.  Define

```text
D_sat(d)=exp(B^sat/B).                                        (4.3)
```

This is the canonical unique owner of the finite cost created specifically by
replacing `B` with `B^sat`.  It is computed from the same endpoint matrix and must
not be charged again after passing to `C_0/B^sat`.  Under (3.1), the constant line
in (3.3) has saturation cost exactly `1`; `D_sat(d)` acts only on the transverse
torsion removed in (2.2).

The exponent, index, and determinant are not interchangeable.  The exponent is
`s_r`, while the saturation index is `product s_i`.  This theorem does not assign
factorial, Euler-selector, relation-model, evaluation, or returned-face
denominators; those require their own typed origins before CRC-1 `FINITE-OWNER` can
close globally.

## 5. Monotone forward closure and returned-face block

Use the finite-support bounded complex of
`CRC1-FINITE-FORWARD-CLOSURE-THEOREM.md`.  Let `W(U)` denote its descending forward
closure.  If the initial windows are nested degreewise,

```text
U_i subset U'_i for every i,                                  (5.1)
```

then the recursion defining the closure gives

```text
W_i(U) subset W_i(U') for every i.                            (5.2)
```

This follows by descending induction because support of a map is monotone under
inclusion.  Hence the smaller closure is a literal based subcomplex of the larger
closure.  Choose the degreewise basis complement

```text
C'_i=C_i direct-sum H_i.                                      (5.3)
```

Since `C` is a subcomplex, the larger differential has the exact block form

```text
d'_i = [ d_i   R_i ]
       [  0    h_i ],                                         (5.4)
```

where `R_i:H_i -> C_(i-1)` is the returned-face block.  The identity `(d')^2=0`
is equivalent to

```text
d_(i-1) R_i + R_(i-1) h_i=0,       h_(i-1)h_i=0.              (5.5)
```

Thus `H=C'/C` is a based quotient complex, but the coordinate projection
`C' -> C` is a chain map if and only if every `R_i=0`.  Forward closure alone does
not prove this vanishing.  In fact, a newly added source cell can have one old and
one new target face, producing `R_i != 0`.

This closes the strict adjacent subfield

```text
NESTED-FORWARD-CLOSURE + EXPLICIT-RETURNED-FACE-DECOMPOSITION. (5.6)
```

It does not close CRC-1 `ADJACENT-BULK`: a `Cone(id)` or norm-one cancellation still
requires an actual theorem controlling or cancelling `R_i` while preserving the
augmentation, evaluation functional, metric, and finite owner.

## 6. Exact no-go boundaries

1. `C_0/im(d)` need not be saturated.  It is saturated exactly when every nonzero
   Smith factor is `1`.
2. `epsilon(c)=1` is insufficient without `epsilon d=0`; otherwise the augmentation
   does not descend to homology or its saturation.
3. A degreewise common based summand is not a common chain summand.  The projection
   is a chain map exactly when the returned-face block `R` vanishes.
4. A nested-window theorem for fixed `(P_N,p)` gives no map between independently
   selected `P_N` and `P_(N+1)`.
5. `D_sat(d)` owns only saturation torsion.  It cannot absorb unrelated relation,
   factorial, evaluation, metric, or Roy-halo costs by name or numerical equality.

## 7. CRC-1 status after this theorem

```text
CANONICAL-TORSION-FREE-H0                                  CLOSED;
actual-coordinate identification for SATURATED-H0         OPEN;
augmentation-implies-primitive theorem                     CLOSED;
actual full-differential augmentation premise              OPEN;
local saturation Smith owner                               CLOSED;
global FINITE-OWNER ledger                                 OPEN;
nested closure and returned-face decomposition              CLOSED;
returned-face cancellation / ADJACENT-BULK                 OPEN;
CRC-1 / CommonRoyCertificate / Gate I                      OPEN.
```

The point is to reduce three CRC-1 fields to explicit, checkable remaining
interfaces without widening a finite prototype's quantifiers.

## 8. Machine check

`computations/crc1_canonical_saturation_primitive_adjacency.py` verifies exact
Smith/saturation/augmentation examples, exhaustive diagonal Smith packets in a
bounded range, monotonicity of a nontrivial forward closure, a nonzero returned-face
block, and failure of the coordinate projection to be a chain map.  The uniform
claims are proved above; bounded computation is regression evidence only.

