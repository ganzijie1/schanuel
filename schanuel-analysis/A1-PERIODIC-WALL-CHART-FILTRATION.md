# A=1 Plucker charts in periodic-wall order

## 1. Tableau inversion filtration

Order the 22 flag monomials by the inversion rank `rho` from the explicit
periodic-wall bijection. Their layer multiplicities are

```text
rho:    0 1 2 3 4 5 6 7 8
count:  1 1 2 3 4 4 4 2 1.
```

Use the 22 orbit minors from the symbolic A=1 chart and project their
coefficient vectors to the cumulative target `rho<=d`. Row selection at
`q=2` gives square chart determinants

```text
d  size  determinant
0    1   -q
1    2   -q
2    4    q^2(q-1)^2
3    7    q^3(q-1)^3(2q-1)
4   11    q^6(q-1)^10
5   15    q^7(q-1)^17
6   19   -q^8(q-1)^21
7   21    q^8(q-1)^23
8   22   -q^8(q-1)^25.
```

## 2. The intermediate chart artifact

The factor `2q-1` at `d=3` is not intrinsic. Selecting a chart at `q=1/2`
instead gives

```text
q^3(q-1)^3(q^2-3q+1).
```

The two residual factors have gcd one. Hence the cumulative `rho<=3`
Fitting ideal is already the unit ideal after localizing at `q(q-1)`, even
though neither displayed chart is globally sufficient. Every other
cumulative layer has a single displayed structural chart.

## 3. Meaning and limitation

This is an exact base-case model for tableau-compatible multi-chart
straightening. It shows that chart artifacts can appear before the final
layer and that a recursive proof must retain the Fitting ideal rather than a
fixed pivot family.

Projection to cumulative target coordinates is not by itself Rees
strictness: once the full coefficient map is surjective, its projections are
automatically surjective. The still-missing theorem must put a compatible
filtration on the source orbit-minor module and identify its associated-
graded leading map. The calculation here supplies the correct target order
and demonstrates the required chart-cover behavior without claiming that
lifting step.

The computation is reproduced by
`computations/a1_tableau_filtered_chart_audit.py`.
