# Theta lifting and interpolation must kill the residual Jacobian

## Status

`NEW SYNTHESIS / TWO CONDITIONAL JACOBIAN-MINOR CRITERIA / CURRENT DATA INSUFFICIENT`.
Notes 534, 537, and 538 rule out the most direct interpretation of two theta
levels: two simple determinant branches, even with independent cotangent
directions, do not make

\[
 R/(\operatorname {Fitt}_0(H)+I_{\exp})
\]

have length two when the minimal Schanuel circuit has
`I_exp = m`.  The useful combination of multilevel theta lifting and an
interpolation determinant is instead global.  Theta lifting should provide a
large valuation at one arithmetic place; interpolation should bound the
denominators and all conjugate sizes.  The product formula can then force an
algebraic determinant to vanish exactly.  To reach Schanuel, that determinant
must be identified with a maximal minor of the exponential residual Jacobian,
not merely with the Fitting determinant of an auxiliary theta module.

## 1. The exact local target

Let the selected minimal circuit have completed local ring

\[
 R=\mathbf C[[t_1,\ldots,t_d]],\qquad
 I_{\exp}=(f_1,\ldots,f_n).
\]

Note 531 proves that its residual Jacobian

\[
 J_{\exp}=\left(\frac{\partial f_i}{\partial t_j}(0)\right)
\]

has rank `d`, equivalently `I_exp=m`.  Thus a contradiction follows if every
`d x d` minor of `J_exp` vanishes.  Equivalently, it is enough to construct a
nonzero tangent vector `v` with

\[
 df_i(v)=0\quad(1\le i\le n).                              \tag{1.1}
\]

This is the correct infinitesimal endpoint.  Repeated auxiliary branches or a
large fibre dimension of a theta module do not imply (1.1).

## 2. Product-formula zero criterion

Let `K` be a number field, `v|p` a finite place, and let
`Delta_N in K` be a determinant produced at theta level `N`.  Choose a
denominator `a_N in O_K` such that

\[
 A_N=a_N\Delta_N\in\mathcal O_K.
\]

### Proposition 2.1

If

\[
 -n_v\log|A_N|_v
 >\sum_{w\mid\infty}n_w\log^+|A_N|_w,                    \tag{2.1}
\]

then `A_N=0`, and hence `Delta_N=0`.

Indeed, a nonzero algebraic integer has `|A_N|_w<=1` at every other finite
place, while the product formula says that the weighted sum of all logarithms
is zero.  Inequality (2.1) is incompatible with that equality.

This separates the two jobs cleanly:

1. multilevel theta/Frobenius lifting proves the lower bound on
   `ord_v(A_N)`;
2. confluent interpolation controls `a_N` and the archimedean sizes of all
   conjugates strongly enough to prove (2.1).

Finite `p`-adic divisibility alone never gives exact algebraic vanishing.

## 3. The required comparison factorization

Exact vanishing of an arbitrary theta determinant is still irrelevant.  For
each maximal residual minor `M_I` one needs a comparison identity over the
common function field,

\[
 \Delta_{N,I}=u_{N,I}M_I,\qquad u_{N,I}\ne0,              \tag{3.1}
\]

or a block-triangular interpolation matrix whose declared complementary
minor is a unit and whose remaining Schur complement is `M_I`.  If (2.1)
forces every `Delta_(N,I)` to vanish, (3.1) forces every `M_I=0`, contradicting
the rank-`d` theorem of Note 531.

The equality (3.1) must include the full normalization ledger: the canonical
59-isogeny, the transported level-14 basis, the holomorphic Frobenius term,
the Katz regularizer, periods, and divided-power factorials.  Equality only
after reduction modulo 59 does not transfer a tangent relation to the complex
circuit.

### 3.1 Function-field type obstruction

There is a further typing condition.  The local circuit is naturally
defined over the finitely generated field

\[
 K_c=\overline{\mathbf Q}(a,e^a),
\]

which has positive transcendence degree under the counterexample
hypothesis.  Its Jacobian minors are not generally algebraic numbers.
Proposition 2.1 therefore cannot be applied to `M_I` merely by choosing a
complex embedding.

One needs either:

1. a common normal arithmetic model of `K_c`, together with a polarized
   product formula controlling every horizontal and vertical divisorial
   valuation and the archimedean metrics; or
2. a specialization to a number field which preserves the chosen nonzero
   minor, the theta comparison identity, and all denominator bounds.

The second option is not automatic: the selected relation
`y_i=exp(x_i)` is an analytic coefficient at a transcendental generic point,
not an algebraic family of exponential relations.  In particular, a fixed
`Q=7` modular determinant over a number field cannot by itself satisfy
(3.1) for an arbitrary Schanuel circuit.  Constructing the common arithmetic
model or a legitimate specialization is part of condition `(J)`, not a
formal consequence of theta lifting.

## 4. What confluent rows can and cannot do

Hasse or divided-power rows are useful here because they avoid artificial
factorial valuation and can expose the first nonzero Schur complement.  They
can certify that `u_(N,I)` in (3.1) is nonzero.  They cannot turn a simple
root into two horizontal layers, as Note 525 proves.

Likewise, the unit-slope Mahler certificate of Note 524 can provide a unit
complementary minor and a controlled local normalization.  Its simple root
is not the final contradiction.  The contradiction comes only if the entire
global determinant estimate forces the residual Jacobian minor itself to be
zero.

## 5. A stronger fixed-minor alternative

There is one way to avoid the global height problem.  Let `v` be a fixed
height-one valuation of a normal arithmetic model of the circuit field and
let `M_I` be one fixed residual Jacobian minor.  Suppose multilevel theta
lifting constructs identities

\[
 \Delta_{N,I}=u_{N,I}M_I                              \tag{5.1}
\]

in the same valued field, with `v(u_(N,I))` uniformly bounded, while

\[
 v(\Delta_{N,I})\longrightarrow\infty.                 \tag{5.2}
\]

Then `M_I=0`.  Indeed, a nonzero element has one finite valuation, whereas
(5.1) would give

\[
 v(M_I)=v(\Delta_{N,I})-v(u_{N,I})\longrightarrow\infty.
\]

This is the cleanest possible use of a genuine all-level theta lift.  It
requires every level to measure the same circuit minor in one fixed integral
lattice.  A sequence of unrelated Fitting determinants, changing
normalizations, or increasing vertical torsion modules does not satisfy
(5.1).  The present computation through `59^15` is finite and therefore
cannot invoke this separatedness argument.

If (5.1) is unavailable and the determinants genuinely vary with `N`, one
must return to the product-formula criterion of Section 2 and pay the full
function-field height cost of Section 3.1.

## 6. Present numerical effect at `Q=7,p=59`

The current computation supplies important inputs but does not meet the
criterion:

1. the canonical subgroup is known and the quotient coefficients are now
   computed through `59^3` using guard precision `59^15`;
2. one packet determinant has a certified simple Mahler root;
3. two raw weight branches do not give a direct rank-two construction;
4. no determinant `Delta_(N,I)` has yet been constructed over the circuit
   function field;
5. no factorization (3.1), global denominator bound, conjugate-height bound,
   function-field product formula, or asymptotic valuation surplus (2.1) is
   known.

Consequently the combined method has a coherent proof architecture, but the
present finite computation is evidence only for its local arithmetic input.
It does not yet produce a Schanuel contradiction.

## 7. Revised proof target

The next decisive theorem should not assert that two simple theta roots give
cross-length two.  It should construct a family of algebraic interpolation
determinants satisfying all three properties:

\[
 \begin{array}{ll}
 \text{(T)} & \operatorname {ord}_v(\Delta_{N,I})
               \text{ has a theta-lifting lower bound};\\
 \text{(H)} & \text{denominators and every archimedean conjugate have a
               strictly smaller total bound};\\
 \text{(J)} & \Delta_{N,I}=u_{N,I}M_I
               \text{ with }u_{N,I}\ne0.
 \end{array}
\]

`(T)+(H)` gives exact vanishing by Proposition 2.1; `(J)` converts it into a
rank drop of the actual exponential residual Jacobian.  This route uses
multilevel theta lifting and interpolation simultaneously while avoiding the
vertical-length and direct-sum Fitting obstructions.

Alternatively, replace `(H)` by the fixed-minor identities (5.1), bounded
comparison valuations, and the unbounded lifting estimate (5.2).  That
version forces the same rank drop by valuation separatedness rather than by
the product formula.
