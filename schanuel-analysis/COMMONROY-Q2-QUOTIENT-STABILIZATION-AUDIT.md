# Common--Roy `q=2` quotient and owner-retaining stabilization audit

Date: 2026-11-26

## 1. Verdict

For the actual packet `q=2,M=2,E=3,R=B=1`, neither the naked quotient by
`ker(Phi)` nor its Euclidean orthogonal complement is a typed weighted Roy
frame:

```text
rank(Phi T ker(Phi))=4,
maximal T-invariant subspace of ker(Phi)=0,
rank(K^T T K^perp)=3.
```

Thus Spencer lowering does not descend to the quotient and does not preserve
the orthogonal complement.  The two mode projections also fail to descend,
each with escape rank four.  This is independent of the already known image
index two.

There is, however, a minimal finite **triangular graph stabilization**.  In
the class where auxiliary directions do not feed back into the original
physical source, the `T`-stable projection of the stabilized relation owner
must contain the lowering closure

```text
S=sat_Z <K,TK,T^2K>,  rank(K)=4, rank(S)=10.
```

Hence at least six auxiliary owner directions are necessary.  Six suffice:
four have multiplier level zero and two have level one.  The resulting
`24 -> 16` endpoint has a primitive rank-ten relation kernel, an integral
strictly window-lowering operator, and no new denominator.  It retains the
original Smith factor two and admits an integral quotient basis whose Gram
determinant is four.

This is a finite typed endpoint stabilization, not a weighted selector
theorem.  Individual mode maps still do not descend from the original
quotient, and no same-object near-isometry/HS estimate for the stabilized
mode family is supplied.

## 2. Naked quotient obstruction

The exact production map has

```text
Phi: Z^18 -> Z^16,
rank(Phi)=14,
SNF_nonzero(Phi)=(1^13,2).
```

Rows `12` and `14` in zero-based indexing are identically zero.  Its integral
kernel `K` is primitive of rank four.  For the block-diagonal genuine
Spencer lowering `T`,

```text
rank(Phi T K)=4,
rank(Phi T^2 K)=2,
T^3=0.
```

The nonzero Smith factors of the first escape matrix `Phi T K` are
`(1,2,2,2)`.  Thus even before asking for full lowering closure, an integral
repair needs at least four directions and must absorb three nonunit
2-primary escape directions as well as one primitive direction.  The
six-dimensional graph stabilization below also repairs the two further
closure directions.

Moreover the simultaneous equations `Phi Kc=Phi TKc=Phi T^2Kc=0` have only
`c=0`.  Therefore the largest lowering-invariant subspace contained in
`ker(Phi_Q)` is zero.  There is no induced lowering on `Q^18/K_Q`.

Let `Pi_m` be projection to mode `m`.  Exact computation gives

```text
rank(Phi Pi_0 K)=rank(Phi Pi_1 K)=4.                    (2.1)
```

Thus neither `B_0` nor `B_1` defines a map from the common quotient.  A
single injective quotient endpoint can be formed, but it is not the indexed
family required by a weighted-frame second-moment argument.

## 3. Orthogonal and integral complements

The saturated integral orthogonal complement

```text
K_perp=ker_Z(K^T)
```

has rank fourteen, but

```text
[K K_perp] has Smith factors (1^17,37392),
den(I-K(K^TK)^(-1)K^T)=37392,
rank(K^T T K_perp)=3.
```

Hence it is neither an integral owner splitting nor lowering invariant.
The restriction `Phi|K_perp` has Smith factors
`(1^12,2,37392)` and Gram determinant `5592646656=(2*37392)^2`.
The factor `37392` is a complement artifact, not a new endpoint owner.

In contrast, because `K` is primitive, it has a nonorthogonal integral
direct complement `C_Z`.  On a displayed standard-coordinate complement,
`Phi|C_Z` has Smith factors `(1^13,2)` and Gram determinant four.  This
retains the endpoint image lattice, but the naked quotient still has no
lowering and no individual mode maps by (2.1).

## 4. Lowering closure and its arithmetic

The ranks of the natural closure are

```text
rank <K,TK>       =8,
rank <K,TK,T^2K> =10.
```

Its saturation `S` is `T`-stable.  The unsaturated generated lattice has
Smith inclusion factors

```text
(1,1,1,1,1,2,2,2,16,16) in S.                         (4.1)
```

The filtered ranks are

```text
             W_0  W_1  W_2
K cap W_a      0    2    4
S cap W_a      4    8   10
```

so `S/K` requires four new level-zero directions and two new level-one
directions.  The image `Phi(S)` has rank six and all nonzero Smith factors
equal to one.  The six new directions are therefore primitive image
directions; the old endpoint factor two is not being hidden in them.

## 5. Minimal triangular graph stabilization

Choose a filtered integral basis

```text
J=[K L] for S,
L=(four level-zero columns, two level-one columns).
```

Add six auxiliary coordinates and define

```text
Phi_st=[Phi,-Phi L],
R_st=[ J ]
     [0 I_6].                                           (5.1)
```

Then `ker_Z(Phi_st)=im_Z(R_st)`.  Both lattices are primitive and

```text
SNF_nonzero(R_st)=(1^10),
SNF_nonzero(Phi_st)=(1^13,2).
```

There is an integral cross-lowering `E:Z^18->Z^6`, supported only from
level `s` to auxiliary levels at most `s-1`, such that

```text
T_st=[T 0; E 0],
T_st R_st=R_st M,
T_st^3=0.                                               (5.2)
```

The nonzero entries of `E` are `-1` or `-2`; its denominator is one.  Thus
lowering descends integrally to the stabilized rank-fourteen quotient and
strict multiplier-window compatibility holds.

For an integral quotient complement `C`,

```text
F=Phi_st C,
SNF_nonzero(F)=(1^13,2),
det(F^T F)=4.                                           (5.3)
```

For the standard-coordinate complement used by the checker, the exact Gram
is `G_8 direct_sum G_6`, where

```text
G_8 =
[2 1 1  3  2 0 0 0; 1 3 3  2  5 0 0 0;
 1 3 5  2  6 0 0 0; 3 2 2 10  8 0 3 4;
 2 5 6  8 13 0 2 4; 0 0 0  0  0 2 1 1;
 0 0 0  3  2 1 3 3; 0 0 0  4  4 1 3 5],

G_6 =
[2 1 1  3  2  2; 1 3 3  2  5  6;
 1 3 5  2  6 10; 3 2 2 10  8  8;
 2 5 6  8 13 16; 2 6 10 8 16 24].
```

Both the quotient basis and its induced lowering have denominator one.

The induced quotient lowering is an integral nilpotent matrix of order at
most three.  Equations (5.1)--(5.3) prove a finite owner-retaining endpoint,
not near-Parseval control.

### Minimality boundary

In a triangular graph stabilization, the projection of the stabilized
relation lattice to the original source is `T`-stable and contains `K`.
It must therefore contain `S`.  If the stabilized quotient keeps rank
fourteen, `r` auxiliary coordinates add exactly `r` relation owners, so

```text
4+r >= rank(S)=10,
```

and `r>=6`.  The construction attains equality.  This lower bound does not
cover extensions allowing auxiliary-to-physical feedback, changing the
endpoint image, or abandoning the original owner embedding.

## 6. Status

```text
NAKED QUOTIENT LOWERING                                   NOT DEFINED
NAKED QUOTIENT INDIVIDUAL MODE MAPS                       NOT DEFINED
RATIONAL ORTHOGONAL COMPLEMENT OWNER SPLITTING            FALSE
MINIMAL TRIANGULAR GRAPH STABILIZATION DIMENSION           6
q=2 INTEGRAL OWNER-RETAINING STABILIZED ENDPOINT           FINITE WITNESS
STABILIZED SAME-OBJECT WEIGHTED MODE FRAME                 OPEN
UNIFORM RationalWeightedRoyFrame / G1 / CRC-1 / SCHANUEL  OPEN
```

Machine check:
`computations/check_commonroy_q2_quotient_stabilization.py`.
