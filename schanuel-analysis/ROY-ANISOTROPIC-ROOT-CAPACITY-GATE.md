# Anisotropic root-capacity gate in the quadratic model

**Status update.**  The sampled gate below is now closed negatively in the
fixed binary quadratic model.  `PRINCIPAL-ROOT-ANISOTROPIC-CAPACITY-THEOREM.md`
expresses every principal-root chart as a confluent evaluation determinant.
Its odd-row projection has rank at most the number of distinct `m` values,
so it requires at least `n` of them.  Higher jets and additional `t` layers
cannot repair that shortage.

## 1. The issue

For

```text
U=V^2-1,       Z=mU+tV,
```

the two node coordinates are not symmetric at the place `V=infinity`:
`U` has pole order two and `V` has pole order one.  The consecutive-node
root determinant therefore has leading factor

```text
Vandermonde(m_1,...,m_n)^2,
```

independent of the horizontal-layer coordinates `t_i`.

Roy gives `L=N^(s1+o(1))` values on each axis, whereas the additive degree
is `A=N^(t0+o(1))` and `s1<t0`.  Hence the simple zero-jet root chart cannot
scale: it asks for `A+1` distinct `m` values but only `L` are available.

## 2. Mixed jets do not automatically remove it

At `n=4`, the full p-only target has dimension 55.  The sampled node box

```text
(m,t) in {0,1} x {1,2}
```

uses all jets `0<=d<4` and both epsilon columns.  After 250,000 deterministic
and fixed-seed sampled charts its span has rank only 36.  Its computed null
space contains the root coordinate itself:

```text
p^(2,2,2,2).
```

By contrast, the `4 x 2` box reaches rank 55 and has an explicit mixed-layer
completion chart.  Thus total node cardinality alone is not the relevant
resource; directional diversity matters.

The `2 x 2` result is a finite sampled obstruction, not yet a proof that
every chart with fewer than `n` distinct `m` values has zero root
coefficient.  Establishing or refuting that all-rank statement is the next
gate.

## 3. Consequence for the compression theorem

The inequalities

```text
2s1>t0,       s0>t0
```

are enough for total nodes and for the integral binary spectral projectors,
but they do not by themselves prove principal-Borel strictness in this
anisotropic quadratic chart.  A successful construction must do one of the
following:

1. prove that higher jets and Pluecker exchanges recover the root using only
   `L` values in the pole-leading direction;
2. change the mapping-cone grading so both Roy axes contribute to the leading
   root symbol;
3. use several projective places/charts and control their adelic gluing cost.

This gate must be closed before the binary result is promoted to the full
Roy curve budget.
