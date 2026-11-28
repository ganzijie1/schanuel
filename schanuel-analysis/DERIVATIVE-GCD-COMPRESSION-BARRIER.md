# Derivative-gcd compression and the residual height barrier

## 1. Fixed-node derivative gcd

For a fixed nonzero integer `c`, put

```text
q_k(Z)=(D^kP)(Z,c),
D=partial_Z+W partial_W,
H_(c,K)=gcd_Z(q_0,...,q_(K-1)).                (1)
```

If `alpha` is a root of `H_(c,K)`, then the restriction of `P` to the
`D`-trajectory through `(alpha,c)` has multiplicity at least `K`:

```text
ord_(t=0) P(alpha+t,c exp(t)) >= K.             (2)
```

The vector field has no relevant invariant algebraic curve. Indeed, a
Darboux polynomial for `D` is, up to constants and products, a power of `W`;
the only irreducible invariant curve is `W=0`. Thus every trajectory through
`c!=0` is Zariski dense and satisfies the D-property uniformly.

The multi-point multiplicity forest of Binyamini, specialized to the
rectangle `deg_Z P<=A`, `deg_W P<=B`, gives

```text
sum_alpha mult_D(P;(alpha,c)) <= C_D (A+q)B,    (3)
```

for `q` distinct points. Applying (3) to the roots of (1), and using
`K/B -> infinity`, yields

```text
deg H_(c,K) <= C AB/K.                          (4)
```

At Roy scale the residual degree exponent is

```text
ell=t_0+t_1-s_0>0,                              (5)
```

strictly below `t_0` because `s_0>t_1`.

## 2. The scale is essentially sharp

The coefficient space has dimension `(A+1)(B+1)`. Prescribing contact order
`K` at `q` generic points gives `qK` homogeneous linear conditions. Hence
one expects nonzero polynomials with `q` high-contact points up to
`q` of order `AB/K`.

The exact construction in
`computations/derivative_gcd_compression.py` imposes these integral jet
conditions at several integer points on `W=2`. In the tested cases the
conditions have full expected rank and the gcd of the first `K` specialized
derivatives contains exactly the prescribed product
`product_alpha(Z-alpha)`. Thus (4) is a real compression, but its power cannot
be improved generically.

## 3. Height of the residual factor

The primitive integer polynomial `H_(c,K)` divides

```text
q_0(Z)=P(Z,c).
```

Mignotte's factor bound therefore gives

```text
log H(H_(c,K))
 <= log H(P(Z,c))+O(A)
 <= O(N+B log|c|+A).                            (6)
```

For fixed `c=2` or `3`, the power in (6) is at most
`max(1,t_0,t_1)<=h`. Importantly, it does not contain the derivative order
`K`; using the zeroth member of the gcd removes that artificial height.

## 4. Why an ordinary residual resultant still fails

Suppose optimistically that the curve-certificate problem can be reduced to
one or several residual factors of degree `N^ell` and that their coefficient
height has only the original Waldschmidt scale `exp(O(N))`. A standard
resultant or Bezout bound still pays

```text
residual degree * logarithmic height,
```

whose smallest possible exponent is

```text
ell+1=1+t_0+t_1-s_0.                            (7)
```

This is uniformly supercritical. Since `s_0<u` and
`2u<1+t_0+t_1`,

```text
1+t_0+t_1-s_0
  >1+t_0+t_1-u
  >u.                                           (8)
```

Thus multiplicity compression alone cannot close the proof. It replaces the
old degree `A` by `AB/K`, but Roy's parameter inequalities conserve exactly
enough degree-height budget to remain above `N^u`.

## 5. Usable output

The positive output is a quotient-specific reduction from `A` to `AB/K`.
The remaining theorem must also amortize the original coefficient height,
for example by proving that the primitive subresultant/content of the whole
derivative family has logarithmic height

```text
O(N+AB/K polylog N)
```

rather than their product. This is narrower than the earlier full
primitive-Plucker problem: it concerns the last nonzero differential
subresultant of the fixed-node family (1).

## 6. Source

Gal Binyamini, *Multiplicity estimates, analytic cycles and Newton
polytopes*, especially the global multiplicity forest and the multiple-point
mixed-degree estimate.

