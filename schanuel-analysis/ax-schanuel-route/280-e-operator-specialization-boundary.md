# E-operators and the transcendental-specialization boundary

## 1. What the 2026 E-function theorem gives

Adamczewski--Faverjon treat a fixed vector of `E`-functions satisfying a
fixed differential system over `Qbar(z)` and specialize at a nonzero
algebraic point.  Their preparation matrix includes the full space of
functional algebraic relations as fixed rows and uses Padé rows only for
the genuinely small directions.  The resulting alternative is

```text
P(f_1(alpha),...,f_r(alpha))=0
or
|P(f_1(alpha),...,f_r(alpha))| >= H^(-C d^t),              (1.1)
```

where `t` is the functional transcendence degree of the fixed system.
This is precisely the right architecture for avoiding redundant Padé
directions.

## 2. Why it does not specialize the cylinder

In the cylinder branch the relevant value is

```text
(exp(a_1 alpha),...,exp(a_m alpha))                        (2.1)
```

at a hypothetical **transcendental** `alpha`.  The E-functions
`exp(a_i z)` form a fixed system, but Theorem (1.1) requires the
specialization point to be algebraic.  Replacing `alpha` by the algebraic
Padé/Khovanskii roots of note 276 introduces growing degree and loses the
normalized local gain.

Kirby's reduction in note 275 does not repair this: an exponentially
algebraic number is an isolated zero of integer exponential polynomials,
but it is not known to be a value of an E-function at an algebraic point.
Even the solutions of `exp(x)=x` illustrate the distinction.

## 3. The growing-system obstruction

The toric auxiliary of degree `V` contains

```text
R_V=(2V+1)^m                                               (3.1)
```

exponential frequencies.  Treating them as coordinates of one E-function
system makes both the system rank and the functional relation degree grow
with `V`.  The constants and the exponent `d^t` in (1.1) are allowed to
depend on the fixed system and do not give the linear-in-`V,T` uniformity
required by note 253.  Therefore the theorem cannot be applied as a black
box to the full auxiliary packet.

## 4. Valid transfer

The reusable part is the preparation-matrix principle:

```text
insert all fixed functional/geometric relations first;
apply Pade rows only to a complementary quotient.          (4.1)
```

In the present route, the fixed relations are the Rees/Spencer resolution
of `Y`, and the complementary quotient is the diagonal-anchor
observability module.  Notes 250--253 implement the geometric analogue of
(4.1).  What remains absent is a specialization theorem at the isolated
transcendental point with constants uniform in the growing Laurent packet.

Thus E-operator arithmetic explains the correct organization of the proof,
but it does not supply the missing arithmetic strictness.

## Reference

B. Adamczewski and C. Faverjon, *The Siegel--Shidlovskii Method Revisited*,
arXiv:2611.02907, especially Theorem 1.1 and the preparation-matrix proof.

