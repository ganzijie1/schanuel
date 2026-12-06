# The Koszul transition spectrum of the two cone gauges

## 1. Exact transition on the Veronese cover

Use the double cover of the completed cone

```text
A=x^2,       B=xy,       C=y^2.                  (1.1)
```

The lower and upper gauges of note 88 lift respectively to

```text
G_-(x,y)=(chi(x),y),       G_+(x,y)=(x,chi(y)),  (1.2)
chi(x)=sqrt(exp(x^2)-1).                           (1.3)
```

### THEOREM 1.1 -- EXACT GAUGE TRANSITION

The lower-to-upper transition is

```text
G_+^(-1) G_-(x,y)
 =(chi(x),chi^(-1)(y)),                           (1.4)
chi^(-1)(y)=sqrt(log(1+y^2)).                    (1.5)
```

### Proof

Equation (1.3) is the square-root lift of
`A -> exp(A)-1`.  Squaring (1.5) and applying `exp` proves that it is the
compositional inverse of (1.3).  The two coordinate substitutions commute,
so (1.4) follows.

## 2. Iterative logarithm

Let

```text
w(t)=itlog(exp(t)-1)
    =sum_(m>=1) K_m t^(m+1)/(m+1)!,              (2.1)
```

where `itlog` is the unique vector-field generator whose time-one formal
flow is the indicated tangent-to-identity series.  The rational numbers
`K_m` are the Koszul numbers.

### THEOREM 2.1 -- TRANSITION GENERATOR

Put

```text
v(x)=w(x^2)/(2x).                                 (2.2)
```

Then

```text
G_+^(-1)G_-
 =exp(v(x)partial_x-v(y)partial_y),               (2.3)
```

and

```text
v(x)=x^3/4-x^5/24+x^7/96-x^9/360
     +11x^11/17280+... .                          (2.4)
```

### Proof

The time-one flow of `w(t)partial_t` sends `t` to `exp(t)-1`.  Under
`t=x^2`, a vector field `v(x)partial_x` induces
`2xv(x)partial_t`, giving (2.2).  Its time-one flow is therefore `chi`.
The inverse flow has generator `-v`, and the two coordinate vector fields
commute, proving (2.3).  Formula (2.4) follows from the first Koszul numbers

```text
K_1=1, K_2=-1/2, K_3=1/2, K_4=-2/3, K_5=11/12.
```

The checker

```text
tools/compute-cone-gauge-transition.py
```

computes (2.4) from the logarithm of the finite substitution matrix and
verifies the inverse composition exactly through the chosen truncation.

## 3. The first overlap differential

The transition is the identity through quadratic order.  Its first
nontrivial filtered symbol is

```text
delta_1=(x^3 partial_x-y^3 partial_y)/4.          (3.1)
```

On a rectangle monomial it acts by

```text
delta_1(x^i y^j)
 =(i x^(i+2)y^j-j x^i y^(j+2))/4.                (3.2)
```

In particular,

```text
delta_1(x)=x^3/4,       delta_1(y)=-y^3/4.       (3.3)
```

Thus the first lower/upper overlap differential is supported in the odd
Veronese sector and carries its two degree-one extremal states to the two
degree-three extremal states.  This is exactly the location and
multiplicity of the additional lower/upper odd-tail pair which first
appears in radial block three.

### THEOREM 3.1 -- THIRD-BLOCK-TRANSITION-RESIDUE

After quotienting by the two baseline chart chains, the map induced by
(3.1) on the parity-split rectangle Koszul complex has a two-dimensional
vertex residue, represented by the lower and upper
`b=1` extreme tails.  Equivalently, four minimal chains begin at relation
block three: two baseline chains and two odd-tail chains.  Together with
the six inherited chains, this predicts ten active relations at every
unsaturated order `3B<=q<4B`.  This is Theorem 4.1 of note 90 and Theorem
3.1 of note 92.

This is now a finite calculation with the explicit derivation (3.2); there
is no unspecified analytic or frequency operator in the target.

## 4. Higher odd tails

The term containing `K_m` in (2.1) contributes

```text
K_m/(2(m+1)!)
  (x^(2m+1)partial_x-y^(2m+1)partial_y).         (4.1)
```

After lower transition terms have been eliminated, (4.1) is the primitive
candidate which links the odd tail of boundary degree `2m-1` to the next
odd tail.  This identifies the entire higher transition with a known
one-variable sequence rather than an arbitrary family of correction
matrices.

### THEOREM 4.1 -- KOSZUL-VERONESE-TRANSITION

The action of the full generator (2.3) on the finite rectangle resolution
has homology series

```text
2t^3/(1-t^2),                                    (4.2)
```

after the baseline two chart chains are removed.  The proof must use the
full triangular action, not assume that every individual Koszul number is
nonzero; later coefficients can mix with iterates of the leading
derivation.

### Proof

The full transition chain map is Theorem 2.1 of note 94.  Its descent to
the parity-split Koszul--Veronese resolution identifies odd tails with the
two-periodic `M` class and even tails with boundaries, giving (4.2) from
the matrix-factorization Hilbert series of note 63.

Together with the baseline chart series, (4.2) gives the required

```text
(4t+2t^2)/(1-t^2)                                (4.3)
```

boundary generator law.
