# T4 pointwise adelic reduction and Kato finite-norm follow-up audit

Date: 2026-11-27

## 0. Verdict

The pointwise reduction is logically valid but conditional, and it does not
close the current determinant gate.

For a fixed coefficient point, an Arakelov/product-formula contradiction
needs no curvature on a surrounding `(A,b)` surface.  It needs instead:

```text
(P1) one rational line Lambda_Q;
(P2) one nonzero rational section s_N of Lambda_Q;
(P3) adelic norms on that same line, fixed before estimating s_N;
(P4) an equality between ||s_N||_infinity and the analytic Wronskian norm;
(P5) finite-place integrality bounds for the same s_N.
```

Under `(P1)`--`(P5)`, pointwise norms are sufficient and curvature is not a
premise of the product formula.  At present only the pure top target line and
its Hodge metric are constructed.  The Roy/Rees exterior has not been shown
to be the section `s_N` of that line, so the conditional reduction is not a
certificate.

The Kato local calculation can be sharpened at the geometric `I_21` place.
In the integral symplectic normalization its primitive norm is exactly

```text
q_I21=21*7^2=1029,       h_(0,3,I21)=1029^(1/3).       (0.1)
```

It is rational, realization-independent and positive.  This conclusion uses
the regulator compatibility that identifies the extension singularity in
`coker(N_V)` with the already computed tame winding `+/-7`.

The arithmetic primes `2,3,7` are different valuations.  At the generic
vertical divisor `p=0` of the integral Weierstrass family the discriminant is
nonzero modulo each of these primes, and `t,u,v` are `p`-adic units.  Hence
the codimension-one pure and mixed monodromies there are zero and their Kato
primitive norms are zero.  This does **not** compute the height of a
number-field specialization, because no value `t=t_0` has been specified.
Nor does it compute the two-dimensional log/syntomic comparison at the
intersection `(p,t=0)`.

```text
POINTWISE_REDUCTION_AS_LOGICAL_IMPLICATION:       VALID
CURRENT_SAME_SECTION_POINTWISE_CERTIFICATE:       OPEN
I21_GEOMETRIC_PRIMITIVE_NORM:                     1029
I21_Q_VALUE_ELL_INDEPENDENCE_POSITIVITY:           CLOSED
GENERIC_VERTICAL_P_2_3_7_PRIMITIVE_NORM:           0
NUMBER_FIELD_SPECIALIZATION_P_2_3_7_HEIGHT:        NOT_DEFINED_WITHOUT_t0
INTERSECTION_(p,t=0)_INTEGRAL_LOG_COMPARISON:      OPEN
SCHANUEL_PROVED:                                   FALSE
```

## 1. Exact pointwise sufficiency statement

Let `K` be a number field, `Lambda` a one-dimensional `K`-vector space and
`s!=0` a `K`-rational vector.  Suppose `Lambda` has adelic norms such that all
but finitely many model norms satisfy `||s||_v=1` after a fixed integral
trivialization.  Then its Arakelov degree is the finite sum

```text
deg_hat(Lambda,s)=sum_v -[K_v:Q_v] log ||s||_v.        (1.1)
```

Every determinant product-formula argument uses (1.1), not a derivative of
the metric in a parameter direction.  Thus curvature is unnecessary once
`(Lambda,s,{||.||_v})` is constructed.

There are three indispensable qualifications.

1. An isomorphism only over `C` does not identify the finite norms.
2. A positive Hodge Gram proves that a norm exists; it does not prove that
   the small analytic Wronskian is the norm of a rational vector.
3. Choosing a metric depending on the observed small value makes (1.1)
   circular.  The Tate/Hodge metric and all rational comparison maps must be
   fixed independently of the Roy polynomial.

For the pure top object,

```text
Lambda_h=det(TSym^h H^1(E)(2))=Q(3h(h+1)/2)           (1.2)
```

is a valid rational target, and its standard Tate lattices give compatible
finite norms.  The missing statement is not existence of (1.2), but the
based map

```text
Roy/Rees/Wronskian exterior -> Lambda_h               (1.3)
```

whose complex realization is the analytic Wronskian and whose finite
realizations preserve the claimed integral section after all lower-filter
and boundary corrections.  The earlier Wronskian homogeneity no-go shows
that (1.3) cannot be inferred from the old scalar Common--Roy quotient.

## 2. Exact `I_21` primitive norm

Let `V=H^1(E)(2)` and choose an integral symplectic basis `(a,b)` with

```text
<a,b>=1,       N_V(a)=0,       N_V(b)=21a.             (2.1)
```

For an extension

```text
0 -> V -> M_eta -> Q(0) -> 0,
```

the singularity of its logarithm is the class of `N(e_0)` in
`coker(N_V)`.  Compatibility of the higher-cycle regulator with localization
and tame symbols sends the componentwise residue `z^(+/-7)` to

```text
[N(e_0)]=+/-7[b] in coker(N_V).                       (2.2)
```

Consequently, for some rational `lambda`,

```text
N(e_0)=+/-7b+lambda a.                                (2.3)
```

The lift ambiguity does not change the primitive pairing:

```text
<N_V(+/-7b+lambda a), +/-7b+lambda a>
 =21*7^2=1029.                                        (2.4)
```

Equation (2.4) is Kato's positive primitive form on
`(gr_-2 V)_prim(-1)` in this rank-one case.  It proves all three finite-norm
properties at the **geometric `t`-adic place**:

```text
rationality:       1029 in Q;
ell-independence:  the matrices (21,7) are integral and arise from the same
                   semistable model and motivic tame boundary;
positivity:        1029>0 by the polarized primitive form.
```

Changing the orientation changes the sign in (2.2), not (2.4).  Under the
degree-seven ramified pullback from `I_3`, the entire logarithm is multiplied
by seven, so the cubic primitive norm is multiplied by `7^3`; its cube root
is multiplied by seven, exactly as Kato's base-change law requires.

This also clarifies the graph numbers from the prior audit.  Kato's
degree-three primitive norm is `1029` before taking the cube root; it is
neither the harmonic-flow energy `7/3` nor the Neron component correction
`14/3`.

## 3. Arithmetic vertical primes `2,3,7`

The integral Weierstrass equation is

```text
Y^2+c(t)XY+t^7Y=X^3,       c(t)=1-8t-3t^2,
Delta=t^21(c(t)^3-27t^7).                              (3.1)
```

At the generic vertical divisor over a prime `p`, smooth reduction is
equivalent here to the second factor in (3.1) being nonzero in `F_p(t)`.
For the three primes it reduces to

```text
p=2: c^3-27t^7 = 1+t^2+t^4+t^6+t^7;
p=3: c^3-27t^7 = 1+t^3;
p=7: c^3-27t^7
     =1-3t+t^2+3t^3-3t^4+t^5+t^6+t^7.                (3.2)
```

All are nonzero.  Thus the generic elliptic curve over `F_p(t)` is smooth
and the pure monodromy at the vertical valuation `p` is zero.

At the same generic divisor the rational functions `t,u=U/R,v=V/R` all have
`p`-adic valuation zero.  Each Milnor symbol in

```text
eta=3{u,v}+7{t,u/v}                                   (3.3)
```

therefore has tame symbol one.  The coefficients `3` and `7` do not create a
residue when both entries are units.  Hence the mixed extension is unramified
at these three codimension-one vertical valuations:

```text
N_(p,0,3)=0,       q_p=0,       p=2,3,7.              (3.4)
```

The value zero is trivially rational and realization-independent, and is
the allowed nonnegative value in Kato's criterion.

### 3.1 What (3.4) does not prove

There are two distinct uncomputed objects.

First, Kato's finite-place height over a number field applies after choosing
a smooth specialization `t=t_0 in K`.  Reduction of `E_(t_0)` depends on
`v_p(t_0)`, `v_p(c(t_0)^3-27t_0^7)` and denominators of `t_0`.  Since the
pointwise determinant proposal fixes `(A,b)=(8,3)` but does not choose `t_0`,
there is no number-field mixed motive `M_eta(t_0)` whose local heights at
`2,3,7` could be computed.  Equation (3.4) is not a substitute for that data.

Second, the closures of `p=0` and `t=0` meet.  A codimension-one tame-symbol
calculation does not determine the integral comparison at `(p,t=0)`.  The
following remain open:

```text
an explicit regular/log-smooth Z_p[[t]] model of the mixed extension;
the integral log-motivic class and its componentwise residues;
the etale--Hyodo--Kato--syntomic comparison on one common lattice;
the Smith index of the primitive winding line inside that lattice;
the induced index on TSym^h and on the Roy/Rees determinant section.
```

At `p=2` this includes the previously isolated sign/two-primary refinement.
At `p=3` divided-power/Nygaard denominators must be compared on the actual
elliptic `K2` extension, not borrowed from the coordinate-symbol model.  At
`p=7` the ramification order and the winding both meet the residue
characteristic, so the rational monodromy matrix alone does not certify the
integral log-syntomic lattice.

## 4. Revised proof contract

The minimal terminal does not require a Kato--Lear curvature theorem if it
can prove the following fixed-point record directly:

```text
PointwiseEtaTSymAdelicComparison(N):
  line_Q             = Q(3h(h+1)/2);
  section_Q          = one based image of the full Roy/Rees exterior;
  archimedean_norm   = the same-polynomial Wronskian/Hodge norm;
  finite_models      = standard Tate top plus explicit mixed correction;
  I21_geometric_norm = 1029^(1/3) in the chosen base normalization;
  p_2_3_7_indices    = computed at the arithmetic/log intersections;
  product_formula    = applied to section_Q itself;
  total_charge       = o(N^(27/20)).
```

The curvature route remains a possible stronger supplier of the
archimedean field, but is not logically mandatory.  Removing it from the
minimal contract does not remove `section_Q`, the bad-prime integral fields,
or the same-object Wronskian equality.

## 5. Sources

- K. Kato, *Heights of mixed motives*, Sections 2--3 and Example 3.7(2):
  <https://arxiv.org/abs/1306.5693>.
- K. Kato, *Height functions for motives*, Sections 1.6--1.7:
  <https://arxiv.org/abs/1701.07082>.
- J. Nekovar and W. Niziol, *Syntomic cohomology and regulators for varieties
  over p-adic fields*: <https://arxiv.org/abs/1309.7620>.

## 6. Reproduction

Run

```text
python computations/check_t4_sixterm_pointwise_adelic_kato_finite_norm_followup.py
```

The checker verifies the exact `I_21` nilpotent matrix and primitive norm,
its base-change law, the discriminant reductions at `2,3,7`, and the zero
generic vertical tame/monodromy ledger.

