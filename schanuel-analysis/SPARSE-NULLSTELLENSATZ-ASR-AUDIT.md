# Sparse arithmetic Nullstellensatz audit for ASR

## 1. Available theorem

Krick--Pardo--Sombra and D'Andrea--Krick--Sombra give arithmetic
Nullstellensatz bounds in terms of intrinsic degrees, mixed heights, and, for
sparse systems, normalized Newton-polytope volume. A representative sparse
bound has height proportional to

```text
n^3 d V (h + log(number of equations) + O(n+d log d)),
```

where `n` is the number of variables and `V` is the normalized volume of the
combined support polytope.

## 2. Direct application is supercritical

The variables for the syzygy-resultant ideal are the coefficients of `P`, so

```text
n=(A+1)(B+1).
```

Although the orbit matrix is sparse in its geometric variables, its
certificate constants are homogeneous forms that generally occupy a
full-dimensional degree simplex in these coefficient variables. The generic
normalized volume is therefore comparable to a power such as `d^n`, not to a
boundary quantity `O(A+B)`.

Consequently neither the affine sparse theorem nor the multiprojective mixed
height theorem, used as a black box, yields the subcritical bound `(ASR)`.
They reproduce an elimination cost vastly larger than `N^u`.

## 3. Required specialization

The ideal is not an arbitrary sparse system. It is the ideal of constants of
adjacent syzygies of one striped confluent Krylov tensor. A useful theorem
must exploit its determinantal resolution, primitive contents, and
degree-one gap between boundary rows and constants before applying arithmetic
intersection theory. Equivalently, the relevant mixed volume must be computed
on the rank-one determinant-line modification, not in the full coefficient
simplex.

Thus the cited arithmetic Nullstellensatz theory supplies the correct height
formalism, but a new structured degree/height calculation is still required.
