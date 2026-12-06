# The aligned confluent determinant saturates the collision gain

## 1. Exact aligned minor

Take the aligned radial/tangent frame on the consecutive grid

```text
i,j=0,...,n-1.                                             (1.1)
```

Fix an integer `m>=1`, put `T=mn`, and assume the polynomial confluence
degree satisfies `U>=m-1`.  In the radial factor choose the `T` functions

```text
z^b exp(i z),           0<=i<n,       0<=b<m.             (1.2)
```

and the first `T` divided Taylor rows at zero.  The ordinary confluent
Vandermonde formula, followed by row division by `q!`, gives

```text
Delta_rad
 = [product_(b=0)^(m-1)b!]^n
   product_(0<=i<j<n)(j-i)^(m^2)
   /product_(q=0)^(mn-1)q!.                               (1.3)
```

Writing `G` for the Barnes function, `G(r+1)=product_(q=0)^(r-1)q!`,

```text
Delta_rad=G(m+1)^n G(n+1)^(m^2)/G(mn+1).                 (1.4)
```

If divided source columns `z^b/b!` are used, the first factor in (1.4) is
absent.  This changes only a lower-order term in the limit below.

The tangent factor with rows `1,j,...,j^(n-1)` becomes determinant one
after its ordinary Newton normalization.  Hence the two-dimensional square
minor is

```text
Delta_2=Delta_rad^n.                                      (1.5)
```

## 2. Asymptotic content

Use

```text
log G(N+1)=1/2 N^2 log N-3/4 N^2+O(N log N).              (2.1)
```

First fix `m=x` and let `n` tend to infinity.  Equations (1.4)--(2.1)
give

```text
log|Delta_rad|
 =-1/2 T^2 log x+O_x(T^2),                                (2.2)

log|Delta_2|
 =-1/2 nT^2 log x+O_x(nT^2).                              (2.3)
```

The leading term is unchanged by divided source columns because
`n log G(x+1)=o_x(T^2)` as `n->infinity`.

## 3. Consequence for the proposed collision contradiction

The negative term in (2.3) has exactly the scale of the collision saving
in note 254.  It is not an extra small-value gain: it is the archimedean
appearance of the unavoidable confluent factorial/Vandermonde content.
At finite places, or after primitive row saturation, the product formula
restores the same determinant-line contribution.

Therefore the normalization-scalar estimate (5.1) of note 267 cannot hold
with a constant `o(log x)` for the raw full-row Hermite matrix.  The
projective Plucker bound omits precisely the scalar measured by (1.4).

### THEOREM 3.1 -- RAW COLLISION IS ARITHMETICALLY CRITICAL

The fixed-ratio arithmetic target in Section 4 of note 254 is false for
the aligned model if it is based only on the full-row collision matrix and
its primitive row lattice.  The collision upper bound and the confluent
content have the same leading `nT^2 log x` scale.

This does not contradict the geometric rank theorem of notes 265--266.
It shows that rank alone cannot turn the collision estimate into a
product-formula contradiction.

## 4. What the pi proof has that is missing here

The 2026 `pi` proof combines collision saving with a second alternative:
rows that do not collide sufficiently are forced into large transverse
indices, where rational approximations give an additional smallness gain.
Its interpolation weights are fixed before the asymptotic degree and its
arithmetic preparation is matched to those approximations.

The current Schanuel adaptation retained the collision term but replaced
the approximation alternative by a bare tangent Hasse packet.  Equation
(2.3) proves that this partial transfer is insufficient.

## 5. Revised target

Note 285 extends the obstruction from the aligned initial-segment minor to
arbitrary choices of radial confluence columns: the exact identity
`sum Taylor orders = sum confluence orders + node degree` shows that moving
content out of the Vandermonde determinant puts exactly the same amount
into polynomial circle growth.  Thus source abundance and minor selection
alone do not provide the missing surplus.

Any viable full-row route must create a **surplus** beyond (2.3), for
example by one of the following mechanisms:

1. algebraic approximations to the transcendental specialization parameter
   at many controlled places;
2. a second family of rows whose large transverse indices carry genuine
   arithmetic smallness, as in the `pi` proof;
3. several algebraic dilation centers with a collision gain larger than
   their exact confluent content; or
4. a counterexample-locus relation that removes a positive fraction of
   the factorial determinant line before the analytic estimate.

Without such a surplus, the product formula is an equality ledger rather
than a contradiction.
