# From the transversal product to orbit determinants

## 1. Conca's dimension bound

The row blocks of the orbit matrix are indexed by curve-output degree. The
two rows in block `k` have entries in the tail linear space `T_k`. Therefore
every maximal minor belongs formally to

```text
T_0^2 T_1^2 ... T_A^2 = K_A.
```

Conca's theory of products of linear spaces gives a standard-monomial upper
bound for such products and proves that generic spaces attain it. In our
notation the upper bound is exactly the Catalan/flag dimension. Thus the
finite determinant theorem asks whether the highly structured three-node
columns still attain the generic product dimension.

This is a useful reformulation, but Conca's generic theorem cannot be cited
directly: the orbit columns depend on one spectral ratio and jet identities,
whereas generic matrices have independent parameters.

## 2. Why direct total positivity fails

At `A=1,q=2`, among the 495 maximal minors one finds

```text
99  coefficientwise nonnegative,
15  coefficientwise nonpositive,
381 with mixed coefficient signs.
```

Hence the raw orbit matrix is not a subtraction-free planar path matrix, and
a direct LGV argument on its individual minors cannot prevent cancellation.
Any network proof must first pass to Plucker linear combinations or an ASL
standard basis.

## 3. The q=0 fiber is not coordinate from A=2

For `A=1`, the local Smith exponents happen to match the monomial statistic
`min(beta_0,beta_1)`. This does not persist naively. At `A=2`, one reduced
basis of the rank-85 `q=0` row space uses pivot monomials whose second-color
support sizes are distributed as

```text
support size 0: 12,
support size 1: 45,
support size 2: 26,
support size 3:  2.
```

Many monomials supported on only one second-color block are not pivots and
are exchanged for multi-block directions. The zero fiber is therefore a
genuine Plucker-mixed subspace, not a coordinate face of the transversal
polytope.

## 4. Remaining exact lemma

The right statement is a filtered ASL/Fitting assertion:

1. filter the orbit maximal-minor span by additive tail spaces;
2. identify its associated graded with a quotient of the Segre presentation
   of `T_0^2...T_A^2`;
3. use weighted Plucker straightening to show that the quotient has Conca's
   full standard-monomial Hilbert function after structural localization;
4. track the non-strict spectral-scale torsion by the local Toeplitz Smith
   tails rather than discarding it.

This combines the target's transversal ASL with the source's exterior
relations and is compatible with every computed obstruction.
