# Fixed-Roy saturated adjacent endpoint: first literal packet

Date: 2026-11-26

## 1. Verdict

The first executable fixed-polynomial adjacent endpoint already present in
the corpus is the principal-relation prototype over

```text
p=(V),                 Z[U,V]/p=Z[U].
```

It is a literal same-source pair

```text
M_*=[c_*;B_*]:Z^8 -> Z*1 direct_sum Z<U,U^2>,
B_*:Z^8 -> Z<U,U^2>,
rank M_*=3,            rank B_*=2.                         (1.1)
```

The constant coordinate is primitive, the returned factor is one, and a
declared unimodular source basis puts the pair in exact split-kernel form.
Consequently its augmented and boundary exterior charts have a literal
based map: wedge with the returned vector.  All boundary minors, exterior
relations, and any lowering operations formed from those relations are then
common on the two sides.

This is not the production `M_N(p_N)`.  Its fixed polynomial and relation
are a finite prototype, and the corpus still does not emit the selected
Waldschmidt--Roy `p_N`, the arbitrary relation prime, the saturated target
bases, and the Pascal/factorial lowering operators under one production
object key.  The separate `53 -> 22` exterior packet cannot fill this gap:
it is a maximal-minor coefficient map and no deletion of one of its 22
coordinates drops rank.

## 2. Fixed polynomial, bases, and matrices

Use the fixed polynomial

```text
P_*(Z,W)=1+2Z+3Z^2+(2-Z+Z^2)W,
D=partial_Z+W partial_W.                                  (2.1)
```

For `m=0,1` and `k=0,1`, put

```text
q_(m,k)(U,V)=(D^k P_*)(mU+V,3*2^m).
```

The ordered source basis is

```text
s_1=(0,0,1), s_2=(0,0,V), s_3=(0,1,1), s_4=(0,1,V),
s_5=(1,0,1), s_6=(1,0,V), s_7=(1,1,1), s_8=(1,1,V),       (2.2)
```

where `(m,k,h)` denotes the multiplier column `h q_(m,k)`.  Reduce modulo
`(V)` in the saturated target basis

```text
(1,U,U^2).
```

The resulting matrix and its constant-row deletion are

```text
M_* = [ 7 0 5 0 13 0  8 0 ]
      [ 0 0 0 0 -4 0 12 0 ]
      [ 0 0 0 0  9 0  6 0 ],

B_* = [ 0 0 0 0 -4 0 12 0 ]
      [ 0 0 0 0  9 0  6 0 ].                            (2.3)
```

The quotient is integrally saturated because the ambient finite relation
sequence has the explicit unimodular splitting

```text
0 -> <1,U,V,U^2,UV,V^2> --times V-->
     <1,U,V,U^2,UV,V^2,U^2V,UV^2,V^3>
   -> <1,U,U^2> -> 0.                                    (2.4)
```

Thus the first target coordinate in (2.3) is the actual primitive constant
class in this displayed finite packet, not a coordinate chosen after taking
ranks.

## 3. Primitive return and exact SKI basis

The vector

```text
e_*=-2s_1+3s_3                                             (3.1)
```

is primitive and satisfies

```text
B_* e_*=0,              c_* e_*=1.                         (3.2)
```

Hence the rank-one returned ideal is `Z`, so `a_*=1`.  Direct maximal-minor
calculation gives the same invariant:

```text
cont_2(B_*)=132,        cont_3(M_*)=132,
a_*=cont_3(M_*)/cont_2(B_*)=1.                             (3.3)
```

Declare the complement basis

```text
f_1=-5s_1+7s_3,
f_2=s_2,                 f_3=s_4,
f_4=s_5-13e_*,           f_5=s_6,
f_6=s_7-8e_*,            f_7=s_8.                          (3.4)
```

The change-of-basis matrix `P=[e_*,f_1,...,f_7]` has determinant `-1`, and

```text
M_* P = [1  0]
        [0 B_0],          B_*P=[0 B_0],                    (3.5)
```

with

```text
B_0 = [0 0 0 -4 0 12 0]
      [0 0 0  9 0  6 0].                                 (3.6)
```

In particular `c_*|S_0=0` for `S_0=<f_1,...,f_7>`.  This is integral SKI
with `lambda=0`, no localization denominator, and no hidden shear height.

## 4. Literal map to the adjacent exterior/lowering object

The correct exterior sources for this endpoint are

```text
Lambda^2 S_0  (21 nonzero-capable based boundary charts),
Lambda^3 S    (56 based augmented charts),                (4.1)
```

not the 53 chart generators of the unrelated coefficient packet.  Define

```text
J:Lambda^2 S_0 -> Lambda^3 S,
J(w)=e_* wedge w,                                          (4.2)
```

and let `K` extract the coefficient of `e_*` in the first exterior factor.
Then `KJ=1`.  Under the canonical target identification
`1 wedge Lambda^2 R = Lambda^2 R`, (3.5) gives the based identity

```text
(Lambda^3 M_*) J = Lambda^2 B_0.                           (4.3)
```

Every triple wholly in `S_0` has zero augmented determinant.  Therefore all
nonzero augmented exterior charts are precisely the images under `J` of the
boundary charts.  If a based multilevel lowering presentation is constructed
from relations among the 28 boundary charts, the augmented presentation is
obtained by applying `J` to the same source relations.  This is the minimal
literal common-bulk map for the displayed packet.

Equation (4.3) does not yet connect to the production AFREC lowering
operators.  The corpus supplies no matrices for those operators on the
source basis (2.2), so stability of the complement (3.4) under the declared
Pascal/factorial algebra cannot be checked.  Nor is there a typed linear map
from the separate chart-coefficient map

```text
Phi_53,22:Z^53 -> Z^22
```

to (1.1).  The former has rank 18 after every one-coordinate deletion; it
is not an adjacent constant-line endpoint.

## 5. Minimal missing production supplier

The smallest checkable supplier which upgrades this packet to the actual
fixed-`p_N` endpoint is the following data object.

```text
FixedRoySaturatedAdjacentEndpoint(N,p_N,p):
  source_basis       = labelled multiplier/orbit-jet basis of S_N;
  target_basis       = (1,r_1,...,r_t) of R_N^sat;
  saturation_map     = ambient coordinates -> R_N^sat, with Smith witness;
  M_N                = literal evaluation/relation matrix in those bases;
  B_N                = deletion of the labelled constant coordinate;
  rank_witness       = rank(M_N)=rank(B_N)+1;
  return_witness     = primitive e_N in ker_Z B_N and a_N=c_N(e_N)>0;
  complement_witness = unimodular [e_N,S_(0,N)];
  lowering_matrices  = all declared Pascal/factorial operators on S_N;
  stability_witness  = preservation of ker B_N, ker M_N, and S_(0,N);
  exterior_map       = J_N(w)=e_N wedge w, compatible with M_N and B_N;
  object_binding     = the same selected Roy vector p_N used by the
                       small-value and FREA consumers.                    (5.1)
```

Without `saturation_map`, `M_N`, and `lowering_matrices` in literal bases,
neither the primitive return nor the common lowering bulk is computable.
Ranks, an abstract quotient, the Sylvester determinant, and the 53-chart
packet do not determine these fields.

## 6. Status

```text
FIXED PRINCIPAL-RELATION 3x8/2x8 ENDPOINT          EMITTED
SOURCE AND SATURATED TARGET BASES                  EMITTED
PRIMITIVE CONSTANT AND RANK JUMP 2 -> 3            PROVED
PRIMITIVE RETURN e_* AND a_*=1                     PROVED
INTEGRAL SKI / UNIMODULAR COMPLEMENT               PROVED
ADJACENT EXTERIOR MAP J(w)=e_* wedge w             PROVED
MAP TO SEPARATE 53 -> 22 PACKET                    NOT TYPED / NOT USED
PRODUCTION FIXED-p_N ENDPOINT FAMILY               OPEN
PRODUCTION LOWERING-STABLE COMPLEMENT              OPEN
FINITE-CUTOFF FREA                                 OPEN
SCHANUEL                                           NOT CLAIMED
```

## 7. Checker

Run

```text
python computations/check_fixed_roy_saturated_adjacent_first_packet.py
```

The checker reconstructs (2.3) from the fixed polynomial, verifies the
unimodular saturated quotient, ranks, determinantal contents, primitive
return, SKI basis, and every exterior identity in (4.3).  It also verifies
that the separate `22 x 53` packet retains rank 18 after every coordinate
deletion.  Its largest matrix is `22 x 53`.
