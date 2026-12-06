# The residual quotient is exactly the missing `v=1` chart

The universal residual factorization is useful for formal noncancellation,
but the Padé attachment quotient has an even simpler description at the
level of the original chart columns.

## 1. Base and missing columns

For the base case `(s,v)=(q+1,1)`, let `B_s` contain

1. every active `v=0` chart column at every source position;
2. the interior `v=1` spine columns
   \[
   (a,0,1),\qquad0\le a\le2s-3,                      \tag{1}
   \]
   at every source position.

The full `v=1` chart has `q=s-1`, hence `n=2s-1`.  Its complement to (1)
has exactly `2s` columns.  In arm-depth order they are

\[
 h_{m,+}=(2s-m,m-1,1),
 \qquad
 h_{m,-}=(2s-m-1,m-1,1),
 \quad1\le m\le s.                                  \tag{2}
\]

For `m=1` these are the two terminal spine columns.  For `m>=2` they are
the two arms of depth `m-1`.  Thus (2) is exactly the entire missing chart,
with no omitted or repeated label.

## 2. Residual classes

The upper and lower collision residuals are

\[
 c_{m,+}=g_{2s+1-m,m,0}-2g_{2s-m,m-1,1},             \tag{3}
\]

\[
 c_{m,-}=g_{2s-m,m,0}-2g_{2s-m-1,m-1,1}.             \tag{4}
\]

The first term in each formula is a `v=0` chart column and therefore lies
in `im B_s`.  Equations (2)--(4) give the exact quotient identities

\[
 \boxed{[c_{m,+}]=-2[h_{m,+}],\qquad
        [c_{m,-}]=-2[h_{m,-}]}                       \tag{5}
\]

in the target modulo `im B_s`, at every source translate.

Consequently the attachment module is canonically

\[
 \boxed{
 \mathcal M_s=
 {\operatorname{im}(B_s+\{h_{m,\pm}\})
  \over\operatorname{im}B_s}.}                       \tag{6}
\]

Over `Q`, multiplication by `-2` is invertible, so (5) preserves every
prefix rank, cyclic length, source filtration, and tail relation.

## 3. Reformulated tail-cut theorem

The armwise tail-cut lemma of Note 1205 is therefore equivalent to:

> Append the complete missing `v=1` chart (2) to the `v=0` chart plus the
> interior `v=1` spine.  In the finite radial Toeplitz module, the resulting
> quotient has the balanced controllability indices of Note 1201.

This is a standard finite Hermite--Padé chart-extension problem.  It no
longer requires proving that the complicated residual factor `R(z,x)`
survives an arbitrary Schur projection.  The residual factor remains useful
for proving formal independence, while the exact finite-wall quotient should
be proved directly from the chart extension (6).

## 4. Interface with the packet theorems

For the fixed Hermite block `q=s-1`, the labels (2) consist of its complete
arm packet together with the two terminal spine columns.  The inverse-symbol
packet theorems of Notes 1134--1135 already provide unit associated-graded
minors for precisely these chart directions.  The unresolved point is now
only their finite Toeplitz/Popov placement relative to the `v=0` base.

This reformulation is safer than identifying a dense Schur complement with
a model matrix: equation (5) is an identity in the actual quotient, with no
choice of pivot rows or quotient coordinates.
