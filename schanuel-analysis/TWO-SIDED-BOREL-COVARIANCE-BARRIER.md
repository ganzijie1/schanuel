# Two-sided Borel covariance barrier

Write the orbit pencil as `M(x)=sum_s x_s M_s`. For an adjacent right-Borel
derivation `X=x_target partial_(x_source)`, a constant two-sided covariance
identity would be

```text
X M = L M + M R.                                      (1)
```

Taking the top exterior power in (1) would make the span of maximal-minor
coefficients Borel-stable and would generate the whole principal Borel
target from its already known root vector.

The integer system for (1) was ranked modulo `1000003` and `1000033`. For
`A=1`, all three adjacent arrows are solvable: both ranks are `148` among
`160` unknowns. For `A=2`, the homogeneous rank is `359` among `360`
unknowns, but each of the five arrows raises the augmented rank to `360`;
jointly they raise it to `364`. For `A=3`, the homogeneous rank is `639`
among `640` unknowns and the seven arrows jointly raise it to `646`.

Thus all adjacent arrows give independent normal obstructions from `A=2`
onward. The `A=1` identity is a base-case accident. A Borel/EK lift must
live after exteriorization, on Plucker combinations, and must contain a
genuine mapping-cone correction.

Reproducible audit: `computations/two_sided_borel_covariance_audit.py`.
