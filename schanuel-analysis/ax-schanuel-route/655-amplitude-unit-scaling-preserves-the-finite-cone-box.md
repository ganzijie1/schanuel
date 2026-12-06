# Amplitude unit scaling preserves the finite cone box

## The scaling

In the exact generating factorization of Note 653, write

    r = z,       u = alpha*z^(-1),
    R = (1+t) r, U = (1+t) u.

Thus the complete amplitude factor is obtained from the leading amplitude
factor by the common unit scaling

    (r,u) -> ((1+t)r,(1+t)u).

## Finite-box automorphism

Work over the formal power-series ring K[[t]][r,u]. Since 1+t is a unit,
the substitution

    r -> (1+t)r,   u -> (1+t)u

is an automorphism, with inverse r -> r/(1+t), u -> u/(1+t). It carries the
finite rectangle ideal to

    (r^(L+1),u^(L+1))
      -> ((1+t)^(L+1)r^(L+1),(1+t)^(L+1)u^(L+1)),

which generates the same ideal. Hence it induces an automorphism of the
finite cone box

    K[[t]][r,u]/(r^(L+1),u^(L+1)).

On the socle monomial r^L u^L it acts by the unit (1+t)^(2L). After
normalizing the socle generator, the Gorenstein pairing is unchanged.

## Consequences

1. The amplitude binomial factor `(1+t)^(i+j)` is a finite unit change of the
   cone-box coordinates, not a new rank defect.
2. The cone/Koszul resolution and its Gorenstein transpose transport through
   this scaling with no change in exactness.
3. The associated-graded `ru` symbol and the full amplitude factor differ by a
   unitriangular formal automorphism in the t-adic filtration.

The only caveat is that after evaluating r=z and u=alpha/z one is on the
rank-one cone chart. The correct order is therefore to apply the automorphism
before the chart quotient, exactly as required by the homology-first
factorization of Note 639.

## Status

`THEOREM`: common amplitude unit scaling preserves the finite cone box,
Koszul exactness, and normalized socle pairing.

`REDUCTION`: amplitude binomial corrections are removed before chart
evaluation; they cannot create a new endpoint determinant defect.

`TARGET`: combine this scaling with the two-variable exponential frequency
automorphism and prove compatibility with the pointed arithmetic jet.
