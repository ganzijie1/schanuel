# 707. Constant terminal logarithms are impossible

## Proposition

Let `c` be algebraic over `Qbar` and suppose `exp(c)` is algebraic. Then

```text
c=0.
```

### Proof

If `c!=0`, Lindemann--Weierstrass says `exp(c)` is transcendental, a
contradiction. Hence `c=0`. QED.

## Consequence for the minimal defect

In Note 685 the terminal element satisfies

```text
c in F_b^alg,       exp(c) in F_b^alg,
```

and is Q-linearly new modulo `F_b+ker(exp)`. If the algebraic extension were
constant over `Qbar`, the proposition would force `c=0`, which is not Q-new.
Therefore every surviving isolated terminal defect is genuinely nonconstant
over the lower exponential field. It is a nonlinear algebraic function on the
lower field together with an algebraic exponential value at the selected
fibre.

This removes the apparent possibility that the unresolved target is merely a
new algebraic logarithm of a fixed algebraic number. That fixed-number case is
already covered by Lindemann--Weierstrass; the remaining problem is strictly a
relative fixed-fibre specialization problem.

## Route implication

Any attempted arithmetic functional can restrict its search to nonconstant
algebraic terminal covers of the lower exponential locus. A construction that
only handles constant 1-motives, or only invokes ordinary Lindemann, cannot
close the remaining AFT(q0) target.
