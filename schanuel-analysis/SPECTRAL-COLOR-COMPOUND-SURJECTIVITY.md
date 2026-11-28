# Spectral-colour compound surjectivity

## 1. Local Pascal compound lemma

Let `P_n=(binom(j,i))_(0<=i,j<n)` and

```text
X_lambda(p,r)=p I_n+lambda r P_n.
```

Fix `a` with `2a<=n`.  For every `s=0,...,a`, take rows and columns

```text
R_s = {0,...,s-1} union {2s,...,a+s-1},
C_s = {s,...,2s-1} union {2s,...,a+s-1}.              (1)
```

The lower-left cross block is zero, the second diagonal block is upper
triangular with diagonal `p+lambda r`, and the first diagonal block is the
consecutive Pascal minor

```text
P_n[{0,...,s-1},{s,...,2s-1}],
```

whose determinant is one.  Hence

```text
det X_lambda[R_s,C_s]
  = (lambda r)^s (p+lambda r)^(a-s).                  (2)
```

At `lambda=1`, the `a+1` forms in (2) are a unitriangular basis of
`Sym^a(Z^2)` when ordered by the `r` exponent.  For `lambda=q^m`, they remain
a basis over `Z[q,q^(-1)]`.

Thus the coefficient lattice of all `a`-minors of one Pascal block maps
onto the complete binary-form lattice whenever `2a<=n`.  This is an
integral statement, not merely characteristic-zero rank.

## 2. Six blocks cover every required colour degree

The common spectral operator is the direct sum of six blocks

```text
B = direct_sum_(m=0,1,2) direct_sum_(epsilon=0,1) q^m P_n.
```

For `n>=2`, each block can carry any degree

```text
a_j <= floor(n/2).
```

Since

```text
6 floor(n/2) >= 2n,
```

every required exterior degree `0<=t<=2n` can be written

```text
t=a_1+...+a_6,       0<=a_j<=floor(n/2).               (3)
```

Block-diagonal compound minors multiply.  The multiplication maps

```text
Sym^(a_1)(Z^2) tensor ... tensor Sym^(a_6)(Z^2)
  -> Sym^t(Z^2)
```

are integrally onto, because every binary monomial of degree `t` is a
product of binary monomials of the allocated degrees.  Combining this with
(2) proves:

> For `n>=2` and every `t<=2n`, the coefficient lattice of all `t`-minors
> of `pI+rB` surjects onto `Sym^t(Z[q,q^(-1)]^2)`.

No collision factor `q-1` is needed for this local colour statement.

## 2a. Full rational range and exact factorial support

The forward Stirling form removes the restriction `2a<=n` after passing to
characteristic zero.  Since `P_n-I` is integrally conjugate to the weighted
lowering matrix `K_n`, the pencil is equivalent to

```text
(p+r)I_n+rK_n.
```

For every `0<=k<=a<n`, take columns `1,...,a` and rows

```text
{0,...,k-1} union {k+1,...,a}.
```

The unique bidiagonal matching lowers the first `k` columns and keeps the
rest, giving the exact minor

```text
k! r^k (p+r)^(a-k).                                  (4)
```

The forms (4) are a basis of `Sym^a(Q^2)`.  Hence every compound degree
`a<n`, not merely `2a<=n`, is rationally surjective.  Its integral cokernel
is supported only at primes at most `a`; the earlier `2a<=n` construction
is the sharper unit-lattice range.  For example, at `(n,a)=(3,2)` the full
Smith invariants are `(1,1,2)`, exactly the factorial defect seen in the
first mixed six-block packet.

## 3. What has now been removed from the main obstruction

In the height decomposition of the flag target, every top-layer colour
factor `Sym^(h+2)(p_A,r_A)` has degree at most `2n`.  The theorem above gives
its complete integral transition lattice from the common right action `B`.
Therefore the local `sl_2`/colour transition is closed on every *full
compound source packet* after inverting only the spectral scale `q`.

The observed global rank loss at `q=1` must consequently occur in coupling
the additive Krylov layers and exterior Plucker coordinates; it is not a
failure to generate the binary colours inside one layer.  The remaining
uniform theorem can be narrowed to the uncoloured additive strictness map.
Once additive strictness supplies the full degree-`t` compound packet (not
merely one invariant vector in it), the construction above fills its entire
`p_A,r_A` symmetric-power factor without further factorial or collision
loss.  Proving that the additive associated graded really exposes this full
packet remains part of the main lifting theorem; the compound lemma does not
assert it automatically.

The case `n=1` is exceptional because the Pascal blocks are scalar.  It is
already covered by the explicit base calculation and does not enter the
inductive step `n-1 -> n`.
