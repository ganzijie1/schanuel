# The minimal `4,2` generator complex has an explicit operator syzygy

## 1. Generators

Fix one angular chart and put

```text
P=product_(v=0)^(B-1)(partial_z-v),       B=2L+1.          (1.1)
```

Use the actual Hermite-row columns of Notes 1000--1003:

```text
B_h(q): coefficient recurrence of P^max(1,h) T_h
        beginning at shift q,

C_h(q): coefficient recurrence of
        P^h(T_(h+1)+zT_h),       h>=3.                     (1.2)
```

The proposed minimal set consists of `B_0,B_1`, every baseline `B_h` for
`h>=2`, and `C_h` only for odd `h>=3`, together with their upper-chart
reflections.

## 2. Universal first differential

For any constant-coefficient operator `Q`, denote its shifted coefficient
recurrence by `R_Q(q)`.  If

```text
P(X)=sum_(j=0)^B p_j X^j,                                (2.1)
```

then direct convolution gives

```text
R_(PQ)(0)=sum_(j=0)^B p_j j! R_Q(j).                      (2.2)
```

Use the row-column representative
`C_h=P^h(T_(h+1)+zT_h)`.  The commutator identity `[P,z]=P'` and
`P^hT_h=0` now give the literal
generator syzygy

```text
sum_j p_j j! C_h(j)
 -B_(h+1)(0)
 -(h+1) sum_j p'_j j! B_h(j)=0.                           (2.3)
```

This is an equality of sparse actual row columns.  It defines the first
nonzero differential in the generator complex:

```text
delta_h
 |-> sum_j p_j j! C_h(j)-B_(h+1)(0)
     -(h+1) sum_j p'_j j!B_h(j).                          (2.4)
```

For odd `h`, equation (2.4) is an internal syzygy among the retained
minimal generators.  For even `h`, it says that the displayed even
coupling is `P`-torsion modulo the two adjacent baselines; this is the
precise algebraic datum needed by the grid/vertex attachment.

## 3. Exact `L=2,3` syzygies

Normalize (2.3) by `B!` so that the coefficient of `C_h(B)` is one.  For
`h=3`, the nonzero coefficients at `L=2`, `B=5`, are

```text
B_3(0..4): -4/5, 10/3, -7, 8, -4;
B_4(0):    -1/120;
C_3(1..5): 1/5, -5/6, 7/4, -2, 1.                         (3.1)
```

For `L=3`, `B=7`, they are

```text
B_3(0..6): -4/7, 14/5, -116/15, 14, -50/3, 12, -4;
B_4(0):    -1/5040;
C_3(1..7): 1/7, -7/10, 29/15, -7/2, 25/6, -3, 1.          (3.2)
```

The checker constructs all columns independently from the exact Hermite
row formulas and verifies that (3.1)--(3.2), their upper reflections, and
the analogous `h=4` equations vanish entrywise over `Q`.

## 4. Why the even coupling needs the vertex differential

At cutoff `4B`, take all shifted baselines through layer four and all
shifts of the retained odd coupling `C_3`.  Exact rational ranks give

```text
L=2: rank(minimal columns)=55,
     rank(minimal columns,C_4(0))=56;

L=3: rank(minimal columns)=75,
     rank(minimal columns,C_4(0))=76.                       (4.1)
```

Thus `C_4(0)` is not a scalar linear combination of the odd and baseline
row columns.  Omitting it from a *minimal module presentation* cannot mean
deleting it as a vector-space consequence.  Equation (2.3) with `h=4`
shows instead that its `P` multiple is a boundary.  The missing operation
is multiplication in the other grid direction.

Let `P_u=P(u)` and `P_v=P(v)`.  The grid-intersection/vertex differential
must contain the standard Koszul block

```text
d_2(omega)=(-P_v gamma_u, P_u gamma_v),
d_1(gamma_u,gamma_v)=P_u gamma_u+P_v gamma_v,              (4.2)
```

or, as matrices,

```text
d_1=[P_u P_v],       d_2=[-P_v,P_u]^T,
d_1d_2=0.                                                    (4.3)
```

The sign in (4.3) is the same exterior Koszul sign fixed in Notes
196--197.  It is the only canonical candidate for killing the paired
lower/upper `P`-torsion classes.

## 5. What is proved and what remains

The generator differential (2.4) and vertex block (4.3) are explicit for
every `L`.  Their coefficients are integral before normalization.  After
normalization by `B!`, their height is `O(L log L)`.

The small matrices prove:

1. the odd coupling has exactly the predicted syzygy with successive
   baselines;
2. the even coupling is not redundant over the scalar row field;
3. its class is killed after multiplication by the grid polynomial;
4. the two chart directions have the unique standard vertex Koszul
   differential with the required sign.

It remains to construct the literal map identifying the two torsion
classes in (4.1) with `gamma_u,gamma_v` in (4.2).  Without that
identification, (4.3) is the necessary grid differential but not yet a
proof that the actual lower and upper even-coupling classes are paired by
the vertex generator.

Run:

```text
python tools/check-minimal-generator-complex-syzygies.py
```
