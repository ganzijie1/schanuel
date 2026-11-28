# Canonical homology-matched core for the B/R comparison

Date: 2026-11-26

## Verdict

There is a canonical, label-defined matched core for the current two-term B/R
literal-to-actual comparison.  It uses no nullspace complement, RREF section,
or arbitrary homology basis.

For each face and window, the literal complex has a split exact quotient

```text
0 -> K_f,q -> L_f,q -> P_f,q -> 0,                 (1.1)
```

where `P_B,q=(phi_q)` is the common raw production complex and `P_R,q` is the
same complex with the one natural zero halo target retained.  On the actual
side, the coordinate block consisting of the labelled `shifted_f` role has
differential `3 phi_q`.  Thus

```text
P_f,q tensor Q  ~=  A_core,f,q tensor Q             (1.2)
```

by the chain isomorphism whose degree-one map is `(1/3)I` and whose
degree-zero map is `I`.  It preserves the target labels, evaluation functional,
and the repaired `q=1 -> q=2` window transition.

This does **not** make either original complex quasi-isomorphic to the other.
It replaces both by their common homological image.  It also does not identify
the integral literal lattice with the integral actual consumer lattice: the
cleared comparison has `H0=(Z/3)^m`, with exponent `3` but order `3^m`.

## 1. Basis-free definition

Write the emitted rational chain comparison as

```text
d_A J1 = J0 d_L.                                    (1.3)
```

The actual degree-one labels carry the six ordered roles

```text
(shifted_f, shifted_g, static_f, static_g, returned_f, returned_g).
```

Let `pr_sf` be the coordinate projection to the labelled `shifted_f` roles and
put

```text
H = pr_sf (3 J1).                                   (1.4)
```

The local interpolation theorem gives two exact integral identities:

```text
H restricted to the common production labels = I,
J0 restricted to the common target labels       = I. (1.5)
```

For R, the second statement includes the labelled halo `(q+2,0,0)`.  That halo
has zero incoming differential and is required for simultaneous evaluation and
window naturality.

The actual differential on `shifted_f` is `3 phi_q`.  Dividing (1.3) by this
visible factor gives the integral chain identity

```text
phi_q H = J0 d_L.                                   (1.6)
```

Define

```text
K1=ker(H),       K0=ker(J0),
P1=Z{common production labels},
P0=Z{common target labels}          (plus the R halo).
```

Equation (1.6) proves `d_L(K1) subset K0`.  Identities (1.5) prove that both
maps are split surjections over `Z`.  Hence (1.1) is an exact sequence of
complexes over `Z`, and

```text
L_f,q / K_f,q  =  P_f,q                            (1.7)
```

canonically as a labelled quotient.  The literal labels survive as quotient
classes with the canonical interpolation relations; no selected kernel basis
is part of the definition.

## 2. Why common-coordinate deletion alone is wrong

The span of the common literal source labels is not a subcomplex of `L_f,q`.
Common columns have nonzero components in the tail rows.  Let `s1,s0` be the
canonical label sections of `H,J0`.  The failure is the explicit map

```text
C_f,q = (I-s0 J0) d_L s1 : P1 -> K0.                (2.1)
```

It is nonzero in every audited case:

| face, q | rank `C_f,q` |
|---|---:|
| B, 1 | 5 |
| B, 2 | 7 |
| R, 1 | 8 |
| R, 2 | 10 |

With the degreewise canonical splittings, the literal differential therefore
has the triangular form

```text
d_L = [ phi_q   0 ]
      [ C_f,q  R_K].                                (2.2)
```

Thus the 38 extra source labels and the tail rows are not silently deleted.
They form the kernel complex `K`, and their interaction with the common core is
the nonzero coupling (2.1).  The checker proves that this coupling is natural
under the repaired `q=1 -> q=2` transition.  It is the first canonical candidate
for the later non-split extension block, although it is not yet the final
same-endpoint `C_N`: its higher attachment, owner, and transport into the full
`144 x 1164` endpoint remain to be constructed.

## 3. The actual consumer core

Let `A_core` have the entire actual target (and the R halo) in degree zero and
only the labelled `shifted_f` coordinates in degree one.  Its differential is

```text
d_A,core = 3 phi_q.                                 (3.1)
```

The six role columns over every production label are exact integral multiples
of the first one, with multipliers

```text
(1,-3,0,0,-1,3).                                   (3.2)
```

Consequently

```text
im_Z(d_A,core) = im_Z(d_A).                         (3.3)
```

This is stronger than equality over `Q`.  Replacing the complete six-role
two-term actual block by `A_core` preserves its degree-zero cokernel, Smith
factors, target labels, evaluation row, and order-three consumer integrally.
For the standard, non-halo target the Smith data are

```text
q=1: Z^2 + (Z/3)^9  + Z/6,
q=2: Z^2 + (Z/3)^13 + Z/6.                         (3.4)
```

The natural R halo adds one free target class and no torsion.

The replacement does not preserve positive-degree homology.  For example, at
`q=2`, `A_core` has `H1=Q^4`, whereas the two-term six-role actual truncation
has `H1=Q^94`.  Higher conormal differentials remove only part of those extra
classes.  Therefore (3.3) is a degree-zero consumer theorem, not a
quasi-isomorphism to the full conormal or four-face complex.

## 4. Rational isomorphism and exact integral defect

The common raw core and actual consumer core are

```text
P:       Z^n --phi_q-->   Z^m,
A_core:  Z^n --3 phi_q--> Z^m.                      (4.1)
```

Over `Q`, the maps

```text
f1=(1/3)I_n,       f0=I_m                            (4.2)
```

give a chain isomorphism.  Clearing it in the chain-compatible way gives the
integral map

```text
F1=I_n,           F0=3I_m.                          (4.3)
```

Its cone has differentials

```text
D2=[-I_n; phi_q],       D1=[3 phi_q, 3I_m].          (4.4)
```

The unit block in `D2` makes it injective, and every cycle of `D1` is in its
image.  Since `D1` has Smith form `3I_m`, exactly

```text
H2(Cone F)=H1(Cone F)=0,
H0(Cone F)=(Z/3)^m.                                 (4.5)
```

For B, `m=4q+8`.  Strictly natural R uses one halo, so `m=4q+9`.  Omitting that
halo restores `m=4q+8` but loses the simultaneous label-faithful evaluation and
window transition proved here.

The exponent in (4.5) is `3`; its total order is `3^m`, not `3`.  Thus this
comparison cannot yet be charged to one cyclic consumer.  Its logarithmic order
is

```text
m log 3 = O(q).                                     (4.6)
```

Under `q <= N^(6/5)`, this is `o(N^(27/20))`, so it is subcritical for the
current height ledger.  That asymptotic fact does not turn the rank-growing
group into a single cyclic defect.

## 5. Homological image, not an arbitrary matched subspace

The core homology equals the image of the original rational comparison on
homology:

| face, q | `H0(P)` | `H1(P)` | image rank on `(H0,H1)` |
|---|---:|---:|---:|
| B, 1 | 2 | 2 | `(2,2)` |
| B, 2 | 2 | 4 | `(2,4)` |
| R, 1 | 3 | 2 | `(3,2)` |
| R, 2 | 3 | 4 | `(3,4)` |

Here R includes the zero halo class.  The checker obtains the image ranks from
the induced maps, while the core itself is defined only by (1.4)-(1.7).  Hence
the table verifies the universal homological role of the quotient; it does not
define it by a chosen splitting.

The consumer effect is now precise:

- `L -> P` changes the literal complex by retaining the kernel complex `K` as a
  separate defect; it is not a quasi-isomorphism.
- `P_Q -> A_core,Q` preserves rational homology and the target evaluation
  exactly.
- `A_core -> A` preserves the full integral degree-zero consumer by (3.3), but
  not positive-degree homology.
- There is no single integral identification preserving both the primitive
  literal lattice and the actual `a=3` lattice.  The cone (4.5) is the exact
  obstruction.

Thus this construction is valid for a consumer depending only on the actual
degree-zero quotient and evaluation.  A determinant line, full derived
consumer, or final T2-T4 endpoint cannot be transferred without also retaining
`K`, the positive actual homology, and the coupling (2.1).

## 6. Naturality and scope

The formulas `H`, `J0`, `s1`, and `s0` are defined by production labels and the
fixed local interpolation table.  For B they commute with ordinary adjacent
window inclusion.  For R the old halo becomes the next window's ordinary actual
row; the three structural-zero, evaluation-zero nonconstant tails use the
previously established reduced transition to zero.  The checker verifies at
`q=1 -> q=2`:

```text
window maps commute with H and J0,
window maps commute with phi,
evaluation is unchanged,
the tail coupling C is natural.                     (6.1)
```

The local formulas define the construction for every `q`; the exact matrix
regression and all displayed ranks in this note are asserted only for `q=1,2`.

## 7. Consequence for the next step

The earlier whole-cone failure came from forcing both the surviving literal
defect and all redundant actual role cycles into one comparison cone.  The
canonical quotient isolates the common production core without pretending those
classes are contractible.  The next admissible construction is to retain

```text
K_f,q,       C_f,q,       A_core,f,q                (7.1)
```

simultaneously, then attach the literal higher map to `K` and transport the
nonzero coupling into the actual post-common-bulk basis.  Only after that
transport may one test `L_P C_N K_R=0` and a bounded augmented nullhomotopy.

## Checker

Run

```text
python computations/t4_canonical_homology_matched_core.py
```

It constructs the labelled quotient, exact sequence, rational isomorphism,
cleared cone, Smith equality, homological image, evaluation identities,
adjacent-window maps, and nonzero tail coupling exactly for `q=1,2`.  It emits
`T4_CANONICAL_HOMOLOGY_MATCHED_CORE=PASS`.
