# The zero-dimensional arithmetic Ax--Schanuel core

## 1. The isolated atypical intersection

Let

```text
Gamma_exp={(z,exp z):z in C^n} subset G_a^n x G_m^n.
```

If `z_1,...,z_n` are `Q`-linearly independent and

```text
d=trdeg_Qbar Qbar(z,exp z)<n,
```

their algebraic locus `W` over `Qbar` has dimension `d` and contains the
isolated graph point `(z,exp z)`.  The expected intersection dimension is

```text
dim W + dim Gamma_exp - 2n = d-n<0,                        (1.1)
```

whereas the actual local component has dimension zero.  Its excess is

```text
delta_geom=n-d>0.                                         (1.2)
```

Thus a numerical Schanuel counterexample is exactly a zero-dimensional
arithmetic atypical intersection of the exponential graph.

## 2. Why differential Ax--Schanuel stops here

Differential Ax--Schanuel measures differential rank over the field of
constants.  At a numerical point all coordinates are constants, so the
differential rank is zero and the theorem supplies no lower bound over
`Qbar`.  Positive-dimensional analytic components can force a weakly
special locus; an isolated point cannot be moved by this argument.

Equivalently, existing Ax--Schanuel controls functional transcendence,
while (1.2) asks for an arithmetic Ax--Schanuel theorem whose constants are
`Qbar`, not all of `C`.  This is not a technical endpoint: excluding all
such isolated intersections is Schanuel's conjecture itself.

## 3. Kirby's essential-counterexample reduction

Jonathan Kirby proves that every counterexample contains an **essential**
counterexample in its `Q`-linear span and that every essential
counterexample lies in

```text
ecl^C(emptyset),                                          (3.1)
```

the exponential algebraic closure of the empty set.  Consequently every
essential counterexample is part of a solution of a square system of
integer exponential polynomials

```text
f_1(x)=...=f_s(x)=0,       det(partial f_i/partial x_j)!=0. (3.2)
```

The nonzero Jacobian makes the solution analytically isolated.  Since
there are only countably many such isolated solutions, there are only
countably many essential counterexamples.

This gives the genuine reduction

```text
Schanuel for all tuples
  <=> Schanuel for tuples contained in ecl^C(emptyset).    (3.3)
```

The reverse implication uses the fact that every counterexample contains
an essential one.

## 4. What the Jacobian does and does not provide

For a fixed hypothetical counterexample, (3.2) supplies a fixed local
condition number.  Hence any sufficiently accurate approximation to the
exponential functions in the system produces a nearby approximate or
algebraic solution, with error changed only by a fixed multiplicative
constant.  This is useful because asymptotic constants may depend on the
fixed Khovanskii system.

But isolation alone is not an arithmetic smallness theorem.  For example,
every solution of

```text
exp(x)=x
```

is a nonsingular Khovanskii zero (the derivative is `x-1`) and has
predimension zero, not a contradiction.  The Jacobian supplies local
invertibility but no height, denominator, bounded-degree, or conjugate
control.  It therefore cannot by itself repair the factorial conservation
in notes 269 and 271.

## 5. Revised arithmetic target

Because of (3.3), it is enough to prove an arithmetic isolation theorem for
each fixed integer Khovanskii system: algebraic approximations to an
isolated solution must either

1. have a strict height-versus-distance exponent beyond the universal
   Padé/confluent content;
2. have uniformly bounded algebraic degree; or
3. approximate a positive proportion of their conjugates simultaneously.

Note 276 audits the most direct construction, obtained by replacing every
exponential in (3.2) by a Padé approximant.

## References

J. Kirby, *Exponential algebraicity in exponential fields*,
arXiv:0810.4285, especially Definition 3.1 and Proposition 7.2.

