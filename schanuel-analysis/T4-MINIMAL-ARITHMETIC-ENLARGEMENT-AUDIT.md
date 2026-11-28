# Minimum same-object arithmetic enlargement audit

Date: 2026-11-27

## 1. Verdict

Let `W=Z_p^r` be a proposed new arithmetic level carrying a semilinear
Frobenius whose underlying integral matrix, after choosing a rank-minimal
basis, is

```text
phi=p^s U.                                             (1.1)
```

The minimum mapping-fiber diagnostic is the two-term complex

```text
K(phi,a)=Cone(phi-p^a I)[-1].                         (1.2)
```

There is a sharp dichotomy.

1. If `phi-p^a I` has full rank, (1.2) has only finite torsion homology.
   Every integral map from this torsion to the torsion-free CommonRoy,
   Gamma-toric or Kummer label lattice is zero.  A rational linking return
   divides by exactly the torsion order.  Hence its post-saturation net
   valuation is zero.
2. If `phi=p^a I` on a free direct summand, the cone differential vanishes
   there and both fiber and cone contain a free rank-`r` class.  With a
   primitive return this is a formal positive candidate: the Frobenius has
   valuation `ar` per layer.  Its determinant height is simultaneously
   `ar log p`; after `N` layers both become `Nar` and `Nar log p`.

For the two stable CommonRoy/Gamma node labels, the minimum resonant rank is
two.  No existing geometry supplies `phi=p^a I_2` on those same labels, and
no theorem identifies its free fiber class with the actual Roy-small
endpoint.  Thus the resonant model is the minimum falsifiable candidate,
not a constructed arithmetic layer and not a Schanuel proof.

```text
NONRESONANT_CONE_FREE_HOMOLOGY: ZERO
NONRESONANT_TORSION_TO_COMMONROY_FREE_RETURN: ZERO
NONRESONANT_POST_SATURATION_NET_VALUATION: ZERO
RESONANT_PHI_EQUALS_POWERA_FORMAL_FREE_CANDIDATE: EXISTS
MINIMUM_TWO_LABEL_RESONANT_RANK: 2
RESONANT_PER_LAYER_P_VALUATION_RANK_R: a*r
RESONANT_PER_LAYER_LOG_HEIGHT: a*r*log(p)
RESONANT_N_LAYER_P_VALUATION: N*a*r
RESONANT_N_LAYER_LOG_HEIGHT: N*a*r*log(p)
WITT_FV_POST_SATURATION_NET: ZERO
NYGAARD_DIVIDED_FROBENIUS_RELATIVE_SMITH: UNITS
SAME_OBJECT_GEOMETRIC_FROBENIUS_SUPPLIER: NOT_CONSTRUCTED
PRIMITIVE_COMMONROY_ARITHMETIC_RETURN: CONDITIONAL
SCHANUEL_PROVED: FALSE
```

## 2. Rank-one classification

Write the rank-one Frobenius as

```text
phi=p^s u,       u in Z_p^x.                           (2.1)
```

If `p^s u-p^a` is nonzero, the cone has

```text
H_1=0,
H_0=Z_p/(p^s u-p^a),                                  (2.2)
```

and its length is

```text
ell=
  s                         if s<a,
  a                         if s>a,
  a+v_p(u-1)                if s=a and u!=1.           (2.3)
```

For `s=a,u=1`, the differential is zero and both homology groups are free
of rank one.  Formula (2.3) is exact: factor out `p^min(s,a)` and observe
that the remaining parenthesis is a unit unless the slopes coincide.

For a diagonal rank-`r` model, all lengths and determinant valuations are
multiplied by `r`.  A general full-rank matrix reduces to the same conclusion
through the Smith form of `phi-p^a I`: its cone homology is finite, and no
finite group admits a nonzero homomorphism to a torsion-free integral label
lattice.

This last point is the earliest return obstruction.  If `x` is killed by
`m!=0` and `R(x)` lies in a free lattice, then

```text
m R(x)=R(mx)=0,       hence R(x)=0.                    (2.4)
```

Using a linking value in `Q/Z` avoids zero only by introducing denominator
`m`.  At `p`, the return denominator has valuation `ell`, exactly equal to
the torsion valuation in (2.3).  Saturation and return therefore leave zero
net gain.

## 3. Preservation of CommonRoy labels

Let

```text
Y=Z<t_3,t_6>                                          (3.1)
```

be the stable primitive two-label lattice transported by the corrected
Gamma direct system.  Tensoring a nonresonant cone with `Y` gives finite
torsion of rank two, but every integral return to `Y` is still zero by
(2.4).  Direct-summing the torsion cone with `Y` preserves the labels only
because the return ignores the arithmetic summand; its returned valuation
is again zero.

In the resonant case, declare on the same two-label lattice

```text
phi=p^a I_2.                                          (3.2)
```

Then `K(phi,a)` has free rank two in both adjacent homological degrees, and
the identity return to (3.1) is primitive.  The formal operator Smith data
are

```text
SNF(phi)=(p^a,p^a),       v_p(det phi)=2a.             (3.3)
```

This is the minimum algebraic model retaining both labels.  Rank one can
decorate only one label and cannot supply the required rank-two theta/T2
interface.

However, (3.2) is presently a declaration.  The Gamma/Kummer construction
provides an integral mixed-Hodge period matrix but no crystalline or
prismatic Frobenius on the selected Roy object.  Attaching an unrelated
rank-two `F`-crystal would not be a same-object enlargement.  A genuine
supplier must construct (3.2), its filtration, and its comparison with the
existing labels from one geometric endpoint.

## 4. F/V ledger

Suppose a rank-`r` Witt model factors the resonant scalar through

```text
V=p^v I_r,
F=p^(a-v) I_r,
FV=p^a I_r,       0<=v<=a.                            (4.1)
```

Then

```text
v_p(det V)=vr,
v_p(det F)=(a-v)r,
v_p(det FV)=ar.                                       (4.2)
```

The complete F/V construction therefore owns exactly all `ar` units of the
displayed valuation.  Saturating the image of `V` and returning through the
Witt levels charges the same total index:

```text
ar-vr-(a-v)r=0.                                       (4.3)
```

This parameterized identity includes the extreme conventions where either
`F` or `V` is primitive.  It proves the rank-minimal Witt no-go; changing
the factorization cannot create a leftover valuation.

## 5. Rees and Nygaard normalization

The rank-minimal Rees/Nygaard model has a filtered inclusion

```text
N^a=p^a Z_p^r -> Z_p^r                               (5.1)
```

and an integral divided Frobenius

```text
phi_a=phi/p^a:N^a -> Z_p^r.                           (5.2)
```

If `phi_a` is primitive, its relative Smith factors are all units.  The
undivided map displays `p^a I_r`, but those `ar` units are precisely the
index of (5.1).  If `phi_a` is nonprimitive, its additional Smith factors
must themselves be charged before return.  Hence the bare Rees/Nygaard
normalization also has zero corrected gain.

A geometric prismatic complex can have meaningful slopes not captured by a
single diagonal lattice.  To help here it must produce nonzero filtered
homology on the actual endpoint and a comparison return whose Smith index
does not own the same slope.  Such a supplier is not present in the current
Gamma carrier.

## 6. Homotopy correction and layer growth

The corrected production transfer already transports `t_3,t_6` exactly and
primitively.  A hypothetical resonant Frobenius (3.2) commutes with that
identity transport, so the earlier homotopy correction introduces no new
Smith cost.  For `N` independent arithmetic layers,

```text
raw p-valuation=N a r,
log determinant height=N a r log p.                   (6.1)
```

Thus even the formal positive candidate has no finite-versus-archimedean
surplus when its eigenvalue is the rational integer `p^a`.  It may still be
useful as a typed arithmetic multiplicity operator, but it does not improve
the product-formula exponent by itself.

A genuinely useful supplier would need arithmetic eigenvalues whose chosen
`p`-adic slopes survive the primitive comparison while all conjugate and
archimedean heights remain inside the existing budget.  Establishing that
requires actual geometry, not another integral cone construction.

## 7. Minimum supplier contract

The next candidate must emit one record

```text
ArithmeticGammaLayer(p,a):
  geometric_object       the same selected Roy/relation/Kummer endpoint;
  integral_realization   a saturated rank-two lattice carrying t_3,t_6;
  filtration             an actual Rees/Nygaard filtration, not pZ by fiat;
  frobenius              semilinear phi with a proved resonant free summand;
  fiber_class            nonzero free filtered homology of phi-p^a;
  gamma_comparison       compatible with every corrected S_q;
  commonroy_return       primitive rank-two return on the same endpoint;
  fv_ledger              every F,V,inclusion and divided-map index once;
  global_height          all conjugate and archimedean norms over N layers.
```

Without the `fiber_class`, the nonresonant torsion-return no-go applies.
Without the primitive return, the slope is paid during saturation.  Without
the geometric object, (3.2) is merely an artificial `p^a I_2`.

## 8. Reproduction

Run:

```text
python computations/check_t4_minimal_arithmetic_enlargement.py
```

The checker exhausts rank-one slope cases over several primes, verifies the
rank-`r` cone and return ledger, all F/V splittings of `a`, Rees/Nygaard
normalization, and the `N`-layer valuation/height formulas.  It uses only
matrices of rank at most three and does not use the excluded Masullo
manuscript.
