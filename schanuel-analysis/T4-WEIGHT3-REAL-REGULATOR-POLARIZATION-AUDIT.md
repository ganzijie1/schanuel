# T4 weight-three real regulator polarization audit

## 0. Result

The complete single-valued real trilogarithm, its depth-one Hodge-correlator
realization, and the Grassmannian trilogarithm on the one-variable special
stratum do not supply a positive rank-two terminal on the fixed
`z=1/3,2/3` path packet.

There are two distinct notions of differentiation, and keeping them separate
is decisive.

1. Differentiation in the actual complex variable `z` is one-dimensional.
   The points `1/3` and `2/3` give two evaluations on the same constrained
   curve.  They do not define two independent directions in the formal
   `(log 2,log 3)` label plane.
2. In the standard Goncharov-Zagier splitting, polarizing the explicit
   lower-weight logarithmic product terms in the two formal labels gives an
   honest `2 x 2` Hessian.  Every nonzero real linear combination of the
   `1/3` and `2/3` Hessians is indefinite.

The regulator values themselves are positive, but scalar positivity is not
positive definiteness of a label polarization.  Squaring a Hessian, gradient,
or evaluation matrix creates a positive Gram matrix, but its normalization is
then exactly owned by the same operator norm.  None of the cited constructions
provides an independent positive metric or support lattice that would evade
the same-owner bound.

This is a no-go for these standard real weight-three realizations on the
fixed path.  It is not a no-go for a genuinely new arithmetic height pairing,
and it is not a proof of Schanuel's conjecture.

## 1. Complete single-valued real trilogarithm

Goncharov and Zhao use the single-valued function

```text
L_3(z) = Re(Li_3(z)-log|z| Li_2(z))
         -(1/3) log^2|z| log|1-z|.              (1.1)
```

For `0<z<1`, all terms are real.  Equivalently, since
`Li_1(z)=-log(1-z)`, this is

```text
L_3(z)=Li_3(z)-Li_2(z) log z
       +(1/3)Li_1(z) log^2 z.                   (1.2)
```

The last two terms are not optional decoration.  They are the lower-weight
terms that make the real period single-valued.  Dropping them would return to
the multivalued classical `Li_3` and would change the owner ledger.

At the two points, put

```text
X=log 2, Y=log 3.
```

Then the complete formulas are

```text
L_3(1/3)
 = Li_3(1/3)+Y Li_2(1/3)-(1/3)(X-Y)Y^2,        (1.3)

L_3(2/3)
 = Li_3(2/3)-(X-Y)Li_2(2/3)
   +(1/3)Y(X-Y)^2.                              (1.4)
```

Numerically,

```text
L_3(1/3) = 0.9142794461727860005411703144...,
L_3(2/3) = 1.1361279893076000809073662603....
```

Both are positive.  This proves only nonvanishing of two scalar real periods.
It supplies no positive bilinear form on the two Kummer labels.

## 2. Formal two-label polarization

There is no canonical operation that differentiates `Li_2(1/3)` or
`Li_3(1/3)` with respect to the prime labels `log 2` and `log 3`: these are
fixed special values, not functions on a two-dimensional label manifold.
The canonical part visible in the standard lower-weight splitting (1.1) is
the explicit cubic logarithmic product.  Its two specializations are

```text
C_13(X,Y)=-(1/3)(X-Y)Y^2,
C_23(X,Y)= +(1/3)Y(X-Y)^2.                       (2.1)
```

Holding the indecomposable `Li_2` and `Li_3` coefficients fixed, as required
when polarizing this product sector, gives

```text
det Hess(C_13)=-(4/9)Y^2,
det Hess(C_23)=-(4/9)(X-Y)^2.                    (2.2)
```

Both are strictly negative at `(X,Y)=(log 2,log 3)`, so both Hessians have
one positive and one negative eigenvalue.

More strongly, for arbitrary real `A,B`, exact calculation gives

```text
det Hess(A C_13+B C_23)=-(4/9)Q(A,B),            (2.3)

Q(A,B)=A^2Y^2-ABY(X-Y)+B^2(X-Y)^2.
```

The coefficient matrix of `Q` has determinant

```text
(3/4)Y^2(X-Y)^2>0
```

and positive leading diagonal entries.  Hence `Q` is positive definite and

```text
det Hess(A C_13+B C_23)<0
```

for every `(A,B) != (0,0)`.  No real linear combination of the two standard
real-regulator product polarizations is positive or negative definite.

This statement is tied to the standard coproduct-compatible splitting.
Functional equations can move cubic log products between displayed terms.
They cannot manufacture a canonical ambient two-label Hessian: without a
specified splitting and off-constraint extension, such a Hessian is not an
intrinsic invariant in the first place.

## 3. Actual z derivatives are only one-dimensional

On the real interval, differentiating the complete function (1.1) gives

```text
dL_3(z)/dz
 = (1/3)[log(1-z)log(z)/z
         +log^2(z)/(1-z)].                       (3.1)
```

At the two points, the second derivatives are numerically

```text
L_3''(1/3) = -3.2954488878985401738880...,
L_3''(2/3) = -1.2730377297791622961165....
```

These negative numbers express concavity along a one-dimensional real
`z`-curve.  They are not the eigenvalues of a two-label Hessian.

Indeed, use local logarithmic coordinates

```text
a=log z, b=log(1-z).
```

Their tangent is

```text
(da,db)=(dz/z,-dz/(1-z)).                        (3.2)
```

At `z=1/3` and `z=2/3`, primitive integer representatives are respectively

```text
(2,-1), (1,-2).                                  (3.3)
```

If (3.3) is viewed in two unrelated local `(a,b)` planes, it forms the
matrix

```text
T=[[2,-1],[1,-2]],
det T=-3,
eigenvalues(T^t T)=(1,9).                        (3.4)
```

That apparent rank two is not a rank-two global label derivative.  At the
first point and its complement, the exact label identifications are

```text
z=1/3: (a,b)=(-Y,X-Y),
z=2/3: (a,b)=(X-Y,-Y).                           (3.5)
```

Pulling (3.3) through (3.5) gives opposite representatives of one line:

```text
(-3,-2), (3,2).                                  (3.6)
```

The same line follows from the constraint

```text
exp(Y)=1+exp(X),
3 dY=2 dX
```

at `(X,Y)=(log 2,log 3)`.  Thus analytic differentiation of the pair
`L_3(z),L_3(1-z)` explores one common tangent.  Treating the two rows of
(3.3) as derivatives in one unconstrained label plane silently changes the
problem.

## 4. Grassmannian trilogarithm

Goncharov-Zhao distinguish an integral/analytic Grassmannian trilogarithm
from its Lie-motivic version.  Their Theorem 1.3 computes the difference:

```text
analytic Grassmannian L3
 = Lie-motivic Grassmannian L3
   -(1/9) Alt_6(log|Delta_012|
                log|Delta_123|
                log|Delta_234|).                (4.1)
```

Thus the extra term is explicitly a product of three logarithms.  It belongs
to the decomposable `S^3` product sector; it is not an additional primitive
weight-three owner.  The paper makes this distinction precise using the two
period maps:

```text
p^H: algebra homomorphism retaining products,
p^L: Lie period killing positive-weight products.
```

Their Theorem 1.4 states that the Lie-motivic Grassmannian trilogarithm on
the one-variable special stratum `g_3(z)` is exactly the classical
single-valued `L_3(z)`.

Consequently, at `z=1/3,2/3`:

* the Lie-motivic part is exactly the function already audited in Sections
  1--3;
* the difference to the analytic Grassmannian realization is a cubic log
  product of the same type as Section 2;
* a generic six-point Grassmannian configuration would introduce genuinely
  new variables and support, hence a different owner problem rather than a
  completion of the fixed path for free.

No independent positive two-label metric follows from (4.1).

## 5. Hodge correlator

Goncharov's *Hodge correlators*, Section 10.1, constructs the depth-one
correlator on `P1` from the cyclic word

```text
{1} tensor {z} tensor {0}^{tensor(n-1)}.
```

Lemma 10.2 identifies its real period with a normalized single-valued
classical `n`-logarithm.  The paper explicitly records that the relevant
modification equals the Goncharov-Zagier single-valued function for `n<=3`.
Therefore the weight-three depth-one Hodge correlator at the present points
is the same `L_3(z)`, up to a fixed universal scalar normalization.

Multiplication by a nonzero scalar cannot change the sign of a Hessian
determinant in dimension two, because

```text
det(cH)=c^2 det(H).
```

Nor does the correlator construction supply a positive form on the extension
coordinates.  It supplies a real period functional and a Lie-coalgebra
cobracket.  Pure Tate graded pieces may be polarized, but that fact does not
turn mixed extension coordinates into a canonically positive rank-two
terminal metric.

Thus the depth-one Hodge-correlator route has exactly the same polarization
verdict as Sections 1--3.

## 6. Same-owner normalization

There are several ways to force positivity from indefinite or scalar data:

```text
H -> H^t H,
gradient rows -> J^t J,
several evaluations -> sum_i r_i^t r_i.
```

All are Gram constructions.  If their rows come from the same fixed path
owner, the support map is the same operator whose Gram is being used.  Its
largest singular value is the normalization cost.  Therefore

```text
lambda_min(J^t J)/||J||_op^2 <= 1.               (6.1)
```

For the most favorable primitive local-tangent frame (3.4), stacking below
the original identity terminal gives squared raw singular values `(2,10)`.
The exact joint operator normalization is `10`, so

```text
beta^2=2/10=1/5<1.                               (6.2)
```

The number `1/5` is illustrative rather than an intrinsic regulator
invariant, since the local tangent parameterizations can be rescaled.  That
rescaling dependence is itself the problem: the real regulator papers define
period functionals, not a second support normalization independent of the
operator norm.

To escape (6.1), one would need a theorem furnishing a separate arithmetic
positive form with its own integral lattice and a comparison showing that its
normalization is not the norm of the same evaluation operator.  The
single-valued, Grassmannian, and Hodge-correlator constructions cited here do
not provide such a theorem for the fixed two-label path.

## 7. Minimal missing lemma

The exact missing result can now be stated without referring vaguely to a
"better trilogarithm".

> **Rank-two arithmetic polarization supplier lemma.**  There exist a
> weight-three owner `O_3`, an integral realization lattice `L_3`, a
> comparison map
>
> ```text
> c: U=Z<e_2,e_3> -> L_3,
> ```
>
> and an intrinsic arithmetic bilinear form `q_3` on `L_3` such that:
>
> 1. `c^t q_3 c` is positive definite on `U_R`;
> 2. if `C_3^2` is the complete support/comparison normalization owned by
>    this construction, then
>
>    ```text
>    lambda_min(c^t q_3 c) > C_3^2;              (7.1)
>    ```
>
> 3. `O_3` is independent of the existing path owner, with an explicit
>    no-double-charge comparison;
> 4. integral good-prime return, bad-prime lattices, and the archimedean
>    normalization preserve the strict inequality (7.1); and
> 5. `q_3` is not introduced merely as the Gram square of the same map whose
>    norm defines `C_3`.

Condition (7.1) is precisely what is needed after stacking with the old unit
terminal:

```text
(1+lambda_min)/(1+C_3^2)>1
  iff lambda_min>C_3^2.
```

For the real `L_3`, Grassmannian-special-stratum, and depth-one Hodge
correlator candidates, clause 1 already fails for the direct polarization.
Gram squaring repairs clause 1 but then fails clauses 2 and 5.  Generic
Grassmannian configurations might change clause 1, but clauses 2--4 would be
new theorems and new owner data.

This lemma is the minimal honest target left by the present audit.

## 8. Verdict

```text
REAL_L3_ONE_THIRD_VALUE_POSITIVE: TRUE
REAL_L3_TWO_THIRDS_VALUE_POSITIVE: TRUE
ACTUAL_Z_DERIVATIVE_DIMENSION: 1
FORMAL_CUBIC_HESSIAN_ONE_THIRD: INDEFINITE
FORMAL_CUBIC_HESSIAN_TWO_THIRDS: INDEFINITE
ANY_NONZERO_REAL_LINEAR_COMBINATION: INDEFINITE
GRASSMANNIAN_SPECIAL_STRATUM_NEW_PRIMITIVE: FALSE
GRASSMANNIAN_EXTRA_TERM: DECOMPOSABLE_CUBIC_LOG_PRODUCT
DEPTH1_HODGE_CORRELATOR_NEW_FUNCTION: FALSE
INDEPENDENT_POSITIVE_NORMALIZATION: NOT_CONSTRUCTED
RANK_TWO_ARITHMETIC_POLARIZATION_SUPPLIER_LEMMA: OPEN
SAME_OWNER_STRICT_TERMINAL_NOGO_BROKEN: FALSE
SCHANUEL_PROVED: FALSE
```

The remaining viable weight-three direction is not another presentation of
the real trilogarithm.  It would have to be an arithmetic height pairing or a
generic higher-dimensional configuration with an independently justified
owner, integral return, and positive normalization.

## 9. Primary references

* A. B. Goncharov and J. Zhao, *Grassmannian trilogarithms*, especially
  formula (10), Theorems 1.3 and 1.4, and the distinction between `p^H` and
  `p^L`:
  https://arxiv.org/abs/math/0011165
* A. B. Goncharov, *Geometry of configurations, polylogarithms, and motivic
  cohomology*, single-valued trilogarithm and weight-three regulator:
  https://www.maths.dur.ac.uk/users/herbert.gangl/gon_config.pdf
* A. B. Goncharov, *Hodge correlators*, especially Sections 9.5 and 10.1 and
  Lemma 10.2:
  https://arxiv.org/abs/0803.0297
* A. B. Goncharov, *Polylogarithms, regulators and Arakelov motivic
  complexes*, for Grassmannian regulators and their relation to the Borel
  regulator:
  https://arxiv.org/abs/math/0207036

## 10. Reproduction

Run

```text
python computations/check_t4_weight3_real_regulator_polarization.py
```

The checker verifies the two complete cubic product sectors, both individual
Hessian determinants, the all-linear-combinations indefiniteness certificate,
the local and global tangent ranks, the derivative formula and numerical
concavity, and the exact same-owner Gram normalization example.
