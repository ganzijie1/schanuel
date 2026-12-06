# The first anchor order is at most the constraint rank

## 1. Abstract flag lemma

Let `E` be an `R`-dimensional vector space and let

```text
ell_0,...,ell_(R-1) in E^*                               (1.1)
```

be a basis of the dual.  Let `K subset E` have codimension `c<R`.

### THEOREM 1.1 -- FIRST-SURVIVAL BOUND

There is an index

```text
0<=S<=c                                                   (1.2)
```

such that `ell_S|_K` is nonzero.

### Proof

If all of `ell_0,...,ell_c` vanished on `K`, then

```text
K subset intersection_(j=0)^c ker ell_j.
```

The right side has codimension `c+1`, because the functionals are
independent, whereas `K` has codimension `c`.  This is impossible. QED.

The result uses the actual rank `c` of the constraint map, not merely the
number of displayed equations.

## 2. Application to the toric cylinder

For the Laurent box `B_V`, the anchor Taylor rows are

```text
ell_S(P)=(1/S!)D_a^S P(1)
        =sum_nu c_nu (nu dot a)^S/S!.                     (2.1)
```

The rational independence of `a_1,...,a_m` makes the frequencies
`nu dot a`, `|nu_i|<=V`, pairwise distinct.  Hence the first

```text
R_V=(2V+1)^m                                              (2.2)
```

rows form a confluent-free Vandermonde isomorphism and satisfy the
hypothesis of Theorem 1.1.

Let `K_(V,T)` be the kernel of

```text
D_a^j P|_Y=0,       0<=j<T,
```

and let `c_(V,T)` be the actual rank of these conditions.  Then the first
anchor survival order obeys

```text
S<=c_(V,T)<=C_Y T V^(m-2).                                (2.3)
```

For the abundant parameters `T=V^2/omega` of note 247,

```text
S<=C_Y V^m/omega,
log(S+1)=O_Y(log V).                                      (2.4)
```

This sharpens `S<R_V` in note 247 by the factor `omega` and, more
importantly, identifies the first-survival range with the constraint rank.

## 3. Arithmetic consequence and remaining limit

Equation (2.4) removes any possibility that an uncontrolled super-polynomial
anchor order is responsible for the height gap.  In the desired bound

```text
h(A_S^prim)<=C_Y(V log V+T+log(S+1)),                     (3.1)
```

the explicit `log(S+1)` term is only `O(log V)`.

It does **not** prove (3.1).  In monomial coordinates the raw row (2.1) has
height of order `S log V`, and division by `S!` moves rather than removes
its finite-place content.  The remaining theorem is precisely a saturated
maximum-slope statement for one of the first `c+1` quotients.  The bound
above narrows the flag length on which that theorem must be proved from
`R_V` to the actual normal-constraint rank `c_(V,T)`.

## 4. Interaction with Padé contact

A diagonal Padé approximant of order `N` has the same Taylor rows as the
exponential through order `2N`.  Taking

```text
2N>c_(V,T)                                                (4.1)
```

therefore represents the guaranteed first-survival row exactly on the
Padé curve of note 277.  This gives a finite algebraic model of the entire
relevant anchor flag.  Its coefficient height is still `N log N`, and note
277's determinant-height comparison must account for it; exact contact
alone does not yield the product-formula contradiction.

