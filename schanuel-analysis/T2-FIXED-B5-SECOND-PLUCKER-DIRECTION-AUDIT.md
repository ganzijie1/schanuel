# T2 fixed-B=5 second Pluecker direction audit

Date: 2026-11-27

## 1. Verdict

The existing post-frame packet at one fixed parameter `B` is strictly rank
one.  For every frame change `C in Mat_2`, its divided-square map is

```text
L_B=[0,0,0,0,0,0,p_B,-p_B,0,0],                     (1.1)
```

so all nearby `Gamma^2(Mat_2)` roles land in the same Pluecker line or in
the kernel.  The rank-nine transverse Gram previously added on the source
does not create a second T2 output direction.

At the single fixed packet `B_*=5`, the complete actual central defect does
contain a minimal second direction.  Let

```text
K_5:Q^10->Q^2,       T_5:Q^10->Q^10,
W_5=T_5(ker K_5),    dim W_5=8.                       (1.2)
```

For the canonical rational nullspace basis `u_0,...,u_7` of `K_5`, define

```text
q_raw=(T_5u_0) wedge (T_5u_1),
q_*=11439000 q_raw in Lambda^2 Z^10.                 (1.3)
```

The vector `q_*` is primitive.  Together with the saturated actual orbit
line `p_5^prim`, it gives

```text
P_*=[p_5^prim,q_*],       rank P_*=2,
SNF(P_*)=(1,1).                                           (1.4)
```

The standard Gram and the actual fixed-`B=5` transported local weighted
Gram are both positive definite on this same rank-two lattice.  Thus a
same-parameter primitive rank-two **local defect image** exists.

It is not yet a rank-two actual consumer.  The top cap supplies only one
determinant line `Q tau_5`; its image is `Q p_5`.  The new `q_*` has a
rational preimage under the full defect operator but no source line in the
current top determinant-line chain.  At the other end, the actual bottom
map is the single exterior covector `beta_5:Lambda^2 Q^10->Q`, whose
restriction to any two-plane has rank at most one.  The minimal chain
extension therefore requires one new top exterior source line and one new
independent bottom alternating row, propagated through the existing
changing-mode maps.

```text
FIXED_B_EXISTING_GAMMA2_IMAGE_RANK: ONE
FIXED_B_EXISTING_NEARBY_ROLES_SECOND_DIRECTION: NONE
B5_FULL_DEFECT_IMAGE_RANK: 28
B5_SECOND_DIRECTION_SOURCE_PAIR: (u_0,u_1)
B5_SECOND_DIRECTION_CLEARING: 11439000
B5_RANK2_IMAGE_SMITH: (1,1)
B5_STANDARD_RANK2_GRAM: POSITIVE_DEFINITE
B5_LOCAL_WEIGHTED_RANK2_GRAM: POSITIVE_DEFINITE
B5_SECOND_DIRECTION_FULL_DEFECT_OWNERSHIP: PROVED
B5_SECOND_DIRECTION_TOP_ORBIT_OWNERSHIP: FALSE
B5_EXISTING_BOTTOM_RANK2_RETURN: IMPOSSIBLE
MINIMAL_EXTENSION: ONE_TOP_EXTERIOR_LINE_PLUS_ONE_BOTTOM_ALTERNATING_ROW
GLOBAL_ACTUAL_WEIGHTED_CONSUMER: NOT_CONSTRUCTED
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

## 2. Why the current packet is exactly rank one

Let the actual post-defect two-plane have an integral frame

```text
N_5=[n_0,n_1].                                         (2.1)
```

For a frame change `C=[[a,b],[c,d]]`, the two vector-state generators are

```text
A(C)=a n_0+c n_1,
B(C)=b n_0+d n_1.                                     (2.2)
```

Their wedge is

```text
A(C) wedge B(C)=(ad-bc)(n_0 wedge n_1).               (2.3)
```

Equation (2.3) proves (1.1) for every `C`, not only for sampled roles.  In
the standard divided-square basis, eight generators map to zero, `ad` maps
to `p_5`, and `bc` maps to `-p_5`.  Hence

```text
rank L_5=1,       rank ker L_5=9.                     (2.4)
```

Any extension confined to frame changes of the same two-plane remains on
the same projective Pluecker point.  A second direction must change the
two-plane itself, so it must enter through the complete central defect image
or through genuinely new cells.

## 3. The fixed-B full defect supplies a second local direction

For odd `B=5`, the actual completed central maps satisfy

```text
rank K_5=2,       rank T_5=10,
W_5=T_5(ker K_5),       dim W_5=8.                    (3.1)
```

Therefore the complete image on exterior degree two is

```text
Lambda^2 W_5,       rank 28.                          (3.2)
```

Use the canonical nullspace basis emitted by the exact rational matrix
calculation.  The first pair is already transverse to the actual orbit
line.  Clearing its wedge gives (1.3), with

```text
content(q_*)=1,
max_i |(q_*)_i|=296596566000.                         (3.3)
```

The exact determinantal divisors of (1.4) are

```text
gcd(all entries of P_*)=1,
gcd(all 2x2 minors of P_*)=1.                         (3.4)
```

Thus (1.4) is a primitive rank-two embedding.  No saturation factor is
hidden in the new target pair.

This choice is minimal in rank: one new line is necessary because the old
image has rank one, and one new line is sufficient by (1.4).  It is not
claimed canonical under a different choice of nullspace basis.  The
underlying rank-two saturated lattice is the certified object.

## 4. Exact Grams on the same B=5 object

### 4.1 Standard post-frame Gram

The standard pullback is

```text
G_std=P_*^T P_*
 =[1970637420437202136216734377454772117045692705263878056519470987293350288801449836940935080622,
   18807117340757521751898119565511500183474251352773577019993;
   18807117340757521751898119565511500183474251352773577019993,
   201502366136491460821513].                         (4.1)
```

Its determinant is

```text
43380440346185888581263638921193831362729620534739939868303348020036941983511947089886639045457330499239638685301037,
```

which is positive.  Equivalently it is the sum of the squares of all
`2x2` minors of `P_*`.

### 4.2 Transported local weighted Gram

Use the actual `B=5` odd target chart from the seven-layer lattice bundle.
Let

```text
A_5=F_(3,4)^(-1) D_3                               (4.2)
```

be the exact target-frame/gauge coordinate map used by the local defect
checker, and put `C_5=Lambda^2 A_5`.  Declaring the transported coordinates
orthonormal gives the actual local exterior Gram.  Its restriction is

```text
G_wt=(C_5P_*)^T(C_5P_*)
 =[657131550828581254601522426491099210131985203998844109018961360979807130362556946019604322589495711/40328,
   -55953434887947252584821902852544782311962676487801746872499322/5041;
   -55953434887947252584821902852544782311962676487801746872499322/5041,
   420312732099002651167730748/5041].                 (4.3)
```

The first principal minor is positive and

```text
det G_wt
=884346698842033782775226214420356430724326825444563530717629690685531691269261014198230362132143111425315490342955445158959/715822
>0.                                                       (4.4)
```

Thus the second direction and the positive weighted restriction live at the
same fixed `B=5`, unlike the earlier cross-`B` construction.

This is the actual **local transported** weighted Gram.  It is not the still
missing stabilized cap-to-bottom `G_T2,N`: changing-mode energy and endpoint
comparison remain open.

## 5. Chain ownership and integral cost

Choose a right inverse `R_5:Q^2->Q^10` with `K_5R_5=I_2` and put

```text
sigma_*=R_5e_0 wedge R_5e_1 wedge u_0 wedge u_1.     (5.1)
```

The literal contraction formula gives

```text
D_5 sigma_*=q_raw.                                    (5.2)
```

This proves that the new direction is owned by the existing full defect
operator, rather than merely lying in the ambient 45-space.

It does not make it part of the current actual orbit.  The top cap chooses
one four-plane and hence one determinant generator `tau_5`; its image is
`p_5`.  The independent `sigma_*` is not a multiple of `tau_5`.  Adding it
requires one new top exterior source line.

The explicit lift also gives a controlled integral ledger.  The primitive
target normalization is `q_*=11439000 q_raw`.  The normalized preimage
`11439000 sigma_*` has denominator

```text
d_src=49298=2*157^2.                                  (5.3)
```

Consequently the present explicit standard-lattice lift gives

```text
D_5(d_src*11439000 sigma_*)=49298 q_*.                (5.4)
```

This is an explicit upper bound for a controlled-isogeny realization, not a
claim that `49298` is the minimum over all possible integral preimages.  If
the new source line is defined as the saturated rational line generated by
`11439000 sigma_*`, then (5.2) has unit Smith data; its comparison with the
standard exterior lattice carries the once-paid denominator (5.3).

All numbers in Sections 3--5 are fixed at `B=5`, so their logarithmic height
is `O(1)` in the Roy cutoff.  The all-`B` defect theorem separately gives
`O(log(B+1))` local primitive-lattice height, but this report makes no
all-`B` extrapolation of the selected pair `(u_0,u_1)`.

## 6. Why this still is not a rank-two consumer

The actual exterior chain begins with one line and ends with one scalar:

```text
Q tau_5 -> Q p_5 -> ... ->[beta_5] Q.                (6.1)
```

After adjoining `q_*`, the regular changing-mode compounds can propagate
the two-dimensional local span.  But the existing bottom map remains

```text
beta_5:Lambda^2 Q^10->Q.                              (6.2)
```

Its restriction to `span(p_5,q_*)` has rank at most one, and
`Lambda^2 beta_5=0`.  No source preprocessing or positive Gram can turn
(6.2) into a rank-two alternating return.

The minimal chain extension therefore has exactly two new rank-one pieces:

1. one top exterior source line generated by a saturated version of
   `sigma_*`;
2. one bottom alternating row independent of `beta_5` on the transported
   two-plane.

It must also prove that both propagated directions survive to the bottom,
return to the same T4/two-node endpoint, and charge (5.3), the weighted Gram
height, and any bottom clearing once.  None of these global return fields is
currently emitted.

## 7. Reproduction

Run:

```powershell
python computations/check_t2_fixed_b5_second_plucker_direction.py
```

The checker uses only `10x8`, `45x2`, `2x2`, and one local contraction
calculation.  It verifies strict rank one of the old packet, the full-defect
source ownership, primitive Smith data, both positive Grams, height and the
explicit source denominator.

The excluded Masullo manuscript is not used, cited, or mined.
