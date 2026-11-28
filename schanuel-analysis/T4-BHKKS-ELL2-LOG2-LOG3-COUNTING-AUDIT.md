# T4 BHKKS counting theorem audit for `ell=2` and `log 2, log 3`

## 0. Scope and primary sources

This audit uses only the following primary arXiv papers:

1. G. Binyamini, N. Hirata-Kohno, M. Kawashima, Y. Salant,
   *Counting Theorems for Algebraic Relations*, arXiv:2604.15189v1:
   https://arxiv.org/abs/2604.15189
2. G. Binyamini, Y. Salant,
   *Sharp zero estimates for trajectories of polynomial vector fields*,
   arXiv:2609.24148:
   https://arxiv.org/abs/2609.24148

The question is not whether the theorem has enough ambient dimension in an
abstract sense.  It is whether one can construct a fixed `Q`-defined
trajectory containing the point `log 2,log 3`, verify the arithmetic
`D`-property, meet

\[
 k<\sqrt n-1,
\]

and then use the exceptional-ball statement plus the existing Roy nodes to
force information back at the distinguished point.

The sharp answer is:

* a legitimate fixed `n=5`, `k=1` logarithmic trajectory exists and the
  theorem applies;
* it places the one distinguished relation point inside the exceptional
  set, rather than removing it;
* a relation at that point supplies no growing family of other exact
  low-dimensional intersections on the same trajectory;
* the Roy exponential nodes lie on a different `n=2` trajectory, where the
  relevant algebraic varieties have `k=1` and fail the dimension condition;
* moreover, the theorem fixes one compact trajectory piece, whereas the Roy
  nodes run to infinity with `N`;
* the sharp-zero exceptional-disc count for the actual Roy polynomial is
  `N^(12/5+o(1))`, larger than the entire two-axis Roy node count
  `N^(33/25+o(1))`, while its lower-bound exponent is also larger than the
  Roy smallness exponent.

Thus multi-node escape and return to the distinguished point are not
available from the 2026 theorems.

## 1. Exact theorem used

Let `gamma:D_1 -> C^n` be a compact trajectory of a polynomial vector field
`xi` over a number field and let `Gamma=gamma(D_(1/e))`.  Under the arithmetic
`D`-property, BHKKS Theorem 4 (Theorem 6.2.1 and Remark 6.2.2 in the paper)
says that, for `rho>=1` and

\[
 k<\sqrt n-1,
\]

the points of `Gamma` lying on `Q`-varieties of dimension `k` and complexity
at most `T` are covered by at most

\[
 T^{\rho C_{\xi,\gamma,K}}
\]

exceptional balls/disc images of radius, or in the precise parameter-disc
form total diameter, bounded at the scale

\[
 \exp(-T^\rho).                                      \tag{1.1}
\]

The constant `C_(xi,gamma,K)` is fixed for a fixed trajectory but is not an
explicit universal exponent in the theorem.

The arithmetic `D`-property is not cosmetic.  The sharp-zero paper assumes
that the trajectory is not contained in a proper algebraic variety and its
Remark 58 shows that the arithmetic `D`-property itself forbids containment
in a proper `K`-variety invariant under the vector field.  Consequently one
cannot pass the inequality `k<sqrt(n)-1` by appending duplicate or algebraic
coordinates.

The same paper's Corollary 3 gives the polynomial-value form: outside at
most

\[
 C\,\operatorname t(P)^n
\]

parameter discs whose total diameters are less than an arbitrary `epsilon`,

\[
 \log|P(\omega)|
 \geq-C\log(1/\epsilon)\operatorname t(P)^n.          \tag{1.2}
\]

## 2. Minimal natural trajectory: valid `D`, wrong dimension

The paper explicitly treats

\[
 \gamma_3(z)=(z,\log z,\log(1+z))\in\mathbf C^3       \tag{2.1}
\]

on a simply connected compact set avoiding `0,-1`, and states that its
arithmetic `D`-property is easy to verify.  It is tangent to the rational
polynomial vector field

\[
 \xi_3=z(z+1)\partial_z+(z+1)\partial_x+z\partial_y. \tag{2.2}
\]

At `z=2`, it gives `(2,log2,log3)`.  If

\[
 G(\log2,\log3)=0
\]

for a nonzero `G in Q[X,Y]`, the point lies on

\[
 V_G:\quad z=2,\quad G(x,y)=0.
\]

This is a curve, so `k=1`.  But

\[
 1<\sqrt3-1
\]

is false.  The strongest theorem therefore does not cover the minimal
three-coordinate state.

## 3. A genuine `n=5` lift that passes the dimension gate

Formal padding is invalid, but a genuine logarithmic lift is possible.  Put

\[
 \gamma_5(z)=
 (z,\log z,\log(z+1),\log(z+4),\log(z+6))\in\mathbf C^5. \tag{3.1}
\]

Let `a=(0,1,4,6)` and

\[
 Q(z)=\prod_{a_i\in a}(z+a_i).
\]

Then (3.1) is tangent to the `Q`-defined polynomial vector field

\[
 \xi_5=Q(z)\partial_z+
       \sum_i\frac{Q(z)}{z+a_i}\partial_{y_i}.         \tag{3.2}
\]

The verification used for the paper's two-log example extends literally:
loops about the four distinct poles translate the four logarithm coordinates
independently.  A polynomial relation invariant under all these monodromies
is independent of every `y_i`, and then independent of `z`; hence the
trajectory is Zariski dense.  The invariant vertical divisors are the fixed
finite list `z=-a_i`, so the finite-invariant-variety criterion of the two
primary papers gives the arithmetic `D`-property on a compact disc about
`z=2` avoiding those divisors.

At `z=2`,

\[
 y_0=\log2,\quad y_1=\log3,\quad
 y_2=\log6=y_0+y_1,\quad y_3=\log8=3y_0.              \tag{3.3}
\]

The target point therefore lies on the `Q`-defined variety

\[
 z=2,\quad G(y_0,y_1)=0,\quad
 y_2-y_0-y_1=0,\quad y_3-3y_0=0.                     \tag{3.4}
\]

For a nonconstant irreducible factor of `G`, (3.4) has dimension `k=1` in
`C^5`, and

\[
 1<\sqrt5-1.                                         \tag{3.5}
\]

This is the strongest directly applicable special case of the BHKKS theorem
for the pair `log2,log3`.

It does not prove the pair algebraically independent.  Under the assumed
relation it says precisely that the point (3.3) belongs to one of the
exceptional disc images.  Increasing `T` makes the covers smaller, but each
new cover may recenter a disc at the same distinguished point.

## 4. Exact escape criterion and why the target gives only one point

Suppose one had `R(T)` distinct parameter nodes, all belonging to
`Gamma(k,T,T)`, separated by more than twice the radius in (1.1).  Since one
exceptional disc could then cover at most one node, the counting theorem
would force

\[
 R(T)\leq T^{\rho C_{\xi,\gamma,K}}.                 \tag{4.1}
\]

Therefore a multi-node contradiction requires all three inputs:

1. more than `T^(rho C)` exact low-dimensional intersection points;
2. separation greater than `2exp(-T^rho)`;
3. one fixed trajectory and one fixed ambient dimension, so that `C` is
   fixed.

The hypothetical equation `G(log2,log3)=0` supplies only the point `z=2` in
(3.4).  It is a pointwise numerical relation, not the functional identity

\[
 G(\log z,\log(z+1))\equiv0.
\]

Analytic continuation therefore creates no other intersection point.
Adding one logarithmic coordinate tailored to each desired node would make
the trajectory and `n`, hence also the theorem constant, depend on the Roy
parameter; that is outside (4.1).

There is a useful sanity check.  On a rational translation flow, a relation
could sometimes be transported to many rational times.  But the algebraic
saturation of those transported varieties is then a proper `Q`-invariant
variety containing the trajectory.  By Remark 58 of the sharp-zero paper,
that situation violates the arithmetic `D`-property.  Thus it cannot be
used simultaneously with the theorem.

## 5. The actual Roy nodes lie on a dimension-forbidden trajectory

The two-log Roy nodes are

\[
 z_{m,n}=m\log2+n\log3,\qquad
 w_{m,n}=2^m3^n=e^{z_{m,n}},
 \quad0\leq m,n\leq M_N.                             \tag{5.1}
\]

They lie on the `Q`-defined trajectory

\[
 \gamma_{\exp}(z)=(z,e^z)\in\mathbf C^2,
 \qquad\xi=\partial_z+w\partial_w.                   \tag{5.2}
\]

There is an earlier compactness mismatch.  BHKKS fixes one map
`gamma:closed D_1 -> C^n` and all constants depend on that compact
trajectory piece.  Since `m,n>=0`, the parameters in (5.1) grow to infinity
with `M_N`; a fixed compact subarc of (5.2) contains only `O(1)` of them.
Replacing it by a growing compact, translating it with `N`, or using
`gamma_N(t)=(M_Nt,exp(M_Nt))` changes `gamma` and gives no uniform control of
`C_(xi,gamma_N,K)`.  Neither primary paper states the required uniform
growing-compact theorem.

Each node lies on the rational horizontal line

\[
 w=2^m3^n,
\]

which has dimension `k=1`.  For `n=2` ambient coordinates, however,

\[
 1<\sqrt2-1
\]

is false.  Appending coordinates `w^2,w^3,...` leaves algebraic relations
and destroys the required Zariski density.  Appending genuinely independent
coordinates such as `exp(z^2)` restores density, but their values at (5.1)
are not known to lie on low-dimensional `Q`-varieties as a consequence of
`G(log2,log3)=0`.  Thus the Roy grid is not a family to which Theorem 4 can
be applied with `k<sqrt(n)-1`.

The parameters in (5.1) are distinct.  Quantitative linear-form estimates
give polynomial separation

\[
 \min_{(m,n)\ne(m',n')}|z_{m,n}-z_{m',n'}|
 \geq M_N^{-C_{2,3}}.                                \tag{5.3}
\]

Hence exponentially small exceptional radii would not be the problem.  The
missing input is exact membership in eligible low-dimensional varieties.

## 6. Even a hypothetical uniform sharp-zero extension would not select a node

Ignore the compactness obstruction and hypothetically assume that (1.2)
were uniform on the growing Roy segment of (5.2).  Even this stronger,
unavailable statement would not give a node selector.  At the current
scales,

\[
 \operatorname t(P_N)=N^{6/5+o(1)}.                 \tag{6.1}
\]

Since the ambient dimension of (5.2) is `n=2`, Corollary 3 permits

\[
 C\operatorname t(P_N)^2=N^{12/5+o(1)}              \tag{6.2}
\]

exceptional parameter discs.  The complete Roy box contains only

\[
 (M_N+1)^2=N^{2s_1+o(1)}=N^{33/25+o(1)}             \tag{6.3}
\]

distinct nodes; a one-dimensional ray contains only
`N^(33/50+o(1))`.  Since

\[
 \frac{12}{5}>\frac{33}{25},                         \tag{6.4}
\]

the allowed discs can cover every Roy node separately.  Jet multiplicity
does not help, because one parameter disc covers all jets at its center.

Choose the total exceptional diameter below the polynomial spacing (5.3),
so `log(1/epsilon)=O(log N)`.  The lower bound outside the discs is only

\[
 \log|P_N(\omega)|
 \geq-N^{12/5+o(1)},                                 \tag{6.5}
\]

whereas Roy supplies smallness on the scale

\[
 \log|P_N(\omega)|\leq-N^{27/20+o(1)}.               \tag{6.6}
\]

Because `12/5>27/20`, (6.5) is much weaker and cannot contradict (6.6),
even if an outside node were supplied by some other argument.

## 7. No return from an escaped node to the distinguished point

Finally, suppose hypothetically that a node outside all exceptional discs
were found.  The theorem gives a lower bound or absence of a low-complexity
relation at that node only.  It supplies no transport map back to `z=2`.

* A pointwise relation at `z=2` is not a functional identity and is not
  preserved by analytic continuation.
* Cauchy estimates propagate upper bounds from a neighborhood; they do not
  propagate a lower bound at one point through possible zeros to another.
* For the logarithmic trajectory, flow from a Roy node to `z=2` introduces
  logarithms of rational functions and is not a `Q`-algebraic action on the
  relation variety.
* If a rational algebraic flow did propagate every relation, its invariant
  saturation would conflict with the arithmetic `D`-property as noted in
  Section 4.

Thus “escape first, then return to `t=1`” requires an additional functional
lifting or relation-transport theorem.  It is not a consequence of either
2026 paper.

## 8. Status

```text
NATURAL_LOG_TRAJECTORY_n3_ARITHMETIC_D:          YES
NATURAL_LOG_TRAJECTORY_n3_k1_DIMENSION_GATE:     FAILS
GENUINE_DISTINCT_LOG_LIFT_n5_ARITHMETIC_D:       YES
GENUINE_LOG_LIFT_n5_k1_DIMENSION_GATE:           PASSES
TARGET_RELATION_POINTS_PRODUCED:                 ONE
TARGET_FORCED_OUTSIDE_EXCEPTIONAL_BALLS:         NO
ROY_EXPONENTIAL_GRID_ELIGIBLE_FOR_k1_THEOREM:    NO
ROY_FULL_NODE_COUNT_EXPONENT:                    33/25
SHARP_ZERO_DISC_COUNT_EXPONENT:                  12/5
SHARP_ZERO_LOWER_BOUND_EXPONENT:                 12/5
ROY_SMALLNESS_EXPONENT:                          27/20
FIXED_COMPACT_CONTAINS_GROWING_ROY_GRID:          FALSE
UNIFORM_GROWING_COMPACT_CONSTANT:                 NOT_SUPPLIED
MULTI_NODE_ESCAPE:                               NOT_AVAILABLE
RETURN_TO_DISTINGUISHED_POINT:                   REQUIRES_NEW_THEOREM
SCHANUEL_ELL2_PROVED:                             FALSE
```

The attached checker verifies the vector-field tangency and special-value
relations for the genuine lift, both dimension inequalities, the abstract
escape counting condition, and the exact Roy exponent comparisons.
