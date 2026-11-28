# Shifted Pascal Smith lemma for ordinary jets

## 1. Exact one-layer factorization

Fix one spectral weight `j`. On its coefficient polynomial `P_j(Z)`, the
mixed invariant derivative acts as `partial_Z+j`. Relative to the additive
divided-derivative coordinates

```text
P_j^[r] = partial_Z^r P_j / r!,       0<=r<=A,
```

the first `A+1` ordinary jets have transition matrix

```text
C_j(k,r) = (k)_r j^(k-r)
         = binom(k,r) j^(k-r) r!,     0<=k,r<=A.       (1)
```

Write `C_j=S_j diag(0!,1!,...,A!)`. The matrix

```text
S_j(k,r)=binom(k,r)j^(k-r)
```

is lower unitriangular over `Z`; its inverse is `S_(-j)`. Consequently

```text
SNF(C_j)=diag(0!,1!,...,A!),                          (2)
```

and the exponent of its cokernel is exactly `A!`, independently of `j`.
This is an identity over `Z`, including all small characteristics.

## 2. Relevance to the adjacent mapping cone

Formula (2) supplies the desired one-factorial bound for every diagonal
spectral block of an associated-graded ordinary-jet map. A direct sum of
such blocks still has cokernel exponent dividing `A!`; it does not multiply
the factorial by the number of blocks. Together with the rank-free lattice
comparison, this is precisely the local arithmetic statement needed after
a strict filtration has separated the spectral layers.

## 3. Necessary limitation

The Roy data before taking the associated graded are sums of all spectral
layers. Their matrices `S_j` differ with `j`, while the geometric node also
translates `Z`. Therefore one may not apply (2) independently to the raw
mixed packet. Doing so would amount to the false complete spectral
interpolation ruled out by `CONFLUENT-SMITH-EXPONENT-BARRIER.md`.

The remaining theorem is now sharper: prove that the exterior
degree-filtration mapping cone is strict over the structural localization,
so that its arithmetic diagonal blocks really are the `C_j` of (1) plus the
node Casoratian blocks. The former cost one `A!` in exponent; the latter cost
only the spectral and orbit-collision factors.

`computations/shifted_pascal_smith.py` verifies (2) through `A=7` at several
positive, zero, and negative spectral weights.
