# Newton frequency operators and the boundary commutator

## 1. Frequency multiplication is a first-order Newton operator

Put

```text
w=exp(tz)-1.                                    (1.1)
```

The order-`c` forward-difference column is `w^c`.  Since

```text
(1+w)^k=exp(ktz),                               (1.2)
```

frequency multiplication by `k` is represented on the Newton polynomial
space by

```text
delta_w=(1+w) partial_w.                        (1.3)
```

Indeed,

```text
delta_w(w^c)=c w^(c-1)+c w^c,                  (1.4)
```

which is exactly the bidiagonal operator of note 166.  The second
frequency coordinate has the identical operator `delta_v`.

## 2. Strict Euler chain lifts

Let

```text
K=Koszul_B(w^P,v^Q)                             (2.1)
```

with generators `e_w,e_v` and differential

```text
d(e_w)=w^P,       d(e_v)=v^Q.                  (2.2)
```

Write `E_w=w partial_w`.  Extend it to the Koszul generators by

```text
L_w(e_w)=P e_w,       L_w(e_v)=0,              (2.3)
```

and use the Leibniz rule on exterior products.  Define `L_v` similarly.

### THEOREM 2.1 -- EULER-KOSZUL CHAIN LIFT

One has

```text
[d,L_w]=[d,L_v]=0.                              (2.4)
```

Both operators preserve every `mu_4` character component and therefore
descend to the four A3 modules and their matrix-factorization resolutions.

### Proof

It is enough to check the degree-one generators.  For example,

```text
d L_w(e_w)=P w^P=E_w(w^P)=L_w d(e_w),
d L_w(e_v)=0=L_w(v^Q).                         (2.5)
```

The derivation rule proves the assertion in every Koszul degree.  Euler
operators are diagonal on monomials, hence commute with the `mu_4` action;
exact character projection and the matrix-factorization splice from note
144 preserve the chain map.  QED.

Thus the diagonal part of the Hahn/Newton spectral operator already has a
canonical all-degree chain lift.

## 3. Translation is exactly the boundary defect

The remaining part of (1.3) is `partial_w`.  Acting coefficientwise on the
Koszul complex without a generator correction gives

```text
[partial_w,d](e_w)=P w^(P-1),
[partial_w,d](e_v)=0.                           (3.1)
```

Similarly,

```text
[partial_v,d](e_v)=Q v^(Q-1),
[partial_v,d](e_w)=0.                           (3.2)
```

### THEOREM 3.1 -- BOUNDARY-COMMUTATOR FORMULA

The failure of the full frequency operators `delta_w,delta_v` to be chain
maps is supported entirely on the two coordinate boundary modules

```text
(w^(P-1))/(w^P),       (v^(Q-1))/(v^Q),         (3.3)
```

and their corner intersection.  Away from those boundaries, multiplication
by `w` or `v` makes (3.1)--(3.2) contractible.

### Proof

Equations (3.1)--(3.2) are direct differentiation of the two cutoff
relations.  Localizing at `w`, respectively `v`, identifies `w^(P-1)` with
`w^P` up to a unit, so the defect factors through the existing Koszul
boundary and is null-homotopic.  Only the indicated boundary quotient can
remain.  Their simultaneous support is the corner.  QED.

This is the operator-level version of the amplitude boundary-support
theorem in note 146.

## 4. Relation with the maximal raw leakage

The raw kernel of note 166 forgets the Koszul generators and hence cannot
absorb (3.1)--(3.2).  Its maximal leakage is therefore expected: it is the
unresolved boundary commutator, not evidence that the Hahn operator is
wrong.

After adjoining the boundary states, the Euler part is already strict by
Theorem 2.1.  The only remaining correction is a homotopy for the two maps

```text
P w^(P-1),       Q v^(Q-1).                    (4.1)
```

Notes 146--148 prove all-degree acyclicity on the open coordinate edges,
the bottom edge, and the corners.  Consequently the global terminal
comparison is reduced to checking that the actual filtered coefficient map
carries (4.1) to those already computed edge maps with unit diagonal.

### REDUCTION 4.1 -- BOUNDARY UNIT COMPARISON

The `A3-JACOBI CHAIN OPERATOR` target of note 166 follows if the
tanh/Bernstein chain equivalence intertwines the boundary commutators
(4.1) with:

1. the coordinate-edge operators `J_L` of note 147;
2. the bottom Ferrers unit blocks of note 148; and
3. the residue-reflected corner pairing of note 144,

with associated-graded diagonal a 3-adic unit.

No interior commutator remains: it is killed by Theorem 2.1 and the
localization homotopy of Theorem 3.1.

## 5. Boundary

This note constructs the strict interior chain operator and computes the
complete boundary defect.  It does not yet prove that the nonlinear global
gauge carries the defect to the selected terminal row quotient with unit
diagonal.  That finite boundary comparison is now the sole operator-level
gap before applying the endpoint Jacobi determinant of note 156.
