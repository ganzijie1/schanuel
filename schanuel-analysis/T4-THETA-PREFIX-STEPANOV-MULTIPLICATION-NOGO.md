# Theta prefix composition and the Stepanov multiplication boundary

Date: 2026-11-28

## 0. Verdict

Let

```text
ev: K[Z,W] -> K[[x]],   Z |-> x,   W |-> exp(x)
```

in characteristic zero.  The ordinary way to turn low-order certificates
into one certificate whose order is their sum is multiplication.  It is
exact, but it is not a compression:

```text
ord ev(product_l P_l) = sum_l ord ev(P_l),
deg_Z(product_l P_l) <= sum_l deg_Z(P_l),
deg_W(product_l P_l) <= sum_l deg_W(P_l),
log ||product_l P_l||_1 <= sum_l log ||P_l||_1.
```

Thus using `H` full-budget theta layers gives the desired order but charges
the degree and coefficient budgets `H` times.  Splitting the degree budgets
among the layers removes that overrun but also removes the proposed height
gain.  Ordinary multiplication cannot realize the same-map arithmetic
compression required by the active Schanuel packet.

Linear recombination has the opposite defect.  It preserves the ambient
bidegree, but its valuation is generically the minimum input valuation, not
the sum.  Raising the order requires solving the missing Taylor equations
again and therefore supplies no automatic Stepanov surplus.

```text
PRODUCT_ADDS_EXACT_EXPONENTIAL_ORDERS:              PROVED
PRODUCT_ADDS_BIDEGREE_BUDGETS:                      PROVED
PRODUCT_LOG_L1_HEIGHT_IS_SUBADDITIVE_SUM:            PROVED
LINEAR_SUPERPOSITION_ADDS_ORDERS_UNIFORMLY:          FALSE
POWER_SUBSTITUTION_COMPRESSES_ORDER_VS_DEGREE_CHAR0: FALSE
EXP_GRAPH_GROUP_ENDOMORPHISM_AMPLIFIES_ORDER:        FALSE
NAIVE_THETA_PREFIX_MULTIPLICATION_COMPRESSES_HEIGHT: FALSE
FROBENIUS_LIKE_THETA_ENDOMORPHISM:                  OPEN
SAME_MAP_ADDITIVE_VALUATION_RETURN:                 OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Exact local-ring statement

Because `K[[x]]` is a discrete valuation domain, nonzero series satisfy

```text
ord(fg)=ord(f)+ord(g).                              (1.1)
```

The evaluation map is a ring homomorphism, so (1.1) proves the first
identity.  Polynomial multiplication gives the two degree inequalities.
For the coefficient `l1` norm, convolution and the triangle inequality give

```text
||PQ||_1 <= ||P||_1 ||Q||_1,                       (1.2)
```

and iteration proves the logarithmic-height bound.

These statements are sharp on monomials.  In particular, there is no hidden
discount from packaging the multiplication as a theta prefix or a Rees
product: any such packaging must exhibit a further quotient, isogeny, or
divisibility theorem that lowers the normalized target cost.

## 2. Why addition does not repair it

For series `f_l=x^(n_l)u_l` with `u_l(0) != 0`, a generic linear combination
has order `min_l n_l`.  Even when all `n_l=n`, cancellation beyond `n`
requires explicit linear equations on the leading coefficients.  Repeating
this through order `sum n_l` recreates the original jet system rather than
compressing it.

So the two elementary composition laws give exactly the forbidden tradeoff:

```text
addition:       degree cheap, valuation not additive;
multiplication: valuation additive, degree/height additive.
```

## 3. Stepanov/Frobenius comparison

The finite-field Stepanov gain escapes this tradeoff because Frobenius makes
`d(g^p)=0`; high multiplicity appears without paying `p` independent
derivative conditions.  In characteristic zero, the direct analogues do not
compress:

```text
x |-> x^H       multiplies both order and polynomial degree by H,
W |-> W^H       sends exp(x) to exp(Hx) and multiplies W-degree by H.
```

Consequently a useful theta operator must be more than multiplication or
power substitution.  It must provide a normalized arithmetic endomorphism
or correspondence for which valuation grows by `H` while adelic degree and
height grow by `o(H)`, and it must preserve the mod-16 mark.  This is the
precise characteristic-zero Frobenius replacement still missing.

## 4. Interaction with the arcsine layers

Largest-remainder rounding constructs `H` integer low-order arcsine layers,
each of order about `T/H` and endpoint load
`O(T/(H sqrt(B))+1)`.  Multiplying their auxiliary functions restores total
order `T`, but (1.2) sums their coefficient costs and the bidegrees sum as
well.  Therefore the rounding theorem alone cannot convert the per-layer
`21/20-eta` exponent into the height of one active certificate.

The remaining target is not another load-balancing lemma.  It is a genuinely
compressed same-map theta return, equivalently a characteristic-zero
Stepanov operator that defeats the elementary addition/multiplication
tradeoff above.

## 5. Algebraic-group endomorphisms do not supply Frobenius

Put `G=G_a x G_m`.  In characteristic zero the cross homomorphisms
`G_a->G_m` and `G_m->G_a` are trivial, so a group endomorphism of `G` has
the form

```text
(Z,W) |-> (a Z,W^n).                                (5.1)
```

Preservation of the formal exponential graph requires
`exp(a x)=exp(x)^n=exp(n x)`, hence `a=n`.  For `n != 0`, pullback along the
graph sends a restricted series `f(x)` to `f(nx)`.  Its leading coefficient
is multiplied by a nonzero power of `n`, and therefore

```text
ord_x f(nx)=ord_x f(x).                             (5.2)
```

For `n=0` the map collapses the graph and cannot be an injective observation.
Thus no ordinary algebraic-group multiplication or Adams operation amplifies
the exponential order.  A Frobenius-like supplier must leave this standard
endomorphism class or obtain its gain from arithmetic divisibility rather
than geometric ramification.

## 6. Audit

Run:

```powershell
python computations/check_t4_theta_prefix_stepanov_multiplication_nogo.py
```

The checker verifies valuation additivity on truncated series, bidegree and
`l1` convolution bounds, the linear-superposition counterexample, and the
active exponent identity.
