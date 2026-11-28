# Conservation law for simultaneous transverse jets and spectral blocks

## 1. The tempting product construction

Two independent refinements of Waldschmidt's auxiliary construction are
available:

1. restrict the `W`-degree to many disjoint blocks;
2. impose smallness simultaneously on `J^bP`, where `J=W partial_W`.

Separately, both have the standard exponent

```text
h_J=1+t0+t1-2u.
```

It is tempting to combine `N^h` transverse orders with `N^c` spectral
blocks and claim `N^(h+c)` independent modes, perhaps as large as
`N^(2h_J)`.  This double counting is invalid because both refinements spend
the same coefficient-dimension budget.

## 2. Loss inside one block

Take a `W`-degree block of width

```text
J_block=N^b.
```

With `deg_Z P=N^t0`, the number of coefficient variables in that block is

```text
L_block=N^(t0+b+o(1)).                         (1)
```

For one auxiliary function, the affine-dimension argument behind the
multivector Waldschmidt lemma leaves an exceptional codimension

```text
C_1=N^(2u-1+o(1)).                             (2)
```

If smallness is imposed simultaneously for `J^rP`, `0<=r<N^h`, the number
of complex linear forms is multiplied by `N^h`.  The same box count therefore
gives

```text
C_h=N^(h+2u-1+o(1)).                           (3)
```

This is also forced at the origin: the rows indexed by `(k,r)` have exact
rank `K(H+1)` in the valid degree range, so the factor `N^h` is not a loose
upper bound.

To retain even one asymptotically full short space in every block, `(1)`
must dominate `(3)`.  Hence

```text
b > h+2u-1-t0.                                 (4)
```

## 3. Number of blocks

The full `W`-degree range has length `N^t1`, so blocks of width `N^b` provide
at most

```text
N^c,  c<t1-b.                                  (5)
```

Combining `(4)` and `(5)` gives

```text
c < 1+t0+t1-2u-h = h_J-h.                     (6)
```

Therefore the total number of labelled transverse-block modes satisfies

```text
h+c < h_J.                                     (7)
```

The allocation is fungible: one may spend the budget on more `J` orders or
on more spectral blocks, but their exponents cannot be added beyond `h_J`.

For the standard tuple, `h_J=0.1`.  Examples are

```text
h=0       => c<0.1,
h=0.04    => c<0.06,
h=0.08    => c<0.02.
```

There is no `N^0.2` combined family.

## 4. Uniform consequence in the Roy region

Roy admissibility implies

```text
h_J<t0,  h_J<t1,  h_J<1/2.
```

By `(7)`, every construction obtained solely by partitioning the coefficient
box in `W` and repeating the same Waldschmidt constraints for powers of `J`
has fewer than `N^t0` effective mode labels.  It cannot fill the curve
section rank, recover the full `W` spectrum, or by dimension alone force a
short vector into the rank-one certificate quotient.

This does not rule out using the large short dimension *inside* each block.
It rules out treating the block count and transverse-jet count as independent
sources of codimension.  A successful use of the internal dimensions must
prove a new incoherence statement for their images under the discrete-flow
Macaulay map.

## 5. Research implication

The conservation law narrows the missing theorem.  It cannot be obtained by
tensoring the existing block and `J` constructions.  It must exploit one of:

- cancellation between primitive Plucker coordinates from different blocks;
- a lower bound for principal angles between block images modulo `G`;
- a structured interpolation identity whose height is shared across blocks;
- an arithmetic property of the two-dimensional node set
  `(mU+nV,2^m3^n)` not already counted by the Waldschmidt box constraints.

