# Chain lift of the cone-gauge transition

## 1. The rectangle resolution

Let

```text
S=K[x,y],       I_L=(x^(L+1),y^(L+1)),
A_L=S/I_L.                                      (1.1)
```

Write its Koszul resolution as

```text
K_L=S tensor Lambda(e_x,e_y),
d(e_x)=x^(L+1),       d(e_y)=y^(L+1).            (1.2)
```

Let `v(x)` be the odd transition generator from note 89 and put

```text
D_S=v(x)partial_x-v(y)partial_y.                 (1.3)
```

Since `v(x)` is divisible by `x^3`, the two series `v(x)/x` and `v(y)/y`
have positive even order.

## 2. Exact chain derivation

### THEOREM 2.1 -- KOSZUL TRANSITION LIFT

There is a unique even derivation `D_K` of the graded-commutative algebra
`K_L` extending (1.3) and satisfying

```text
D_K(e_x)=(L+1)v(x)/x e_x,
D_K(e_y)=-(L+1)v(y)/y e_y.                       (2.1)
```

It commutes with the Koszul differential:

```text
[d,D_K]=0.                                       (2.2)
```

Consequently `exp(D_K)` is an explicit filtered chain automorphism lifting
the lower-to-upper gauge transition on `A_L`.

### Proof

It is enough to check (2.2) on the two exterior generators.  For `e_x`,

```text
dD_K(e_x)
 =(L+1)v(x)/x x^(L+1)
 =(L+1)x^L v(x)
 =D_S(x^(L+1))
 =D_Kd(e_x).                                     (2.3)
```

The calculation for `e_y` is identical with the two minus signs.  The
derivation rule proves (2.2) on all of `K_L`.  Exponentiation is finite on
every jet truncation and produces the required chain automorphism.

## 3. First transition symbol

The order-two part of `D_K` is obtained from `v(x)=x^3/4+O(x^5)`:

```text
D_1=(x^3 partial_x-y^3 partial_y)/4,
D_1(e_x)=(L+1)x^2 e_x/4,
D_1(e_y)=-(L+1)y^2 e_y/4.                        (3.1)
```

Thus `D_1` is already a chain map, including on the two Koszul relations.
For example, when `x^3` is killed by the rectangle quotient, equation
(3.1) records its contribution in the `e_x` relation component rather than
discarding it.  This explains why the third-block transition is uniform in
small `L` even when the naive monomial `x^3` lies beyond the rectangle.

The lift respects the parity splitting because every coefficient in (2.1)
has even total degree.  Hence it restricts to the even `R` and odd `M`
complexes of notes 63--64.

## 4. Finite residue problem

Let `C_1` be the degree-two associated-graded mapping cone of `D_1` on the
parity-split complex (1.2), after tensoring with the single mixed grid
intersection packet `P(u)P(v)` appearing at order `2B`.

### THEOREM 4.1 -- THIRD-BLOCK-KOSZUL-RESIDUE

For `L>=3`, the degree-one to degree-three odd-sector residue satisfies

```text
coker(D_1:(A_L)_1 -> (A_L)_3)
 =span {x^2y,xy^2},                              (4.1)
ker(D_1:(A_L)_1 -> (A_L)_3)=0.                  (4.2)
```

The two cokernel classes are exchanged by `x<->y` and are the chain lifts
of the `b=1` lower and upper extreme weights.

### Proof

For `L>=3`, no monomial of total degree at most three is removed by the
rectangle ideal.  Hence

```text
(A_L)_1=span {x,y},
(A_L)_3=span {x^3,x^2y,xy^2,y^3}.                (4.3)
```

Equation (3.1) sends `x` to `x^3/4` and `y` to `-y^3/4`.  The map is
injective and has the stated two-dimensional cokernel.  The weights of
`x^2y,xy^2` are `1,-1`, the two weights of `Sym^1`; thus they are exactly
the lifted `b=1` tails.  The chain lift of Theorem 2.1 shows that the same
map is the residue of the filtered Koszul transition, not merely a map of
the unreduced quotient.

Together with the two baseline chart classes, (4.1) gives four new minimal
chains beginning at `q=3B`; the six earlier chains remain active, for a
total deficit of ten per order in that block.  Unlike the earlier formulation,
all entries of the finite complex are now explicit: they are the Koszul
matrices (1.2) and the diagonal chain derivation (3.1).

For later blocks, replace `D_1` by the successive homogeneous pieces of
the full chain derivation (2.1).  This is the chain-level form of
`KOSZUL-VERONESE-TRANSITION` from note 89.
