# Power residues are not A3 divisor classes

## 1. The two four-fold structures

Let

```text
S=O[[U,V]],
R=S[eta]/(eta^4-UV).                            (1.1)
```

As an `S`-module,

```text
R=S direct_sum S eta direct_sum S eta^2
    direct_sum S eta^3.                         (1.2)
```

Multiplication by `eta` is the companion map

```text
1 -> eta -> eta^2 -> eta^3 -> UV.               (1.3)
```

These are the four amplitude power residues used in notes 127 and 140.

After adjoining a fourth root of unity, let

```text
B=O'[[a,b]],
sigma(a)=i a,       sigma(b)=i^(-1)b.           (1.4)
```

Then

```text
R=B^(mu_4),       U=a^4, V=b^4, eta=ab.         (1.5)
```

The four character modules are

```text
M_j={f in B:sigma(f)=i^j f}.                    (1.6)
```

They represent the four divisor classes of the `A_3` singularity.

### THEOREM 1.1 -- RESIDUE/CHARACTER DISTINCTION

The decompositions (1.2) and (1.6) are not the same decomposition.
Specifically,

```text
sigma(eta)=sigma(a) sigma(b)=eta,               (1.7)
```

so multiplication by `eta` preserves every character module `M_j`.  It
shifts the four `S`-power residues in (1.2), but does not shift the
`mu_4` character.

### Proof

Formula (1.2) is ordinary division by the monic polynomial
`eta^4-UV`.  Formula (1.7) is immediate from (1.4), and proves the final
claim.  QED.

## 2. What remains true about matrix factorizations

The matrices

```text
phi_j=[[U,eta^(4-j)],[eta^j,V]],
psi_j=[[V,-eta^(4-j)],[-eta^j,U]]               (2.1)
```

still satisfy

```text
phi_j psi_j=psi_j phi_j=(UV-eta^4)I.            (2.2)
```

Their cokernels represent the rank-one MCM/divisor-class modules.  The
matrix-factorization theorem in note 143 is therefore valid independently.
What was not proved is that the mixed-characteristic Bockstein differential
on the power-residue basis (1.2) is the same chain complex as a splice of
these MCM resolutions.

Multiplication by `eta` does define inclusions between some fractional-ideal
representatives, for example

```text
eta (U,eta^j) subset (U,eta^(j+1)),             (2.3)
```

but (2.3) is not the character decomposition (1.6).  To use it one must
specify the fractional-ideal identifications and compute the boundary
cokernel; merely matching the four labels is insufficient.

## 3. Corrected comparison target

### TARGET RESIDUE-TO-MCM COMPARISON

Construct explicit maps

```text
S eta^d  ->  fractional-ideal representatives of M_j               (3.1)
```

on each filtered amplitude/frequency block such that:

1. the companion map (1.3) intertwines the proposed MCM differential;
2. every fourth composite is multiplication by `UV` on both sides;
3. the maps respect the rectangle Koszul differential and the terminal
   row filtration;
4. their associated-graded diagonals are units.

Without these maps, A3 matrix-factorization exactness cannot be imported
as exactness of the amplitude Bockstein strings.

### Later resolution of the module comparison

Note 194 constructs, for every character module `M_j`, the explicit
`S`-basis

```text
e_(j,r)=a^((j+r) mod 4)b^r,       0<=r<4.
```

Multiplication by `eta` preserves `j`, cycles these four internal residues,
and acquires the exact `U,V` wrap factors whose product is `UV`. This closes
the unfiltered module and Koszul clauses of the target without identifying
the four power residues with four characters. The terminal filtration
endpoint allocation remains open.

## 4. Effect on the current terminal route

The following results remain valid without change:

1. the exact Appell entry formula and terminal rank certificates;
2. the `S`-module four-state companion relation (1.3);
3. the boundary localization calculations performed directly on the
   coefficient matrices;
4. the staircase-hole arithmetic of note 172;
5. the independent MCM and Gorenstein theorems of note 144.

The implication

```text
four amplitude residues
  => four A3 divisor classes
  => periodic resolution controls every Smith string                (4.1)
```

is withdrawn until `RESIDUE-TO-MCM COMPARISON` is proved.  Consequently
the most conservative critical path is the direct missing-edge Appell
unisolvence of notes 169--170; it does not rely on (4.1).

## 5. Claim-discipline correction

Earlier notes used the same index `j mod 4` for power residue, character,
and divisor class.  Equality of index sets is not an isomorphism of the
underlying modules.  This note separates them so that subsequent uses of
the A3 geometry must exhibit an actual intertwiner rather than infer one
from notation.
