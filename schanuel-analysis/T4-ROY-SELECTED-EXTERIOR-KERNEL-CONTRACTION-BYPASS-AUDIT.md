# T4 Roy-selected exterior kernel-contraction bypass

Date: 2026-11-28

## 0. Verdict

The actual selected-plane route does **not** need a short integral basis of
the clean-kernel plane, provided every subsequent consumer is linear on the
determinant line.  Starting from one paired frame of `2r` actual Roy-small
integral columns, exterior contraction constructs the primitive determinant
section of the selected kernel plane directly.

Let `X:Z^(2r)->S_short,Z` have independent actual Roy-small columns and put

```text
A=R_I X in Z^(r x 2r),
B=L_I X in Z^(r x 2r),
rank A=r,                det [A;B] !=0.               (0.1)
```

If `Omega=e_1 wedge ... wedge e_(2r)`, define

```text
kappa_A=i_(wedge^r A) Omega,
kappa_prim=kappa_A/Delta_r(A).                        (0.2)
```

Then `kappa_prim` is the primitive decomposable generator, in the selected
coordinate lattice, of

```text
det(ker_Z A) subset wedge^r Z^(2r).                   (0.3)
```

Its image under the clean map satisfies the exact Laplace identity

```text
(wedge^r B)(kappa_prim)
   = +/- det([A;B])/Delta_r(A).                       (0.4)
```

Thus the same selected-plane finite invariant from the relative Smith
theorem is already the scalar image of one explicit primitive exterior
section.  No Bezout basis, affine-coset representative, covering-radius
rounding, or factorization of `kappa_prim` into short individual vectors is
needed.

If `X(Z^(2r))` is not primitive in the full Roy-short lattice, the image of
`kappa_prim` can have one further ambient content.  Dividing by it gives the
primitive ambient selected-plane section, but this is **not** a free
improvement in an adelic argument.  It divides the Archimedean value and
also changes the finite local section by the same content.  If that content
contains selected label primes, their local valuations must be charged.
The safest route retains the possibly nonprimitive `sigma_X` as the one
global section.  The displayed Laplace and label identities are then exact.

This is a genuine bypass, but it is conditional on the still-open actual
paired-frame theorem.  It also does not make the analytic estimate free.
Writing `pl(A)` and `pl(B)` for the maximal-minor vectors, Cauchy--Schwarz
gives the exact same-plane sufficient bound

```text
|det([A;B])|/Delta_r(A)
 <= (||pl(A)||_2/Delta_r(A)) ||pl(B)||_2.             (0.5)
```

The new missing quantity is therefore the primitive boundary Pluecker norm
of `A`, paired with the clean exterior norm of `B`.  This is strictly weaker
than constructing `r` individually short integral kernel vectors and more
precise than an affine covering-radius estimate.

```text
PRIMITIVE_KERNEL_EXTERIOR_CONTRACTION:                PROVED
RELATIVE_SMITH_SCALAR_LAPLACE_IDENTITY:               PROVED
COORDINATE_PRIMITIVE_IMPLIES_AMBIENT_PRIMITIVE:       FALSE
AMBIENT_CONTENT_DIVISION_IS_ADELICALLY_FREE:          FALSE
DETERMINANT_CONSUMER_NEEDS_SHORT_KERNEL_BASIS:        FALSE
ACTUAL_PAIRED_ROY_SMALL_2R_FRAME:                     OPEN
PRIMITIVE_BOUNDARY_PLUECKER_TIMES_CLEAN_EXTERIOR:     OPEN
AFFINE_COVERING_OR_TRANSFERENCE_REQUIRED:             FALSE_FOR_DET_LINE
NONLINEAR_OR_VECTORWISE_CONSUMER_BYPASSED:            FALSE
ROY_T4_T2_SAME_LINE_METRIC_IDENTIFICATION:            OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Integral exterior construction

For `J subset {1,...,2r}`, `|J|=r`, let `A_J` be the corresponding square
minor and let `J^c` carry the induced complementary order.  In coordinates,

```text
kappa_A
 =sum_(|J|=r) sign(J,J^c) det(A_J) e_(J^c).           (1.1)
```

Every contraction of (1.1) by a row of `A` vanishes, so it lies in
`wedge^r ker_Q A`.  Since `rank A=r`, this exterior space is one
dimensional and (1.1) is nonzero.  Its coordinate content is exactly
`Delta_r(A)`.  Division by that gcd therefore gives a primitive integral
decomposable vector.

The lattice `ker_Z A` is saturated: if `m x` is killed by `A`, then `A x=0`
in the torsion-free target.  A primitive generator of its determinant line
is consequently unique up to sign, proving (0.3).  This proof does not
choose a basis of the kernel.

Applying `wedge^r B` to (1.1) gives

```text
sum_(|J|=r) sign(J,J^c) det(A_J) det(B_(J^c)),        (1.2)
```

which is the Laplace expansion of `det([A;B])`.  Division by
`Delta_r(A)` proves (0.4).  In particular,

```text
[Z^r:B(ker_Z A)]
 =|det([A;B])|/Delta_r(A),                            (1.3)
```

the square-frame instance of the relative determinantal-divisor theorem.

## 2. Why this stays on the actual Roy-selected plane

The construction begins with columns of one based integral map

```text
X:Z^(2r)->S_short,Z.                                  (2.1)
```

The section used downstream is

```text
sigma_X=(wedge^r X)(kappa_prim)
        in det(S_short,Z intersect X_R(ker_R A)).      (2.2)
```

It is an integral decomposable `r`-vector in the actual Roy-short lattice.
Let `c_X` be its content in the saturated ambient determinant line and put
`sigma_X^prim=sigma_X/c_X`.  This primitive vector determines the saturated
selected `r`-plane even if every convenient integral basis of that plane
has large coefficients relative to the original `2r` columns.

There are therefore two distinct legal bookkeeping choices:

```text
nonprimitive-section route: retain sigma_X globally;
  exact scalar = det([A;B])/Delta_r(A);

ambient-primitive route: use sigma_X^prim;
  scalar = det([A;B])/(Delta_r(A)c_X),
  and book v_p(c_X) at every finite place.             (2.3a)
```

The product formula permits a nonprimitive nonzero rational section.  It
does not require primitive normalization.  Retaining `sigma_X` avoids an
unproved assertion about how `c_X` meets the selected label primes.

For the exact labelled factorization

```text
Gamma_I=M_I(L_I+R_I),
M_I=diag(p_i^(T-h_i)),                                (2.3)
```

equation `R_I X kappa_prim=0` yields on this same section

```text
(wedge^r Gamma_I)(sigma_X)
 =det(M_I) (wedge^r L_I)(sigma_X)
 =+/-det(M_I) det([A;B])/Delta_r(A).                 (2.4)
```

For `sigma_X^prim`, the right side is divided by `c_X`.  This strengthens
the Archimedean upper bound but simultaneously subtracts `v_p(c_X)` from
the local valuation of the displayed section.  One may claim the full
declared label gain after this division only after proving that the local
lattice normalization restores it, or after explicitly deducting

```text
sum_(p in P(I)) v_p(c_X) log p,                       (2.5)
```

where `P(I)` is the set of finite places occurring among the labels; the
valuation is charged once to the determinant section at each place, not
once per repeated row label.

No such coprimality or local-restoration theorem is currently available.

For the retained nonprimitive `sigma_X`, the selected prime labels,
clean-kernel plane, relative Smith scalar, and Archimedean determinant are
owned by one section with no normalization change.  Coordinate primitive
division by `Delta_r(A)` is already part of that exact construction;
ambient division by `c_X` is a separate adelic operation and must not be
silently identified with it.

## 3. The weakest direct analytic inequality

Give the coordinate exterior spaces of the chosen `2r` columns their based
Euclidean norms.  Cauchy--Schwarz applied to (1.2) proves (0.5).  Hence a
fully explicit sufficient condition is

```text
log(||pl(A)||_2/Delta_r(A))
+log ||pl(B)||_2
+H_bridge(N)+H_clear(N)+H_chart(N)
 < sum_((p,h) in I) (T-h) log p.                     (3.1)
```

Every term refers to the same `I`, the same `X`, and the same determinant
section `sigma_X`.  `H_bridge` is the actual
Roy-to-literal-T4-to-weighted-T2 metric
comparison; `H_clear` contains only denominator and integral comparison
costs not already present in `A,B`; and `H_chart` accounts for the chosen
based coordinate exterior norm if it is not the literal transported Gram.

The coordinate-free version uses the dual exterior norms induced by the
actual Gram on `X_R`:

```text
log ||pl_prim(A)||_(det ker quotient)
+log ||wedge^r B||_(dual quotient)
+same bridge costs < selected-prime gain.             (3.2)
```

Formula (3.2) is the weakest unsigned Hilbert-space inequality supplied by
exterior Cauchy--Schwarz.  A signed Laplace or total-positivity theorem may
improve it by bounding the normalized scalar in (0.4) directly.  It is not
necessary to prove both factors in (3.1) separately if such cancellation is
available.

If the ambient-primitive section is used instead, both sides must use the
same normalization: subtract `log c_X` at infinity and subtract the local
content contribution (2.5) from the credited finite gain.  Dropping only
the Archimedean term would violate the product formula.

If all `2r*r` clean entries obey `|B_ij|<=eta_clean`, then

```text
||pl(B)||_2
 <=sqrt(binomial(2r,r)) r^(r/2) eta_clean^r.          (3.3)
```

Thus a convenient, stronger sufficient inequality replaces the second
term of (3.1) by

```text
r log eta_clean +(r/2)log r
+(1/2)log binomial(2r,r).                             (3.4)
```

At `r=N^(3/5+o(1))`, the entropy terms in (3.4) have power `3/5` times
logarithms and are negligible relative to the declared gain.  The serious
new term is

```text
log(||pl(R_I X)||_2/Delta_r(R_I X)),                  (3.5)
```

the primitive boundary Pluecker norm on the actual paired Roy frame.

## 4. Relation to the Smith--Schur combined covolume

Let `H=X^T G_Roy X` be the actual Gram on the selected `2r`-column span.
The conditional matrix

```text
C=B H^(-1)B^T
 -B H^(-1)A^T(A H^(-1)A^T)^(-1)A H^(-1)B^T          (4.1)
```

is the clean map's Schur matrix after imposing the boundary constraint.
The previous same-plane audit proves that the quotient covolume is

```text
[|det([A;B])|/Delta_r(A)] / sqrt(det C).              (4.2)
```

For a square paired frame, (4.2) is also the metric covolume of the
primitive exterior section (2.2) modulo the common kernel.  Therefore
relative Smith and Schur leverage should be simplified together before
estimating (3.1).  Exterior contraction supplies the missing integral
section which makes that simplification legitimate on the actual selected
plane.

It does not prove that the literal T4/T2 metric equals the Schur metric in
(4.1).  That remains the based metrized endpoint-identification theorem.

## 5. Why covering averages and transference are unnecessary here

Banaszczyk transference and affine covering bounds answer a harder question:
find a short integral representative of a prescribed class.  The
determinant consumer does not ask for such a representative.  It asks for
one primitive element of the determinant line and the norm of its image.
Equations (0.2)--(0.4) construct and evaluate that element directly.

Averaging over affine cosets also loses information.  It requires dual
theta separation or a covering radius in every exceptional direction.  In
contrast, exterior contraction pays only the primitive boundary Pluecker
factor (3.5), which is attached to the actual paired frame.  The Fibonacci
affine-coset obstruction remains valid for a vectorwise endpoint-one
consumer, but it does not obstruct a determinant-line calculation that
never chooses that endpoint-one vector.

There is a sharp limitation.  If a later step applies a nonlinear operation
to each kernel vector, needs individual coefficient-height bounds, or uses
pointwise Roy smallness after the contraction, `kappa_prim` alone is not
enough.  In the current T4/T2 product-formula branch, all post-selection
operations are linear maps followed by exteriorization, so the determinant
section is the correct consumer.  This statement still depends on
constructing the actual based Roy/T4/T2 maps; it cannot be transferred to a
different endpoint by an abstract isomorphism.

## 6. Strict no-go for rank-only closure

The remaining primitive boundary factor is not controlled by paired rank or
relative Smith index.  For `r=1`, take

```text
A=[1 M],                 B=[0 1].                     (6.1)
```

Then

```text
Delta_1(A)=1,
det([A;B])=1,
[Z:B(ker_Z A)]=1,                                    (6.2)
```

but

```text
||pl_prim(A)||_2=sqrt(1+M^2).                        (6.3)
```

This can be arbitrarily large.  It shows that the unsigned bound (0.5) may
be very wasteful even when the exact normalized scalar is one.  Therefore
one has two valid next targets:

1. prove the primitive boundary Pluecker bound (3.5); or
2. exploit signed/structured cancellation to bound
   `det([A;B])/Delta_r(A)` directly.

Neither follows from adaptive nonvanishing, Smith primitivity, or restricted
invertibility alone.

## 7. Exact next theorem

The shortest sufficient replacement for a short-kernel-basis theorem is:

```text
RoyPairedExteriorSection(N):
  emit 2r actual simultaneous Roy-small integral columns X;
  choose one globally retained labelled I, |I|=r;
  prove rank(R_I X)=r and det([R_I X;L_I X])!=0;
  form sigma_X by primitive exterior contraction (0.2),(2.2);
  retain this possibly ambient-nonprimitive sigma_X as the global section,
    or explicitly charge every local valuation of its ambient content c_X;
  prove either (3.1), or a sharper direct normalized mixed-determinant
    bound, in the actual transported Roy/T4/T2 metric;
  retain sigma_X, I, every finite lattice, and the same metric at all places.
```

This theorem removes the requirement to emit `r` individually short vectors
in `ker R_I`.  It does not remove paired transversality, the primitive
boundary/mixed-determinant inequality, or the metrized endpoint bridge.

## 8. Reproduction

Run

```powershell
python computations/check_t4_roy_selected_exterior_kernel_contraction_bypass.py
```

The checker verifies primitive contraction, decomposable kernel ownership,
the normalized Laplace/relative-index identity, Cauchy--Schwarz, the
entrywise clean exterior bound, and the rank-one strict no-go family.
