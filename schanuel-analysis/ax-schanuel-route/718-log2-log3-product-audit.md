# 718. Audit of the `log 2 * log 3` test case

Let

```text
x = log 2,   y = log 3.
```

The elementary multiplicative-independence argument proves that `x,y` are
`Q`-linearly independent.  Baker's theorem strengthens this to the
`Qbar`-linear independence of `1,x,y`.  Neither statement controls the
quadratic monomial `xy`.

In particular, the implication

```text
xy in Q  ==>  a contradiction
```

does not follow from a nonzero linear form in `1,x,y`: the assumption is a
degree-two relation, not a linear relation.  The same obstruction remains
after the standard four- or six-exponentials setup.  Those theorems require a
carefully chosen grid of *linear* forms and give information about individual
exponentials; the hypothesis `xy in Q` does not by itself supply the missing
linear independence of the other logarithmic combinations.

Thus this test is a useful arithmetic return gate for the Ax--Schanuel route,
but not a shortcut around its nonlinear fixed-fibre step.  Current lecture
notes explicitly record that even the transcendence of `log(2) log(3)` is
unknown; algebraic independence of `log 2, log 3` is the corresponding
two-variable Schanuel consequence.

## Status labels

- `THEOREM`: `1,log 2,log 3` are linearly independent over `Qbar`.
- `REDUCTION`: a proof of algebraic independence of `log 2,log 3` proves the
  n=2 logarithmic Schanuel instance.
- `BARRIER`: Baker, four exponentials, and six exponentials do not by
  themselves turn a rational product into a forbidden linear form.
- `TARGET`: construct the exponential-compatible cotangent functional and its
  arithmetic return square for this fixed fibre.

## References

- Evertse's transcendence notes state that it is not known whether
  `log(2) log(3)` is transcendental:
  <https://pub.math.leidenuniv.nl/~evertsejh/dio14-4.pdf>.
- Waldschmidt's notes give the multiplicative-independence argument for
  `log(2)/log(3)` and the linear logarithm framework:
  <https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/AWSLecture1.pdf>.
