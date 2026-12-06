# The excess-intersection determinant under dilation

## 1. The defect is a tangent obstruction space

Let

```text
G=Ga^m x Gm^m,
Gamma={(x,exp(x))},
```

and let `W` be the `Qbar`-Zariski locus of a hypothetical minimal
counterexample `p`, with

```text
dim W=r<m.
```

The compressed Khovanskii system is simple on `Gamma`. Its defining
polynomials lie in the ideal of `W`. Therefore

```text
T_p W intersect T_p Gamma = 0.
```

Indeed a vector in the intersection would be killed by the differentials of
all those polynomials, contradicting invertibility of the restricted
Khovanskii Jacobian.

Define the excess obstruction space

```text
E_p=T_p G/(T_p W+T_p Gamma).
```

### THEOREM 1.1 (geometric realization of the Schanuel defect)

There is an exact sequence

```text
0 -> T_p W direct-sum T_p Gamma -> T_p G -> E_p -> 0,
```

and

```text
dim E_p=m-r.
```

Thus the amount by which the conjectured dimension inequality fails is
exactly the rank of the obstruction bundle of the derived intersection
`W derived-intersection Gamma` at its isolated point.

This is intrinsic and does not use a monomial box, a p-basis, or a choice of
Cartier coordinates.

### COROLLARY 1.2 (conormal kernel model)

At a smooth point of `W`, restriction of conormal covectors to the
exponential tangent space gives an exact sequence

```text
0 -> E_p^* -> N^*_(W/G,p) -> T_p^* Gamma -> 0.
```

The last arrow is surjective because the compressed Khovanskii equations
belong to the ideal of `W` and their restricted Jacobian on `Gamma` is
invertible. Its kernel has rank

```text
(2m-r)-m=m-r.
```

Consequently

```text
det(E_p^*)
 = det(N^*_(W/G,p)) tensor det(T_p^* Gamma)^(-1).
```

This gives an algebraic presentation of the excess line through the
conormal bundle of `W`, while the Khovanskii Jacobian supplies an explicit
trivialization of the quotient. It is the practical form for future height
and denominator estimates.

## 2. Dilation acts on the same determinant line

For a nonzero integer `n`, let

```text
[n](x,y)=(n x,y^n),
p_n=[n]p,
W_n=[n]W.
```

In characteristic zero, `[n]` is etale on `G`. It maps the three tangent
spaces at `p` isomorphically to the corresponding spaces at `p_n`, and hence
induces

```text
[n]_*: E_p -> E_(p_n).
```

The determinant line is

```text
det E_p = det(T_p G)
          tensor det(T_p W)^(-1)
          tensor det(T_p Gamma)^(-1).
```

### THEOREM 2.1 (invariant-frame excess factor)

Use the invariant tangent frame consisting of the additive vectors and the
logarithmic torus vectors. In this frame the differential of dilation is

    d[n] = n identity

on the entire tangent bundle of G. It follows that the induced map on E is
also n times the identity and hence

    det([n]_* on E)=n^(m-r).

At a good nonarchimedean place where the tangent and quotient lattices are
saturated, its valuation is exactly

    (m-r)v(n).

### Proof

The additive differential sends dx to n dx, while

    dlog(y^n)=n dlog(y).

Thus dilation is scalar multiplication by n in the invariant tangent
trivialization. It maps T_p W and T_p Gamma to their image tangent spaces,
so scalar multiplication descends to the quotient E of rank m-r. QED.

If ordinary coordinate vectors are used instead, factors y_i^(n-1) appear.
They are cancelled exactly by the change from ordinary to invariant torus
frames. Likewise, transporting a frame of T_p W by d[n] cancels the apparent
Pluecker factor. Neither is an intrinsic source of gain.

For n=p^s, the exact vertical order is s(m-r) on the same
characteristic-zero determinant line.

## 3. Why this avoids the p-rank/Vandermonde mismatch

The determinant line in Theorem 2.1 has both a complex realization and an
integral dilation action before reduction. Its vertical factor is obtained
by differentiating an algebraic correspondence, not by identifying
nonlinear power rows with Frobenius-linear Cartier rows.

Therefore the counterexample in `23-prank-vandermonde-mismatch.md` and the
comparison-cost theorem in `24-determinant-conservation-barrier.md` do not
apply to this construction. There is no second square matrix and no hidden
change of basis: `m-r` is already the rank of the same excess complex.

## 4. The invariant metric is exactly critical

The factor n^(m-r) is not a contradiction. Under the invariant complex
tangent metric its norm is exactly

    (m-r)log n.

This is the same leading term as its good-prime valuation. There is no
remaining torus monomial or moving Pluecker angle after the invariant-frame
cancellation in Theorem 2.1.

Changing endpoint frames or metrics can move this term between the
determinant scalar and the metric of the two fibers, but the arithmetic
degree records both. A metric change alone cannot create strictness.

### BARRIER EXCESS-EQUALITY

Bare dilation on the excess-intersection determinant line gives an exact
finite/archimedean critical equality. It correctly detects m-r but supplies
no surplus.

## 5. Symplectic formulation and its boundary

The logarithmic symplectic form is

    omega=sum_i dx_i wedge dlog(y_i).

The exponential graph is Lagrangian, and dilation is conformally symplectic:

    [n]^* omega = n^2 omega.

In invariant tangent coordinates it is scalar on every subspace and on the
excess quotient. Hence the relative Lagrangian position of T_p W and
T_p Gamma is transported without change to their images under [n].

Symplectic geometry remains useful only if an additional family, connection,
or correspondence has nonzero curvature or monodromy on the excess line.
The fixed dilation correspondence itself has no Lagrangian-angle contraction.

## 6. TARGET EXCESS-AUXILIARY

Use the excess complex as the determinant target of a genuinely nontrivial
auxiliary construction satisfying:

1. the arithmetic model retains the exact baseline finite term
   -(m-r)log p;
2. every comparison, endpoint metric, and saturation index is included, so
   the baseline term is not counted twice;
3. a rectangular auxiliary section, nontrivial connection, or multicenter
   analytic continuation contributes an additional strict negative
   archimedean term beyond the scalar dilation norm;
4. a zero estimate proves that this extra section is not identically zero on
   the exponential graph;
5. the capacity and horizontal-height costs are smaller than the additional
   term, including in the all-unit-circle case.

Theorems 1.1 and 2.1 establish the correct line and the exact critical
baseline. BARRIER EXCESS-EQUALITY proves that dilation or symplectic
reframing alone cannot complete the argument.

## 7. Relation to the rectangular auxiliary route

`RECTANGULAR-SLOPE` remains a possible auxiliary-function implementation.
The excess line supplies its intrinsic geometric target: a successful
rectangular complex should have determinant quasi-isomorphic to the excess
tangent complex, rather than to the full dilation Vandermonde. This gives a
test for future constructions and prevents the comparison cost from being
hidden in a basis change.
