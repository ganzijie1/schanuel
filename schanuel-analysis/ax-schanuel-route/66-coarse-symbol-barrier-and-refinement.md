# The coarse-symbol barrier and the refined boundary symbol

## 1. The Newton leading monomials are too coarse

The leading double-cover monomial from note 65 is

```text
x^(L+d+m+2U)y^(L-d+m+2V),                         (1.1)
```

where

```text
-L<=d<=L,
0<=m<=L-|d|,
0<=U,V<=2L.
```

There are `M^2=(L+1)^2(2L+1)^2` source columns, but many columns have the
same monomial (1.1).

### THEOREM 1.1 -- COARSE SYMBOL COUNT

The number of distinct monomials in (1.1) is exactly

```text
17L^2+6L+1.                                        (1.2)
```

In particular, the ordinary cone-degree initial map has rank only
`O(L^2)` and cannot prove the required `Theta(L^4)` full rank.

### Proof

Put

```text
p=L+d+m,       q=L-d+m.
```

The possible base pairs are exactly

```text
0<=p,q<=2L,
p+q>=2L,
p=q mod 2.                                         (1.3)
```

Adding `2U,2V` shows that the reachable exponent pairs have equal parity
inside the square `[0,6L]^2`, except for the equal-parity triangle

```text
A+C<2L.
```

The square contains

```text
(3L+1)^2+(3L)^2=18L^2+6L+1
```

equal-parity pairs.  The omitted triangle contains `L^2` pairs.  Their
difference is (1.2).

The maximum collision multiplicity is

```text
(L+1)(L+2)/2,                                      (1.4)
```

attained in the interior where all rectangle weights can contribute.

## 2. Why the degeneration loses the needed information

Replacing

```text
(exp(z)-1)^U
```

by its first Taylor monomial `z^U` collapses a perfect exponential system
to an ordinary monomial ideal.  It forgets both:

1. the `B` distinct eigenfrequencies `exp(avz)`;
2. the polynomial Jordan order `z^r exp(avz)` detected by powers of
   `P(partial_z)`.

Those are precisely the dimensions that grow across the radial blocks and
eventually supply `Theta(L^4)` pivots.  The count (1.2) therefore does not
contradict the Weyl--Veronese route; it shows that cone degree alone is the
wrong filtration.

### BARRIER 2.1 -- FIRST-MONOMIAL SPECTRAL SEQUENCE

No argument may infer the one-center Hilbert formula from exactness of the
ordinary leading-monomial complex.  Its rank is bounded by (1.2), so its
associated graded cannot be isomorphic to the actual Stirling jet module.

This corrects the overly strong possible reading of Corollary 4.1 in note
65: the Veronese presentation controls the *type* of residual collision,
but the higher exponential/Jordan layers remain indispensable.

## 3. The refined symbol

The correct associated graded object keeps three gradings:

```text
boundary degree b     -> even/odd Veronese module R or M,
frequency root v      -> exp(avz), 0<=v<B,
Jordan order r        -> z^r exp(avz).             (3.1)
```

By Theorem 1.1 of note 62,

```text
ker P(partial_z)^h
 = direct_sum_(v=0)^(B-1)
   exp(avz)K[z]_(<h),                              (3.2)
```

so the `(v,r)` part has exact dimension `Bh`.  It must not be replaced by
the single Taylor monomial of `(exp(az)-1)^V`.

The refined symbol complex is therefore the tensor product, with the radial
shifts of note 58, of

```text
the R/M parity matrix factorization of note 63,
the rectangle Koszul cutoff of note 64,
B ordinary Weyl Jordan chains from note 62.         (3.3)
```

## 4. Euler characteristic of the refined complex

The proved layerwise boundary chains contribute the generator series

```text
4x+2x^2/(1-x).                                     (4.1)
```

The odd Veronese class, shifted by the first tail block `b+2`, contributes

```text
2x^3/(1-x^2).                                      (4.2)
```

Their sum is

```text
(4x+2x^2)/(1-x^2),                                 (4.3)
```

whose block multiplicities are `4,2,4,2,...`.  The cumulative active
relation count through block `r` is

```text
delta_r=3r+(r mod 2).                              (4.4)
```

Consequently the Euler characteristic of the refined symbol gives exactly

```text
g_L(q)=B+2q-delta_floor(q/B)                       (4.5)
```

before the rectangle source dimension is exhausted.

Equation (4.5) is an Euler-characteristic calculation.  It becomes the
actual rank only after refined-symbol exactness is proved.

## 5. The corrected comparison target

### TARGET REFINED-SYMBOL-EXACTNESS

Construct a filtered complex for the centered Stirling map whose associated
graded is (3.3), not the coarse monomial map of Section 1, and prove:

1. the Newton transform of note 65 identifies the Hamiltonian weight
   filtration;
2. the Appell transform is used only to prove characteristic-zero
   exactness of the `(v,r)` chains;
3. the integral Stirling basis gives a filtration-preserving lattice after
   pulling the proof back;
4. the Koszul cutoff is the only finite-length correction at the vertex;
5. the associated-graded terminal pairing is the Macaulay anchor pairing.

If these hold, filtered-complex exactness and (4.5) imply

```text
rank J_L(T)=min(M^2,G_L(T))
```

with `G_L` from note 56.

## 6. Next concrete test

The refined complex predicts not merely ranks but canonical quotient bases.
For `L=5`, block `5` has a two-dimensional residual quotient after the
`b=1` complex, supported in layers `0,...,7`.  Map those two representatives
to the two extremal generators `x,y` of the shifted odd Veronese module for
`b=3`.  Equality of the transition matrix with the Appell/Jordan basis,
up to a nonzero triangular diagonal, is the first finite certificate of
`REFINED-SYMBOL-EXACTNESS`.
