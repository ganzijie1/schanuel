# Filtered Frobenius rigidity of the gauge comparison

## 1. Transport of a Frobenius trace

Let `A` be a finite-dimensional filtered commutative algebra over a field
of characteristic zero.  Suppose

```text
lambda:A->K                                                   (1.1)
```

is a Frobenius trace, so `(x,y)->lambda(xy)` is perfect.  Let `Phi` be a
filtered algebra automorphism.

### THEOREM 1.1 -- FILTERED FROBENIUS TRANSPORT

Define

```text
lambda_Phi=lambda compose Phi^(-1).                           (1.2)
```

Then `lambda_Phi` is a Frobenius trace and

```text
<Phi(x),Phi(y)>_Phi=<x,y>.                                   (1.3)
```

If `gr(Phi)=id`, the top filtration degree, socle character, and
associated-graded anti-diagonal of the pairing are unchanged.

### Proof

One has

```text
lambda_Phi(Phi(x)Phi(y))
 =lambda(Phi^(-1)(Phi(xy)))=lambda(xy),                       (1.4)
```

which proves (1.3) and perfection.  A filtered automorphism with identity
associated graded preserves every filtration quotient and acts as the
identity on the one-dimensional top socle quotient.  Hence it preserves
the stated degree, character, and leading anti-diagonal.  QED.

The theorem does not require the original trace itself to be invariant
under `Phi`; the Jacobian correction is absorbed by the transported trace.
This is the correct formulation for nonlinear formal coordinate changes.

## 2. Koszul self-duality

Let `f_1,f_2` be a filtered regular sequence in a filtered Frobenius
algebra, and let `K(f_1,f_2)` be its Koszul complex.  Transport the sequence
by `Phi` and lift `Phi` to the exterior generators as in notes 90 and 204.

### COROLLARY 2.1 -- GAUGE-RIGID KOSZUL SHIFT

The lifted chain isomorphism identifies the self-dual Koszul complexes with
their transported Frobenius pairings.  Their total duality shift is the
same, and any parity exchange determined by the socle character is
preserved.

### Proof

Koszul self-duality is functorial under algebra isomorphisms: the dual of
multiplication by `Phi(f_i)` under the transported pairing is the transport
of the dual of multiplication by `f_i`.  Theorem 1.1 preserves the top
filtration and socle character, so neither the shift nor parity can change.
QED.

## 3. Application to the asymmetric Appell gauges

The transformations used in the terminal comparison are filtered
automorphisms or filtered unitriangular basis changes:

1. the lower and upper cone gauges of notes 88--90;
2. their arbitrary-rectangle lift of note 204;
3. the global hyperbola coordinate change of note 129;
4. the binomial frequency and Weyl--Appell transforms of notes 62, 75,
   and 94.

Each has identity associated graded after the displayed normalization.
Theorem 1.1 and Corollary 2.1 therefore show that the asymmetric
checkerboard comparison retains:

```text
total radial duality shift = (L+1)B-2,                       (3.1)
parity action              = exchange of the two sectors.   (3.2)
```

The value in (3.1) is the complete-intersection-power shift proved in note
208, while (3.2) is the odd-socle result of note 204.

### THEOREM 3.1 -- TERMINAL REFLECTION IS GAUGE-RIGID

Every filtered comparison obtained by composing the above gauges sends the
terminal order

```text
q_*=H_L-1                                                    (3.3)
```

to the opposite-parity dual order

```text
q_0=(L+1)B-2-q_*=B-r_L-1<B.                                (3.4)
```

No formal gauge term can move this reflected order out of the first
frequency block.

### Proof

Equation (3.1) fixes the sum of paired filtration degrees.  Substitute
`q_*` and use `H_L=LB+r_L` from note 208.  Inequality `q_0<B` is Theorem
3.5 there.  Parity exchange follows from (3.2).  QED.

## 4. Remaining obstruction

Theorem 3.1 closes the shift-preservation clause of `SHIFT-PRESERVING
FAT-GRID COMPARISON`.  It does not prove that the actual terminal kernel
pairs nondegenerately with the first-block model: a filtered mapping cone
may still have finite-length homology, as the `L=2` correction demonstrates.

The remaining statement is now narrower:

### TARGET REFLECTED MAPPING-CONE ACYCLICITY

For `L>=3`, prove that the comparison mapping cone has zero homology in the
paired orders `(q_*,q_0)`.  Since `q_0<B`, its model-side differential is
the tensor Vandermonde map of note 85.  Only failure of the comparison map,
not movement of the duality shift or a hidden parity choice, can produce a
terminal zero mode.

