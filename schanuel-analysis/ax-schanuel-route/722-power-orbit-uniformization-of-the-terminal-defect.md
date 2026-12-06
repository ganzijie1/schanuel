# 722. Power-orbit uniformization of the terminal defect

The terminal relative defect does not produce only one bad logarithmic
fibre.  It produces infinitely many algebraic base parameters with one fixed
algebraic degree over the equality field.

## 1. Setup

Use the matched-character coordinates of Note 595.  Put

```text
K_2 = Qbar(u_1,u_2,exp(u_1),exp(u_2)),
q = exp(c) in Qbar^*,
c in K_2^alg,
[K_2(c):K_2] = d < infinity,
```

where `c,u_1,u_2` are `Q`-linearly independent modulo the exponential
kernel in the relative sense of the minimal-defect reduction.

## 2. The algebraic value is non-torsion

### LEMMA 2.1

The algebraic number `q` is not a root of unity.

### Proof

If `q` has order `r`, then

```text
exp(r c)=q^r=1,
```

so `r c` belongs to `ker(exp)`.  Hence `c` lies in the rational divisible
hull of the kernel and is not a new relative logarithmic direction.  This
contradicts the terminal relative linear-dimension condition.  QED.

Consequently the points `q^N`, `N>=1`, are pairwise distinct and

```text
h(q^N)=N h(q)>0.
```

## 3. Uniform algebraic degree along the power orbit

### THEOREM 3.1

For every nonzero integer `N`, put `c_N=Nc`.  Then

```text
exp(c_N)=q^N,
K_2(c_N)=K_2(c),
[K_2(c_N):K_2]=d.
```

Moreover `c_N,u_1,u_2` remain `Q`-linearly independent modulo the relevant
kernel and lower field.

### Proof

The exponential identity is immediate.  Since `N` is a nonzero rational
integer,

```text
c_N in K_2(c),       c=(1/N)c_N in K_2(c_N),
```

so the two fields and their degrees agree.  Multiplication of one coordinate
by a nonzero rational number preserves the relative rational linear rank.
QED.

Thus one terminal counterexample gives the infinite packet

```text
(q^N,c_N),  N=1,2,...,
```

with algebraic base height growing linearly but logarithmic degree over
`K_2` fixed exactly at `d`.

## 4. A sharper exceptional-intersection target

For a fixed equality surface `V_2` with function field `K_2`, define
`E_d(V_2)` to consist of algebraic `Q in Qbar^*` for which some branch `z`
satisfies

```text
exp(z)=Q,
[K_2(z):K_2] <= d,
z is Q-linearly new over the lower exponential field and kernel.
```

Theorem 3.1 gives

```text
{q^N:N>=1} subset E_d(V_2).                         (4.1)
```

This motivates the following strictly uniform target.

### TARGET PUF (power-orbit finiteness)

For every free equality surface `V_2`, every `d`, and every non-torsion
algebraic `q`,

```text
E_d(V_2) intersection {q^N:N>=1}
```

is finite.

`PUF` immediately excludes the terminal defect by (4.1), and therefore
closes the matched-character branch.

## 5. Relation to AMC and unlikely intersections

The gain over the one-point formulation is that all parameters `q^N` are
algebraic, have an explicit height, and lie in one finitely generated
subgroup of `G_m`.  If an additive--multiplicative circuit construction
turns bounded logarithmic degree into a proper algebraic or arithmetic
zero locus in the `Q`-line, then Mordell--Lang/Pila--Zannier mechanisms can
act on the power orbit.

The missing assertion is uniformity.  The minimal polynomials of `Nc` are

```text
P_N(T)=N^d P(T/N)
```

after a monic normalization, so their coefficients move with `N`.  Ordinary
generic Ax--Schanuel only says that a variable logarithm is transcendental;
it does not make the bounded-degree exceptional set `E_d(V_2)` algebraic or
constructible.  Note 614's moving-variety obstruction is precisely this
failure.

An AMC sufficient for `PUF` must therefore be:

1. functorial under `(z,Q) -> (Nz,Q^N)`;
2. defined over one number field independently of `N`;
3. coupled to the fixed equality surface rather than only to `z=log Q`;
4. of bounded complexity in terms of `d`, not the coefficient height of
   `P_N`; and
5. equipped with an etale/crystalline zero comparison.

This is a more arithmetic and potentially usable target than descending the
single transcendental point `c=log q`.

## Status

- `THEOREM`: the terminal algebraic value is non-torsion.
- `THEOREM`: its entire power orbit has constant logarithmic degree over the
  equality field and linearly growing algebraic height.
- `REDUCTION`: `PUF` excludes the terminal matched-character branch.
- `TARGET`: construct a power-functorial AMC proving `PUF`.
