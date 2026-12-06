# 714. The `log 2, log 3` arithmetic baseline

Take

```text
x_1 = log 2,   x_2 = log 3.
```

Unique factorization gives Q-linear independence of `x_1,x_2`: a rational
relation would exponentiate to `2^a 3^b=1`, hence `a=b=0`.

Baker's theorem gives the stronger *linear* conclusion that

```text
1, log 2, log 3
```

are linearly independent over `Qbar`.  It does not give algebraic independence
of `log 2` and `log 3`, nor does it rule out an algebraic relation such as
`P(log 2,log 3)=0` of degree at least two.  That two-logarithm algebraic
independence statement is a genuine n=2 Schanuel consequence and remains
open.

## Consequence for the Ax--Schanuel route

The pair `(log 2,log 3)` is the smallest concrete instance of the selected
fixed-fibre problem.  Any AFT construction that excludes the terminal
configuration

```text
log 2 in Qbar(log 3)^alg
```

while preserving the branch and the algebraic exponential values would already
prove algebraic independence of these two logarithms.  Conversely, a proof
using only Baker's linear-form estimates cannot close this endpoint.

This is why the current target is stated in terms of the exponential-compatible
cotangent functional and its arithmetic return square, rather than another
linear Hermite--Padé estimate.

## References

See Baker's theorem as summarized in the London Mathematical Society survey
on Baker's work and Waldschmidt's notes on linear independence of logarithms.
