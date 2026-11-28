# Balanced top chart does not anchor the Borel root

The balanced node-one/node-two chart used in the uniform pure-top theorem
was tested against the mixed coefficient

```text
product_(i=0)^(n-1) p_i^2.
```

Its exact coefficients are

```text
n=1: 1,
n=2: 1,
n=3: 0,
n=4: 0.
```

Thus the chart that proves complete `Sym^(2n)(p_(n-1),r_(n-1))` does not
also supply the principal-Borel root from `n=3` onward. Pure highest-layer
cyclicity and mixed additive strictness are genuinely different assertions.
The root anchor must use a capacity-exchange/Plucker combination rather than
one fixed balanced top chart.

Reproducible calculation:
`computations/principal_borel_root_chart.py`.

The obstruction is stronger than failure of this one chart. At `n=4`, a
complete modular scan of all `binom(24,8)=735471` three-node charts finds
zero principal-root coefficient in every case. Hence the full three-node
coefficient span misses the Borel root. Four nodes repair the obstruction;
see `CONSECUTIVE-NODE-ROOT-DETERMINANT.md`.
