# CDT holonomy route: exact obstruction for `log(2) log(3)`

## Imported audit

The `ganzijie1-schanuel` archive contains a detailed exact audit of the
Calegari--Dimitrov--Tang Apéry/Hadamard construction for a hypothetical
rationality of `log(2) log(3)`.  For the rational pair `(a,b)=(3,2)`, the
denominator growth after the required symmetrization is exactly

    lim_N log(D_N)/N = 4.

The universal-cover/conformal-radius estimate for the residual punctures gives

    log R <= 1.4598839219.

The CDT holonomy criterion requires a slope exceeding the maximal denominator
row sum `sigma_m=4`, so the existing construction is quantitatively
incompatible with its own analytic bound.

## Structural obstruction

Changing the linear combination inside the four-dimensional Hadamard tensor
space cannot make both the primary cusp and the adjacent cusp overconverge:
their connection constants differ by `i*pi`, and subtracting the two vanishing
conditions forces every coefficient to vanish.  Polynomial traces, norms, and
symmetric powers likewise remove the logarithmic coordinate under the two
reflection monodromies.

Thus the failure is not a missing numerical estimate.  The current local
system cannot supply a branch-labelled arithmetic jet certificate of the type
required by Notes 674--676.

## Consequence for the Ax--Schanuel programme

The CDT route can at most provide a candidate period comparison object; its
existing Hadamard/Kummer block fails the fixed-fibre AJR test already at the
first residual cusp.  To contribute to Schanuel, one would need a genuinely
new local system or a holonomic extension that changes both the monodromy
representation and the denominator slope, not another scalar normalization.

## Status

`IMPORTED EXACT NO-GO`: the existing CDT holonomy construction does not prove
the `log(2) log(3)` test and cannot be used as the missing AJR module.

`TARGET`: construct a new branch-rigidified local system with a nonzero
fixed-fibre comparison class.
