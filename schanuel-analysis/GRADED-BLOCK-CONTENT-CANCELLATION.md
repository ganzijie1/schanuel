# Graded block content and global cancellation

## 1. Every allowed graded block has full rational span

Group coefficient inputs at additive degree `i` as `(p_i,r_i)` and curve
outputs at degree `r` as `(U^r,U^rV)`. Projection of the orbit-column operator
space to the corresponding `2 x 2` block has dimension

```text
4  if r<=i,
0  if r>i.
```

This was checked exactly for all blocks through additive degree five. The
support is therefore precisely the block-triangular support predicted by the
nested-tail Hall inequalities.

At node one, using jets zero and one and multipliers `1,V`, the four projected
operators have determinant

```text
-q^2 Delta_(i,r)^2,                                    (1)
```

where, writing

```text
(U+V)^i=f_i(U)+g_i(U)V,
```

one has

```text
Delta_(i,r)=f_(i,r)^2-g_(i,r)(g_(i,r)+g_(i,r-1)).       (2)
```

No zero of (2) was found for `0<=r<=i<=40`, so (1) is a convenient
characteristic-zero full-rank certificate.

## 2. Blockwise integer inversion is too expensive

The gcds of all integral `4 x 4` minors of the projected blocks at `q=2`
already include

```text
i=3: 18,
i=4: 16,64,
i=5: 50,2500,
i=6: 81,1600,36,
i=7: 98,9604,
i=8: 896^2,392^2,32^2.
```

Thus a proof that independently inverts every graded block accumulates primes
`3,5,7,...` and large powers. It risks the same factorial/content explosion
as the rejected full Smith inverse.

## 3. The contents cancel globally

For `A=2`, `q=2`, and initial spectral scale one, complete modular span tests
give

```text
characteristic 3: rank 211,
characteristic 5: rank 211,
characteristic 7: rank 211.
```

In each case 211 is the full nested-tail flag dimension, reached after the
same 11355 column subsets. Hence the global Plucker coefficient lattice has no
`3`, `5`, or `7` defect at this level, even though individual graded blocks do.

The cancellation must come from Plucker straightening relations that mix
additive layers. This rules out any proof organized as a product of local
block inverses. The correct Rees proof has to retain the entire exterior
complex and establish global unimodularity after only the genuine structural
factors `q`, `q-1`, the initial spectral scale, and higher-spectral Euler
collisions are inverted.

The block-content calculation is reproduced by
`computations/graded_block_content_scan.py`.

Polymatroid exchange cannot be implemented by a coefficient-side stabilizer
of individual orbit columns: from `A=2` onward that stabilizer is scalar. The
required cancellation is genuinely exterior; see
`RIGHT-STABILIZER-EXCHANGE-BARRIER.md`.
