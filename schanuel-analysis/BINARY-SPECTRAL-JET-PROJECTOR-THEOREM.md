# Integral binary spectral jet projectors

## 1. Statement

Let

```text
E_(A,1)={P(Z,W): deg_Z P<=A, deg_W P<=1},
N=partial_Z,       J=W partial_W,       D=N+J.
```

For every color `c in {0,1}` and every `0<=d<=A`, there is a unique
polynomial `H_(c,d)(T)` of degree at most `2A+1` such that

```text
H_(c,d)(D) = N^d Pi_c,                              (1)
```

where `Pi_c` is projection to the `W^c` coefficient block.  Moreover

```text
H_(c,d)(T) is in Z[T].                              (2)
```

Thus the first `2A+2` invariant jets at any Roy node integrally recover
every ordinary additive jet in each binary spectral color.

## 2. Proof

On the color-`j` block, `D=j+N` and `N^(A+1)=0`.  It is enough to solve

```text
H_(c,d)(T) = T^d       mod T^(A+1)                 if c=0,
H_(c,d)(T) = 0         mod T^(A+1)                 if c=1,

H_(c,d)(T) = 0         mod (T-1)^(A+1)             if c=0,
H_(c,d)(T) = (T-1)^d   mod (T-1)^(A+1)             if c=1.  (3)
```

The ideals `(T^(A+1))` and `((T-1)^(A+1))` are comaximal already in
`Z[T]`, since `(T)` and `(T-1)` are comaximal.  The integral Chinese
remainder theorem gives `(2)`, and reduction to degree below `2A+2` gives
existence and uniqueness.  Substituting `T=j+N` in `(3)` proves `(1)`.

## 3. Roy budget

For Roy parameters, `A=N^(t0+o(1))` and the available invariant-jet order is
`K=N^(s0+o(1))`.  Since admissibility gives `s0>t0`, eventually

```text
2A+1 < K.                                           (4)
```

The binary spectral separation is therefore strictly inside the jet
budget and introduces no denominator or finite-place loss.

This does not finish node packing.  After `(1)`, repeated `(c,d,epsilon)`
labels must still be separated by the two-dimensional Roy node box before
taking the exterior product.  Independent-slot bivariate coefficient
interpolation would use order `A^2` nodes and is too expensive; the explicit
two-layer rank-four certificate shows that Pluecker straightening can do
better, but the uniform compression theorem remains open.

Reproducible construction and checks through `A=8`:
`computations/binary_spectral_jet_projectors.py`.
