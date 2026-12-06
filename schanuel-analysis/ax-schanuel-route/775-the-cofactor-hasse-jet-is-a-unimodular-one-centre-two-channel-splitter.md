# 775. The cofactor Hasse jet is a unimodular one-centre two-channel splitter

Notes 772--774 show that two distinct algebraic centres recover two channel
directions only with a distance/height charge.  The moving cofactor provides
a better splitter.  Use its ratio itself as an etale coordinate and separate
the channels by multiplicity at one centre.

## 1. Universal algebraic identity

Let `R` be a commutative ring, let `U` be a free `R`-module of rank `s`, and
let `t` be an indeterminate.  For `u,v in U`, form the scalar `U`-valued
linear section

```text
F(t)=t u+v.                                               (1.1)
```

Its order-zero and order-one Hasse jets are

```text
H_t^0 F=t u+v,
H_t^1 F=u.                                                (1.2)
```

Thus the jet map is

```text
P_t:U direct-sum U -> U direct-sum U,
    (u,v) |-> (t u+v,u),                                 (1.3)
```

with inverse

```text
(b_0,b_1) |-> (b_1,b_0-t b_1).                           (1.4)
```

### THEOREM 1.1 -- UNIMODULAR HASSE SPLITTING

The map `P_t` is an isomorphism over `R[t]` and

```text
det P_t=(-1)^s.                                          (1.5)
```

In particular it has a primitive full-rank minor over every integral model;
there is no centre-distance determinant and no local index charge.

### Proof

For one basis vector of `U`, the matrix is

```text
[t 1]
[1 0],                                                   (1.6)
```

whose determinant is `-1` and whose inverse is

```text
[0  1]
[1 -t].                                                  (1.7)
```

The rank-`s` map is the direct sum of `s` copies.  QED.

The recovery identities are checked in
`lean_checks/CofactorHasseSplitterCheck.lean`.

## 2. Realization by the circuit cofactor coordinate

By Note 434, after relabelling cofactor coordinates,

```text
t=C_i/C_j                                                (2.1)
```

is part of a separating transcendence basis on a finite etale circuit
chart.  On the projective chart `C_j !=0`, the two relevant normalized
cofactor components are exactly `(t,1)`.  Therefore (1.1) is not an external
parameter trick: it is contraction of two channel coefficients with the
actual moving cofactor line.

Let `D_t` be the etale derivation dual to `dt`, holding the other base
coordinates fixed.  Then

```text
D_t(tu+v)=u                                               (2.2)
```

when `u,v` are taken from the coefficient module pulled back from the other
coordinates.  Equations (1.3)--(1.4) show that the complete first Hasse-jet
packet of the single scalar section `tu+v` contains the two coefficient
channels independently and primitively.

Poles of the rational coordinate `t` are handled by deleting the fixed
divisor and twisting the section space by that fixed divisor.  This changes
degrees and heights linearly in `s` but does not change the determinant
identity (1.5); no growing centre separation is introduced.

## 3. Transfer of the separated Fitting product

Let `S_A,S_B` be the two square Sylvester maps from Note 765, each on a
rank-`s` channel module.  Apply the inverse jet recovery (1.4) and then the
two channel maps:

```text
(H_t^0 F,H_t^1 F)
 |-> (u,v)
 |-> (S_A u,S_B v).                                     (3.1)
```

The determinant of (3.1) is

```text
+-det(S_A)det(S_B),                                     (3.2)
```

with no extra `Delta^s`.  Equivalently,

```text
Fitt_0(coker((S_A direct-sum S_B) P_t^(-1)))
 =(Res_A Res_B).                                        (3.3)
```

This closes the **abstract saturated-splitting** clause of Note 765 inside a
single scalar first-jet packet.  The missing independent directions are the
coefficients of `1` and `t`; the extra Hasse level recovers them
unimodularly.

## 4. What is and is not closed

> **Gauge audit (Note 776).**  Conjugating `S_A direct-sum S_B` by the
> unimodular Hasse splitter gives
> `[S_B, t(S_A-S_B); 0, S_A]`, but this complex is integrally isomorphic to
> the original direct sum.  Its off-diagonal block is therefore a gauge
> term, not the missing same-line linking class.  A genuine transfer still
> requires an exponential normal-function column and a nonzero divided
> Bockstein/Toda pairing as in Note 501.

The identity is stronger than the two-centre construction in three ways.

1. it uses one algebraic centre;
2. its determinant is a unit rather than a centre distance;
3. it places both channels in the value/derivative flag of one scalar
   cofactor-contracted section.

It does **not** yet prove that the particular Farey/Kummer Sylvester maps are
the row operators occurring in the primitive selected-residual Hermite
complex.  That requires a chain map intertwining:

```text
cofactor Hasse flag
    <-> Kummer/Farey two-channel complex
    <-> selected exponential residual flag.             (4.1)
```

If the first arrow is merely appended as a block and the second does not
identify the same determinant line, Notes 428 and 568 still cancel the
resultant factors as external comparison content.  The new theorem removes
the coefficient-rank and saturation obstruction; it does not remove the
same-line obstruction.

## 5. Exact next target

Construct an integral filtered chain map on the cofactor-adapted circuit
chart such that:

1. the degree-zero and degree-one `D_t` rows are the two components of
   (1.2);
2. the two Farey/Kummer Sylvester differentials act on the recovered
   channels `u=D_tF` and `v=F-tD_tF`;
3. after eliminating the certificate variables, the resulting determinant
   is the primitive Hermite minor of the selected exponential residual,
   not an external direct-sum comparison determinant; and
4. the fixed divisor and `D_t` connection heights are below the separated
   resultant surplus.

This is now a same-line compatibility problem, not a search for a saturated
two-channel coefficient map.

## Status

- `THEOREM`: the cofactor value/first-Hasse-jet flag is a unimodular
  two-channel splitter with determinant `(-1)^s`.
- `THEOREM`: the abstract separated Fitting product transfers to this one
  scalar jet packet with no distance/index factor.
- `PROGRESS`: the saturated-map target of Note 765 is closed at the
  coefficient-module level.
- `OPEN`: construct the integral same-line chain map (4.1) to the actual
  selected-residual Hermite complex.
