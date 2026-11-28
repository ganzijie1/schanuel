# Full-2r repeated-line product-formula consumer audit

Date: 2026-11-28

## 0. Verdict

The repeated actual-T2-line endpoint does retain its complete `2r`
determinant.  This can be promoted to an exact endpoint-local adelic
consumer, with no scalar fold:

```text
L_Z=Z^(2r) --T_p--> P_Z=(Z p_*)^(direct sum 2r)
                    --B_*--> Z^(2r),
T_p=U_p,            B_*=delta_* I_(2r).             (0.1)
```

Here bases identify every copy of `Z p_*` with `Z`, `U_p` is the complete
Hasse translation, and

```text
det U_p=1,
det(B_* T_p)=delta_*^(2r).                          (0.2)
```

At every finite place, `T_p` is an integral isometry of determinant
lattices.  At the infinite place the target Gram is `q_* I_(2r)`, so the
squared determinant norm of `T_p` is `q_*^(2r)`.  The squared determinant
norm of `B_*` is `delta_*^(4r)/q_*^(2r)`.  Thus `q_*` cancels on the same
metrized determinant line and the composite has squared norm
`delta_*^(4r)`.  The ordinary product formula for the rational section
`delta_*^(2r)` is therefore exact.

This endpoint-local result does **not** close the Roy product formula.  Its
finite determinant has no selected-prime depth:

```text
v_p(det U_p)=0,
v_p(delta_*^(2r))=0                                 (0.3)
```

for every active large selected prime `p` away from the fixed prime support
of `delta_*`.  In particular this endpoint does not contain the desired
factor `p^(sum_j (T-h_j))`.  The factor can enter only through an additional
same-object high-precision row map before exteriorization.

The existing declared Roy evaluation cannot supply that map.  It has rank
one.  Composing a rank-one scalar fold with (0.1) makes its `2r`-th exterior
power zero for `r>=1`; it does not turn (0.2) into a growing Roy-small
determinant.  The exact missing interface is therefore a
`SelectedPrimeAnalyticExteriorAttachment`, not another metric on the
repeated T2 copies.

```text
ENDPOINT-LOCAL Full2rRepeatedLineConsumer:          CONSTRUCTED
COMPLETE 2r DETERMINANT THROUGH T2 BOTTOM RETURN:   PROVED
FINITE/INFINITE q_* METRIC CANCELLATION:            PROVED
PRODUCT FORMULA FOR delta_*^(2r):                   PROVED
SELECTED-PRIME VALUATION OF ENDPOINT DETERMINANT:   ZERO
UPSTREAM TWO-CHANNEL SELECTED-PRIME FINITE OWNER:   CONSTRUCTED
EXISTING RANK-ONE SCALAR FOLD PRESERVES Lambda^2r:  FALSE
ROY-SMALL FULL-RANK ANALYTIC ATTACHMENT:             OPEN
GROWING SELECTED-PRIME PRODUCT-FORMULA SURPLUS:      OPEN
SCHANUEL PROVED:                                     FALSE
```

## 1. The endpoint-local consumer

Put `n=2r`.  Let `P_k=Z p_(.*,k)` be the `k`-th copy of the actual primitive
`B=5` T2 exterior line.  The fixed actual metric restricts to

```text
<p_(.*,k),p_(.*,l)>=q_* delta_(k,l).                (1.1)
```

In the grade basis `e_0,...,e_(n-1)` and repeated-line basis
`p_(.*,0),...,p_(.*,n-1)`, define

```text
T_p(e_j)=sum_(k<=j) binom(j,k)p^(j-k) p_(.*,k),
B_*(p_(.*,k))=delta_* f_k.                          (1.2)
```

The matrix of `T_p` is upper unitriangular.  Therefore it is an isomorphism
of integral lattices, not merely a rational full-rank map.  Its top exterior
map is

```text
Lambda^n T_p(e_0 wedge ... wedge e_(n-1))
 =p_(.*,0) wedge ... wedge p_(.*,n-1).              (1.3)
```

The bottom return gives

```text
Lambda^n(B_*T_p)=delta_*^n.                         (1.4)
```

Equations (1.3)--(1.4) are precisely the full-rank determinant consumer that
was absent from the older single-copy inventory.  Repetition has changed the
endpoint: it supplies `n` independent target lines and retains them until
top exteriorization.

## 2. All-place determinant ledger

Give `L_Z` and the returned `Z^n` their standard finite integral norms.  Give
`P_Z` the direct-sum integral lattice at finite places.  Since `U_p` lies in
`GL_n(Z)`, for every rational prime `ell`,

```text
||Lambda^n T_p||_ell=1.                             (2.1)
```

The bottom determinant is the rational scalar `delta_*^n`, hence

```text
||Lambda^n B_*||_ell=|delta_*|_ell^n.               (2.2)
```

At infinity, (1.1) gives

```text
det(T_p^t(q_* I)T_p)=q_*^n,
||Lambda^n T_p||_infinity=q_*^(n/2),                (2.3)

||Lambda^n B_*||_infinity=|delta_*|^n/q_*^(n/2).
                                                               (2.4)
```

Multiplying (2.3) and (2.4) cancels the intermediate metric exactly.  Then

```text
|delta_*|_infinity^n
 product_ell |delta_*|_ell^n=1.                     (2.5)
```

This is a valid product formula on one rational determinant section.  No
finite norm is borrowed from a different minor, and no Archimedean norm is
measured on a different plane.

The old/halo Schur split is compatible with this consumer.  The old and
projected-halo determinant norms are respectively `q_*^(r/2)` and
`q_*^(r/2)`, because both diagonal Hasse blocks have determinant one.  Their
product is the full norm `q_*^r` in (2.3).  Schur complementation therefore
does not discard any determinant coordinate.

## 3. Why this product formula carries no growing gain

The active selected prime is large and can be chosen away from the fixed
support

```text
delta_*=2^5 3^2 7601170349
          *42423449770825149612131734338263419.      (3.1)
```

For such `p`, (0.3) follows immediately.  Although entries of `U_p` contain
large powers of `p`, top exteriorization sees their alternating determinant,
which is one.  Entry size is an Archimedean conditioning issue; it is not a
finite determinantal divisor.

By contrast, the derivative-conormal finite theorem seeks rows with

```text
p^(T-h_j) | I_j,
v_p(det I)>=sum_j(T-h_j).                           (3.2)
```

To put (3.2) into the present determinant line one needs a based matrix

```text
C_(N,p): U_Roy,Z -> L_Z                              (3.3)
```

whose same rows have both properties:

1. their integral exterior determinant has the valuations in (3.2);
2. their complex realization is controlled by the Roy-small analytic
   functionals.

Neither `U_p` nor `delta_* I_n` is (3.3).  Appending a formal diagonal
`diag(p^(T-h_j))` would manufacture the finite valuation, but without the
same-object analytic identity it merely restates the missing theorem.

## 4. The scalar-fold obstruction

Let `lambda:L_Z -> Z` be any scalar evaluation.  For `n>1`,

```text
rank(lambda T_p)<=1,
Lambda^n(lambda T_p)=0.                              (4.1)
```

This applies to the declared coefficient evaluation at `u=3` and to a
single Roy-small scalar.  Repeating its numerical value in `n` output slots
does not repair (4.1): the resulting rows are proportional unless one first
constructs `n` independently owned Roy-small sections.  The artificial
direct sum of T2 lines does not manufacture those sections.

Thus there are exactly two honest consumers:

* keep all `n` repeated bottom coordinates, obtaining the nonzero but fixed
  determinant `delta_*^n`;
* apply the existing scalar evaluation, obtaining Roy analytic smallness but
  zero top exterior determinant.

No emitted map currently has both properties.

## 5. Minimal global completion interface

The endpoint-local consumer becomes a Roy product-formula consumer after the
following record is supplied on one object key:

```text
SelectedPrimeAnalyticExteriorAttachment(N,p,r):
  roy_lattice       primitive rank-2r lattice of independently Roy-small
                    sections in the actual coefficient/Roy metric;
  grade_map C       based full-rank map to the Hasse grade lattice L_Z;
  label_match       its rows are the selected (p,h) derivative-conormal rows;
  finite_owner      v_p(det C)=sum_j(T-h_j), with every clearing and
                    saturation index charged exactly once;
  analytic_owner    the same matrix C has a nonzero top exterior value and
                    a determinant/Hadamard upper bound from Roy smallness;
  t4_intertwiner    C commutes with the literal relation/conormal/four-face
                    maps before exteriorization;
  metric_pullback   the coefficient/Roy determinant metric is compared with
                    q_* U_p^t U_p at subcritical total cost;
  bottom_consumer   composition with B_*T_p is retained as rank 2r until
                    Lambda^(2r), never passed through a scalar fold;
  net_inequality    selected-prime valuation exceeds clearing, metric,
                    return and coefficient-height costs.
```

The two-channel high-precision orbit now supplies the finite part of
`grade_map C`: multiplication by `X^T` and `X^(T-r)` on its two Hasse
channels gives an integral full-rank map with exact depth `2rT-r^2`, and
that map attaches to these same repeated lines.  The first absent arrow is
therefore `analytic_owner` for that very matrix, together with its literal
T4 chain intertwiner.  Equations (0.1)--(2.5) show that the repeated T2
endpoint itself does not lose the determinant.  Until the analytic owner
exists, the product formula for `delta_*^n` is exact but asymptotically
tautological.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_full2r_repeated_line_product_formula_consumer.py
```

The checker verifies the Hasse determinant and inverse, old/halo Schur
determinants, finite and infinite determinant ledgers, exact factorization
and product formula for `delta_*^n`, vanishing selected-prime depth, rank-one
exterior collapse, and the valuation supplied only by a hypothetical
high-precision diagonal attachment.
