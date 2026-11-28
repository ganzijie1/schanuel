# Roy linear-prime Weyl--Spencer totalization audit

Date: 2026-11-27

## 1. Verdict

Keep the same selected Roy polynomial `P`, the same primitive linear prime

```text
Q=beta V-alpha U,       X=uU+vV,       u beta+v alpha=1,
```

and the same saturated endpoint used in the preceding linear-prime audits.
The two filtered leakage arrows cannot be totalized with only the currently
declared four boundary faces and the `k`-weighted `R/S/C` Spencer cells.
There are two independent, exact reasons.

First, multiplier raising `M_X` and tangent lowering `L` obey the truncated
Weyl relation

```text
[L,M_X]=1-(H+1)P_H.                                      (1.1)
```

The second term is an upper multiplier face, but the identity in (1.1) is
supported on every layer below the top.  When `H>=2`, its restriction to the
strict interior `e_1,...,e_(H-1)` is the identity.  A differential made only
from the four boundary-face maps therefore has a nonzero interior square.

Second, the already emitted production `R/S/C` cell over jet layer `k` is
`k+1` times the primitive tangent Leibniz cell on that layer.  Its image is
not saturated for `k>0`; recovering the primitive identity from all layers
through `K` requires localization with exponent

```text
D_weight=lcm(1,2,...,K+1).                               (1.2)
```

There is an integral repair on the same selected endpoint: retain one
**unweighted tangent Leibniz cell** on every `(n,m,k,a)` label.  Its incidence
is primitive, its complete three-role boundary evaluates to zero, it absorbs
both filtered leakage arrows, commutes with the jet and relation directions,
and has only logarithmic coefficient height.  This supplies the missing
interior Weyl--Spencer coherence.

It still does not complete the four-face totalization.  The currently
declared cellular multiplier/jet edges are label incidences, not endpoint
boundaries: their Roy evaluations are generally nonzero.  A new typed
face-to-Weyl comparison (with production-column versus boundary ownership)
is required.  No such comparison or its contraction is inferred here.

## 2. The exact Weyl curvature

For fixed `(m,k,a)` let `V_H` have basis `e_0,...,e_H`.  Write

```text
M_X e_n=e_(n+1)          (n<H),
N e_n=n e_(n-1),
A e_(n,a)=e_(n,a+1),
L=N+c_m A,               c_m=m beta+alpha.                (2.1)
```

The derivative-collar shift `A` commutes with `M_X`.  Direct calculation at
every basis vector gives

```text
N M_X-M_X N=1-(H+1)P_H,
L M_X-M_X L=1-(H+1)P_H.                                 (2.2)
```

Thus a signed mapping-cone total differential using `L` and multiplier
translation has an interior identity curvature.  Changing the sign only
replaces a commutator by an anticommutator and does not make the interior
term vanish.  Boundary cells can account for `P_H`, but cannot account for
the identity on `e_0,...,e_(H-1)`.

The jet shift commutes with `L`, including under coordinate truncation,
because `D_ZW=partial_Z+W partial_W` commutes with `partial_Z` and the
coefficients in (2.1) do not depend on `k`.  The obstruction is therefore
specifically the multiplier--tangent Weyl corner, not a generic failure of
all directions to commute.

## 3. Primitive tangent Leibniz cells

Put

```text
F_(m,k,a)(X)
 =D_ZW^k partial_Z^a P((m beta+alpha)X,3*2^m).             (3.1)
```

For every live label define three actual roles

```text
R^0_(n,m,k,a)=theta(X^n F_(m,k,a)),
S^0_(n,m,k,a)=X^n theta(F_(m,k,a))
              =c_m X^n F_(m,k,a+1),
C^0_(n,m,k,a)=n X^(n-1)F_(m,k,a).                         (3.2)
```

Out-of-range derivative-collar labels and the `n=0` `C^0` role are zero.
Leibniz gives the polynomial identity

```text
R^0-S^0-C^0=0.                                            (3.3)
```

Let `z^0` be a degree-two cell and `(r^0,s^0,c^0)` formal degree-one
roles.  Set

```text
d_2 z^0=r^0-s^0-c^0,
d_1(r^0,s^0,c^0)=(R^0,S^0,C^0).                           (3.4)
```

Then `d_1 d_2=0` over `Z` on the actual saturated endpoint.  The incidence
vector `(1,-1,-1)` is primitive and is cancelled by a unimodular role
change.  Every evaluation of the quotient polynomial lattice kills the
complete boundary (3.3), although it need not kill any individual role.
This preserves the required owner distinction.

The two filtered leakage arrows are precisely the two degenerate forms of
(3.3):

```text
n=1,a=A:       S^0=0,       R^0=C^0=e_(m,k,0,A),
n=0,a=A-1:     C^0=0,       R^0=S^0=c_m e_(m,k,0,A).       (3.5)
```

Consequently the primitive cells absorb both arrows without a denominator
and without changing `P`.

## 4. Relation to the existing production Spencer cell

The previous `R/S/C` cell at indices `(s=n,m,k+1)` uses
`F_(m,k,a)` and satisfies exactly

```text
(R,S,C)_(n,m,k+1,a)
 =(k+1)(R^0,S^0,C^0)_(n,m,k,a).                           (4.1)
```

Thus it is a correct square-zero identity but not a saturated supplier of
the primitive Weyl coherence except on `k=0`.  On the direct sum of jet
layers `0,...,K`, the comparison from primitive roles to the weighted roles
has diagonal entries `1,2,...,K+1`.  Its cokernel exponent is exactly (1.2).
In particular unit Smith data of each *formal* weighted `R-S-C` coherence
does not imply that its map to primitive endpoint roles is unit.

This comparison already grants the weighted construction its missing
`k=K+1` upper-face cell.  Without that adjoining face, the top live jet layer
has no weighted supplier at all, so the obstruction is stronger than the
finite exponent (1.2).

One may localize by (1.2), but that does not solve the upper jet face and it
is unnecessary: (3.2)--(3.4) are already integral.  The coefficient bound
for the primitive source roles is

```text
max(1,H,max_m |m beta+alpha|),                            (4.2)
```

so the structural height is

```text
O(log(H+M|beta|+|alpha|+2)).                              (4.3)
```

There is no determinant power in the unit coherence contraction.

## 5. Why the present four-face labels still do not totalize

The rectangular cellular edge

```text
d e^m_(n,k)=v_(n+1,k)-v_(n,k)                             (5.1)
```

is a valid label incidence.  Under the actual endpoint it becomes

```text
X^(n+1)F_(m,k,a)-X^nF_(m,k,a),                            (5.2)
```

whose evaluation at `X=tau` is generally
`tau^n(tau-1)F_(m,k,a)(tau)`, not zero.  For example, with
`P=Z`, `a=1`, `n=k=m=0`, and `tau=2`, the value is `1`.
Therefore (5.1) cannot be inserted as an ordinary boundary in the same
evaluation-augmented complex.

Tensoring the primitive cells with this cellular rectangle does not repair
the problem: a tensor totalization presupposes that both factor maps are
chain maps.  Nor do the unit relation cells help, since evaluation already
kills them and they cannot cancel the nonzero value in (5.2).

The minimal missing object is not another abstract four-face complex.  It is
an endpoint-compatible comparison which maps each multiplier and jet face
cell to actual primitive Weyl--Spencer roles, includes the upper curvature
term `(H+1)P_H`, and keeps individual production roles out of the boundary
augmentation until the full signed combination is formed.

## 6. Replacement interface

The complete folded construction must now supply:

```text
WST-1  primitive unweighted cells (3.2)--(3.4) on every live label;
WST-2  the exact truncated Weyl curvature (2.2), including its upper face;
WST-3  an actual face comparison kappa_mult whose total boundary is (2.2);
WST-4  a jet comparison kappa_jet commuting with tangent lowering;
WST-5  signed compatibility with the split Q-resolution;
WST-6  an owner-preserving augmentation which kills complete boundaries,
       not individual production roles;
WST-7  a contraction of the resulting non-product total complex and a
       subcritical Smith/Gram height bound on that same endpoint.
```

`WST-1`, `WST-2`, `WST-4` at the operator level, `WST-5` at the primitive
cell level, and the local statement in `WST-6` are proved here.  `WST-3`
and `WST-7` are open.  The old four-face label complex does not satisfy
`WST-3` because of (5.2).

## 7. Status

```text
same selected P and saturated linear-prime endpoint          YES
truncated Weyl identity                                      PROVED
boundary-only square-zero totalization                        IMPOSSIBLE
current weighted R/S/C saturates primitive leakage            FALSE
exact weighted comparison exponent                            lcm(1,...,K+1)
primitive unweighted tangent Leibniz cells                    EMITTED
primitive cells square-zero and evaluation-compatible         PROVED
both filtered leakage arrows absorbed integrally              PROVED
jet and relation compatibility                                PROVED
current cellular four-face evaluation compatibility           FALSE
endpoint-compatible face-to-Weyl comparison                   OPEN
complete contraction and same-object height                   OPEN
Gate I                                                        OPEN
Schanuel                                               NOT CLAIMED
Masullo 940-page material                    EXCLUDED_FALSE_PROOF
```

## 8. Checker

Run

```text
python computations/check_roy_linear_prime_weyl_spencer_totalization.py
```

The checker verifies (2.2), the symbolic identities (3.2)--(3.5), the
finite square-zero role matrices, the exact comparison (4.1), the Smith
exponent (1.2), jet/relation commutation, and the minimal evaluation
obstruction (5.2), all over exact integer or symbolic arithmetic.
