# Conditional logarithmic-residue lift

This note records a conditional fifth branch which uses the assumed rationality
of `log(2)log(3)` without adding a finite singularity.  It is a genuine
functional consequence of the numerical relation, unlike replacing `FG` by a
constant shift.  Its denominator cost is nevertheless too large for the
currently available `d=5` geometry.

## 1. Setup at the removable point over infinity

Use the structured degree-five functions from
`STRUCTURED-RAMIFIED-PULLBACKS.md` and the corrected coordinate

```text
T(z)=-z/(1+3z).
```

Write

```text
F(z)=F_5(T(z)),    G(z)=G_5(T(z)),    a=-1/3.
```

The point `a` maps to old infinity and is removable for both functions.  Hence

```text
F(a)=log 2,    G(a)=log 3.
```

Assume for contradiction that

```text
c=log(2)log(3) belongs to Q.
```

Define the germ at zero

```text
P(z) = integral_0^z (F(t)G(t)-c)/(t-a) dt.
```

The numerator vanishes at `a`, so the apparent pole of the integrand is
removable.  Thus `P` has no singularities beyond those already belonging to
`F` and `G`.  This is the missing geometric feature of the construction: the
relation cancels the logarithmic residue at a regular point, instead of merely
changing a constant term.

The coefficients of `P` are rational under the assumption `c in Q`.  Indeed,
`1/(z-a)=3/(1+3z)` has integral Taylor coefficients and `F,G` have rational
coefficients.  Without the relation, a primitive of `FG/(z-a)` acquires a
logarithmic term with residue `F(a)G(a)=log(2)log(3)` at `a`.

## 2. Linear independence

The five functions

```text
1, F, G, FG, P
```

are linearly independent over `C(z)`.

First, `F` and `G` are algebraically independent over `C(z)`.  They are
logarithms of two rational functions whose divisors are multiplicatively
independent.  Equivalently, continuation around a zero belonging only to the
first logarithm translates `F` by `2*pi*i` while fixing `G`, and a zero
belonging only to the second translates `G` while fixing `F`.  Independent
translations rule out a nonzero polynomial relation of minimal bidegree.

Now suppose that `P=A+BF+CG+DFG` with `A,B,C,D in C(z)`.  Differentiating and
comparing the coefficient of `FG` in the polynomial ring `C(z)[F,G]` gives

```text
D'(z)=1/(z-a).
```

This is impossible: the derivative of a rational function has zero residue at
every finite point, whereas `1/(z-a)` has residue one at `a`.  Therefore `P`
is not in the span of `1,F,G,FG`, proving the claim.

## 3. Exact CDT cost of one lift

For general structured degree `d`, the four old denominator rates are

```text
0, 1/d, 1/d, 3/(2d).
```

The new primitive has the same principal LCM rate `3/(2d)` as `FG`, together
with one explicit coefficient denominator `n`.  In the notation of the CDT
integrated holonomy theorem, the five rows therefore have

```text
b-rates: 0, 1/d, 1/d, 3/(2d), 3/(2d)
e-vector: 0, 0,   0,   0,        1.
```

The principal rearrangement cost is

```text
tau_flat = 32/(25d).
```

Using the integration-cost function `I_xi^5(xi)` from CDT gives

```text
tau_sharp = (2/25) min_(0<=xi<=5) (xi + I_xi^5(xi)) = 9/25.
```

Consequently

```text
tau_total(d) = 32/(25d) + 9/25.
tau_total(5) = 77/125 = 0.616.
```

The formerly reported numerical full-domain value in one corrected
degree-five coordinate was

```text
log R = log(1.54066...) = 0.432210896...,
```

but a later coordinate-invariance audit showed that this value was inflated by
the outer cusp truncation.  Stable refinements in a chart with compactly
clustered punctures give values near `1.29`.  Either value is below
`exp(0.616)=1.851...`, so the one-branch lift is ruled out by the standard CDT
criterion independently of which numerical estimate is closer to the truth.

## 4. Multiple integrated branches

One can try primitives

```text
P_R(z)=integral_0^z R(t)(F(t)G(t)-c)/(t-a) dt
```

for rational kernels `R` regular at `a`.  They keep the same finite
singularity set.  If `k` such primitives are independent and each has one
added `n`, the total number of functions is `m=4+k`.  Direct evaluation of the
CDT formula gives:

```text
k     tau_total      log R - tau_total
1      0.61600          -0.18379
20     0.59166          -0.15945
40     0.49170          -0.05949
60     0.44483          -0.01262
70     0.42953          +0.00268
80     0.41737          +0.01484
```

Thus roughly seventy same-type one-integration classes would be needed merely
to make the positivity denominator nonzero.  The precise de Rham calculation
actually supplies 41 ordinary classes in a better filtration.  Together with
the conditional class this gives a 46-function array of cost `0.417832...`, as
worked out in `DE-RHAM-AMPLIFICATION.md`; the refined analytic radius still
falls short.

## 5. Remaining viable refinement

The construction isolates the next concrete target.  It must do at least one
of the following:

1. prove that the conditional primitive has a smaller principal denominator
   rate than `3/(2d)` because of the vanishing at `a`;
2. add many independent algebraic or pure holonomic functions of zero or very
   small LCM rate without shrinking the analytic map through an `A^n` scaling;
3. find a family with a larger corrected analytic radius while retaining the
   same residue cancellation; or
4. use a second-fiber/vanishing filtration which charges the primitive more
   cheaply than the current integrated holonomy template.

The first item is the most arithmetic and testable: it asks for prime-by-prime
congruences in the coefficients of `(FG-c)/(z-a)` that are not visible in the
separate upper bounds for `FG` and the integration factor.
