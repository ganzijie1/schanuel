# Two-tilt production evaluation reduction and its exact limit

Date: 2026-11-28

## 0. Verdict

In the relation-free Spencer bridge, evaluation of the whole coefficient
polynomial at `U=3` has an exact orbit-jet interpretation.  If

```text
F_b(U)=sum_(m,k) b_(m,k)(U) p_(m,k)(U),
Q_3(X,Y)=sum_(m,k) b_(m,k)(3) X^k Y^m,
D_c=partial_X+cY partial_Y,
```

then every target coordinate satisfies

```text
F_b(3)[j,r]=(D_3^r Q_3)(j,2^j).                    (0.1)
```

Thus the zero-order production evaluation can be supplied algebraically by
one additional tilted packet, `D_3`, alongside the ordinary Roy direction
`D_1`.  This is a real compression of the rank-one attachment target: a
packet of all independently labelled Euler levels is not needed merely to
describe (0.1).

The compression stops at this point.  Positive production-Hasse rows
differentiate the coefficient polynomials `b_(m,k)(U)` as well as the
packet.  Their exact formula contains growing Euler order.  Moreover

```text
D_3^r=(D_1+2E)^r
     =sum_(a=0)^r binom(r,a)2^a D_1^(r-a)E^a,       (0.2)
E=Y partial_Y.
```

Consequently the existing fixed-`K` multilevel Wronskian theorem, which
controls `D_1^a E^k` only for fixed `1<=k<=K`, does not establish the
growing `D_3` packet.  A new simultaneous two-tilt Roy theorem is still
required, and relation totalization plus the mod-three relative-DROC collar
conditions remain separate.

```text
ZERO_ORDER_U3_EVALUATION_EQUALS_D3_PACKET:             PROVED
POSITIVE_HASSE_PRODUCT_FORMULA:                         PROVED
TWO_TILTS_ALGEBRAICALLY_SUFFICE_FOR_RANK_ONE_U3_ROW:   PROVED
TWO_TILTS_REPLACE_FULL_POSITIVE_HASSE_FLAG:             FALSE
FIXED_K_WRONSKIAN_THEOREM_IMPLIES_GROWING_D3_PACKET:     FALSE
SIMULTANEOUS_ROY_SMALLNESS_FOR_D1_AND_D3:                OPEN
RELATION_TOTALIZED_TWO_TILT_ATTACHMENT:                  OPEN
RELATIVE_DROC_COLLAR_CONGRUENCE_FROM_TWO_TILTS:          OPEN
SCHANUEL_PROVED:                                         FALSE
```

## 1. Exact zero-order identity

The relation-free bridge proves

```text
p_(m,k)(U)[j,r]
 =(D_U^r X^kY^m)|(X,Y)=(j,2^j),
D_U=partial_X+U E.                                   (1.1)
```

Evaluation is a ring homomorphism, so substituting `U=3` into the fold gives

```text
F_b(3)[j,r]
 =sum_(m,k)b_(m,k)(3)(D_3^r X^kY^m)(j,2^j)
 =(D_3^r Q_3)(j,2^j).                               (1.2)
```

Notice that `Q_3` is a derived polynomial.  Its coefficients are
`b_(m,k)(3)`, not automatically the coefficients of the auxiliary
polynomial already controlled by the ordinary Roy theorem.  Equation (1.2)
therefore identifies the correct new analytic object; it does not prove its
smallness.

For the selected rank-one row `h_0`, only `(j,r)=(0,0)` is retained.  This
is a coordinate of (1.2), so a typed `D_3` packet would give the needed raw
row on the relation-free target.  It must still be carried through the
fixed relation resolution and satisfy the actual relative-DROC congruence.

## 2. Positive Hasse rows

The operators `partial_X`, `E`, and hence all `D_c`, commute.  Divided
differentiation in `U` gives

```text
partial_U^[q] D_U^r |_(U=3)
 =binom(r,q) E^q D_3^(r-q)                           (2.1)
```

for `0<=q<=r`, and zero otherwise.  Applying the Hasse product rule yields

```text
partial_U^[q] (b(U)D_U^r M)|_(U=3)
 =sum_(i=0)^q b^[i](3) binom(r,q-i)
                  E^(q-i)D_3^(r-q+i)M,              (2.2)
```

where a term with `q-i>r` is zero.  This proves that positive coefficient
jets are not just additional `D_3` jets.  They couple coefficient-Hasse
jets of `b` to mixed Euler/tilted jets of the monomial.

On the selected slice `r=0`, (2.2) reduces to

```text
partial_U^[q](b(U)M)|_(U=3)=b^[q](3)M.              (2.3)
```

At `j=0`, `M=X^kY^m` vanishes unless `k=0`.  This recovers the support
separation in the production-Hasse attachment audit: the positive `h_q`
row reads coefficient derivatives and is not an ordinary positive orbit
jet.

## 3. Why fixed-`K` does not close the new target

Since `D_3=D_1+2E` and `[D_1,E]=0`, the binomial identity (0.2) is exact.
The coefficient of the top Euler term is `2^r E^r`; hence no expression of
the displayed operator identity using only `E^k` with a bound independent
of `r` is available.  The current multilevel theorem applies to the
rectangle

```text
D_1^aE^k,  1<=k<=K, 0<=a<R,
```

with `K` fixed.  Substituting `K=R` changes its hypotheses and its metric
budget, so it cannot be cited for the packet `(D_3^a)_(a<R)`.

At the active powers

```text
R<=A=N^(6/5+o(1)),       T=N^(27/20+o(1)),
```

one does have `R=o(T/log T)`.  This shows that a future direct two-tilt
rank/shortness theorem has exponent room; it does not turn the fixed-`K`
theorem into that result.

## 4. Exact remaining theorem

The useful new target is a `TwoTiltRoySupplier` which, on one common
integral auxiliary family, provides typed small rows

```text
(D_1^a P)(x_n,y_n),  (D_3^a P)(x_n,y_n),  0<=a<R,  (4.1)
```

with full required rank and subcritical integral comparison height.  It must
also identify the derived coefficient polynomial `Q_3` in (1.2), rather
than merely produce an unrelated polynomial small in the second direction.
For the positive production-Hasse flag it must be strengthened to the mixed
formula (2.2), or replaced by an exterior construction that only consumes
the zero-order row.

Even after (4.1), the finite-label chain-map criterion and the relative-DROC
obstruction impose independent conditions:

```text
[0|h] in Row([RD|RI]),
(h-lambda)M=0 mod 3
```

on every production collar.  The two-tilt identity supplies a candidate raw
row family; it does not solve either lattice condition automatically.

## 5. Reproduction

Run

```powershell
python computations/check_t4_two_tilt_production_evaluation.py
```

The checker verifies (0.1), (2.1), (2.2), the growing top Euler term in
(0.2), and the active exponent comparison on exact symbolic examples.
