# Weyl--Veronese triangularity and the last exactness gate

## 1. Constant-coefficient commutators

Let `F` be a polynomial and `D=partial_z`.  For every `m>=0`,

```text
F(D)z^m
 =sum_(j=0)^m binom(m,j)z^(m-j)F^(j)(D).          (1.1)
```

More generally, for a polynomial `R(z)`,

```text
F(D)R(z)
 =sum_(j>=0) R^(j)(z)/j! F^(j)(D).                (1.2)
```

### THEOREM 1.1 -- STRICT COMMUTATOR TRIANGULARITY

Filter exponential polynomials by their polynomial degree in `z`.  The
commutator

```text
[F(D),R(z)]                                       (1.3)
```

strictly lowers this filtration whenever `R` is nonconstant.  Hence
constant-coefficient frequency operators commute with multiplication by
Hamiltonian/Veronese symbols on the associated graded.

### Proof

Leibniz's rule gives (1.1)--(1.2).  The `j=0` term is
`R(z)F(D)`; every remaining derivative `R^(j)` has smaller degree.

## 2. Consequence for all Hamiltonian weights

The odd Veronese module is generated over

```text
R=K[x^2,xy,y^2]
```

by its two extremal elements `x,y`.  Their graded shifts give the lower and
upper extreme tails.  Every non-extreme weight is obtained from them by the
even Veronese action.

The exact CRT relations of note 69 lift both extremal tails.  Moving such a
relation through an even multiplier produces, by Theorem 1.1, only terms of
smaller Appell degree.  Repeating the operation therefore terminates.

The factors

```text
(exp(s^2z)-1)^U
```

do not change this conclusion at a fixed jet cutoff: their coefficient in
each `s`-layer is a finite polynomial in `z`, and every commutator again
lowers Appell degree.

### REDUCTION 2.1 -- NON-EXTREME TAILS

Modulo the layerwise annihilator chains, all relations for non-extreme
Hamiltonian weights are generated recursively by the two CRT extreme-tail
relations and their even Veronese multiples.  No new leading symbol can
occur away from the cone vertex.

This is a statement about leading symbols and terminating corrections.  To
obtain a full free resolution, the corrections must also respect the two
matrix-factorization differentials.

## 3. A filtered exactness lemma

Let

```text
... -> C_2 -> C_1 -> C_0
```

be a complex of finite-dimensional spaces with a finite increasing
filtration.  If all differentials preserve the filtration and the
associated-graded complex is exact, then the original complex is exact.

### Proof

Take a cycle and its highest nonzero filtered symbol.  Graded exactness
makes that symbol a boundary.  Subtract a lift of the graded preimage.  The
new cycle has strictly smaller filtration.  Finite descent ends at zero.

This elementary lemma is the rigorous mechanism behind every triangular
lifting assertion in this route.  Its hypothesis includes the requirement
that the corrected maps still form a complex.

## 4. The remaining matrix compatibility

Let `phi,psi` be the odd Veronese matrix factorization from note 63.  On the
refined symbol they satisfy

```text
phi psi=psi phi=0
```

over the cone ring and give the alternating `4,2` relation profile after
the layerwise chains are included.

When their entries are transported through the actual frequency operators,
Theorem 1.1 shows that the failure of the naive transported matrices to
compose to zero has strictly smaller Appell degree.

### THEOREM 4.1 -- WEYL-VERONESE-CHAIN-LIFT IN CHARACTERISTIC ZERO

There are corrected matrices

```text
Phi=phi+lower Appell terms,
Psi=psi+lower Appell terms                         (4.1)
```

such that:

```text
Phi Psi=Psi Phi=0                                 (4.2)
```

on the actual centered Stirling jet module.  The correction must satisfy:

1. at each step it is obtained from the commutator formula (1.2) and the
   CRT unit `W` of note 69;
2. Appell degree strictly decreases, so the recursion terminates;
3. its lower/upper reflection is the transpose under the Gorenstein pairing
   of note 64;

The construction is obtained by conjugating the symbol differential by the
Weyl--Appell transforms and the exact lower/upper cone gauges.  The overlap
chain map is Theorem 2.1 of note 94, so (4.2), termination, reflection, and
the vertex cutoff follow there.

### TARGET INTEGRAL-WEYL-VERONESE-LATTICE

After clearing CRT and Appell denominators, prove that the corrected
matrices preserve a divided-power integral lattice with height
`O_b(B log B)` per fixed block.

Theorem 3 then gives exactness, including the Koszul vertex cutoff.

## 5. What this would close

The preceding notes now provide every associated-graded and extremal input:

```text
frequency Jordan chains              note 62,
odd/even MCM classes                  note 63,
vertex and Gorenstein cutoff          note 64,
correct refined filtration            note 66,
first nontrivial lift certificate     note 67,
all extreme-tail lifts                note 69,
strict commutator descent             Theorem 1.1 here.
```

The characteristic-zero exactness gate is closed in note 94, giving the
unpointed Hilbert formula before source saturation.  The remaining algebraic
tasks are finite-source saturation and pointed lowest-weight survival.  The
integral lattice target above is additionally required for the later
product-formula height estimate.
