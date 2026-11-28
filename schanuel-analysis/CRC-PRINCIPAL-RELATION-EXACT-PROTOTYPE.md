# CommonRoyCertificate: exact principal-relation prototype

Date: 2026-11-25

## 1. Scope and result

This note advances the relation-free CommonRoyCertificate prototype by one
nontrivial relation layer.  It uses the principal prime

```text
p=(V) subset Z[U,V],       R=Z[U,V]/(V)=Z[U].         (1.1)
```

The choice is intentionally small but not vacuous.  It has three useful
features:

1. multiplication by `V` gives an explicit nonzero relation differential;
2. evaluation at `(U,V)=(2,0)` factors through the quotient;
3. `E_U=U partial_U` preserves `(V)`, so the relation complex is compatible
   with the normalized Spencer differential used in the one-axis bridge.

The exact checker
`computations/crc_principal_relation_prototype.py` proves:

```text
finite relation complex ranks             6 -> 9 -> 3,
split exactness over Z                    true,
E_U preserves the relation complex        true,
Phi_rel = rho Phi_free                    true,
primitive constant                       true,
source syzygy rank                        5,
constant-line preimage rank               6,
rank Q                                    1,
positive generator a                      1,
evaluation kills relation boundaries      true,
evaluation kills source syzygies          true,
covol(Q)^2                                1/74.       (1.2)
```

This closes `CRC-2`--`CRC-5` for one genuine principal relation slice.  It
does not include a general free relation resolution, `h_infty`, the four
returned faces, or the final T2 metric.

## 2. The finite principal relation complex

The relation-free target window has the ordered monomial basis

```text
P_T = <1,U,V,U^2,UV,V^2,U^2V,UV^2,V^3>_Z.           (2.1)
```

The quotient normal-form lattice and relation-multiplier lattice are

```text
R_T = <1,U,U^2>_Z,
H_T = <1,U,V,U^2,UV,V^2>_Z.                          (2.2)
```

Define

```text
d_rel:H_T -> P_T,       h |-> Vh,
rho:P_T -> R_T,         f(U,V) |-> f(U,0).            (2.3)
```

Let `sigma:R_T->P_T` include the normal-form monomials.  In the displayed
bases the checker proves

```text
rho d_rel=0,
rho sigma=1,
det[sigma | d_rel]=-1.                               (2.4)
```

The last identity is stronger than rational exactness: the nine columns of
`sigma` and `d_rel` form a basis of `P_T`.  Hence

```text
0 -> H_T --d_rel--> P_T --rho--> R_T -> 0            (2.5)
```

is split exact over `Z`, and `R_T` is the saturated integral quotient rather
than a rational or torsion-contaminated substitute.

## 3. Compatibility with the relation-free Spencer object

On every monomial `U^iV^j`, the normalized Euler operator is diagonal:

```text
E_U(U^iV^j)=i U^iV^j.                                (3.1)
```

Let `E_P,E_R,E_H` be its matrices on (2.1)--(2.2).  Since the relation `V`
has `U`-degree zero, the checker proves the two chain identities

```text
rho E_P = E_R rho,
E_P d_rel = d_rel E_H.                               (3.2)
```

Thus both the Euler differential and the Euler--Spencer homotopy descend
through this relation complex without a correction term.

Let

```text
Phi_free:F_T -> P_T                                  (3.3)
```

be the relation-free one-axis mixed-jet Macaulay matrix used in the previous
prototype.  Define

```text
Phi_rel=rho Phi_free:F_T -> R_T.                     (3.4)
```

Equation (3.4) is verified entrywise.  Combined with (3.2) and the existing
identity

```text
F_mix=F_pure Theta_X+E_U H                           (3.5)
```

from `T2-T4-RELATION-FREE-SPENCER-BRIDGE.md`, it gives the exact principal-
relation descent of the restricted Spencer square.  In particular, reduction
modulo `(V)` is applied to the actual relation-free map; it is not a second
matrix chosen only because it has the same rank as `Phi_q`.

This compatibility uses the special stability (3.2).  For an arbitrary
relation prime, neither `partial_Z` nor the Euler operator need preserve the
ideal.  The recursive chain lift through `C_rel` in
`T4-LOWER-ORDER-SPENCER-LIFT.md`, lines 91--119, is exactly what must replace
(3.2).

## 4. Primitive constant and rank-one quotient

The quotient basis begins with `1`; therefore

```text
C=Z*1 subset R_T                                     (4.1)
```

is a primitive direct summand.  Put

```text
Lambda=Phi_rel^(-1)(C),
Q=Lambda/ker(Phi_rel).                               (4.2)
```

Deleting the constant row from `Phi_rel` gives a matrix of rank two, while
`Phi_rel` has rank three.  Since `F_T` has rank eight,

```text
rank ker(Phi_rel)=8-3=5,
rank Lambda=8-2=6,
rank Q=1.                                            (4.3)
```

The Smith determinantal divisors give

```text
a=Delta_3(A)/Delta_2(B)=1.                           (4.4)
```

This is not obtained from a constant source column.  The explicit integral
certificate is

```text
b=(-2,0,3,0,0,0,0,0)^T,
Phi_rel(b)=1.                                        (4.5)
```

The checker computes a primitive integral basis of the five-dimensional
source kernel and verifies that adjoining `b` gives all six rational
directions in `Lambda`.  Hence `[b]` is the oriented rank-one quotient
generator and its positive image generator is exactly `a=1`.

The exact adjacent Gram/Smith identity gives

```text
covol(Q)^2=1/74.                                     (4.6)
```

All statements in (4.3)--(4.6) use the same `Phi_rel`.

## 5. Evaluation descent and syzygy annihilation

Define ambient and quotient evaluations at the relation point `(2,0)`:

```text
epsilon_P(f)=f(2,0),
epsilon_R(g)=g(2).                                   (5.1)
```

They satisfy

```text
epsilon_R rho=epsilon_P,
epsilon_P d_rel=0,
epsilon_R(1)=1.                                      (5.2)
```

Thus evaluation is a chain augmentation of (2.5), not merely a numerical
functional chosen after taking the quotient.  On the source put

```text
lambda=epsilon_R Phi_rel.                            (5.3)
```

For every one of the five source syzygies `s`, the checker verifies

```text
Phi_rel(s)=0,       lambda(s)=0.                     (5.4)
```

Consequently `lambda` descends to `Q`, and (4.5) gives

```text
bar(lambda)([b])=1=a.                                (5.5)
```

This is the CommonRoyCertificate square with a nonzero relation differential,
a nontrivial source kernel, and a nontrivial certificate combination.

## 6. What is special here

The prototype avoids four difficulties that are present for a general
relation prime.

1. `(V)` is generated by a monic coordinate, so the integral normal-form
   quotient is visibly free and saturated.
2. The finite resolution has length one and is split in the chosen window.
3. `E_U(V)=0`, so the relation differential strictly commutes with the
   normalized Spencer operator.
4. There is no relation torsion or nonsplit filtration extension, so the
   relation contribution to the positive generator is one.

None of these properties follows from primeness alone.

## 7. Conditions for an arbitrary prime and free resolution

Let `p` be a fixed prime relation ideal and

```text
... -> C_2 -> C_1 -> C_0 -> R_p -> 0                (7.1)
```

an integral based free resolution on the selected finite window.  The
principal prototype generalizes if the following conditions are proved.

### 7.1 Integral quotient conditions

1. `R_T^sat` is the torsion-free saturated lattice in the rational relation
   quotient.
2. The augmentation `C_0->R_T^sat` is onto over `Z`, or every finite cokernel
   is retained in the endpoint Smith ledger.
3. The constant `1` is a primitive nonboundary class in `H_0(C_rel)`.
4. Chosen bases expose all relation torsion and do not hide it in rational
   normal forms.

### 7.2 Evaluation conditions

5. Evaluation at the selected point is a chain augmentation

   ```text
   epsilon d_1=0,        epsilon(1)=1.               (7.2)
   ```

6. After the orbit substitutions and multiplier maps, evaluation of every
   source column is the corresponding multiplier-weighted Roy jet.
7. The evaluation augmentation commutes with saturation and every endpoint
   inclusion used to define `Q_N`.

### 7.3 Spencer lift conditions

8. The actual mixed differential admits a chain lift on `C_rel`.  Ideal
   stability is sufficient but not necessary; in general the recursively
   constructed homotopy must supply the correction.
9. The lifted `Theta_X` and homotopy preserve the primitive constant class.
10. The localized contraction `h_infty` is used to locate the endpoint, but
    its denominators do not enter the integral definition of `a_N`.
11. All four finite-window return faces commute with evaluation and map to
    explicit T2 rows or quotient classes.

### 7.4 Rank, Smith, and metric conditions

12. The actual relation-decorated map has the adjacent rank jump
    `rank(A)=rank(B)+1`.
13. Its positive generator is computed from the same integral matrices by
    `Delta(A)/Delta(B)`.
14. Relation endpoint extensions contribute their full exponent
    `D_p^L_p`; one copy of `D_p` is allowed only under a proved splitting.
15. The chain comparison with T2 has recorded finite Smith defects and a
    subcritical pullback Gram bound in the original metrics.

Conditions 1--7 reproduce the exact chain/lattice/evaluation descent proved
here.  Conditions 8--11 replace the special stability (3.2).  Conditions
12--15 are the remaining common-object finite/infinite ledger.

## 8. Status advance

The relation layer is no longer only a list of desired types.  The principal
prime `(V)` gives a complete exact example in which

```text
C_rel + Phi_rel + primitive 1 + evaluation + source syzygies + Q
```

all coexist in one commuting diagram.  The unresolved step is now the
passage from this length-one, Euler-stable, split resolution to an arbitrary
fixed prime resolution with recursive Spencer lift, relation endpoint
extensions, and four returned faces.

The prototype therefore closes a genuine special case of `CRC-5`, but does
not change Gate I from `open` for arbitrary relation primes.
