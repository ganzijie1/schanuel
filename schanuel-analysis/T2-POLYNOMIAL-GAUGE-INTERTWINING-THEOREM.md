# T2 polynomial-gauge intertwining theorem

Date: 2026-11-26

## Method: do not expand the inverse

Let the operator after the verified second shear be

```text
B(e)=eA+C+e^-1D+O(e^-2),
rank(A)=4, tr(A)=-12.
```

To test whether a polynomial gauge lowers it to a bounded rational operator
`H(e)`, use the exact intertwining identity

```text
B(e)G(e)=G(e-2)H(e).                           (1)
```

This avoids expansion of `G(e-2)^-1`, works for every nilpotency index, and
keeps each comparison linear until the first unknown target coefficient.

## Universal single-coefficient no-go

For `G(e)=I+eY` and `H(e)=H0+O(e^-1)`, the two highest coefficients of (1)
give

```text
AY=0,
A+CY=YH0.
```

The first identity implies `im(Y) subset ker(A)`.  Applying `A` to the
second eliminates the unknown `H0`:

```text
ACY=-A^2.                                      (2)
```

For the actual extracted `A,C`, the complete rational system consisting of
`AY=0` and (2) has coefficient/augmented ranks

```text
50 / 51.
```

It is inconsistent.  Therefore no gauge of the form `I+eY` can lower the
operator to order zero.  This includes arbitrary nilpotency index and even
non-nilpotent `Y` whenever the rational inverse exists.  It strictly extends
the square-zero trace obstruction.

## Two-coefficient frontier

For

```text
G(e)=I+eY1+e^2Y2,
```

the two highest necessary equations become

```text
AY2=0,
A^2Y1+ACY2=0.                                  (3)
```

The 200-variable system (3) has rank 60 and nullity 140.  Its projection to
`Y2` has dimension 60, exactly the dimension of matrices whose columns lie
in `ker(A)`.  Hence the single-coefficient contradiction does not extend to
degree two.

As a calibrated witness, take `Y2` to be a rank-six projection onto
`ker(A)` and choose the canonical particular `Y1` solving (3).  Then

```text
det(I+eY1+e^2Y2)=(e^2+1)^6,
```

so this candidate is invertible for every real `e` and passes the two
highest recursions.  At the next coefficient, however, its residual has

```text
rank(A times residual)=4,
```

and therefore does not lie in the required image of `Y2`.  This canonical
candidate fails; the remaining 140-dimensional degree-two family is not
classified.

## Transferable paradigm and boundary

The reusable method is: replace inverse expansion by a shifted
intertwining identity; compare the highest coefficient; convert image
containment into an annihilator equation; only then solve the residual
low-dimensional nonlinear problem.  It simultaneously handles all
nilpotency indices and exposes the first degree at which an obstruction
genuinely disappears.

This theorem excludes all single-coefficient gauges but not all quadratic
or multicoefficient polynomial gauges.  It gives no convergent or sectorial
frame, no actual 45-dimensional weighted metric, and no cap or all-`B`
estimate.  It has no direct Schanuel conclusion.

The exact checker is
`computations/t2_joint_polynomial_gauge_intertwining.py`.
