# The first missing triangle direction is exactly the endpoint Pascal jet

Status: the page-four failure of the old Ferrers triangle coordinates is
resolved exactly.  On the `n=4`, `b=1` diagonal, the apparent extra half
direction is the three-term jet `(1,2,1)` coming from the finite endpoint
factor `(1+x)^2`.  Quotienting this true triangular jet leaves precisely
the weighted-Pascal half vector `(1,-3,-2)`.  The identity is independent
of the ambient page and holds at `s=4,5` over two good primes.  At `n=5`
an additional radial/cutoff direction remains, so this is the first step
of the general triangular-jet construction, not its completion.

## 1. The deficient old chart

At shell distance `n=4`, the predicted dimension is

\[
 4+\left\lceil{4\over2}\right\rceil=6.
\]

For both `s=4` and `s=5`, the old Ferrers coordinate set has rank five.
Its four proposed triangle coordinates have projection rank only three.
After zeroing those coordinates, the residual space therefore has
dimension three rather than the expected half dimension two.

This does not mean that the shell contains an extra half generator.  It
means that one actual triangular direction was not a coordinate vector in
the old chart.

## 2. The two vectors on the `b=1` diagonal

Put

\[
 J=B+s.
\]

On the diagonal `d-q=5-(J-2)`, the residual projection has rank two.  In a
normalized basis its two rows are

\[
 A=e_{(J-4,3)}+4e_{(J-1,6)}+3e_{(J,7)},                       \tag{1}
\]

\[
 T=e_{(J-2,5)}+2e_{(J-1,6)}+e_{(J,7)}.                       \tag{2}
\]

The second row has coefficients

\[
 \boxed{(1,2,1),}                                             \tag{3}
\]

so it is exactly the finite endpoint-Pascal factor

\[
 (1+x)^2=1+2x+x^2.                                            \tag{4}
\]

It is the missing fourth triangular jet.

## 3. The half vector after the correct quotient

Eliminating the jet (2) from (1) gives

\[
\begin{aligned}
 A-3T
 &=e_{(J-4,3)}-3e_{(J-2,5)}-2e_{(J-1,6)}.       \tag{5}
\end{aligned}
\]

The current endpoint `(J,7)` cancels.  The remaining coefficients are

\[
 \boxed{(1,-3,-2),}                                           \tag{6}
\]

exactly the depth-one weighted-Pascal quadratic component already found
at `n=3`.

Thus the correct order of operations is forced by the actual shell:

\[
 \text{actual shell}
 \longrightarrow \text{quotient by the }(1+x)^2\text{ jet}
 \longrightarrow \text{weighted-Pascal half component}.       \tag{7}
\]

This is the finite-dimensional realization of the analytic endpoint
factorization

\[
 K(x,y)=(1+x)^2{e^y-1\over y}.                                 \tag{8}
\]

The old chart failed because it tried to select the half component before
including the full finite factor in the triangular subspace.

## 4. Independence of the ambient page

For `s=4`, the relevant rows are

\[
 (29,3),\ (31,5),\ (32,6),\ (33,7).
\]

For `s=5,n=4`, they translate to

\[
 (42,3),\ (44,5),\ (45,6),\ (46,7).
\]

The coefficients in (1)--(6) are unchanged.  Checks modulo `1000003`
and `1000033` agree.  Hence this is a shell-local endpoint identity, not a
small-page accident.

## 5. What remains at distance five

At `s=n=5`, the residual after the old triangle coordinates has dimension
five.  The `b=1` diagonal has rank three, consistent with more than one
finite Pascal jet before its half quotient.  In addition the actual shell
has a missing pivot

\[
 (42,5),\qquad d-q=-37,                                      \tag{9}
\]

between the predicted half diagonals `-38` and `-36`.  This direction is
not explained by a same-diagonal `(1+x)^2` jet; it is the first radial
cutoff/virtual-Hermite correction.

Therefore (3)--(7) solve the first coordinate failure but do not justify
the old component chart for all `n`.  A general construction must combine
the endpoint-Pascal jets with the radial `T` filtration before taking the
reciprocal-factorial quotient.

## 6. Verification

Run

```text
python tools/check-distance-four-pascal-jet.py 4 5
```

The checker reconstructs the actual shell quotients, identifies (2), and
verifies (5) over two primes.
