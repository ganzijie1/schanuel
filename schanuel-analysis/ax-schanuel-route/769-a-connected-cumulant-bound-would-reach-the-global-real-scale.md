# 769. A connected-cumulant bound would reach the global real scale

The positive-real target of Note 768 does not require keeping the normalized
determinant close to one.  In fact its first logarithmic correction is large
and positive at the required scale.  The right estimate is therefore on the
connected coefficients of `log Q`, not on the absolute coefficients of `Q`.

## 1. Exact first connected terms

For the complete degree-`d` triangle write formally

```text
log Q_d(s)=sum_(nu>=1) K_(d,nu)s^nu.                          (1.1)
```

Notes 751--753 prove

```text
K_(d,1)=T_d,
K_(d,2)=-T_d/2,
K_(d,3)=T_d O(d),                                             (1.2)
```

where `T_d=Theta(d^4)`.  The cancellation in `log Q` is decisive: an
absolute coefficient estimate for `Q` sees disconnected products of
`Theta(d^4)` cross pairs, while a logarithm retains only connected clusters.

## 2. The sufficient all-order lemma

It is enough to prove constants `C_0,C_1`, independent of `d,nu`, such that

```text
|K_(d,nu)| <= C_0 T_d (C_1 d)^(nu-2),  nu>=2.                (2.1)
```

Indeed, for `0<s<1/(2C_1d)`, the tail satisfies

```text
|sum_(nu>=2)K_(d,nu)s^nu|
 <=2C_0 T_d s^2.                                              (2.2)
```

For all sufficiently large `d`, (2.2) is strictly smaller than
`K_(d,1)s/2` throughout `0<s<c/d`, with any fixed sufficiently small `c`.
Consequently

```text
log Q_d(s)>0 and Q_d(s)>0,  0<s<c/d.                          (2.3)
```

The coefficient bound (2.1) also gives convergence of the formal logarithm
in that disk, so using `log Q` is not circular: the formal identity
`Q=exp(log Q)` becomes an analytic identity there and proves nonvanishing.

The scale (2.3) is exactly the population-feasible scale isolated in Note
766, unlike the absolute complex disk of Note 760.

## 3. Combinatorial form of the missing proof

The excess-tableau expansion of Notes 755--759 has a natural dependency
graph.  Its vertices are cross-row interactions; taking the logarithm selects
connected families.  There are `T_d` choices for a root interaction.  The
desired estimate (2.1) would follow if each additional connected excess can
be attached in at most `O(d)` weighted ways after the confluent Schur
normalization.

This is much sharper than the `O(M^4)=O(d^8)` absolute one-step estimate of
Note 760, but it is consistent with all three exact cumulants: order two has
no `d` loss and order three has precisely one possible `d` loss.

For the actual ECT theorem one needs the analogous statement for every
prefix in the chosen grouped triangle order.  The first connected coefficient
from Note 751 is nonnegative.  Prefixes with zero first coefficient (notably a
single spectral row) must be separated: the one-row system is an ordinary
exponential/Vandermonde system and is ECT directly.  For the remaining
prefixes the bound must be normalized by their own positive cross statistic
`T_Lambda`, not by the terminal `T_d`.

## 4. Separation from the square-wall surplus

Proving (2.1) would repair the global population incompatibility.  It would
not create the `eta D^2` branch-selective smallness required in Note 766.
After the real ECT chamber is widened, one must still complete either the
saturated two-channel construction of Note 765 or a new relative determinant
upper bound.

## Status

- `REDUCTION`: the connected-cumulant estimate (2.1), with its prefix
  analogue, implies a positive-real ECT chamber of width `c/d`.
- `EVIDENCE`: the exact first three cumulants have exactly the growth pattern
  predicted by (2.1).
- `TARGET`: prove the connected excess attachment bound `O(d)` per added
  interaction in the confluent Schur/tableau expansion.
- `WARNING`: this solves packet feasibility only, not the final
  `eta D^2` arithmetic/archimedean surplus.

## Lean check

`lean_checks/ConnectedCumulantScaleCheck.lean` verifies the final elementary
implication used in (2.2)--(2.3): if the connected tail has absolute value at
most `2 C_0 T s^2` and `4 C_0 s<=1`, then the positive leading term `Ts`
strictly dominates it.  The file deliberately takes the unproved cumulant
bound as a hypothesis.
