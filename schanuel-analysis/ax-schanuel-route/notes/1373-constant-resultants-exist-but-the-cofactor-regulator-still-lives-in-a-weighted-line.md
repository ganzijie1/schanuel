# Constant resultants exist, but the cofactor regulator still lives in a weighted line

## 1. What can be pushed to the number field

Let `V/K` be a projective model of the minimal locus, of dimension `d`, and
let `Q` be the rank-one logarithmic-Jacobian cokernel on its clean open set.
Let `c` be a rational cofactor section of the dual line `Q^vee`.

Choose `d` hyperplanes over `K` whose intersection with `V` is a finite
reduced zero-cycle `Z` contained in the open set where `Q` is a line and
`c` is regular and nonzero.  Such choices exist by generic avoidance.  Then

\[
 \operatorname {N}_{Z/K}(c|_Z)
 \in \operatorname {N}_{Z/K}(Q^\vee|_Z)                 \tag{1}
\]

is a nonzero element of a one-dimensional `K`-space.  After choosing a
trivialization of that norm line, (1) becomes a nonzero number in `K`.
Equivalently, it is a Chow-form/resultant construction using the cofactor
coordinates and the chosen hyperplanes.

This is a rigorous positive construction.  It can be made effective from
explicit equations and integral bases, and its height can be bounded using
standard resultant height estimates.  It preserves global information about
the algebraic pair `(V,Q,c)`.  It does not yet preserve the value of `c` at
the distinguished transcendental exponential point.

## 2. The unavoidable scaling weight

The number obtained from (1) is a relative invariant.  If

\[
                         c\longmapsto\lambda c,
 \qquad\lambda\in K^*,                                  \tag{2}
\]

then

\[
 \operatorname {N}_{Z/K}(c|_Z)
 \longmapsto\lambda^{\deg Z}
 \operatorname {N}_{Z/K}(c|_Z).                         \tag{3}
\]

Transformation (2) is not artificial.  A constant change of the local
equation generators of `V` rescales the maximal-minor cofactor generator by
a determinant.  It leaves `V`, its generic point, and the abstract line `Q`
unchanged.

The same weight occurs in all proposed constructions:

* a Chow form is defined only up to scalar until coordinates and a primitive
  normalization are fixed;
* a resultant is multihomogeneous in the input equations;
* a discriminant is a section of a discriminant/determinant line and has a
  positive basis-change weight;
* a Deligne pairing
  `langle Q^vee,L_1,...,L_d rangle` is a `K`-line, and scaling a rational
  section of `Q^vee` scales its Deligne symbol by the corresponding
  intersection degree.

Thus these constructions naturally produce a **based determinant line**,
not a presentation-independent scalar.

There is a simple invariant-theoretic obstruction.  If a polynomial
function `P` of a one-dimensional generator satisfies

\[
                         P(\lambda c)=P(c)
 \quad\hbox{for every }\lambda\in K^*,                  \tag{4}
\]

then every positive-weight coefficient of `P` is zero.  Only weight-zero
constants remain.  Consequently one cannot both remove arbitrary cofactor
scaling and retain polynomial information about that generator without
introducing additional normalized data.

## 3. Norm, discriminant, and resultant in the smallest model

Continue the exact model of Note 1371:

\[
 L=\mathbf Q(x)[z]/(z^2-x),\qquad c=\lambda z.           \tag{5}
\]

Then

\[
 \operatorname {N}(c)=-\lambda^2x,
 \qquad
 \operatorname {disc}(T^2-\lambda^2x)=4\lambda^2x.      \tag{6}
\]

Both are nonzero and both remain nonconstant functions with weight two.
If one chooses the closed point `x=r`, the elementary resultant is

\[
 \operatorname {Res}_x(\lambda x,x-r)=-\lambda r.       \tag{7}
\]

For `r=2`, (7) is the nonzero rational number `-2lambda`.  This is the
promised strict constant construction, but it visibly depends on the chosen
closed point and on the cofactor scale.  Removing `lambda` by monic
normalization produces the constant `-r`, which remembers the auxiliary
specialization, not the generic value `x(p)`.

## 4. Why the Deligne determinant does not repair the excess class

For a perfect complex `C`, the determinant functor gives

\[
 \det C\simeq\det H(C).                                 \tag{8}
\]

An acyclic based complex has a numerical torsion, but changing its bases
rescales that coordinate.  In the clean defect-one complex, `H_1(C)=Q^vee`
is nonzero, so (8) retains `(Q^vee)^{-1}=Q` as an actual determinant factor.  There is
no canonical acyclic trivialization to turn it into a number.

Deligne pairing can push this factor from `V` to `Spec K`, but the output is
again the line in (1), with precisely the scaling law (3).  It organizes
the weight correctly; it does not eliminate it.

## 5. Failure to retain the generic exponential point

The algebraic generic point of `V` is determined only by its function-field
embedding.  All geometric generic points have the same algebraic relations.
A `K`-valued Chow, resultant, or determinant invariant of `(V,Q,c)` can
record the global algebraic locus and its logarithmic distribution, but it
cannot distinguish the analytic point

\[
                         p=(a,e^a)                       \tag{9}
\]

from another generic realization of the same function field.  The
exponential relation in (9) is analytic, not an algebraic section over `V`.

Therefore the nonzero constant (1) supplies no archimedean estimate at `p`.
Choosing the auxiliary hyperplanes through, or close to, `p` would reinsert
transcendental coefficients or an uncontrolled algebraic approximation,
undoing the number-field construction.

The exact feasibility boundary is:

> Chow/resultant/Deligne constructions can produce a nonzero, height-bounded
> `K`-constant after auxiliary cycles, lattices, and determinant-line bases
> are fixed.  They do not canonically trivialize the cofactor line and do
> not transport the generic exponential-point estimate to that constant.

A successful regulator theorem must therefore add a canonical arithmetic
lattice/trivialization **and** a comparison formula linking its determinant
coordinate to the Hermite/Macaulay value at `p`.  The first removes the
weight ambiguity; the second restores the information lost by closed-point
elimination.

## 6. Verification

Run

```text
python tools/check-constant-regulator-weight-obstruction.py
```

The checker verifies (6)--(7), checks the scaling of a based two-term
determinant, and proves by coefficient comparison through the requested
finite degree that polynomial invariants of a line generator have no
positive weight-zero part.  The all-degree statement follows immediately
by decomposing any polynomial into its homogeneous weights.
