# Transverse quadratic-curve chart cover

## 1. Why more nodes are not enough

For the one-parameter translation curve

```text
U=V^2-1,       phi_m=V+mU,
```

the p-only flag target has dimensions

```text
n=1,2,3,4,5,6:  1,3,12,55,273,1428.
```

At `n=3`, three nodes already give all 12 directions. At `n=4`, four nodes
plus the explicit Vandermonde root chart give a sampled rank `54/55` over
`F_1000003`; increasing the node pool to five or six does not remove the
observed fixed-curve hyperplane. Thus node count repairs observability of
the root but does not by itself supply transverse curve directions.

The `n=4` sampled null functional for `U=V^2-1`, normalized integrally, has
support

```text
18 p^(1,3,2,2) + 9 p^(2,1,3,2) + 2 p^(2,2,1,3).     (1)
```

The same ratio is recovered modulo `1000033`. Formula (1) is evidence for a
fixed-curve covariant relation; the full all-chart identity has not yet been
proved symbolically.

## 2. A genuinely transverse second curve

Replace the curve by

```text
U=V^2+sV-c,       phi_m=V+mU.                         (2)
```

Changing only `c` preserves the symmetric-root geometry and leaves the
sampled hyperplane unchanged. Taking `(s,c)=(1,1)` changes it: the sampled
rank is again 54, but its unique null functional has four-term support and
is not proportional to (1).

Therefore the union of the two sampled 54-dimensional chart spaces for

```text
(s,c)=(0,1), (1,1)
```

has rank 55 over `F_1000003`. Since all matrices have integer entries, this
is a characteristic-zero rank certificate for the complete p-only target at
`n=4` using two curves.

## 3. General determinant anchor survives

Let `alpha,beta` be the roots of `V^2+sV-c`. The consecutive-node zero-jet
determinant becomes

```text
Vandermonde(nodes)^2
  * product_k Q_k(alpha)Q_k(beta).                    (3)
```

The product is symmetric in `alpha,beta`, hence integral in `s,c`. Its
principal-root coefficient remains the Vandermonde square. Thus transverse
curve variation does not lose the all-`n` root anchor.

## 4. Uniform target

Treat `s,c` as Rees parameters and take the coefficient span in those
parameters before specializing. Each local norm
`Q_k(alpha)Q_k(beta)` is a quadratic form on the tail coefficient space.
As the unordered pair `(alpha,beta)` varies, these evaluation norms span
the expected quadratic directions. The unresolved point is simultaneous
straightening across all `k`; it should be handled by the principal-Borel
cellular mapping cone.

The desired theorem is now:

> a finite integral grid of transverse quadratic curves, together with a
> growing consecutive-node set on each curve, gives a coefficient map onto
> the full principal-Borel module after factorial and collision
> localization.

Reproducible p-only scans:
`computations/growing_node_p_only_span.py`.
