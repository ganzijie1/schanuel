# Literal T4 same-object Arakelov saturation and actual metric bridge audit

Date: 2026-11-28

## 0. Verdict

The fixed conormal scalar in the literal T4 endpoint is now completely
typed.  For a fixed auxiliary packet `X`, the actual four-face totalization
and a primitive Bezout change give

```text
D_T4,X  ~_Z  I_(8m) direct_sum [g_x P | 0],
P=Phi_q X.                                             (0.1)
```

After deleting the zero source, `g_x P` and `P` have the same rational image
inside the same literal production target.  Their saturation is therefore
the same lattice.  On any one predeclared metric on its determinant line,
`SameObjectArakelovSaturationIdentity` applies exactly: the finite length
shift `r v_p(g_x)` and the Archimedean factor `|g_x|^r` are the two local
coordinates of the same rational scalar.

This does **not** identify the Roy metric with the weighted T2 metric.  The
literal reduction emits neither the global weighted T2 Gram nor the based
map pulling it back to the Roy source.  Smith data and common saturation do
not determine a metric.  The missing bridge is the explicit matrix identity

```text
T P = D_T2 S,
G_Roy,I = S_I^T G_T2 S_I                             (0.2)
```

on the same fixed selected packet `I` (together with the target, filtration,
evaluation, and owner compatibilities recorded below).  A rank-one example
with all algebraic data fixed and Grams `1` and `4` proves that the second
identity is independent of the first.

```text
LITERAL_T4_SCALAR_SATURATION_IDENTITY:              PROVED
SAME_ROW_LABELS_BEFORE_AND_AFTER_DIVISION:           PROVED FOR FIXED X
SAME_LITERAL_RATIONAL_IMAGE_AND_SATURATION:          PROVED
FIXED_METRIC_ADELIC_CANCELLATION_OF_G_X_POWER_R:     PROVED
ROY_TO_ACTUAL_WEIGHTED_T2_BASED_MAP:                 NOT CONSTRUCTED
ACTUAL_GLOBAL_WEIGHTED_T2_GRAM:                      NOT CONSTRUCTED
ROY_T2_EXACT_METRIC_COMPARISON:                      OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. The literal objects and the two integral reductions

Let

```text
K_1=Z^12 --d_K--> K_0=Z^9
```

be the signed four-face complex in degree one.  Its Smith form is
`diag(I_8,0)`.  Let `A_0=Z^m` be the global labelled production target and
fix, before any local or metric operation, a based auxiliary packet

```text
X:Z^r -> Z^(6(q+1)),
P=Phi_q X:Z^r -> A_0,       rank_Q(P)=r.              (1.1)
```

At `(U,V,W)=(x,x^2,x^3)`, the six conormal coefficients form the row

```text
c_x=(x^2-2x,-x^2,0,0,-(x^2-2x),x^2),
g_x=content(c_x)=|x| gcd(|x|,2).                      (1.2)
```

The conormal-production source and map are

```text
A_1=Z^r tensor Z^6,
d_A=P (I_r tensor c_x):A_1 -> A_0.                   (1.3)
```

Choose one Bezout completion `B_x in GL_6(Z)` of the primitive row
`c_x/g_x`, once and for all.  With `B_X=I_r tensor B_x`,

```text
d_A B_X=[g_x P | 0_(m by 5r)].                       (1.4)
```

The degree-one differential of the literal total complex is

```text
(K_1 tensor A_0) direct_sum (K_0 tensor A_1)
  --D_T4,X--> K_0 tensor A_0,
D_T4,X=[d_K tensor I_(A_0) | I_(K_0) tensor d_A].    (1.5)
```

Unimodularly split the eight unit pairs of `d_K`.  They eliminate eight
copies of `A_0`, leaving the primitive constant quotient of `K_0`.  Equations
(1.4)--(1.5) then give the based integral equivalence (0.1).  The zero
columns are homologically inert for the image determinant but must not be
mistaken for positive metric directions.

This is the complete typed source of the formula used in the frontier
ledger; no abstract lci replacement is needed for the scalar reduction.

There is one metric qualification.  If the literal source initially has
Gram `G` and the integral splitting uses a matrix `U`, the pulled-back Gram
is `U^T G U`.  After deleting a split unit direction its residual Gram is
the **Schur quotient**

```text
G_lit^res=G_rr-G_r0 G_00^(-1) G_0r,                 (1.6)
```

not the visible lower-right block `G_rr` and not a newly declared identity
Gram.  Formula (0.1) is therefore an integral same-object statement and a
metrized statement only when (1.6), or the equivalent determinant-of-complex
metric, is transported with it.  This is exactly the convention already
proved for the literal reduced complex.

## 2. The actual same-object determinant diagram

Put `V=im(P_Q) subset A_0,Q` and

```text
Lambda=V intersect A_0.                              (2.1)
```

For every prime `p`, there is one commutative diagram in the one fixed
literal target:

```text
                 g_x P
Z_p^r  ---------------------------->  Lambda_p
 | id                                  | id
 |                                     |
Z_p^r  ---------------------------->  Lambda_p
                   P
```

The horizontal images need not be saturated, but their ambient saturation
is literally the same `Lambda_p`.  Thus

```text
length(Lambda_p/im(g_x P))
 =r v_p(g_x)+length(Lambda_p/im(P)).                 (2.2)
```

If `h_v` is any fixed norm on `det(V_v)` and `omega` is one fixed source
orientation, then

```text
||wedge^r(g_x P)(omega)||_(h_v)
 =|g_x|_v^r ||wedge^r P(omega)||_(h_v).              (2.3)
```

Summing `r log |g_x|_v` over all places gives zero.  Equations (2.2)--(2.3)
therefore remove the fixed conormal content exactly **within this one
metrized determinant line**.  The row labels, `X`, target, saturation, and
metric are not reselected after division.

When this line is obtained from the full literal Euclidean complex, its
metric is the one induced using (1.6).  Replacing that Schur metric after
the reduction would leave the same integral saturation but create an extra
Archimedean comparison determinant not cancelled by `g_x`.

This proves the application of `SameObjectArakelovSaturationIdentity` to
the actual scalar factor in (0.1).  It does not prove that a separately
defined analytic norm is `h_v`.

## 3. Where Roy and weighted T2 cease to be the same object

Let `E_R,I` be the fixed rank-`r` Roy packet source and let `P_I` denote
its literal production map.  A weighted T2 comparison requires a based
source `F_T2`, endpoint `D_T2`, and maps

```text
S_I:E_R,I -> F_T2,
T:A_0 -> R_T2,
J:Lambda -> Lambda_T2                              (3.1)
```

such that, on the same bases and labels,

```text
T P_I=D_T2 S_I,
J=P_I-image restriction of T,
rho_T2 T=J rho_T4,                                  (3.2)
```

and the evaluation-complex map is the already required nontrivial
`Cone(3)->Cone(1)` map rather than an identity chosen for convenience.

Suppose `G_Roy,I` is the Gram used for the Roy determinant, `G_lit,I^res` is
the Schur metric induced by the literal reduction, and `G_T2` is a positive
Gram on this actual `F_T2`.  First the Roy realization must identify
`G_Roy,I` with `G_lit,I^res` (or book their determinant ratio).  The external
T2 metric gate is then

```text
G_Roy,I=S_I^T G_T2 S_I.                              (3.3)
```

Equivalently, the induced metrics on the common image satisfy

```text
h_Roy(P_I u,P_I v)
 =h_T2(D_T2 S_I u,D_T2 S_I v).                      (3.4)
```

For a selected column matrix `Z` of full rank, the determinant correction
when (3.3) is not known is exactly

```text
delta_infty(Z)
 =1/2 log det(Z^T G_Roy,I Z)
  -1/2 log det((S_I Z)^T G_T2(S_I Z)).               (3.5)
```

The product formula cancels `r log |g_x|`; it does not cancel (3.5).
If only a rational comparison is available, every denominator and finite
index of `S_I,T,J` must be entered in the same adelic determinant record.

Current artifacts do not provide `F_T2,G_T2,S_I,T,J` as one global object.
They provide a local 45-dimensional Gram, an abstract window assembly, and
finite raw endpoint maps separately.  Therefore (3.3) is presently not an
unproved equality between two emitted matrices: its right-hand side is not
yet instantiated on the actual growing source.

## 4. Minimal metric non-identifiability counterexample

Take

```text
E=F=Z,       P=[1],       g=3,       Lambda=Z.        (4.1)
```

All algebraic fields are fixed:

```text
im(P_Q)=im((3P)_Q)=Q,
Sat(im P)=Sat(im 3P)=Z,
length_3(Z/3Z)=1,
same row label, same orientation, same endpoint map S=[1].
```

Give the Roy source Gram `[1]` and the putative weighted T2 source Gram
`[4]`.  Then the algebraic square `P=P S` commutes, but

```text
S^T [4] S=[4] != [1].                                (4.2)
```

The determinant correction is `delta_infty=-log 2`.  Replacing `[4]` by
`[a^2]` makes this correction `-log a` without changing any Smith factor,
saturation, row label, or conormal scalar.  Hence none of those algebraic
data can prove (3.3).

Choosing `S=[1/2]` would make this particular metric equation hold, but it
changes the based integral bridge and creates a denominator `2` at the
finite places.  That is precisely why the bridge maps and the metric must
be emitted together and charged once; an after-the-fact real isometry is
not a same-object comparison.

## 5. Exact remaining theorem

The scalar part of `PrimitiveSaturatedRoyContactComparison` can now be
replaced by the proved Section 2.  The remaining theorem is narrower:

```text
ActualRoyT2MetrizedSaturationBridge(N,p,I):
  emit the actual growing based objects E_R,I, A_0, F_T2, R_T2;
  emit P_I,D_T2 and fixed S_I,T,J satisfying (3.2);
  emit the actual positive global G_T2 and prove (3.3);
  preserve the seven-layer filtration, rank-28 defect, evaluation cone,
    selected row labels and primitive saturated determinant line;
  record every finite index and Archimedean determinant of S_I,T,J once;
  prove all residual comparison costs, excluding the already cancelled
    g_x^r, are subcritical in the Roy exponent ledger.
```

No appeal to Rees, `TSym`, a Hodge metric, or a local T2 fibre supplies this
record unless it constructs these arrows before exteriorization.  In
particular, the existing Roy/Rees-to-`TSym` audit shows that the
transcendental specialization and Tate twist do not currently provide such
a pre-exterior algebraic map.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_same_object_arak_saturation_actual_metric_bridge.py
```

The checker uses the actual production matrices for small literal windows,
verifies the common saturation and local scalar-length shift, checks the
rank-one metric counterexample, and validates the exact pullback correction
formula.  It does not construct the missing global T2 Gram.
