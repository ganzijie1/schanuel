# Pointed maximum-slope barrier

## 1. Average determinant height is not enough

Let `K_rad` be the envelope-quotient kernel and let `[ell_S]` be the first
surviving pointed class of note 190. Arithmetic Hilbert--Samuel and the
integral Wronskian determinant control the **average** slope of the kernel
and row lattices. They do not imply a bound for the single quotient line
`K[ell_S]`.

In general an arithmetic lattice can have small average slope while one
successive quotient carries nearly all of its degree. Therefore

```text
total determinant height = O(rank * L log L)    (1.1)
```

does not imply

```text
h([ell_S])=O(L log L).                          (1.2)
```

The implication (1.1) -> (1.2) is exactly the missing balancedness or
maximum-slope statement.

## 2. Exact rank-two arithmetic data

The tool `tools/analyze-positive-anchor-cofactors.py` now reports the
primitive projective height of the full Cramer vector. It supports both the
raw divided-power matrix and the integral row normalization obtained by
multiplying radial order `q` by `q!`.

For the terminal rank-two matrices one obtains:

```text
L  source rank  terminal q  normalization  det(num/den bits)  primitive bits
1       36           5       raw                 1/34               13
1       36           5       q!                 81/1               12
2      225          14       raw               353/1859            427
2      225          14       q!               2625/1               424. (2.1)
```

Thus factorial row normalization clears the determinant denominator but
barely changes the primitive pointed height. The height is genuine cofactor
geometry, not merely a factorial-coordinate artifact.

At the same time, the normalized primitive bits per source dimension are
approximately

```text
0.33 for L=1,       1.88 for L=2,               (2.2)
```

which is consistent with an average `O(L log L)` law. Two degrees are not
evidence for a theorem, but they sharply distinguish the plausible average
bound from the still unproved maximum-slope bound.

The `L=3` exact rational inverse did not finish within two minutes. Modular
rank certificates remain fast, so further arithmetic experiments should
use local Smith valuations rather than a global Cramer inverse.

## 3. Correct arithmetic target

Let `Lambda_K` be the integral kernel lattice and filter its dual by the
normalized anchor jets:

```text
F_s=Sat(im((J^E)^*)+K ell_0+...+K ell_s).       (3.1)
```

At the first survival order, `F_(S-1)` has the same rational span as the
jet row lattice and `F_S/F_(S-1)` is a nonzero rank-one lattice.

### TARGET 3.1 -- POINTED MAXIMUM-SLOPE BOUND

Prove uniformly that

```text
widehat deg(F_S/F_(S-1))
 <=C_K(L log L+T log N+log(S+1)),               (3.2)
```

after removing the explicit collision divisor and Hasse-factorial content.

This is stronger than the total determinant estimate of note 176 and
weaker than total positivity of every terminal minor. It is precisely the
one quotient needed by the product formula.

## 4. Spectral formulation

If the filtered row lattice decomposes into primary strings for a
self-adjoint Hahn/Krawtchouk operator and the anchor vector is cyclic on
each string, then consecutive quotient slopes differ by the logarithmic
height of one recurrence coefficient. Those coefficients have size
polynomial in `L,T,N`, giving (3.2) by summation over a single step rather
than over the full rank.

This explains the exact spectral requirement:

```text
not:  diagonalize the terminal matrix;
but:  identify the integral pointed filtration with consecutive
      primary steps of the Jacobi lattice.       (4.1)
```

The endpoint Vandermonde theorem of note 156 proves cyclicity for an
abstract scalar Jacobi matrix. Notes 166--173 show that the raw radial
kernel is not invariant and that the required identification must pass
through the conormal/Koszul chain lift. Closing that filtered integral
intertwiner would prove TARGET 3.1.

