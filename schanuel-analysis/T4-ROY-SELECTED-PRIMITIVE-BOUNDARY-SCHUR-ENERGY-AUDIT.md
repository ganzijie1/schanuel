# T4 Roy-selected primitive-boundary / Schur-energy audit

Date: 2026-11-28

## 0. Verdict

For the actual selected-plane variables

```text
X: Z^(2r) -> S_short,Z,
A=R_I X,                 B=L_I X,
rank A=r,                det [A;B] !=0,               (0.1)
```

the primitive boundary Pluecker norm and the conditional clean Schur
factor are not two independent costs.  With the pulled-back Roy Gram
`H=X^t G_Roy X`, put

```text
C_H=B H^(-1)B^t
    -B H^(-1)A^t(A H^(-1)A^t)^(-1)A H^(-1)B^t.       (0.2)
```

Then the exact normalized mixed-determinant identity is

```text
|det [A;B]|/Delta_r(A)
 = P_H(A) sqrt(det C_H),                              (0.3)

P_H(A)=sqrt(det H det(A H^(-1)A^t))/Delta_r(A).       (0.4)
```

Here `P_H(A)` is exactly the `H`-covolume of `ker_Z A`, equivalently the
norm of the primitive exterior contraction used in the selected-plane
bypass.  Thus the shortest analytic target is the left side of (0.3), or
the *combined* logarithm

```text
log P_H(A)+(1/2)log det C_H.                          (0.5)
```

Bounding `P_H(A)` and `C_H` separately is stronger than necessary and can
lose an arbitrarily large exact cancellation.

The currently recorded Roy information does not bound (0.5)
subcritically.  A sharp family has the same short frame, the same `A`, the
same separate row Grams of `A` and `B`, the same determinantal contents,
and paired full rank, while its normalized determinant is either `1` or
`H_0^r`.  The missing datum is precisely the cross angle `A H^(-1)B^t`, or
equivalently the conditional Schur determinant.  Cauchy--Binet, Hadamard,
successive minima, and generic Bost slope inequalities do not reconstruct
that datum from the presently proved marginal height bounds.

For the active CommonRoy tuple

```text
(t0,t1,s0,s1,u)=(6/5,3/5,32/25,33/50,27/20),
r=N^(3/5+o(1)),                                      (0.6)
```

the currently allowed entry-height envelope permits the bad model with
`log H_0=N^(32/25+o(1))`, and hence

```text
log(|det[A;B]|/Delta_r(A))
 =N^(47/25+o(1)) >> N^(27/20).                       (0.7)
```

This is an information-theoretic countermodel to closure from the existing
bounds, not a claim that the literal Roy operator realizes this adversarial
family.  A literal same-object angle theorem can still exclude it.

```text
NORMALIZED_MIXED_DETERMINANT_SCHUR_IDENTITY:         PROVED
PRIMITIVE_BOUNDARY_NORM_IS_KERNEL_COVOLUME:          PROVED
AMBIENT_CONTENT_DIVISION_PRESERVES_EXACT_PRODUCT:    PROVED
CAUCHY_BINET_HADAMARD_SUBCRITICAL_FROM_CURRENT_DATA: FALSE
SUCCESSIVE_MINIMA_CONTROL_CONDITIONAL_CLEAN_ANGLE:   FALSE
AVERAGE_BOST_SLOPE_CONTROLS_PROJECTED_SLOPE:         FALSE
CURRENT_MARGINAL_DATA_FORCE_SUBCRITICAL_BOUND:       FALSE
SAME_OBJECT_CONDITIONAL_SCHUR_BOUND:                 OPEN
ACTUAL_PAIRED_ROY_FRAME:                             OPEN
ROY_T4_T2_METRIC_IDENTIFICATION:                     OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Exact identity on the selected Roy plane

Let `M=[A;B]`.  Block determinant and Schur complement give

```text
det(M H^(-1)M^t)
 =det(A H^(-1)A^t) det C_H.                         (1.1)
```

Since `M` is square,

```text
det(M H^(-1)M^t)=det(M)^2/det H.                    (1.2)
```

Multiplying (1.1) by `det H`, taking positive square roots, and dividing
by `Delta_r(A)` proves (0.3).

The standard covolume formula with source Gram `H` is

```text
covol_H(ker_Z A)
 =sqrt(det H det(A H^(-1)A^t))/Delta_r(A).           (1.3)
```

It follows either from Smith normal form followed by a real change of
metric, or from the determinant exact sequence.  Therefore (0.4) is not an
auxiliary upper bound: it is the exact primitive boundary norm.

If `K` is any integral basis matrix of `ker_Z A`, then

```text
|det(BK)|=|det M|/Delta_r(A),                        (1.4)
det(BK)^2/det(K^t H K)=det C_H.                      (1.5)
```

Equations (1.3)--(1.5) are the basis version of (0.3).  They show that the
clean factor is the determinant Jacobian on the constrained plane, not the
unconditional row Gram of `B`.

## 2. Coordinate Cauchy--Binet is a one-sided relaxation

For `H=I`, Cauchy--Binet gives

```text
P_I(A)^2
 =det(AA^t)/Delta_r(A)^2
 =sum_(|J|=r) (det A_J/Delta_r(A))^2.                (2.1)
```

The Laplace pairing yields

```text
|det[A;B]|/Delta_r(A)
 <=P_I(A) sqrt(det(BB^t)).                           (2.2)
```

The exact identity is sharper because

```text
0<C_I<=BB^t                                          (2.3)
```

in Loewner order.  The gap between (2.2) and (0.3) is the angle of the
clean rows after projection to `ker A`.  Separate Hadamard estimates erase
this angle and therefore cannot exploit the cancellation.

For the active packet, an entrywise height estimate for `A` followed by an
`r`-fold Hadamard determinant pays approximately `r` times the maximum
logarithmic row height.  With (0.6), this admits power `3/5+32/25=47/25`,
which is supercritical against `u=27/20`.  The entropy factors
`O(r log r)` are harmless; the repeated row-height cost is not.

The synchronized alternative tuple

```text
(6/5,2/3,41/30,41/60,11/8),  r=N^(2/3+o(1)),        (2.4)
```

has the same obstruction: `2/3+41/30=61/30>11/8`.
Changing the parameter tuple does not manufacture the missing angle bound.

## 3. Sharp same-marginals countermodel

Let `H_0>=2`, use the Euclidean source metric and set

```text
A       =[I_r  H_0 I_r],
B_cancel=[0    I_r],
B_large =[I_r  0].                                   (3.1)
```

Both pairs satisfy

```text
Delta_r(A)=Delta_r(B_*)=1,
AA^t=(1+H_0^2)I_r,
B_* B_*^t=I_r,
rank A=r,              rank[A;B_*]=2r.               (3.2)
```

Take `X=I_(2r)`.  Its columns are unit vectors, its span is primitive, and
the ambient content of the contracted determinant section is one.  Thus
all separately visible short-frame, row-Gram, content and rank data agree.
Nevertheless,

```text
|det[A;B_cancel]|=1,
|det[A;B_large ]|=H_0^r.                             (3.3)
```

The conditional matrices expose the entire difference:

```text
C_cancel=(1+H_0^2)^(-1) I_r,
C_large =H_0^2(1+H_0^2)^(-1) I_r,                   (3.4)
P_I(A)=(1+H_0^2)^(r/2).                              (3.5)
```

Therefore (0.3) reads respectively

```text
(1+H_0^2)^(r/2)(1+H_0^2)^(-r/2)=1,
(1+H_0^2)^(r/2)(H_0^2/(1+H_0^2))^(r/2)=H_0^r.       (3.6)
```

This family is sharp in three senses.

1. A large primitive boundary norm can cancel completely, so bounding it
   alone is not necessary.
2. Unit clean row norms and primitive contents do not prevent a determinant
   `H_0^r`, so bounding the clean marginal alone is not sufficient.
3. The two cases differ only through the cross Gram `AB^t`; hence any
   theorem distinguishing them must use same-object conditional geometry,
   signed structure, or an equivalent projected-slope invariant.

The family embeds block-diagonally in a larger `S_short`; consequently the
large proved dimension and small exceptional codimension do not remove the
obstruction without a theorem tying the literal `R_I,L_I` to that short
space.  In the active tuple,

```text
dim S_short>=N^(9/5+o(1))-O(N^(17/10+o(1))),
2r=N^(3/5+o(1)),                                     (3.7)
```

so this embedding is dimensionally compatible with every currently proved
short-space statement.

## 4. Ambient content is neutral, not a rebate

Let `sigma_X` be the coordinate-primitive contracted section in the ambient
Roy lattice and let its ambient content be `c_X`.  Passing to
`sigma_X^prim=sigma_X/c_X` changes both sides of (0.3):

```text
clean scalar       =|det[A;B]|/(Delta_r(A)c_X),
boundary norm      =P_H(A)/c_X,
conditional factor =sqrt(det C_H).                  (4.1)
```

Thus the exact product remains true.  At a selected prime, this division
also subtracts `v_p(c_X)` from the finite valuation of the retained section.
Ambient saturation cannot be counted as an Archimedean saving unless the
same local content is deducted from the prime gain.

This `c_X` must not be confused with the top determinantal divisor of the
stacked square matrix.  For `M=[A;B]` of size `2r`,

```text
Delta_(2r)(M)=|det M|.                               (4.2)
```

Requiring that divisor to be fixed already fixes the numerator in (0.3),
so it cannot serve as independent input for proving a bound on that same
numerator.  The countermodel keeps the genuine ambient section content
`c_X=1`; it intentionally varies the still-uncontrolled relative Smith
index `Delta_(2r)(M)/Delta_r(A)`.

## 5. What the standard tool families do and do not supply

### Cauchy--Binet and Hadamard

They prove (2.1)--(2.2), but replace the conditional `C_H` by an
unconditional exterior norm.  Under the actual height envelopes this is
supercritical.  They become useful only after a structural minor theorem
or a lower-dimensional chart proves the missing cross-angle control.

### Successive minima and Bombieri--Vaaler

Minkowski's second theorem and Bombieri--Vaaler control a product of minima
through `P_H(A)`.  They do not control the determinant of `B` on those
directions.  In (3.1) the kernel lattice and every one of its successive
minima are identical in the two cases, while the clean determinant changes
by `H_0^r`.

### Bost slopes

Taking logarithms of (0.3) decomposes the determinant degree into the
primitive-kernel degree plus the sum of conditional clean singular-value
logs.  A slope theorem can compile this identity, but an average slope of
the ambient source or separate slope bounds for `A` and `B` do not bound
the selected projected slope.  The needed input is a maximum projected
slope, an explicit adjacent extension-class estimate, or semistability of
the literal selected quotient.  None is currently proved for
`(S_short,R_I,L_I,G_Roy)`.

### Signed structure

The countermodel does not rule out a literal confluent-total-positivity,
Toeplitz, or filtered-triangular theorem for `R_I,L_I`.  Such a theorem may
bound the left side of (0.3) directly without separately controlling either
factor.  It must be proved after restriction to the same actual Roy-short
frame; an ambient ordinary-jet identity is insufficient.

## 6. Minimal next theorem

The strongest economical target is:

```text
RoySelectedConditionalDeterminantBound(N):
  emit one actual based lattice S_short,Z and one simultaneous Roy-small
    primitive 2r-frame X;
  emit one same-label set I with rank(R_I X)=r and
    det([R_I X;L_I X])!=0;
  retain the pulled-back literal Roy Gram H=X^t G_Roy X;
  prove directly
    log(|det([R_I X;L_I X])|/Delta_r(R_I X))
      +H_bridge+H_clear+H_chart
      < sum_((p,h) in I)(T-h)log p;
  or equivalently use (0.3) with the same conditional Schur matrix;
  if dividing by ambient content, deduct exactly the corresponding local
    valuations from the credited prime gain;
  identify this H-Schur determinant line with the literal T4/T2 consumer.
```

No abstract rank, marginal Gram, or average-slope hypothesis should be
substituted for the displayed same-object inequality.

## 7. Reproduction

Run:

```powershell
python computations/check_t4_roy_selected_primitive_boundary_schur_energy.py
```

The checker verifies the exact generalized-Gram identity, coordinate
Cauchy--Binet, the two sharp countermodel branches, content/rank data, and
the active exponent comparisons.
