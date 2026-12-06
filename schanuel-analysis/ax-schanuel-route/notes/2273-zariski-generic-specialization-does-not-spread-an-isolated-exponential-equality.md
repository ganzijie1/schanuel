# Zariski-generic specialization does not spread an isolated exponential equality

Let `p=(a,y)`, `y=e^a`, be the `Qbar`-generic point of its algebraic locus
`W`, and let `B` be the `Qbar`-closure of `y` in `G_m^n`. One may view a
dominant component of `W -> B` as an algebraic family of possible logarithm
coordinates over the function field `Qbar(B)`.

It is tempting to replace the arbitrary complex numbers `y_i` by the
universal coordinates of `B`, treat the resulting objects as Kummer motives
over a function field, and apply functional Ax--Schanuel. This step is not
valid for an isolated intersection.

On a local algebraic branch of `W -> B`, write the logarithmic coordinates
as algebraic functions `x=x(t)`. At the selected complex generic point `t_0`
we know
\[
 \exp(x(t_0))=t_0.
\]
Nothing implies
\[
 \exp(x(t))=t
\]
on a neighbourhood of `t_0`. The left-minus-right side is analytic but not
algebraic over `Qbar(B)`, so vanishing at a point that is Zariski generic over
`Qbar` does not invoke the algebraic generic-point principle. Its zero may be
isolated and transcendental. That isolated zero is exactly the configuration
the proof is trying to exclude.

Likewise, specializing `t` to algebraic points produces algebraic points of
the algebraic family `W`, but it does not preserve the exponential equation.
Thus one cannot reduce an arbitrary minimal counterexample to logarithms of
algebraic numbers by Zariski density of algebraic specializations.

Functional Ax--Schanuel applies if the exponential equality holds along a
positive-dimensional analytic germ. The affine-constant analysis of Notes
2266--2269 then becomes relevant. In the isolated case, passing to the
function field silently inserts the missing positive-dimensional germ and is
circular.

Any valid specialization argument must therefore provide an additional
arithmetic principle controlling isolated zeros under specialization—for
example a height/nonvanishing theorem or a period-torsor comparison. Plain
spreading out of the algebraic locus is insufficient.
