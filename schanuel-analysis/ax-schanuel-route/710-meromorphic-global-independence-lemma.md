# 710. Meromorphic proof of global column independence

The row-allocation problem can be bypassed for endpoint faithfulness by using
the meromorphic continuation of the column functions.

Let

```text
phi(S) = 2*tanh(sqrt(S)/2)/sqrt(S),
P(A,B) = A(1+AB)/B,
Q(A,B) = B(1+AB)/A.
```

The column indexed by `(i,j,c,d)` is

```text
A^L B^L [A^2 phi(A^2)]^c [B^2 phi(B^2)]^d P(A,B)^i Q(A,B)^j.
```

## Independence theorem

For every finite index set of quadruples `(i,j,c,d)`, these meromorphic
functions are linearly independent over `C`.

### Proof

Assume a finite relation.  Rewrite it as a polynomial in `phi(A^2)` with
coefficients in `C(A,B,phi(B^2))`.

The function `phi(A^2)=2*tanh(A/2)/A` is transcendental over `C(A)`: it has
simple poles at every `A=(2n+1) pi i`, while an algebraic function over
`C(A)` can have only finitely many poles on its compact algebraic curve.  The
same pole argument remains valid after adjoining the independent parameter
`B` and the meromorphic function `phi(B^2)`.  Hence every coefficient of the
polynomial in `phi(A^2)` vanishes.

Now regard each resulting coefficient as a polynomial in `phi(B^2)` over
`C(A,B)`.  The identical infinite-pole argument in the `B` variable forces
each coefficient of `phi(B^2)` to vanish.

For fixed `c,d`, the remaining relation is

```text
sum_(i,j) lambda_(i,j,c,d) A^(i-j) B^(j-i) (1+AB)^(i+j) = 0.
```

This is `sum lambda_(i,j,c,d) P^i Q^j = 0`.  The rational map

```text
(A,B) |-> (P,Q)
```

is dominant: with `x=AB` and `r=A/B`, one has

```text
P Q = (1+x)^2,       P/Q = r^2,
```

so its generic fibre is finite.  Therefore `P` and `Q` are algebraically
independent, and distinct monomials `P^iQ^j` are linearly independent.  All
coefficients vanish.

The formal power-series relation at `(A,B)=(0,0)` extends to this meromorphic
identity by analytic continuation, so the same conclusion holds for the
original coefficient columns in `Q[[A,B]]`. QED.

## Consequence for the route

This proves global endpoint faithfulness for every finite column family,
without selecting pairwise-disjoint coefficient rows.  Consequently a finite
nonzero coefficient minor exists by finite-dimensional linear algebra.  The
bicone/Hall construction remains relevant only for the stronger prescribed
cutoff and explicit determinant-sign ledger; it is no longer needed to prove
nonvanishing of the endpoint map itself.

The arithmetic `AFT(q0)` return square is still separate and remains the
nonconstant isolated-fibre gap.
