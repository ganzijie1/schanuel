# Polynomial transcendence measure for `log 3` against the Roy budget

Date: 2026-11-27

## Verdict

For every nonzero `P in Z[X]` of degree at most `D` and coefficient height
at most `B`, the strongest directly applicable simultaneous
degree--height estimate located in the primary literature is

```text
-log |P(log 3)|
 <= C_3 D^2 [log((D+1)B)+D log D] / (1+log D),       (0.1)
```

after harmless enlargement of `C_3` for `D<2` or `(D+1)B<3`.
Here `C_3>0` is effectively computable.  Formula (0.1) is Theorem 6 of
Nesterenko--Waldschmidt, with polynomial length
`L(P)<= (D+1)B`; it has the same asymptotic dependence as Waldschmidt's
1978 Corollary 3.7 and makes the dependence on the fixed algebraic number
effective.  The 2000 paper displays a numerical constant for `log 2`, but
states the general fixed-`alpha` result with an effectively computable
constant depending on `alpha` and the logarithm branch.  Thus (0.1) is
effective, although that theorem does not print a numerical value of `C_3`.

For the actual Roy polynomial

```text
q_N(V)=(D_orbit^a P_N)(V,3),
D_orbit=partial_Z+W partial_W,       0<=a<=B_N,
```

the current construction gives

```text
deg q_N <= A_N=N^(6/5+o(1)),
log H_coeff(q_N) <= N^(1+o(1)),
H_Wronskian=N^(3/5+o(1)).                              (0.2)
```

Substitution in (0.1) costs

```text
-log |q_N(log 3)| <= N^(18/5+o(1)).                    (0.3)
```

The available Roy smallness per factor is only `N^(27/20)`.  The proved
measure therefore exceeds the usable exponent by

```text
18/5-27/20=9/4.                                        (0.4)
```

After the same value is repeated in the rank-`H` Wronskian, the lower-bound
cost is `N^(21/5+o(1))`, while the total negative Roy scale is only
`N^(39/20+o(1))`.  The gap remains `9/4`.  The factorial and Rees-Gram cost
`N^(6/5+o(1))` is subcritical but irrelevant to this much larger deficit.

Consequently the known theorem proves quantitative nonvanishing, but is far
too weak for the present Wronskian contradiction.  This is a limitation of
the available theorem, not proof that the actual values are that small.

```text
BEST_VERIFIED_UNIFORM_FORM:       D^2(log B+D log D)/(1+log D)
CONSTANT_FOR_LOG3:                EFFECTIVELY_COMPUTABLE_NOT_NUMERICALLY_PRINTED
ACTUAL_DEGREE_EXPONENT:           6/5
ACTUAL_LOG_HEIGHT_EXPONENT:       1
MEASURE_COST_EXPONENT:            18/5
ROY_PER_FACTOR_EXPONENT:          27/20
WRONSKIAN_MEASURE_COST_EXPONENT:  21/5
WRONSKIAN_NEGATIVE_EXPONENT:      39/20
DIRECT_TRANSCENDENCE_MEASURE_FITS: FALSE
SCHANUEL_PROVED:                  FALSE
```

## 1. Exact primary theorem

Nesterenko and Waldschmidt use the length

```text
L(P)=sum_i |a_i|
```

and prove the following for each fixed algebraic `alpha !=0,1` and fixed
nonzero determination of `log alpha`: there is a constant `gamma_alpha>0`
depending only on this fixed data such that, for every nonzero integer
polynomial with `deg P<=D` and `L(P)<=L`,

```text
|P(log alpha)|
 >= exp{-gamma_alpha D^2(log L+D log D)/(1+log D)}.    (1.1)
```

Their Lemma 1 converts an algebraic-approximation bound to the polynomial
bound, and Theorem 5 supplies the explicit algebraic-approximation estimate;
Theorem 6 states (1.1).  The construction is effective.  For coefficient
height `B=max_i |a_i|`,

```text
L(P)<= (D+1)B,
```

so `alpha=3` gives (0.1).  Since `log 3` is transcendental, no nonzero
integer polynomial vanishes there and the logarithm on the left is defined.

Primary source: Yu. Nesterenko and M. Waldschmidt, *On the approximation of
the values of exponential function and logarithm by algebraic numbers*,
Lemma 1, Theorems 5 and 6:
<https://arxiv.org/abs/math/0002047>.

Waldschmidt's earlier Corollary 3.7 states, in his notation,

```text
-log |P(log alpha)|
 <= 2 C_15(alpha) D^2(log B+D log D)/(1+log D),       (1.2)
```

for usual coefficient height `B` (again up to the paper's harmless lower
cutoffs).  The paper calls the constants easily computable.  This verifies
that the 2000 result improves explicit constants and presentation without
changing the decisive `D^3` regime when `D log D` dominates `log B`.

Primary source: M. Waldschmidt, *Transcendence measures for exponentials
and logarithms*, Corollary 3.7:
<https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/JAustralMS25-1978-445-465.pdf>.

## 2. Relation to Cijsouw and Feldman

Cijsouw's effective uniform theorem gives the weaker but still useful
benchmark

```text
-log |P(log alpha)|
 <= C_alpha D^2(D+log B)(1+log D)^2.                 (2.1)
```

It is uniform in the two growing parameters and effective.  At the current
Roy scale it also has power `18/5`, with extra logarithms.

The same paper records Feldman's sharper height-dominant estimate

```text
-log |P(log alpha)|
 <= C_alpha D^2 log B (1+log D)^2                    (2.2)
```

under the restriction `D<(log B)^(1/4)`.  It cannot be used here:

```text
D=N^(6/5+o(1)),       (log B)^(1/4)=N^(1/4+o(1)).    (2.3)
```

Feldman's unrestricted estimate recorded there has the same cubic-degree
obstruction up to logarithms.  Hence it does not improve the Roy comparison.

Primary source: P. L. Cijsouw, *Transcendence measures of exponentials and
logarithms of algebraic numbers*, Theorem 2 and equations (37)--(39):
<https://www.numdam.org/article/CM_1974__28_2_163_0.pdf>.

Diaz later improved the algebraic approximation bound and constants, and
Nesterenko--Waldschmidt sharpened them further.  The latter explicitly note
that Diaz changes the alternative/constants in the `|exp beta-alpha|` bound;
it does not produce a smaller simultaneous `D,log B` order than (1.1) for
arbitrary integer polynomials.

Primary source: G. Diaz, *Une nouvelle minoration de
`|log alpha-beta|, |alpha-exp beta|`*, Acta Arith. 64 (1993), 43--57:
<https://matwbn.icm.edu.pl/ksiazki/aa/aa64/aa6415.pdf>.

## 3. Why Hermite, Mahler, Amoroso--Viola and Nesterenko criteria do not
give a hidden stronger input

The named methods solve different parameter problems unless they culminate
in a theorem of the form (1.1):

* Hermite's construction establishes qualitative transcendence and supplies
  the Padé paradigm.  Qualitative nonvanishing has no uniform lower-bound
  exponent to compare with the Roy budget.
* Mahler and Feldman obtained historical transcendence measures and special
  height-dominant estimates.  The later primary papers above subsume the
  applicable simultaneous degree--height range.  A statement valid only for
  fixed `D`, or only after a `D`-dependent height threshold, cannot be used
  when `D=N^(6/5+o(1))` and `log B=N^(1+o(1))`.
* Amoroso--Viola prove effective `K`-irrationality measures for approximation
  of `log alpha` by elements of one fixed number field `K`.  This is a
  degree-fixed linear approximation theorem, not a uniform bound for every
  polynomial of growing degree.  Converting arbitrary polynomial values
  requires roots in number fields whose degrees grow with `D`, outside that
  fixed-`K` statement.
* Nesterenko's algebraic-independence and multiplicity criteria concern
  families of values or auxiliary functions.  They do not by themselves
  state a lower bound for an arbitrary one-variable `P(log 3)`.  The directly
  applicable Nesterenko--Waldschmidt consequence is exactly (1.1).

Amoroso--Viola explicitly state that their thresholds and results are
effective.  They are inapplicable here, not ineffective.

Primary source: F. Amoroso and C. Viola, *Approximation measures for
logarithms of algebraic numbers*, Definition 2.1 and Theorems 2.2--2.3:
<https://www.numdam.org/item/ASNSP_2001_4_30_1_225_0/>.

No ineffective theorem is used in this audit.  The distinction is:

```text
Nesterenko--Waldschmidt / Waldschmidt / Cijsouw: effective and applicable;
Feldman restricted estimate:                      effective, hypothesis fails;
Amoroso--Viola fixed-field measure:                effective, wrong quantifiers;
Hermite qualitative transcendence:                no quantitative measure;
fixed-degree or unspecified-threshold asymptotic:  unusable for growing D.
```

## 4. Extraction of the actual Roy parameters

The current Roy polynomial has partial degrees

```text
deg_Z P_N<=A_N=N^(6/5+o(1)),
deg_W P_N<=B_N=N^(3/5+o(1)),
H_coeff(P_N)<=exp(N).                                 (4.1)
```

The proved Wronskian seed selection takes `q_N=D_orbit^aP_N` with
`0<=a<=B_N`.  The orbit derivative does not increase the `Z` degree.  On a
monomial, its coefficients are combinations of

```text
binom(a,r)(i)_r j^(a-r),       i<=A_N, j<=B_N.
```

After setting `W=3`, the additional logarithmic coefficient cost is

```text
O(a log(A_N+B_N)+B_N+log(A_NB_N))
 =N^(3/5+o(1)).                                      (4.2)
```

Together with the original `exp(N)` height, this proves (0.2).  Multiplying
by `V^j`, `0<=j<H`, in the Wronskian does not enlarge the coefficient height
of `q_N`; the factorial and Gram terms are accounted separately.

The parameter sources are
`SCHANUEL-ROY-QUANTIFIER-PARAMETER-CLOSURE.md` and
`T4-SIXTERM-ROY-REES-COLLAR-WRONSKIAN-ATTACHMENT-AUDIT.md`.

## 5. Budget substitution

Set `d_N=deg q_N` and `b_N=H_coeff(q_N)`.  In the worst case allowed by the
proved construction,

```text
d_N=N^(6/5+o(1)),
log b_N=N^(1+o(1)),
d_N log d_N=N^(6/5+o(1)) log N.                      (5.1)
```

The degree term dominates the coefficient-height term.  Formula (0.1) is
therefore

```text
d_N^2(d_N log d_N)/(1+log d_N)
 =N^(12/5+6/5+o(1))
 =N^(18/5+o(1)).                                     (5.2)
```

For Wronskian rank `H=N^(3/5+o(1))`, raising the scalar value to the `H`th
power multiplies both the Roy gain and this lower-bound cost by `H`:

```text
known lower-bound cost:  H N^(18/5)=N^(21/5+o(1));
Roy negative scale:      H N^(27/20)=N^(39/20+o(1));
factorial/Gram cost:                   N^(6/5+o(1)).  (5.3)
```

Thus neither the per-factor comparison nor the total Wronskian comparison
closes.  A fortuitously much smaller degree could change the calculation,
but the current selection theorem supplies no such degree drop.  If
`deg q_N=N^(delta+o(1))` with `delta<1`, (0.1) is height-dominated and costs
`N^(1+2 delta+o(1))`; fitting `27/20` would require `delta<7/40`.  This
quantifies how drastic a new sparsity/degree theorem would have to be.

## 6. Reproduction

Run

```text
python computations/check_t4_log3_polynomial_transcendence_measure_roy_budget.py
```

The checker verifies the height/length conversion, every rational exponent,
the failed Feldman range, and the hypothetical degree threshold.

