# T4 six-term coefficient-base to pure-Tate descent no-go

Date: 2026-11-27

## 0. Verdict

The new Roy--Rees collar determinant can be transported through the integral
production-Hasse/`TSym` coefficient lattice **after base extension** to the
residual coefficient ring.  This does not descend it to the pointwise
rational Tate line by ordinary specialization.

Let

```text
R=Q[V] localized at finitely many fixed structure constants,
Lambda_h=det(TSym^h H^1(E)(2))=Q(3h(h+1)/2).
```

The coefficient-lattice bridge gives an `R`-line comparison of the form

```text
Lambda_Rees,R  ~=  Lambda_h tensor_Q R.                (0.1)
```

Under (0.1), the same-column collar Wronskian is represented by a nonzero
coefficient

```text
E_N(V)=det(G_Rees)(product j!)q_N(V,3)^H in R.          (0.2)
```

There is no `Q`-algebra specialization `R->Q` whose complex realization is
`V->log 3`: every `Q`-algebra map `Q[V]->Q` sends `V` to a rational number,
whereas `log 3` is transcendental.  More generally, no `Q`-linear functional
on a coefficient space containing `1,V` can agree with analytic evaluation
at `log 3`, because its value on `V` would have to belong to `Q`.

Consequently (0.2) may not be called a rational section of `Lambda_h` by
evaluating `V=log 3`.  Restricting scalars does not repair the problem:
`Q[V]` has infinite rank over `Q`, while a finite degree truncation is not
stable under multiplication by `V` and its analytic evaluation row still has
transcendental coordinates.

The natural repair is not another lattice basis change.  The value `log 3`
is a period of the Kummer extension attached to `3`.  A valid comparison
must therefore retain a mixed Kummer period object (or an equivalent
motivic/period realization) until after the Roy evaluation, and then compare
that same mixed determinant/filtration with the eta `TSym` line at every
place.  Merely tensoring with the determinant of the Kummer extension is
insufficient: the determinant of a triangular mixed period matrix forgets
the extension entry `log 3`.

```text
REES_TO_TSYM_AFTER_BASE_EXTENSION_R:          FORMALLY_AVAILABLE
ROY_COLLAR_SECTION_OVER_R:                    NONZERO_E_N_OF_V
EVALUATION_V_LOG3_IS_Q_ALGEBRA_SPECIALIZATION: FALSE
Q_LINEAR_EVALUATION_TO_Q_ON_SPAN_1_V:         IMPOSSIBLE
RESTRICTION_OF_SCALARS_R_TO_Q_FINITE_RANK:    FALSE
FINITE_DEGREE_TRUNCATION_V_STABLE:            FALSE
PURE_TATE_DIRECT_DESCENT_BY_EVALUATION:        IMPOSSIBLE
KUMMER_MIXED_PERIOD_OWNER_REQUIRED:            TRUE
KUMMER_DETERMINANT_ALONE_RETAINS_LOG3:         FALSE
ROY_KUMMER_ETA_ADELIC_COMPARISON:              OPEN
SCHANUEL_PROVED:                               FALSE
```

## 1. What the integral coefficient bridge actually proves

The production-Hasse matrix

```text
J_h[k,i]=binom(i,k)3^(i-k)
```

is unimodular over `Z`.  It identifies the degree-at-most-`h` polynomial
basis with the perfect Hasse dual of `TSym^h` without a factorial index.
This statement is compatible with every base extension.  Applying it over
`R` proves (0.1), and the ordinary Roy/collar calculation supplies (0.2).

The base extension is essential.  The normal-layer coefficient
`(D^aP)(V,3)` is a polynomial in the residual variable `V`; the bridge does
not replace that polynomial by a rational number.  Thus it proves a line
comparison on `Spec R`, not a point of that line over `Spec Q`.

## 2. The direct specialization obstruction

A `Q`-algebra homomorphism

```text
phi:Q[V]->Q
```

is determined by `c=phi(V)`, and necessarily `c in Q`.  If its complex
extension agreed with the Roy evaluation, then applying both maps to `V`
would give `c=log 3`, impossible by Lindemann--Weierstrass.

Dropping multiplicativity does not help for a based rational-line
comparison.  If

```text
ell:span_Q{1,V,...,V^A}->Q
```

agreed with evaluation at `log 3`, then `ell(V)=log 3`; the left side lies
in `Q`, a contradiction.  A complex functional with row
`(1,log 3,...,(log 3)^A)` exists, but it is not a rational morphism and
cannot be used to declare the finite lattices to be the same section.

Likewise, `Res_(Q[V]/Q)` is not a finite-dimensional restriction of scalars.
Truncating at degree `A` makes a finite vector space, but multiplication by
`V` sends `V^A` outside it.  Hence the truncation is not the coefficient
ring on which the Rees, relation and overlap maps are defined.

## 3. Why a Kummer determinant is not enough

The logarithm has the correct motivic type only as an extension period.  In
a conventional basis the Kummer period matrix has triangular shape

```text
[[1, log 3],
 [0, 2 pi i]].                                         (3.1)
```

Its determinant is `2 pi i` and is independent of `log 3`.  Therefore
taking only `det K_3`, or replacing it by its graded Tate determinant,
forgets precisely the entry needed to evaluate `E_N(V)`.

The minimum plausible owner is a filtered mixed object carrying the whole
polynomial functional calculus in the extension coordinate, together with:

1. a rational Roy/Rees section before complex evaluation;
2. the complex period functional sending its extension coordinate to
   `log 3`;
3. compatible crystalline/syntomic or etale realizations at finite places;
4. a based morphism to the eta symmetric object whose determinant and lower
   filtration reproduce the actual collar Wronskian;
5. total comparison height `o(N^(27/20))`.

Call this missing record `RoyKummerEtaAdelicComparison`.  It is stronger
than an isomorphism of the pure determinant lines and weaker than a global
curvature theorem.  No current workspace theorem constructs it.

## 4. Consequence for the proof route

The ordinary Roy lift, noncharacteristic normal chart, relative-Rees Schur
Gram and same-column collar Wronskian remain valid.  This audit changes only
their terminal typing:

```text
nonzero over R + small at V=log 3
  != nonzero rational Tate section with the same finite norms.             (4.1)
```

Any future proof must either construct `RoyKummerEtaAdelicComparison`, or
replace (0.2) by a genuinely rational determinant before analytic
evaluation.  Selecting a nonzero coefficient of `E_N(V)` supplies an integer
but does not inherit the small value of `E_N(log 3)`; taking the analytic
value preserves smallness but loses rationality.  This is the exact
coefficient-versus-value obstruction.

## 5. Reproduction

Run

```text
python computations/check_t4_sixterm_coefficient_base_pure_tate_descent_nogo.py
```

The checker verifies the base-extension determinant model, the form of all
rational specializations, failure of finite truncation stability, the
triangular Kummer determinant, and the exact gate anchors.
