# Relative Schanuel theorem excludes the linear terminal case

## Input theorem

Bays--Kirby--Wilkie prove the following relative inequality in any
exponential field.  If `C` is ecl-closed and `lambda` is exponentially
algebraically independent over `C`, then for every `z`:

    td(exp(z) / C, lambda)
      + ldim_{Q(lambda)}(z / ker)
      - ldim_Q(z / ker) >= 0.

This is a genuine consequence of Ax's differential theorem plus the
pregeometry of exponential algebraicity; it is weaker than the full Schanuel
conjecture but applies over arbitrary exponential fields.

## Application to a terminal defect

Take `z=c` and suppose the lower field is algebraic over `C(lambda)`.  If

    exp(c) in C(lambda)^alg,
    ldim_Q(c / ker) = 1,
    ldim_{Q(lambda)}(c / ker) = 0,

then the left side of the relative inequality is `-1`, a contradiction.

Therefore every terminal negative extension from Note 685 must avoid this
linear configuration: after choosing an ecl-independent parameter basis for
the lower field, the new logarithm `c` must remain linearly independent even
over `Q(lambda)`.

## What remains

The theorem does not exclude a nonlinear algebraic dependence of `c` over
`C(lambda)`.  In that case both linear dimensions can be one, and the
inequality is compatible with `td(exp(c)/C,lambda)=0`.  The residual terminal
problem is therefore a genuinely nonlinear algebraic logarithm extension, not
merely a missing linear relation.

This sharply narrows the arithmetic target for the period-torsor/Jacobian
construction: it only needs to detect nonlinear terminal algebraicity after
the BKW relative-linear cases have been removed.

## Status

`PROVED REDUCTION`: BKW relative Schanuel excludes the `Q(lambda)`-linear
terminal case.

`OPEN`: nonlinear algebraic terminal extensions over an ecl-closed base.
