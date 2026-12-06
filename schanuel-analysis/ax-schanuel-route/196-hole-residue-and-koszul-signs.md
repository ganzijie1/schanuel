# Residue labels and Koszul signs at the A3 staircase holes

## 1. Exact residue arithmetic

Put `B=2L+1`.  The exceptional transitions of note 172 occur at

```text
q=(2r+1)B-1.                                    (1.1)
```

At a left-edge hole one has `I=3r`; using
`I+J=2(L+q)` gives

```text
I=3r,
J=L(8r+6)+r.                                   (1.2)
```

At a right-edge hole the two exponents are interchanged.  Recall from
note 194 that the monomial `a^I b^J` belongs to the character module

```text
j=I-J mod 4
```

and has internal residue `s=J mod 4` in the basis `e_(j,s)`.

### THEOREM 1.1 -- HOLE RESIDUE TABLE

Every staircase hole belongs to an even character module.  More precisely,

```text
q                 =2(r+L) mod 4,
j                 =2(r-L) mod 4 in {0,2},
s_left            =r+2L mod 4,
s_right           =3r mod 4.                  (1.3)
```

The omitted intermediate point has internal residue `s+1`, and the point
which returns at the next radial order has internal residue `s+2`.

### Proof

Expanding (1.1) gives `q=4rL+2r+2L`, proving the first congruence.  Formula
(1.2) gives

```text
I=3r mod 4,       J=r+2L mod 4.
```

Hence `j=I-J=2(r-L) mod 4` and `s_left=J=r+2L mod 4`.
Interchanging `I,J` leaves `j` unchanged because it is even and gives
`s_right=3r mod 4`.  Multiplication by `eta=ab` raises both exponents by
one, preserves `j`, and raises the internal residue by one.  This proves
the last assertion.  QED.

Thus the exceptional layer never mixes all four character modules.  It is
contained in the two explicit companion strings `C_0,C_2` of note 194.

## 2. The local signs

Use the standard oriented Koszul complex

```text
0 -> B --(-b^Q,a^P)--> B e_a + B e_b
  --(a^P,b^Q)--> B ->0.                        (2.1)
```

In the simultaneous bases of note 194, multiplication by `eta` and by
`a^P,b^Q` are monomial matrices.  They commute as multiplication maps in
`B`.  The only sign in the comparison square is therefore the exterior
sign in the first arrow of (2.1).

### THEOREM 2.1 -- MODEL HOLE PAIRING

In the simultaneous algebraic bases of note 194, the left- and right-edge
paths have the same monomial coefficient and the opposite signs prescribed
by (2.1).  The omitted `s+1` state is paired with the returning `s+2`
state; no extra residue permutation occurs.

### Proof

By Theorem 1.1 both states lie in one fixed module `M_j`, with `j=0` or
`2`.  Note 194 realizes the two consecutive class shifts by consecutive
arrows of the single companion matrix `C_j`; hence their product is the
same multiplication monomial whether it is computed before or after the
rectangle Koszul arrow.  The square commutes in `B`.

Anticommutativity of the oriented Koszul square contributes exactly the
minus sign in `(-b^Q,a^P)`.  The residues are `s,s+1,s+2` by Theorem 1.1,
so there is no further permutation.  QED.

### COROLLARY 2.2 -- ACTUAL COEFFICIENT-MAP REMAINDER

The residue-label part of Reduction 3.1 of note 172 is complete.  For the
actual coefficient map, write the four gauge factors around a hole square
as `u_1,u_2,u_3,u_4`.  Its remaining sign clause is exactly the unit
cocycle identity

```text
u_1 u_2=u_3 u_4.                               (2.2)
```

Indeed Theorem 2.1 supplies the monomial and exterior-sign parts, while
note 168 proves that every `u_i` is a unit.  Equality (2.2), rather than
mere nonvanishing of the four units, is what is still required to transport
the model Koszul square to the actual filtered coefficient square.

### Later resolution of the unit cocycle

Note 197 observes that the gauges in notes 129, 143, and 151 transport the
whole Koszul square by global conjugation.  Its formal square lemma proves
(2.2).  The actual local hole pairing is therefore closed; the two global
targets in Section 3 remain.

## 3. What this does not prove

Theorem 2.1 is a local chain statement.  It does **not** imply that the
finite collection of rows `q<Q_L` spans the complete missing-edge column
space.  In particular it does not prove either

```text
MISSING-EDGE RECTANGLE SATURATION
EDGE SPECTRAL-BAND IDENTIFICATION.              (3.1)
```

Those are global finite-lower-set statements.  Combining this note with
notes 194--195 removes residue ambiguity, fixes the model local signs, and
removes edge endpoint and Smith-growth questions.  Note 197 subsequently
closes the unit cocycle (2.2), leaving only the global saturation/band
comparison.
