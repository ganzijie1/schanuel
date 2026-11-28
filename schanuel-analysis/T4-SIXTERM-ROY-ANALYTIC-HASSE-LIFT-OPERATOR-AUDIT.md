# T4 six-term Roy analytic Hasse-lift operator audit

Date: 2026-11-27

## 0. Verdict

For the principal thickening readout

```text
Theta_H(P)=sum_(a=0)^(H-1) f^a (D^aP)(V,3) mod f^H,
D=partial_Z+W partial_W,                                (0.1)
```

there is an exact same-column analytic identity, but it uses **ordinary**
derivatives.  Put `y=log 3` and

```text
q_P(t)=P(y+t,3 exp(t)).                                (0.2)
```

Then the chain rule gives

```text
ev_(V=y)([f^k]Theta_H(P))
 =(D^kP)(y,3)=q_P^(k)(0).                              (0.3)
```

The proposed divided identity

```text
L Theta_H(P)=(q_P^(k)(0)/k!)_(0<=k<H)                 (0.4)
```

cannot be obtained from (0.1) by a `P`-independent integral based change for
`H>=3`.  On the full ordinary-jet packet the unique rational row change is

```text
F_H^(-1)=diag(1/0!,1/1!,...,1/(H-1)!).                (0.5)
```

Already for `P=W` and `k=2`, (0.1) gives `D^2W|_(y,3)=3`, whereas the
analytic divided derivative is `3/2`.  Every integral combination of the
integral ordinary values remains integral, so no integral `L` can produce
`3/2`.

Nor does the production Hasse operator repair this.  Production Hasse acts
on a different variable:

```text
h_a=lambda_3 partial_T^[a],
h_a(T^s)=binom(s,a)3^(s-a).                            (0.6)
```

On `P=W^s`, analytic divided orbit derivatives are

```text
q_P^(k)(0)/k!=3^s s^k/k!.                             (0.7)
```

The exact rational comparison is

```text
q_P^(k)(0)/k!
 =sum_(a=0)^k [S(k,a)a!3^a/k!] h_a(T^s),              (0.8)
```

where `S(k,a)` are Stirling numbers of the second kind.  At `k=2`, the
coefficients are `(3/2,9)` on `(h_1,h_2)`, so this comparison is again not
integral.  More importantly, (0.6) lowers production degree while (0.3)
differentiates the analytic orbit; they are not the same operator before
the rational comparison.

The correct minimal replacement is therefore:

1. retain the ordinary analytic rows in (0.3), which are exactly the rows
   controlled by Roy's jet halo;
2. use the ordinary Wronskian

   ```text
   det(q_P,Zq_P,...,Z^h q_P) derivatives
    =(product_(k=0)^h k!) q_P(0)^(h+1);               (0.9)
   ```

3. own the factorial lattice index `product k!` once, rather than declaring
   the rational divided rows integral.

At synchronized depth `h=N^(3/5+o(1))`,

```text
log product_(k=0)^h k!=O(h^2 log h)=N^(6/5+o(1))
 <N^(27/20),                                             (0.10)
```

with power margin `3/20`.  Thus the integral obstruction does not destroy
the analytic budget; it changes the accepted interface.

```text
THETA_COEFFICIENT_EQUALS_ORDINARY_ROY_JET:          TRUE
THETA_COEFFICIENT_EQUALS_DIVIDED_ROY_JET:           FALSE FOR k>=2
UNIQUE_RATIONAL_ORDINARY_TO_DIVIDED_CHANGE:         diag(1/k!)
INTEGRAL_BASED_ORDINARY_TO_DIVIDED_CHANGE:          IMPOSSIBLE FOR H>=3
PRODUCTION_HASSE_EQUALS_ANALYTIC_HASSE:              FALSE
EULER_DERIVATIVE_EQUALS_PRODUCTION_LOWERING:         FALSE
INTEGRAL_ALGEBRAIC_REPARAMETRIZATION_OF_ROY_FLOW:    IMPOSSIBLE AT ORDER 2
CORRECT_SAME_COLUMN_REPLACEMENT:                     ORDINARY JETS + FACTORIAL INDEX
FACTORIAL_COST_POWER:                                6/5 < 27/20
RELATION_CONORMAL_TOTALIZATION:                      STILL REQUIRED
SCHANUEL_PROVED:                                     FALSE
```

## 1. Four operators with different owners

The current files use the word "Hasse" for several constructions.  Their
types are:

| operator | owner | action |
|---|---|---|
| `D_an=d/dt` | holomorphic orbit (0.2) | `D_an^k q_P(0)=D^kP(y,3)` |
| `D=partial_Z+E`, `E=W partial_W` | raw auxiliary polynomial | ordinary invariant Roy jet |
| `partial_T^[k]` | production coefficient polynomial | `T^s -> binom(s,k)T^(s-k)` |
| `[f^k]` | normal/Rees thickening | extracts the declared `f^k` layer |

The first two agree by the analytic chain rule.  The last operator does not
differentiate `P`: in (0.1), its coefficient was *defined* to be the
ordinary jet `D^kP`.  Production lowering acts on a separate multiplier
degree and cannot be identified by reusing the letters `U`, `T`, or `f`.

The Euler component is also not a Hasse derivative.  On `W^j`,

```text
E^k(W^j)=j^k W^j,
binom(E,k)(W^j)=binom(j,k)W^j.                         (1.1)
```

Ordinary powers and binomial polynomials are related by Stirling transforms,
but `E^k/k!` is not an integral integer-valued polynomial in `E`; for
`j=1,k=2` its eigenvalue is `1/2`.

## 2. Uniqueness and the minimal counterexample

Restrict to the subspace spanned by

```text
1,W,W^2,...,W^(H-1).
```

At `(y,3)`, remove the harmless nonzero column factors `3^j`.  The ordinary
jet matrix and divided jet matrix are

```text
O_H[k,j]=j^k,
A_H[k,j]=j^k/k!.                                      (2.1)
```

The Vandermonde matrix `O_H` is invertible over `Q`.  Therefore any universal
row change satisfying `L O_H=A_H` is unique, and

```text
L=A_H O_H^(-1)=F_H^(-1).                              (2.2)
```

For `H>=3`, (2.2) contains `1/2`, so `L` is not in `Mat_H(Z)`, much less
`GL_H(Z)`.  Integral changes before and after (2.2) do not make the two
lattices equal: the ordinary-to-divided inclusion has Smith/index data

```text
F_H=diag(0!,1!,...,h!),
[L_div:L_ord]=product_(k=0)^h k!.                     (2.3)
```

The one-column witness `P=W` at order two is the smallest numerical form of
the same obstruction:

```text
(q,q',q'')(0)=(3,3,3),
(q,q',q''/2)(0)=(3,3,3/2).                            (2.4)
```

Thus the failure is not caused by relation descent, returned faces, or a
bad choice of basis.  It occurs in the raw relation-free polynomial packet.

## 3. Exact production-Hasse comparison on the multiplicative sector

For `P=W^s`, the production rows at `T=3` are (0.6).  Since

```text
s^k=sum_(a=0)^k S(k,a)(s)_a,
(s)_a=a! binom(s,a),                                  (3.1)
```

equation (0.8) follows after multiplying the `a`th production row by `3^a`
to restore the common factor `3^s`.

For ordinary analytic derivatives the denominator disappears:

```text
q_P^(k)(0)
 =sum_(a=0)^k S(k,a)a!3^a h_a(T^s).                  (3.2)

```

This matrix is integral and lower triangular, with diagonal `3^k`.  It is
not unimodular, and it only handles the pure multiplicative sector.  When
`Z`-dependence is restored, the analytic operator is

```text
D^k=(partial_Z+E)^k
 =sum_(b=0)^k binom(k,b)partial_Z^b E^(k-b).          (3.3)

```

An attachment then needs the corresponding mixed additive derivatives as
well.  Production lowering alone has discarded that data.

Equation (3.2) is the largest valid integral operator comparison exposed by
the present definitions.  It does not prove the formerly requested (0.4),
and it does not make the production Hasse rows into declared Roy rows on the
complete relation endpoint.

## 4. Why an integral variable substitution cannot remove the factorials

The analytic invariant flow is

```text
(Z,W) -> (Z+t,W exp(t)).                              (4.1)

```

Suppose an integral local parameter `u` made both coordinates integral to
second order.  Write

```text
t(u)=u+a u^2+O(u^3).                                  (4.2)

```

Integrality of the additive coordinate requires `a in Z`.  But

```text
exp(t(u))=1+u+(a+1/2)u^2+O(u^3),                     (4.3)
```

whose quadratic coefficient is then nonintegral.  Conversely, the standard
multiplicative parameter `u=exp(t)-1` makes `W exp(t)=W(1+u)` integral but

```text
t=log(1+u)=u-u^2/2+O(u^3)                            (4.4)

```

makes the additive coordinate nonintegral.  Hence there is no unit-linear
integral formal reparametrization of the simultaneous `G_a x G_m` Roy flow,
already modulo `u^3`.

The algebraic motion

```text
(Z,W)->(Z+u,W(1+u))                                   (4.5)

does have integral Hasse coefficients, but it is a different curve.  For
`P=W`, its second Hasse coefficient is zero, whereas the analytic divided
coefficient in (2.4) is `3/2`.  Using (4.5) therefore requires a full ambient
mixed-PD packet and cannot inherit one-dimensional Roy smallness.

## 5. Corrected `RoyAnalyticHasseLift`

The strongest literal identity furnished by the existing `Theta_H` is

```text
RoyAnalyticOrdinaryLift:
  for every selected raw column P_j and every 0<=k<H,
  ev_(V=y)([f^k]Theta_H(P_j))
    =D_an^k q_(P_j)(0).                               (5.1)
```

It is same-column and requires no Cauchy estimate: it is the chain rule.
Roy's hypothesis controls precisely these ordinary invariant jets on the
declared halo.

To use (5.1) on the relative-Rees cylinder, replace the divided-row demand
by one of the following equivalent, correctly owned choices.

1. **Ordinary-row choice.**  Keep (5.1).  The raw normal flag has factorial
   Smith diagonal `F_H`, and the analytic determinant has the factor
   `det F_H=product k!`.  Charge this once in the finite/metric ledger.
2. **Rational divided-row choice.**  Apply `F_H^(-1)` over `Q`.  Record its
   exact denominator lattice (2.3) at all primes `p<=h`; do not call it an
   integral based map.
3. **PD enlargement.**  Change the endpoint to a genuine divided-power
   envelope carrying ambient mixed PD operators.  This is integral but uses
   extra transverse rows not supplied by the Roy one-direction jet packet.

The first choice is the smallest and already fits the synchronized budget.
It does not solve the separate relation/conormal issue: (5.1) must still be
completed to a dual cocycle on the actual arbitrary-relation/four-face
endpoint.  What it removes is the impossible requirement that this
completion also be an integral ordinary-to-divided conjugacy.

## 6. Budget and determinant effect

Let `h=H-1=N^(3/5+o(1))`.  Barnes/Stirling summation gives

```text
log det F_H=sum_(k=0)^h log(k!)
 =1/2 h^2 log h-3/4 h^2+O(h log h).                  (6.1)
```

Thus its power exponent is `2*(3/5)=6/5`, below `u=27/20` by `3/20`.
The ordinary Wronskian factor in (0.9) is exactly this same determinant; it
must be owned once, not once as an analytic factor and again as a lattice
index.

The factor is positive at the complex place, so it does not weaken
nonvanishing.  For an upper smallness estimate,

```text
log |det Wr_ord|
 <=-(h+1)N^u+log det F_H+lower terms,                 (6.2)
```

and (6.1) is strictly lower order.  Consequently the corrected ordinary
lift preserves the full multiplicity amplification.

## 7. Reproduction

Run

```text
python computations/check_t4_sixterm_roy_analytic_hasse_lift_operator.py
```

The checker verifies the ordinary chain-rule matrices, uniqueness and
nonintegrality of (0.5), the `P=W` counterexample, the exact Stirling
comparison with production Hasse rows, the order-two reparametrization
obstruction and the synchronized exponent margin.

