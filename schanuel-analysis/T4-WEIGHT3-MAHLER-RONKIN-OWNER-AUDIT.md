# T4 weight-three Mahler--Ronkin owner audit

## 0. Verdict

Mahler measure and Ronkin convexity produce a genuine rank-two real Hessian
for the two logarithmic labels, but the smallest examples do **not** produce
the missing rank-two arithmetic owner.

There are three distinct outcomes.

1. The trinomial

   ```text
   1 + 2^s X + 3^t Y
   ```

   has an exact positive-definite `2 x 2` Hessian at `(s,t)=(0,0)`.
   Thus the failure is not a covariance rank defect.  However, a three-term
   simplex in two variables has no coefficient moduli after torus rescaling;
   its special Mahler value is a dilogarithmic, weight-two regulator value.

2. The four-term weight-three point

   ```text
   1 + X + Y + Z
   ```

   has Smyth's value `7*zeta(3)/(2*pi^2)`, but it lies on the contour of the
   hyperplane amoeba.  Its diagonal Ronkin Hessian diverges logarithmically.
   The weight-three value therefore does not carry a finite quadratic
   terminal at the symmetric point.

3. Moving to the integral nonsingular point

   ```text
   1 + 2 X + 3 Y + Z
   ```

   gives a finite, positive-definite Hessian, computed below by complete
   elliptic integrals.  But every four-term simplex family in three variables
   is algebraically isotrivial: coefficient changes are absorbed by scaling
   the polynomial and the three torus variables.  The rank-two Hessian records
   motion of the integration torus, not two independent motivic owners.

Consequently this route does not yet supply

```text
lambda_min(c^t q3 c) > C3^2.
```

It supplies a useful analytic metric and a sharp minimum-support theorem:
a three-variable Laurent family needs at least **six** monomials before its
coefficient quotient can even have two independent algebraic moduli.

## 1. Ronkin and coefficient parameters

For a Laurent polynomial `P` in `n` variables, write

```text
N_P(x) = integral_(T^n) log |P(exp(x_1+i theta_1),...,exp(x_n+i theta_n))| dtheta.
```

Then `m(P)=N_P(0)`.  Lundqvist records explicitly that

```text
N_(1+X_1+...+X_n)(x)
  = m(1+exp(x_1)X_1+...+exp(x_n)X_n).
```

Ronkin functions are convex and affine on components of the amoeba
complement.  Convexity only proves positive semidefiniteness.  Rank,
finiteness at the contour, and arithmetic ownership must be checked
separately.

## 2. Two and three terms

For two terms Jensen gives

```text
m(1+exp(u)X) = max(0,u).
```

Its Hessian is zero away from `u=0` and is not a finite classical Hessian at
the wall.

For the trinomial put

```text
F(u,v) = m(1+exp(u)X+exp(v)Y).
```

Inside the triangle chamber, the two first derivatives are the corresponding
triangle angles divided by `pi`.  Differentiating the cosine law at the
equilateral point gives

```text
H_uv F(0,0) = 1/(pi*sqrt(3)) [[ 2,-1],
                              [-1, 2]].
```

Hence

```text
det H_uv = 1/pi^2,
eigenvalues = 1/(pi*sqrt(3)), sqrt(3)/pi.
```

For `u=s log 2`, `v=t log 3`, let `D=diag(log 2,log 3)`.  Then

```text
H_st = D H_uv D,
det H_st = (log 2 log 3)^2/pi^2 > 0.
```

This exactly refutes a blanket claim that a minimal Mahler/Ronkin construction
must be rank one.  Nevertheless its support is an affine simplex.  The map

```text
X' = exp(u) X,  Y' = exp(v) Y
```

identifies every algebraic hypersurface in the family with `1+X'+Y'=0`.
The two real directions move the compact integration cycle.  They do not
give two coefficient-moduli directions of the motive.

Smyth's value

```text
m(1+X+Y) = 3*sqrt(3)/(4*pi) L(chi_-3,2)
```

also has weight two, whereas the open T4 terminal is weight three.

## 3. The symmetric weight-three point is singular

Smyth proved

```text
m(1+X+Y+Z) = 7*zeta(3)/(2*pi^2).
```

This is the right transcendental weight, but not the right differential
regularity.  Lundqvist's exact diagonal-Hessian formula uses

```text
A=(1+exp(x))^2, B=(exp(y)+exp(u))^2,
C=(1-exp(x))^2, D=(exp(y)-exp(u))^2.
```

At `(x,y,u)=(0,0,0)` these roots are

```text
(A,B,C,D)=(4,4,0,0).
```

The diagonal integral therefore contains

```text
2/pi^2 integral_0^4 ds/[s(4-s)].
```

With both endpoints truncated by `epsilon`, this equals

```text
1/pi^2 log((4-epsilon)/epsilon),
```

which tends to `+infinity`.  Equivalently, on Smyth's paired ray

```text
m(1+X+aY+aZ)
 = 2/pi^2 (Li_3(a)-Li_3(-a)),  0<a<1,
```

the second logarithmic derivative is

```text
2/pi^2 log((1+a)/(1-a)),
```

again divergent as `a -> 1-`.  Thus the `zeta(3)` evaluation is not a finite
rank-two polarization at its most canonical integral point.

## 4. Exact nonsingular Hessian at `1+2X+3Y+Z`

Set `x=log 2`, `y=log 3`, `u=0`.  The four branch points in Lundqvist's
integral are

```text
16 > 9 > 4 > 1.
```

Write

```text
k^2 = 25/32,
K = K(k),
Pi_1 = Pi(5/8,k),
Pi_2 = Pi(5/32,k).
```

The Hessian with respect to `(x,y)` is exactly

```text
H_xx = 4 K/(pi^2 sqrt(6)),
H_yy = 9 K/(pi^2 sqrt(6)),
H_xy = -(36 K + 3 Pi_1 - 18 Pi_2)/(4 pi^2 sqrt(6)).
```

High-precision evaluation gives

```text
H_xx =  0.3667510336289194...
H_xy = -0.4918581616672653...
H_yy =  0.8251898256650687...
det H = 0.06071477030403008... > 0.
```

After the label substitution `(x,y)=(s log 2,t log 3)`, the eigenvalues are

```text
0.03084796344834364...,
1.1413206785758567....
```

This is a strong real analytic rank-two metric.  It is not yet an arithmetic
terminal: its entries are elliptic periods, not an integral `Q(3)`-valued
form on the two-label lattice, and no comparison with the normalized T4 loss
constant `C3` has been proved.

## 5. Exact owner-dimension obstruction

Let the exponent support have `m` terms and affine rank `n`.  Coefficients
live in `(G_m)^m`.  One common polynomial scaling and the `n` torus-variable
scalings remove `n+1` dimensions.  Therefore the coefficient-moduli dimension
is at most

```text
m-(n+1).
```

This gives the following table.

| support | variables | coefficient owner dimension |
|---|---:|---:|
| two-term segment | 1 | 0 |
| three-term triangle | 2 | 0 |
| four-term tetrahedron | 3 | 0 |
| four-term square circuit | 2 | 1 |
| five terms in three variables | 3 | 1 |
| six terms in three variables | 3 | 2 |

For example,

```text
1 + A X + B Y + C XY
```

has only the circuit invariant `lambda=C/(AB)` after `X'=AX`, `Y'=BY`.
Even if a two-parameter Ronkin Hessian is nonsingular, its algebraic owner
varies in at most one direction; the other direction is cycle motion.

The four-term simplex `1+A X+B Y+Z` is even more rigid: it has no coefficient
modulus.  Hence its positive Hessian cannot be interpreted as two new
independent motivic regulator directions.

For a weight-three three-variable construction, six monomials are therefore
the first support size at which a rank-two coefficient owner is dimensionally
possible.  This is necessary, not sufficient: one still needs two integral
higher-regulator classes and a positive pairing.

## 6. Integral and all-place cost

For integer `s,t>=0`,

```text
P_(s,t)=1+2^s X+3^t Y+Z
```

is primitive integral.  Its nonarchimedean logarithmic Mahler measure is the
logarithm of the Gauss norm, hence is zero at every finite place because two
coefficients are units and all coefficients are integral.  Its prime support
is only `{2,3}` and there is no coefficient denominator.

For arbitrary integer `s,t`, the finite-place contributions are

```text
m_2(P_(s,t)) = max(0,-s) log 2,
m_3(P_(s,t)) = max(0,-t) log 3,
m_p(P_(s,t)) = 0 for p not in {2,3}.
```

The projective coefficient height is

```text
h([1:2^s:3^t:1])
 = max(0,s log 2,t log 3)
   + max(0,-s)log 2 + max(0,-t)log 3.
```

At `(s,t)=(1,1)` it is `log 3`.

There is nevertheless an arithmetic-jet problem.  Integer parameters form a
discrete lattice, while differentiating the Ronkin function uses real local
deformations.  Rational increments introduce `2^(1/q)` and `3^(1/q)`; the
degrees of the required number fields grow with `q`.  Thus the analytic
Hessian is not presently realized on a fixed integral arithmetic family with
uniform denominator and discriminant control.

## 7. Motivic/regulator and theta/Roy attachment

The literature confirms that Mahler measures can be regulator periods:
Deninger relates suitable multivariable Mahler measures to Deligne periods
and higher regulators.  More recently Brunault proves that
`m((1+X)(1+Y)+Z)` is related to an elliptic `L(E,3)` value using `K_4`
classes on modular curves.  These are genuine weight-three suppliers, but
they do not provide the missing object here:

1. the four-term hyperplane family is coefficient-isotrivial;
2. the symmetric `zeta(3)` point has a divergent Hessian;
3. the known elliptic example has only one essential coefficient modulus;
4. no theorem identifies a rank-two Ronkin Hessian with an integral
   regulator pairing on two independent weight-three classes;
5. no theorem attaches this Hessian to the current theta lift or Roy box
   while preserving its least eigenvalue and charging support, height,
   discriminant and denominator costs.

Therefore the correct status is

```text
ARCHIMEDEAN_RANK_TWO_METRIC: YES
FINITE_AT_SYMMETRIC_ZETA3_POINT: NO
INDEPENDENT_RANK_TWO_MOTIVIC_OWNER: NOT_SUPPLIED
INTEGRAL_FIXED_FIELD_JET: NOT_SUPPLIED
THETA_ROY_ATTACHMENT: NOT_SUPPLIED
SCHANUEL_PROVED: FALSE
```

## 8. Next viable Mahler target

The next honest search space is not another four-term polynomial.  It is a
three-variable, at-least-six-term Laurent family whose support has two
independent circuit invariants.  A successful packet would have to prove all
of the following simultaneously:

```text
rank(coefficient quotient) >= 2,
two independent integral weight-three regulator classes,
finite positive-definite height/Ronkin comparison form,
fixed-field or uniformly controlled arithmetic jets,
theta/Roy attachment with total normalized gain > 1.
```

Until those statements are supplied, Ronkin strict convexity is evidence for
an analytic mechanism, not a Schanuel terminal.

## 9. Reproducibility

Run

```text
python computations/check_t4_weight3_mahler_ronkin_owner.py
```

The checker verifies the exact trinomial Hessian, the logarithmic divergence
at the symmetric four-term point, the exact elliptic parameters at
`1+2X+3Y+Z`, the positive numerical determinant/eigenvalues, and the support
dimension counts.

## 10. Primary sources

1. C. J. Smyth, *On measures of polynomials in several variables*, Bull.
   Austral. Math. Soc. 23 (1981), 49--63.
   `https://doi.org/10.1017/S0004972700006894`
2. J. Lundqvist, *An explicit calculation of the Ronkin function*, Ann. Fac.
   Sci. Toulouse 24 (2015), 227--250.
   `https://arxiv.org/abs/1306.6249`
3. M. Forsberg, M. Passare, A. Tsikh, *Laurent determinants and arrangements
   of hyperplane amoebas*, Adv. Math. 151 (2000), 45--70.
   `https://doi.org/10.1006/aima.1999.1856`
4. C. Deninger, *Deligne periods of mixed motives, K-theory and the entropy
   of certain Z^n-actions*, J. Amer. Math. Soc. 10 (1997), 259--281.
   `https://doi.org/10.1090/S0894-0347-97-00228-2`
5. F. Brunault, *On the Mahler measure of (1+x)(1+y)+z*.
   `https://arxiv.org/abs/2305.02992`
6. F. Brunault, W. Zudilin, *Modular regulators and multiple Eisenstein
   values*.
   `https://arxiv.org/abs/2303.15554`
