# 756. A cubic-size envelope would control every Ferrers prefix

The sharp complete-triangle constant `T_d=Theta(d^4)` cannot hold unchanged
for arbitrary Ferrers shapes: an unbalanced two-row shape already has a first
correction of cubic size in its number of columns. A uniform cubic-size
envelope is nevertheless sufficient for the RTAI route.

## 1. The obstruction to a quadratic-size constant

For a two-row shape `(p,q)`, Note 751 gives

```text
q_(Lambda,1)=p q(p-q).                                        (1.1)
```

At `(p,q)=(8,2)` this is `96`, larger than
`2 binom(10,2)=90`. Thus no universal constant comparable to the number of
all column pairs can dominate even the first coefficient of every Ferrers
shape.

On the other hand, for an arbitrary Ferrers partition of total size `M`,

```text
0<=sum_(j<k)m_jm_k(m_j-m_k)/(k-j) <= M^3.                     (1.2)
```

Indeed `(m_j-m_k)/(k-j)<=m_j`, and the resulting positive sum is bounded by
the unrestricted cubic sum of row sizes.

## 2. Uniform Ferrers envelope

For the dimensionless polynomial of a Ferrers shape, write

```text
Q_Lambda(s;kappa)=1+sum_(nu>=1)q_(Lambda,nu)(kappa)s^nu.
```

The all-prefix target is

```text
FERRERS CUBIC ENVELOPE.
For 0<=kappa<=1,

  |q_(Lambda,nu)(kappa)| <= M^(3nu)/nu!,
  M=|Lambda|.                                                  (2.1)
```

If (2.1) holds, then

```text
|Q_Lambda(s;kappa)-1| <= exp(M^3|s|)-1<1
```

for `|s|<(log 2)/M^3`. Returning to `r=b s` gives

```text
|r|<kappa/M^3.                                                 (2.2)
```

Every grouped prefix of the degree-`d` triangle has
`M<=binom(d+2,2)`, so all prefixes are simultaneously nonzero on

```text
0<r<c d^(-6).                                                  (2.3)
```

This is weaker than the `d^(-4)` terminal-triangle scale but is polynomial,
which is the property required in Notes 748 and 750.

## 3. Exact finite evidence

At `kappa=1`, exact polynomial determinants verify (2.1) for every integer
partition of every total size `M<=10`: 137 Ferrers shapes and every
coefficient of each determinant. At `kappa=1/2`, the same check covers every
shape with `M<=8`: 65 further full-coefficient certificates.

The first-coefficient case of (2.1) is proved for all shapes by (1.2). The
higher-coefficient statement remains a combinatorial theorem, not a
consequence of these finite checks.

## 4. Defect-word proof target

The row recurrence (1.1) of Note 753 builds each coefficient by a word in
three operations:

```text
spectral separation, derivative shift, within-block Newton shift.
```

After division by the leading confluent Vandermonde, an excess unit can be
labelled by at most three column choices: its source column, target block,
and derivative/confluence slot. This gives `M^3` possible labels per unit.
The factorial in (2.1) should arise because the excess units form an
unordered set after determinant antisymmetrization.

The precise remaining lemma is therefore:

```text
FERRERS DEFECT-WORD LEMMA.
Group determinant terms by their unordered excess units. For each word of
nu cubic labels, the total absolute normalized weight of its alternant fibre
is at most 1 when 0<=kappa<=1.                                 (4.1)
```

This is a deliberately coarser version of the cross-pair injection in Note
755. It sacrifices the sharp `d^(-4)` constant to make all Ferrers prefixes
uniform.

## Machine check

`tools/check_ferrers_cubic_coefficient_envelope.py` performs the exact
partition enumeration and coefficientwise inequalities stated above.

## Status

- `THEOREM`: the first coefficient obeys the cubic bound for every Ferrers
  shape.
- `EXACT DATA`: the full factorial envelope holds for all 137 shapes through
  total size ten at `kappa=1`, and all 65 shapes through size eight at
  `kappa=1/2`.
- `REDUCTION`: the defect-word lemma (4.1) implies a common `c d^(-6)` ECT
  chamber for every prefix of the degree-`d` triangle.
- `TARGET`: prove (4.1) by a confluent alternant/Schur expansion.

