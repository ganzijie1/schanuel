# Persistent jet class and canonical saturation absorption

Date: 2026-11-26

## Verdict

The transition-persistent mod-two jet class isolated in
`T4-LITERAL-FIVE-DIRECTION-HIGHER-FACE-NOGO.md` is the mod-two shadow of a
larger integral class in the complete repaired literal R endpoint.  For every
audited `1<=q<=6`, let

```text
e_q=e_(q+2,1,2) in C_0(q),       B_q=im(d_q).
```

Exact integral lattice membership gives

```text
e_q, 2e_q, 4e_q notin B_q,       8e_q in B_q,        (0.1)
e_q in B_q tensor Q.                                      (0.2)
```

Thus `[e_q]` has exact order eight in `C_0(q)/B_q` on the checked windows.
The top-collar projection sees only a factor two because it forgets the lower
rows needed to distinguish the full order-eight class.

The literal evaluation satisfies

```text
epsilon_q(e_q)=0.                                      (0.3)
```

Therefore canonical boundary saturation absorbs this class without changing
the retained evaluation consumer:

```text
B_q^sat=(B_q tensor Q) intersect C_0(q),
e_q in B_q^sat,
epsilon_q(B_q^sat)=0.                                 (0.4)
```

No odd corner column is required at the level of canonical torsion-free
`H_0`.  The factor eight is owned once by the saturation torsion
`B_q^sat/B_q`; it must not be charged again as an independent corner defect.

The order-eight statement is now an all-window theorem.  A fixed fourteen-term
preimage translates to every `q`, and a mod-eight character proves minimality.
The identification of the canonical quotient with the actual relation-prime
coordinate lattice remains open, so CRC-1 is not closed.

## 1. Exact distinction between the projection and full endpoint

The five-row top projection has Smith type `(1,2)` and cokernel
`Z^3 direct-sum Z/2`.  In the full R differential the nonzero Smith factors
on the first two audited windows include several factors two and a final
factor eight.  Direct membership, rather than numerical coincidence of Smith
factors, identifies `e_q` itself:

```text
order([e_q])=8,       q=1,...,6.                      (1.1)
```

The rational system `d_q x=e_q` has solutions with denominator eight.  Taking
the displayed particular solution gives an integral witness to
`d_q(8x)=8e_q`.  Membership tests exclude the three proper divisors
`1,2,4`.  The witness norms grow in the audited range, but their logarithms
are consistent with the required `O(q)` scale; no uniform height theorem is
claimed here.

## 2. Saturation is functorial under window maps

For any integral map `T:C_0(q)->C_0(q+1)` satisfying `T(B_q) subset B_(q+1)`,

```text
T(B_q^sat) subset B_(q+1)^sat.                       (2.1)
```

Indeed, if `nx` belongs to `B_q`, then `nT(x)` belongs to `B_(q+1)`.
Consequently the already-established window chain maps descend to the
canonical torsion-free quotients.  On the residual label the transition is
the label identity, so the class that persisted before saturation becomes
zero on both sides after saturation.

Equation (2.1) is formal for every window.  The stronger local formula now
also holds for every window: the translated boundary and mod-eight character
are recorded in `T4-MINIMAL-ODD-CORNER-INCIDENCE-AUDIT.md`.

## 3. Evaluation and owner

An integral augmentation `epsilon d=0` kills `B^sat`: if `nx` is a boundary,
then `n epsilon(x)=0` in the torsion-free group `Z`.  Here the stronger
coordinate identity (0.3) is directly verified.  Hence saturation neither
changes the primitive constant nor the evaluation of any surviving class.

The canonical owner theorem in
`CRC1-CANONICAL-SATURATION-PRIMITIVE-ADJACENCY-THEOREM.md` assigns the removed
torsion to `D_sat(d)`.  For the distinguished class the local exponent is
eight on the checked windows.  This does not identify it with the separate
common-row saturation factor two or the actual-role denominator three.

## 4. Remaining theorem

This audit changes the next supplier:

```text
old target: invent an odd corner merely to kill the mod-two projection;
new target: identify the canonical saturated quotient with the actual
            relation-prime coordinate lattice, and charge its factor 8 once.
```

A geometrically typed corner may still be useful for a based chain-level
model of saturation, but it is not logically necessary for the torsion-free
`H_0` consumer.  An arbitrary appended column remains invalid evidence.

## Status

```text
exact order eight of the residual class, all q>=1    PROVED;
evaluation of the residual class is zero             PROVED;
canonical saturation removes it                      PROVED;
window functoriality of canonical saturation          PROVED;
all-q labelled order-eight formula                    PROVED;
actual-coordinate SATURATED-H0 identification         OPEN;
CRC-1 / Gate I / Schanuel                             OPEN.
```

## Verification

Run `python computations/t4_persistent_jet_saturation_absorption.py`.
