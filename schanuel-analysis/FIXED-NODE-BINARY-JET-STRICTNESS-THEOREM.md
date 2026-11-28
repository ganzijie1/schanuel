# Fixed-node binary-jet duality and repetition barrier

## 1. The normalized jet matrix

Fix the actual orbit node `Z=U,W=2`. For additive level `h`, spectral color
`j in {0,1}`, and output layer `k<=h`, put `d=h-k`. In the coefficient of
`U^k`, the `r`-th invariant jet contributes

```text
(h)_d binom(r,d) j^(r-d).                              (1)
```

The factor `(h)_d=h!/k!` is independent of `r`. Normalize it away and form
the `2n x 2n` matrix

```text
C_n[r,(j,d)]=binom(r,d)j^(r-d),
0<=r<2n, j=0,1, 0<=d<n.                               (2)
```

## 2. Unimodularity

For `j=0`, the column `d` is the coordinate vector supported at row `r=d`.
Eliminating these first `n` columns leaves the consecutive Pascal minor

```text
[binom(r,d)]_(n<=r<2n, 0<=d<n),
```

whose determinant is one. Hence

```text
det C_n=plus_or_minus 1,
SNF(C_n)=diag(1,...,1).                                (3)
```

This is verified exactly through `n=10` in
`computations/fixed_node_binary_jet_duality.py`.

## 3. What the duality actually gives

For one output slot `(k,epsilon)` assigned the pair `(j,h)`, the row of
`C_n^(-1)` dual to `(j,d=h-k)` isolates its `U^kV^epsilon` coefficient with
factor `h!/k!`. This is an exact, integral local spectral/additive duality.

It does **not** follow that these vectors can be used independently in all
slots. If two slots in the same epsilon block have the same pair `(j,d)`,
the construction gives the same source vector twice, whose exterior product
is zero. The principal root is the sharp counterexample: its forced matching
has `h=k`, hence `d=0` in every layer, and would repeat the same vector `n`
times.

Thus (3) proves that jet order separates distinct `(j,d)` labels at no
integral cost, while node variation is still required to resolve repeated
labels. It complements, but does not replace, the consecutive-node
Vandermonde root theorem.

## 4. Exact limitation

For spectral colors `j=0,...,B`, the analogous full Hermite matrix has
`(B+1)n` columns. Complete fixed-node inversion therefore needs that many
jets. In the Roy parameter region,

```text
K=N^s0,       n(B+1)=N^(t0+t1),       s0<t0+t1.
```

Even for `B=1`, full strictness therefore remains a node-jet packing
problem. For growing `B`, the analogous full Hermite matrix has `(B+1)n`
labels, while Roy supplies fewer jets. The remaining task is to combine the
two-dimensional node box with this local duality, assigning repeated labels
to distinct nodes without paying the full product `nB`.
