# T4 six-term TSym Hodge determinant consumer audit

Date: 2026-11-27

## 0. Verdict

The growing Hasse packet does not have to be forced through the old
rank-one T2 exterior orbit in order to obtain a positive metric.  The same
elliptic owner that produces the rank-two eta derivative already carries a
polarized pure Hodge structure

```text
V=H^1(E,Z)(2),                 rank V=2,
```

and hence a canonical positive Hodge metric on `TSym^h(V)`.  Its perfect
integral Hasse dual `Sym^h(V^*)` receives all `h+1` production-Hasse rows.
Thus it is an actual growing positive consumer on the same top symmetric
eta owner, not `h+1` external copies of the fixed T2 line.

If `G` is the positive `2 x 2` Hodge Gram of `V`, then in a unitary
eigenbasis the orbit-sum vectors `gamma_i`, `0<=i<=h`, have Gram entries

```text
binom(h,i) lambda_1^(h-i) lambda_2^i.
```

Consequently

```text
det G_TSym
 = I_h (det G)^(h(h+1)/2),
I_h=product_(i=0)^h binom(h,i).                       (0.1)
```

The dual Hasse metric has the reciprocal determinant.  Pulling it back by
the certified integral Hasse matrix `TSym^h(C)^T`, with
`det C=-168`, gives a positive rank-`h+1` Gram and

```text
det G_pull
 =168^(h(h+1)) / (I_h (det G)^(h(h+1)/2)).            (0.2)
```

All logarithmic terms in (0.1)--(0.2) are `O(h^2)`.  With the synchronized
depth `h=B_N=N^(3/5+o(1))`, their power exponent is

```text
2*(3/5)=6/5 < 27/20,
```

leaving margin `3/20`.  This closes the positive growing-Gram and its exact
determinant formula at the pure top-graded Hodge realization.

There is a further determinant simplification.  For every rank-two lattice
`V`, functoriality gives the integral character identity

```text
det(TSym^h V) = (det V)^(h(h+1)/2).                    (0.3)
```

The elliptic polarization identifies `det V` with `Z(3)`.  Hence the pure
top determinant local system is the explicit Tate line

```text
Z(3h(h+1)/2).                                         (0.4)
```

Its monodromy determinant and every realization determinant are therefore
fixed; the growing rank does not create an unknown determinant local system.
The matrix `TSym^h(C)` sends the primitive source determinant generator to
`168^(h(h+1)/2)` times the target generator.  This is a genuine new
rank-`h+1` top-graded determinant certificate, distinct from the old
weight-one Common--Roy integer.

It does **not** yet give the Schanuel terminal.  The Hodge metric is a
single-complex-place fibre metric.  A product-formula certificate still
requires an adelic metric/degree on the same rational determinant line,
integral comparison at every finite place, the logarithmic `I_21` extension
terms, and the actual relation/four-face Roy attachment.  In particular the
pure top metric does not prove positivity of the missing weight-minus-three
higher height of `eta`.

```text
SAME_ETA_GROWING_POSITIVE_CONSUMER:          CONSTRUCTED ON gr_top
CONSUMER_RANK:                               h+1
TSYM_HODGE_DETERMINANT:                      I_h*(det G)^(h(h+1)/2)
HASSE_DUAL_DETERMINANT:                      RECIPROCAL
PULLBACK_DETERMINANT:                        168^(h(h+1))/det G_TSym
METRIC_HEIGHT_POWER_EXPONENT:                6/5 < 27/20
OLD_FIXED_T2_LINE_REQUIRED_FOR_TOP_GRAM:      FALSE
PURE_TOP_DETERMINANT_LOCAL_SYSTEM:             EXPLICIT TATE LINE
PURE_TOP_INTEGRAL_DETERMINANT_MULTIPLIER:       168^(h(h+1)/2)
MIXED_ADELIC_DETERMINANT_COMPARISON:            OPEN
LOWER_FILTER_AND_I21_HEIGHT:                  OPEN
RELATION_FOURFACE_SAME_ROY_ATTACHMENT:        OPEN
SCHANUEL_PROVED:                              FALSE
```

## 1. Positive Hodge metric on the invariant symmetric lattice

The elliptic polarization and Weil operator turn `V_C` into a positive
Hermitian space.  Diagonalize its Gram over `C`, with positive eigenvalues
`lambda_1,lambda_2`.  The invariant tensor

```text
gamma_i=sum of all words with i copies of y
```

is a sum of `binom(h,i)` mutually orthogonal tensor words.  Each word has
squared norm `lambda_1^(h-i)lambda_2^i`, which proves the displayed diagonal
Gram and positivity.  Multiplying all entries gives (0.1), because each
eigenvalue occurs with total exponent

```text
sum_(i=0)^h (h-i)=sum_(i=0)^h i=h(h+1)/2.
```

The calculation is basis-independent: both sides of (0.1) transform by the
same determinant character.  The factor `I_h` is not an accidental basis
cost.  It is exactly the discriminant already found when the tensor
polarization identifies `TSym^h(V)` with its integral dual.

## 2. The Hasse dual and pullback

The vector Hasse consumer is the perfect integral pairing

```text
TSym^h(V) x Sym^h(V^*) -> Z.
```

Therefore the dual basis has Gram `G_TSym^(-1)` and determinant
`1/det G_TSym`.  The eta principal symbol pulls this consumer back by

```text
T_h^T=TSym^h(C)^T,
SNF(T_h)=(1,168,...,168^h),
|det T_h|=168^(h(h+1)/2).
```

For the pulled-back Gram `T_h G_TSym^(-1) T_h^*`, the determinant is
`|det T_h|^2/det G_TSym`, proving (0.2).  Its rank is `h+1` and it is
positive definite because both `T_h` and the Hodge Gram are nonsingular.

This construction differs from the rejected block-diagonal repetition of
the old T2 line.  It is the Hodge metric of one genuine symmetric tensor
object, and its determinant line is the top exterior of that object.  It
also has the correct scalar weight `h+1` for the full Roy--Wronskian
orientation.  Therefore a future product-formula assembly should use a new
rank-`h+1` determinant certificate, not force this line to descend to the
old weight-one integer `a_N`.

## 3. Height scale

Stirling's formula gives

```text
log I_h=h^2/2+O(h log h).
```

At the fixed base fibre, `log det G` is a constant independent of `N`, and
the Smith contribution is

```text
h(h+1) log 168.
```

Hence the full top-graded metric/comparison charge is `O(h^2)`.  For
`h=N^(3/5+o(1))` this is `N^(6/5+o(1))`, strictly below the Roy exponent
`N^(27/20)`.  This remains only a one-place calculation until a compatible
adelic determinant line is built; no global product formula is inferred
from the exponent inequality alone.

## 4. The determinant character is Tate

For a `2 x 2` automorphism `g` with eigenvalues `alpha,beta`, the eigenvalues
on `TSym^h` are `alpha^(h-i) beta^i`.  Their product is

```text
(alpha beta)^(h(h+1)/2)=(det g)^(h(h+1)/2).
```

This character identity is defined over `Z`: in the orbit-sum basis it
holds for the universal integral matrix, and the primitive wedge of that
basis maps to the corresponding power of a primitive generator of `det V`.
For `V=H^1(E,Z)(2)`, the unimodular alternating cup product has target
`Z(3)`, so `det V=Z(3)` and (0.4) follows.

This closes the determinant *owner* at the pure graded level, including its
rank, character and integral multiplier.  It does not identify the Roy
Wronskian section with this Tate generator.  That identification must pass
through the complete mixed eta filtration, the relative Rees/four-face
endpoint and the logarithmic boundary.

## 5. Remaining same-object theorem

The next record can now be narrower than `DepthGrowingActualExteriorResolution`:

```text
EtaTSymAdelicDeterminantConsumer(N,p):
  owner              Sym^h(E_eta) with top TSym^h(V);
  integral_dual      Sym^h(V^*) at every finite place;
  complex_metric     the Hodge-dual Gram above;
  log_boundary       the complete I21 admissible extension contribution;
  endpoint_map       the corrected Rees/four-face vector Hasse map;
  Roy_columns        the same q,Zq,...,Z^h q columns;
  rational_section   their nonzero primitive top exterior;
  local_degrees      the Tate determinant plus all mixed/boundary indices;
  global_bound       total adelic degree o(N^(27/20));
  evaluation         the Wronskian norm of that same rational section.
```

This record would replace both the missing growing T2 metric and the attempt
to descend the full Wronskian to `a_N`.  Its open fields are the adelic and
lower-filter comparisons, not positive rank or asymptotic metric capacity.

## 6. Reproduction

Run

```text
python computations/check_t4_sixterm_tsym_hodge_determinant_consumer.py
```

The checker verifies the induced tensor Gram determinants, the dual and
pullback formulas, full rank, Smith determinant and the synchronized budget.
