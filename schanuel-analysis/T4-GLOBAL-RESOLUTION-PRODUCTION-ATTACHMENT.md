# T4 global-resolution production attachment

Date: 2026-11-26

## 1. Verdict

Let

```text
... -> F_2 -> F_1 -> F_0
```

be any fixed based polynomial resolution, in particular the global monic
Groebner/Schreyer resolution of the saturated ideal constructed in
`T4-GLOBAL-SATURATED-RESOLUTION-DESCENT-AUDIT.md`.  There is a canonical,
fully based attachment to the genuine coefficient--Toeplitz production map:

```text
A(q,h) = Tot(P(q) tensor J_h(F)).                         (1.1)
```

It supplies, in one basis schema, every total differential, literal
common-bulk embeddings for adjacent production windows, fibrewise Spencer
returns, and the relation augmentation back to the genuine production
complex.  The construction is not Koszul-specific and does not identify a
local regular-sequence basis with the global Schreyer basis.

This closes the **abstract global-resolution/production attachment**.  It
does not emit the final same-object T2--T4 extension coupling `C_N`.  That
coupling compares (1.1) with a different actual endpoint and is not the
adjacent common-bulk matrix called `C_q` below.  The distinction is forced:
the constant-coordinate row is generally nonzero on `Phi_q`, and the known
actual endpoint has additional label and Smith obstructions.  Consequently
CRC-1 and Gate I remain open.

## 2. General based construction

Write the genuine production complex as

```text
P(q): P_1(q) --Phi_q--> P_0,
```

with source labels `(s,m,k)` and target labels `(t,j,r)`.  For a fixed Roy
direction, the arbitrary-resolution Hasse differential is

```text
J_h(d_a)[r,b] = binom(r,b) theta^(r-b)(d_a),
0 <= b <= r <= h.                                      (2.1)
```

In total degree `n`, set

```text
A_n(q,h)= direct-sum_(e=0,1) P_e(q) tensor J_h(F_(n-e)). (2.2)
```

Use the ordered basis

```text
(production degree, production label,
 global Schreyer role, Hasse level).                    (2.3)
```

The differential is the literal Kronecker-block matrix

```text
D(p tensor z)=Phi_q(p) tensor z+(-1)^e p tensor J_h(d)z,
p in P_e(q).                                            (2.4)
```

Hasse functoriality gives `J_h(d)^2=0`; the two tensor summands in
`D^2` cancel by the sign.  Thus `D^2=0` for an arbitrary fixed based free
resolution.  No regular-sequence or exterior-algebra identity is used.

For several Roy directions, take one outer direct-sum copy of (2.2) for
each direction key.  Formula (2.4) is block diagonal in that key.  This is a
typed construction; it does not identify the production source mode `m`
with the target colour `j`.

## 3. Adjacent `P/C/R` packet

For `q -> q+1`, take the smallest Spencer-forward collar `F_q` of the added
production labels and put

```text
B_q = labels(P_1(q)) - F_q.                            (3.1)
```

Every label in `B_q` has the same global `Phi` column in both windows.
Tensoring its literal inclusion with every based module `J_h(F_a)` gives
the adjacent common-bulk blocks.  After accounting for the stationary
`P_0 tensor J_h(F_a)` summands, the corresponding submatrices of every
total differential agree entry by entry.  This proves common-bulk
compatibility in the actual total coordinates, not only on bare production
columns.

If the production Spencer return is

```text
R_q[(s-1,m,k-1),(s,m,k)]=-sk,                          (3.2)
```

then on every global-resolution fibre it is exactly

```text
R_(q,a)=R_q tensor I_(J_h(F_a)).                       (3.3)
```

It changes neither Schreyer role nor Hasse level and introduces no global
relation-side basis change.  As in the regular-sequence construction,
`R_q` is an adjacent-window operator, not an extra summand of the chain
differential (2.4).  Calling (3.3) a chain differential without the complete
four-face incidence identities would be false.

The symbol `C_q` for these common-bulk embeddings must not be confused with
the nonzero endpoint extension block `C_N` in

```text
[ P_N  C_N ]
[  0   R_N ].                                          (3.4)
```

The former compares nested production windows of the same totalized model;
the latter compares the actual T2 raw block with the residual T4 endpoint.

## 4. Typed constant augmentation

Let `rho:F_0 -> S/I` be the relation-resolution augmentation and let

```text
rho_h = rho composed with projection to Hasse level zero. (4.1)
```

For a non-tangent direction this is the valid lowest-Hasse augmentation;
the returned conormal blocks remain in positive Hasse rows.  Tensoring
`rho_h` with the identity of `P(q)` gives a chain map

```text
Aug_q:A(q,h) -> P(q) tensor S/I.                       (4.2)
```

It sends the based constant

```text
E_(t=0,j=0,r=0) tensor 1_(F_0,Hasse=0)
```

to the genuine production constant `E`.  Hence the global relation
attachment preserves the primitive labelled constant and the order-zero
relation evaluation exactly.

This is the maximal functorial statement available from the stated data.
A scalar constant-coordinate row `kappa` on `P_0` is generally **not** an
augmentation of the total complex, because

```text
kappa Phi_q != 0.                                      (4.3)
```

The checker verifies (4.3) on the actual production formula.  A scalar
consumer requires the actual production evaluation/consumer complex and
its returned correction.  It cannot be created from the relation
resolution alone.

## 5. Quantitative inheritance

All relation blocks in (2.4) are copies of the fixed matrices `J_h(d_a)`;
all production blocks are copies of `Phi_q`.  Therefore the attachment adds
no new basis-change denominator.  It inherits

```text
log(1+||J_h(d_a)||_1)
 = O_p(h log(M+1)+h+log(h+1))                         (5.1)
```

and the existing production-column bound.  Common-bulk inclusions have unit
coefficients, while (3.3) has the same maximum coefficient as (3.2).
Kronecker repetition changes ranks but not the induced maximum column
`1`-norm beyond the product of the two displayed factor norms.

For the monic global package over `Z[1/D]`, its existing `D^O(T)` clearing
identity can likewise be tensored with `P(q)`.  This is still a controlled
isogeny identity on the chosen lattices, not primitive integral descent at
primes dividing `D`.

## 6. Why the final production-labelled attachment is still missing

The construction above uses only the global Schreyer basis.  The localized
regular-sequence basis from
`T4-REGULAR-SEQUENCE-PRODUCTION-HASSE-TOTALIZATION.md` is a separate model.
There is no basis identification between them.  A comparison, if used,
must be emitted as an explicit based chain map with its denominators,
support and height.

More importantly, the final actual endpoint is not merely another copy of
(1.1).  To derive its extension block `C_N`, one still needs the following
minimum additional supplier on the actual forward-closed windows:

1. based comparison maps between `A(q,h)` and the complete signed
   relation/Euler/four-face endpoint, in the original production labels;
2. a comparison homotopy (or mapping-cone differential) whose off-diagonal
   block is the literal `C_N` and which satisfies square-zero;
3. intertwining of (4.2) with the actual evaluation row and preservation of
   the independent `a=3` T2 constant consumer;
4. compatibility with the Spencer collar, so (3.3) is the returned block of
   that same endpoint rather than a separately isomorphic operator;
5. after the already charged finite exponent `D_fin`, an augmented solution
   of

```text
D_fin C_N=P_N X'_N+Y'_N R_N,
lambda_raw Y'_N+D_fin lambda_ext=0,                    (6.1)
```

   with subcritical logarithmic norm in the actual bases.

Items 1--4 emit the missing object; item 5 supplies the required endpoint
change and Gram control.  Arbitrary-resolution Hasse functoriality proves
none of them by itself.  The known literal packet cannot be substituted:
its source labels, cokernel and constant-image generator differ from the
actual endpoint, so a nonzero coupling is mandatory.

## 7. Exact non-Koszul checker

Run

```text
python computations/t4_global_resolution_production_attachment.py
```

It uses a three-generator Hilbert--Burch complex, Hasse order two, and the
actual `16 x 12` and `16 x 18` production matrices.  It verifies all total
square-zero products, the relation augmentation chain identities, primitive
constant preservation, literal common-bulk equality in every total degree,
and all fibrewise Spencer-return shapes.  It also verifies the obstruction
`kappa Phi_q != 0`.  The computation does not claim to emit the final
extension `C_N`.

```text
global-resolution/production totalization                 CLOSED;
adjacent common bulk in total coordinates                 CLOSED;
fibrewise Spencer return                                  CLOSED;
relation augmentation preserving the labelled constant    CLOSED;
local-Koszul/global-Schreyer basis identification          NOT ASSUMED;
actual same-object extension C_N                           OPEN;
augmented subcritical null-homotopy and weighted Gram      OPEN;
CRC-1 / Gate I / Schanuel                                  OPEN.
```
