# Unit covariance of the spectral boundary commutator

## 1. The one-variable conormal line

Let

```text
phi(W)=u W+O(W^2),       u a unit,              (1.1)
```

be a filtered formal coordinate change.  For every `P>=1`, substitution
induces a map of boundary conormal lines

```text
(w^(P-1))/(w^P) -> (W^(P-1))/(W^P).            (1.2)
```

### THEOREM 1.1 -- BOUNDARY UNIT DIAGONAL

The map (1.2) is multiplication by the unit `u^(P-1)`:

```text
phi(W)^(P-1)=u^(P-1)W^(P-1) mod W^P.           (1.3)
```

Moreover the differentiated cutoff class transforms by a unit:

```text
P phi(W)^(P-1) phi'(W)
 =P u^P W^(P-1) mod W^P.                       (1.4)
```

### Proof

Expand (1.1).  Every use of a nonlinear term raises the `W`-order by at
least one, so only the product of the linear terms survives modulo `W^P`.
The constant term of `phi'` is `u`, proving (1.4).  QED.

Thus the boundary commutator of note 167 is invariant, up to an explicit
unit, under every filtered formal gauge with nonzero linear term.

## 2. Two coordinates and character descent

For separate changes

```text
w=phi(W),       v=psi(V),                      (2.1)
```

the two boundary classes acquire the units `u^P` and `s^Q`; their corner
tensor product acquires `u^P s^Q`.  If the changes are equivariant for a
finite character group of order invertible in the coefficient ring, these
maps commute with character projection.  Hence the same unit diagonals
hold on every `mu_4` component of the A3 resolution.

This applies to the formal coordinate changes used in notes 129, 143, and
151 after adjoining their stated unramified units: all have invertible
linear term, and fourth roots of their unit factors exist in the chosen
3-adic extension.

### COROLLARY 2.1 -- LOCAL GAUGE CANNOT KILL AN EDGE MODE

The tanh, Bernstein, exponential, and A3 normalization gauges cannot turn
a nonzero spectral boundary commutator into zero.  On the associated
graded boundary quotient they differ only by units.

## 3. Consequence for the chain comparison

Combine Theorem 1.1 with:

1. the strict interior Euler lift of note 167;
2. the unimodular amplitude edge basis of note 146;
3. the exact coordinate-edge spectrum of note 147;
4. the bottom Ferrers units and corner pairing of note 148.

The local maps in the desired boundary Cech comparison are therefore
nonzero with unit associated-graded diagonal.  The remaining issue is not
local invertibility.  It is a global incidence statement: the selected
terminal quota rows must glue these local conormal generators with exactly
the signs and residue shifts of the A3 Koszul differential.

### TARGET TERMINAL INCIDENCE IDENTITY

Write the terminal coefficient functional in the three boundary charts
and prove that, after the unit normalizations above, its restrictions obey
the same alternating incidence matrix as the character-projected rectangle
Koszul complex.  Equivalently, the boundary Cech square must commute on
the nose, not merely up to maps that are individually invertible.

Once this identity is proved, there is no remaining local determinant:
the global comparison is a filtered isomorphism, and note 156 supplies the
pointed endpoint minor.

## 4. Boundary

This note proves unit covariance of every local spectral boundary map.  It
does not establish the terminal incidence identity, whose signs and
residue allocations depend on the exact quota comb.  That identity is now
the sole filtered-comparison gap between the explicit Appell matrix and
the scalar Jacobi endpoint theorem.
