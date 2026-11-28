# Theta-small family slope audit for the relative orbit quotient

Date: 2026-11-28

## 0. Verdict

There is an exact finite-group replacement for the family mean-slope step
suggested by the Rubinstein RH draft.  It needs no trace formula.  Let

```text
Q_2 = Z/2 e_2 direct-sum Z/4 e_4,
e_2 = 9[Z],                  e_4 = [ZW].              (0.1)
```

For theta-small maps with images `H_w<=Q_2`, project to
`V=Q_2/2Q_2=F_2^2` and write `V_w` for the projected image.  Define the
second image-overlap moment

```text
O_2 = sum_(u,w) 1/|V_u+V_w|.                         (0.2)
```

Then

```text
O_2 < t^2/2  implies  sum_w H_w=Q_2.                 (0.3)
```

Consequently the same theta-small family hits both labelled directions and
every affine class in `Q_2`.  If the family is represented by `s` literal
small generators of common norm at most `B`, the required representative
has norm at most `2sB`; the exact additional logarithmic loss is at most
`log(2s)`.  No determinant or covolume is silently reused.

This closes the abstract finite `P_*` quotient criterion, but does not prove
that the actual theta/Roy family satisfies its hypothesis.  It also does not
lift by itself to the selected-`P_N` modulo-16 cylinder.  That lift requires
the same second-moment theorem on the actual filtered quotient, or a targeted
affine character theorem there.  The order-16 Hasse mark must remain on the
Hasse side of MOHP: the exponent-four quotient (0.1) cannot carry it.

```text
THETA_SMALL_FAMILY_SLOPE_FINITE_TOOL:                 CONSTRUCTED
Q2_SECOND_OVERLAP_SURJECTIVITY_THEOREM:               PROVED
Q2_MARK_DIRECTIONS_HIT:                               CONDITIONAL_ON_OVERLAP
Q2_AFFINE_SELECTION_LOG_LOSS:                         log(2s)
TOTAL_OR_AVERAGE_RANK_ALONE_SUFFICES:                 FALSE
TRACE_FORMULA_USED:                                   FALSE
SELECTED_PN_MOD16_LIFT_FROM_Q2_ALONE:                 FALSE
ORDER16_MARK_MOVED_TO_Q2:                             FALSE
ACTUAL_THETA_OVERLAP_INPUT:                           OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Same-object input

Let `Lambda` be one based integral lattice with one norm, and let

```text
theta_w : Gamma_w -> Lambda,
pi      : Lambda -> Q_2                              (1.1)
```

be literal integral maps.  All analytic estimates must apply to the same
vectors used in (1.1).  Put `H_w=pi(theta_w(Gamma_w))`.  This definition
does not infer residue information from real rank, covolume, or slope.

For every `w`, let `mu_w` be uniform probability measure on the subspace
`V_w=(H_w+2Q_2)/2Q_2` and put

```text
mu = (1/t) sum_w mu_w.                               (1.2)
```

The expression (0.2) is literally its collision moment:

```text
sum_(x in V) mu(x)^2 = O_2/t^2,                      (1.3)
```

because

```text
sum_x mu_u(x)mu_w(x)
 = |V_u intersect V_w|/(|V_u||V_w|)
 = 1/|V_u+V_w|.                                     (1.4)
```

Thus `O_2` measures concentration of actual image subspaces, not merely the
number or ranks of maps.

## 2. Fourier proof and the sharp integer obstruction

For `chi in V^*`, define

```text
c_chi = #{w : chi vanishes on V_w}.                  (2.1)
```

Finite Fourier inversion gives the exact identity

```text
O_2 = t^2/4 + (1/4) sum_(chi!=1) c_chi^2.            (2.2)
```

If `sum_w V_w` is proper, one nonzero character annihilates every `V_w`, so
its `c_chi` equals `t`.  Equations (2.2) then give `O_2>=t^2/2`.
The strict reverse inequality proves `sum_w V_w=V`.

Now put `H=sum_w H_w`.  Since `H+2Q_2=Q_2`, the quotient `Q_2/H` satisfies
`2(Q_2/H)=Q_2/H`.  A finite 2-group cannot equal twice itself unless it is
zero.  Hence `H=Q_2`, proving (0.3).  Equivalently, the family supplies one
class with odd `e_4` coordinate and an independent class modulo `2`; these
generate both `e_4=[ZW]` and `e_2=9[Z]`.

The numerical constant is an exact sufficient threshold for this moment.
Equality cannot be accepted: if every `V_w` is the same line, then
`O_2=t^2/2` and the generated image is proper.

There is also a necessary-and-sufficient character form, useful when the
moment threshold is too strong:

```text
sum_w H_w=Q_2
 iff c_chi<t for each of the three nonzero chi in V^*. (2.3)
```

Thus a trace formula is only one possible supplier of (2.2); it is not part
of the finite theorem.

## 3. Selection cost

Choose literal generators `x_1,...,x_s in Lambda` for the family images and
assume each has norm at most `B` and the corresponding analytic halo values
are at most `E`.  Surjectivity says that every `q in Q_2` can be written

```text
q = sum_i a_i pi(x_i),       a_i in {-2,-1,0,1}.     (3.1)
```

The coefficient set represents every residue modulo the exponent four.
Therefore

```text
||sum_i a_i x_i|| <= 2sB,
halo(sum_i a_i x_i) <= 2sE.                          (3.2)
```

The additional logarithmic height and smallness loss is at most `log(2s)`.
For `s=N^(O(1))` this is `O(log N)`.  This is a scalar selection cost, not a
claim that the exterior determinant is unchanged.  The common lattice,
metric, halo owner, and quotient map in (1.1) are indispensable.

## 4. Why rank averages do not suffice

Take every image to be

```text
H_w=<e_2,2e_4> isomorphic to (Z/2)^2.                (4.1)
```

Each image needs two generators, the same number as `Q_2`, and the sum of
the displayed generator ranks grows linearly with the family size.  Yet all
images miss every class with odd `e_4` coordinate.  Their reductions are one
fixed line, so `O_2=t^2/2` and the overlap test correctly rejects them.

A second counterexample shows why summing individual ranks is misleading:
take `H_w=<e_4>` for every `w`.  Each map carries a maximal order-four
element and arbitrarily many copies give arbitrarily large total rank count,
but no copy hits `e_2`.  The missing datum is transverse image position.

Even two different full-size proper subgroups need not be certified from
their sizes alone.  The character condition (2.3), or the stronger moment
bound (0.3), is the required positional input.

```text
SAME_IMAGE_HIGH_RANK_COUNTEREXAMPLE:                  EXPLICIT
ORDER4_ONLY_COUNTEREXAMPLE:                           EXPLICIT
SECOND_MOMENT_POSITION_DATA_NEEDED:                   TRUE
```

## 5. Affine quotient version

The same argument works without assuming the target is `Q_2`.  Let `A` be a
finite abelian group, `K<=A`, `G=A/K`, and let `H` be generated by the
literal small outputs.  A prescribed affine class `g+K` is hit exactly when

```text
chi(g)=1 for every chi in G^* trivial on image(H).    (5.1)
```

This is the exact targeted character criterion.  Full surjectivity follows
from the unrestricted overlap moment

```text
O_G=sum_(u,w) 1/|I_u+I_w| < 2t^2/|G|,               (5.2)
```

where `I_w` are the images in `G`.  Indeed Fourier inversion gives

```text
O_G=t^2/|G|+(1/|G|)sum_(chi!=1)c_chi^2,              (5.3)
```

and a proper generated subgroup contributes one term `c_chi^2=t^2`.
The threshold is sufficient, not necessary; (5.1) is exact for one target.

If `G` has exponent `e`, affine selection from `s` generators costs at most
`log((e/2)s)` using balanced residues.  For the modulo-16 cylinder this is
the previously observed `log(8s)` cost.

## 6. Lift to selected `P_N` and MOHP

Let the actual selected-polynomial problem have

```text
A_N = Lambda_N/16Lambda_N,
F_N = ker(J_T mod 16),
C_N = G_16 intersect F_N,                            (6.1)
```

where `G_16` is the good Smith/mark set.  The fixed `P_*` class is not in
`F_N`, so surjectivity onto the toy quotient does not solve this incidence
problem.  A valid lift needs one of the following same-object inputs.

1. A family moment theorem on a quotient `A_N/K_N` whose chosen affine
   fibre lies inside `C_N`, followed by (5.2).
2. The weaker targeted theorem (5.1) for one explicitly constructed
   `g_N in C_N`.
3. Direct modulo-16 surjectivity of the theta-small packet in `F_N`.

In every case the maps must be reductions of the actual Roy-small vectors,
not abstract maps having equal ranks.  A Rubinstein-style trace estimate
could supply (5.2), but the required covariance and trace identity have not
been proved for this orbit family.  They are explicit external inputs:

```text
(i)   literal same-owner theta maps into A_N;
(ii)  a common norm and halo estimate for all selected generators;
(iii) an exact or upper-bounded overlap moment for their finite images;
(iv)  an affine fibre contained in the filtered good Smith set C_N;
(v)   polynomial family size, so log(8s)=O(log N).    (6.2)
```

The toy quotient has exponent four.  Hence it cannot receive an order-16
element injectively or preserve its order.  In the final MOHP, the natural
`Z/16` derivative mark remains in the Hasse complex; the family theorem only
supplies the common orbit image and the compatible affine lift.

```text
Q2_FINITE_SURJECTIVITY_GATE:                          EXACTLY_FORMULATED
FILTERED_MOD16_AFFINE_GATE:                           EXACTLY_FORMULATED
RUBINSTEIN_TRACE_INPUT_FOR_ACTUAL_FAMILY:             NOT_PROVED
HASSE_Z16_OWNER_REMAINS_HASSE_SIDE:                   REQUIRED
ADMISSIBLE_ANALYTIC_MOHP:                             OPEN
```

## 7. Reproduction

Run

```powershell
python computations/check_rembt_theta_small_family_slope.py
```

The checker enumerates `Q_2`, verifies the collision/Fourier identity for
all families of its subgroups of length at most four, verifies the strict
overlap implication, and checks both positive and negative examples.

