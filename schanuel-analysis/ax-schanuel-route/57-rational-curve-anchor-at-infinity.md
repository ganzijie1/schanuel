# Rational-curve coordinates and the anchor at infinity

## 1. Starting point

Use the lower-boundary blowup from note 56,

```text
w=sz,
H_-(s,z)=s^L F(sz,s),
T(s,z)=(1+sz)^(-L)H_-(s,z).                      (1.1)
```

The factor `(1+sz)^(-L)` is a unit at the jet center `z=0`, so it does not
change any order-`T` radial vanishing condition.  It does, however, expose
the exact projective meaning of the rational anchor.

## 2. Rectangle coordinates

Define

```text
r=s(1+sz),
u=s/(1+sz).                                      (2.1)
```

Then

```text
ru=s^2,
r(1-uz)^2=u,                                     (2.2)
r=u/(1-uz)^2.                                    (2.3)
```

The second identity follows from `1-uz=(1+sz)^(-1)`.

### THEOREM 2.1 -- RATIONAL-CURVE NORMAL FORM

For the centered source basis `(i,j,U,V)`, the normalized pullback (1.1) is

```text
a^j r^i u^(L-j)
(exp(ruz)-1)^U (exp(az)-1)^V,                    (2.4)
```

restricted to the rational curve (2.2).  Equivalently, after eliminating
`r`, it is

```text
a^j u^(i+L-j)(1-uz)^(-2i)
[exp(u^2 z/(1-uz)^2)-1]^U [exp(az)-1]^V.         (2.5)
```

### Proof

The additive factor in note 56 satisfies

```text
s^(L+i-j)(1+sz)^(i+j-L)
  =[s(1+sz)]^i [s/(1+sz)]^(L-j)
  =r^i u^(L-j).
```

Also `s^2z=ruz`.  Substitution gives (2.4), and (2.3) gives (2.5).

Thus the apparently skew `(i,j)` box is exactly the ordinary rectangle

```text
0<=deg_r<=L,       0<=deg_u<=L                   (2.6)
```

on a one-parameter family of rational curves.  The centered first-frequency
box is the ordinary polynomial box in `exp(ruz)-1`.

## 3. Reinterpretation of the boundary recurrences

At `z=0`, equation (2.2) degenerates to the diagonal `r=u`.  Expanding
(2.4) in `u` or in the original `s` therefore conflates different rectangle
monomials `r^i u^(L-j)`.  The annihilator

```text
D_B=product_{v=0}^{2L}(partial_z-av)
```

controls the remaining second-frequency factor `exp(az)-1`.

The layerwise chains of note 56 come from expanding individual powers of
`u` near this diagonal degeneration.  The additional pair in odd blocks
must encode relations between several rectangle layers under the curve
equation `r(1-uz)^2=u`.  The exact quotient computation at `L=3` supports
this: after all layerwise chains are removed, one residual relation is
supported on the lower five boundary layers and the other is its upper
mirror.

### TARGET RECTANGLE-CURVE-RESOLUTION

Compute the filtered restriction module of the finite rectangle (2.6) and
the frequency box `0<=U<=2L` along (2.2).  Prove that its row-relation
generators occur with block multiplicities

```text
4,2,4,2,...,
```

and that its cumulative Hilbert function is (5.2) of note 56.

This is now a concrete elimination problem for the single equation (2.2),
with the exponential part handled by the perfect confluent system generated
by `D_B`.

### THEOREM 3.1 -- MULTI-LAYER BOUNDARY COUPLING

Let

```text
P(X)=product_{v=0}^{B-1}(X-av),
```

write `P=P(partial_z)`, and let `P'=P'(partial_z)`.  For every `h>=3`,
the normalized lower-boundary layers satisfy

```text
P^h T_(h+1) + h P' P^(h-1) T_h = 0.              (3.1)
```

The upper boundary satisfies the symmetric identity.

### Proof

Use the normalized basis from Theorem 3.3 of note 56,

```text
s^b(1+sz)^e(exp(s^2z)-1)^U(exp(az)-1)^V.
```

For `h>=3`, the unique contribution of polynomial degree `h-1` to `T_h`
has

```text
b=1, U=0, e=-1,
```

and is

```text
(-1)^(h-1) z^(h-1) A(z),       A in E_B.         (3.2)
```

Indeed, if a term has `s`-degree `h` and `z`-degree `h-1`, then the indices
in the proof of Theorem 3.3 satisfy `b+p=1`.  The alternative `b=0,p=1`
would require a positive power from `(1+sz)^0` and vanishes.  For `b=1`,
the two possible exponents are `e=-1,1`; only `(1+sz)^(-1)` has terms of
degree at least two.  All other contributions have degree at most `h-2`.
Likewise, the top term of `T_(h+1)` is

```text
(-1)^h z^h A(z).                                  (3.3)
```

The operator `P^m` annihilates `Q(a)[z]_(<m)E_B`.  Since the roots `av` of
`P` are simple, for `A in E_B` one has

```text
P^m(z^m A)=m! (P')^m A.                           (3.4)
```

This follows termwise from
`P(partial_z+av)=P'(av)partial_z+O(partial_z^2)`.
Applying (3.4) to (3.2)--(3.3), the two surviving top terms in (3.1) are

```text
(-1)^h h!(P')^h A
  +(-1)^(h-1) h(h-1)!(P')^h A=0.
```

All lower-degree terms are annihilated, proving the identity.

For `h=3`, (3.1) is a genuinely new chain: it involves `T_4`, whereas the
layerwise order-`3B` chain only involves `T_3`.  Together with its upper
mirror it supplies exactly the two relations missing from the layerwise
count at the third block.  The checker

```text
tools/check-logproduct-boundary-coupling.py
```

verifies (3.1) independently for `h=3,4`, `L=1,...,5`, and three consecutive
coefficient shifts.

### TARGET COUPLING-MINIMALITY

The identities (3.1) for all `h>=3` arise from the same boundary tail
`b=1,e=-1`.  The computation at the fourth block indicates that their later
coefficient chains are generated by the first identity at `h=3`, together
with the layerwise identities.  They must not be counted as new generators
merely because (3.1) exists for every `h`.

For fixed boundary degree `b`, the possible exponents are

```text
e=-b,-b+2,...,b.
```

This suggests the following precise hierarchy to prove:

1. (3.1) is minimally generated by its `h=3` instance;
2. the next independent coupled chain, beginning in block `5`, is generated
   by the new negative tail `b=3,e=-3`;
3. in general, `b=2m+1,e=-(2m+1)` contributes one new chain on each boundary
   in block `2m+3`;
4. the even-`b` tails are generated by the layerwise chains and the adjacent
   odd-tail couplings;
5. these generators exhaust the boundary relation module.

This hierarchy has exactly the extra series `2x^3/(1-x^2)` in (5.5) of note
56.  Proving it would establish the unpointed Hilbert formula (5.2).

## 4. The rational anchor is a leading coefficient

Let

```text
c_1=log(2),       c_2=log(3),       a=c_1c_2,
z_*=-1/c_1.                                         (4.1)
```

Along the curve (2.3), as `u` tends to infinity,

```text
r = u/(1-uz_*)^2 = 1/(z_*^2 u)+O(u^-2),
ruz_* -> 1/z_* = -c_1,
az_* = -c_2.                                      (4.2)
```

Also, by (1.1) and (2.1),

```text
T=u^L F.                                           (4.3)
```

### THEOREM 4.1 -- ANCHOR-AT-INFINITY

For every source polynomial `P`,

```text
P(o)=lim_{u->infinity} u^(-L) T(u,z_*),           (4.4)
```

where `o=(0,0,1,1)`.  Equivalently, the rational anchor is the coefficient
of the top `u^L` term at the point at infinity of (2.2).

### Proof

Divide (2.4) by `u^L`.  By (4.2), the factor

```text
r^i u^(-j)
```

tends to zero unless `i=j=0`.  In that remaining case,

```text
exp(ruz_*)-1 -> exp(-c_1)-1 = -1/2,
exp(az_*)-1  = exp(-c_2)-1 = -2/3.
```

These are exactly the centered anchor weights in (2.2) of note 55.  This
proves (4.4).

## 5. Pointed normality becomes projective normality

The target `POINTED-LAST-KERNEL` from note 56 can now be restated without an
external evaluation functional.

### TARGET INFINITY-LEADING-COEFFICIENT

At an order immediately before the filtered restriction map becomes
injective, its kernel contains a section of (2.4) whose leading coefficient
at `u=infinity` over `z=z_*` is nonzero.

This is a projective normality statement on a rational curve:

- high radial contact is imposed at the degenerate fiber `z=0`;
- the distinguished coefficient is read at the opposite point
  `u=infinity` of the fiber `z=z_*`;
- the rectangle degrees in `r,u` are exactly bounded by `L`.

The formulation suggests three rigorous tools:

1. a two-point interpolation determinant on the compactified curve;
2. Serre duality for the terminal cokernel of the filtered restriction
   module;
3. an explicit resultant between the boundary-annihilator complex and the
   leading coefficient at infinity.

Any of these must compute the class (4.4), not merely the unpointed Hilbert
series.

## 6. Terminal-anchor evidence through L=5

The independent checker

```text
tools/check-logproduct-last-kernel-anchor.py
```

uses the first verified saturation order `T_L`, returns to `T_L-1`, and
adds the infinity-leading-coefficient functional.  Over the prime field of
order `1000003` it gives

```text
L     T_L     rank at T_L-1 / columns     kernel     anchor gain
1       6              27 / 36                9          1
2      15             208 / 225              17          1
3      28             761 / 784              23          1
4      45            2012 / 2025             13          1
5      65            4240 / 4356            116          1
```

The `L=5` row is important because `T_L=65` is already smaller than
`M=66`: the anchor follows the actual Hilbert saturation layer rather than
the earlier guessed order `M`.

### EVIDENCE BOUNDARY

These are exact finite-field ranks, but they are not a proof of the
characteristic-zero statement for arbitrary `L`.  Until the complete
boundary resolution supplies a matching upper rank bound, modular anchor
gain is recorded only as evidence for `INFINITY-LEADING-COEFFICIENT`.
## 7. Consequence for the main route

Notes 53--56 treated the anchor as a distinguished boundary row.  Theorem
4.1 identifies its intrinsic geometry: it is the top coefficient at the
second marked point of the rational-curve family (2.2).

The next proof obligation is therefore sharper than generic
Hermite--Pade normality:

```text
prove RECTANGLE-CURVE-RESOLUTION
        + compute its terminal class at u=infinity
        -> one-center pointed normality
        -> fixed-center propagation
        -> the height/two-radius contradiction.
```

This removes the last ambiguity about where the rational identity sits in
the cone model and gives the pointed part of the proof a projective target.
