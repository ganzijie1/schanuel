# The all-order boundary cascade is a Pascal path array

Status: the coefficient polynomials controlling the repeated
`A_d/B_d` source-boundary cascade have a closed formula.  Their isolated
coefficient array is totally nonnegative by a planar Pascal-path
realization.  The full finite-wall convolution is not proved totally
nonnegative here: translated deficit copies can merge, and the Newton
change has signed Stirling coefficients.  To prove `AWT(s)` one must build
one enlarged network compatible with both effects.

## 1. Closed coefficient formula

Use the notation of Note 1100:

\[
 \Phi(t,z)=
 {\exp\!\left({tz^2\over(1-tz)^2}\right)-1\over t},
 \qquad P_q(z)=[t^q]\Phi(t,z).
\]

Expanding first the exponential and then `(1-tz)^(-2ell)` gives

\[
 \Phi(t,z)=
 \sum_{\ell\ge1}{t^{\ell-1}z^{2\ell}\over\ell!}
 (1-tz)^{-2\ell}.
\]

Thus

\[
 \boxed{
 P_q(z)=\sum_{\ell=1}^{q+1}
 {1\over\ell!}{q+\ell\choose q-\ell+1}
 z^{q+\ell+1}.}                                  \tag{1}
\]

For `q=1`, (1) is `2z^3+z^4/2`, recovering the band of Notes 1099--1100.

## 2. Total nonnegativity

Discard the positive column factors `1/ell!` and put

\[
 B_{q,\ell}={q+\ell\choose q-\ell+1}
 ={q+\ell\choose2\ell-1},
 \qquad1\le\ell\le q+1.                         \tag{2}
\]

This is a Pascal path matrix.  In the north/east integer lattice take

\[
 S_\ell=(\ell,-2\ell+1),\qquad T_q=(q+1,0).
\]

The number of monotone paths from `S_ell` to `T_q` is the binomial
coefficient (2): the horizontal and vertical step counts are respectively
`q+1-ell` and `2ell-1`.  Restrict the network to the wedge between the
lower boundary `y=-2x+1` and the upper boundary `y=0`.  The sources occur
in northwest-to-southeast boundary order and the sinks in left-to-right
boundary order.  For a non-identity pairing, choose an inversion
`ell_i<ell_j` whose paired sinks have the reverse order.  The two monotone
planar paths must intersect.  Hence only the identity pairing can
contribute to the Lindstrom--Gessel--Viennot determinant.  Therefore every
minor of `B`, and hence
of

\[
 A_{q,\ell}={1\over\ell!}B_{q,\ell},             \tag{3}
\]

is nonnegative.

The square leading truncation is lower triangular with diagonal
`1/ell!`, so

\[
 \det(A_{q,\ell})_{0\le q<m,,1\le\ell\le m}
 =\prod_{\ell=1}^m{1\over\ell!}>0.              \tag{4}

Thus every full initial cascade has a positive pivot minor.

## 3. Consequence and remaining point

The exact pair elimination is

\[
 t^{-1}B_d-A_d
 =\sum_{q\ge1}t^q z^{d-2}P_q(z).
\]

Equations (1)--(4) show that the isolated lift-order coefficient array is
a planar path matrix.  In particular, any truncation which is literally a
row/column submatrix of (3) is nonnegative, and it is positive exactly when
the identity source-sink pairing admits vertex-disjoint paths.  This
upgrades the isolated first-lift band `2I+(1/2)S` to every lift order.

The exact expansion in the honest deficit labels is

\[
 t^{-1}B_d=A_d+
 \sum_{q\ge1}\sum_{\ell=1}^{q+1}
 A_{q,\ell}t^q A_{d+q+\ell-1}.                 \tag{5}
\]

Thus `(q,ell)` shifts the source by `q` and the deficit by
`q+ell-1`.  When several values of `d` are present, translated copies of
(3) can merge at the same output.  The resulting finite-wall matrix is a
skew convolution, not in general a submatrix of (3).  Total
nonnegativity of (3) alone therefore does not prove total nonnegativity of
the full convolution.

There is a second issue.  Formula (5) is in the `t`-power coordinate,
whereas the actual finite source uses `T=e^t-1`.  The change of basis has
signed Stirling coefficients.  It preserves determinants of complete
filtered initial blocks (unitriangular diagonal one), but it does not
preserve signs of arbitrary Ferrers minors.

Accordingly this note does not alone prove `AWT(s)`.  The remaining task
is to construct a single planar or sign-controlled network which includes
the deficit translations in (5), the finite source wall, and the filtered
Newton change.  One must then exhibit the required vertex-disjoint path
family connecting the selected `Q,P,rho` wall rows to inverse-system
probes.  Note 1097 supplies the nonzero confluent factors once that
relative source matching is established.

## 4. Verification

Run

```text
python tools/check-boundary-cascade-pascal-array.py --size 7
```

The checker verifies the closed entries, the positive triangular
determinant, and every minor through the requested finite size.  The
all-size total-nonnegativity proof is the planar-network argument above.
