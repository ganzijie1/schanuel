# Cross-object submacroscopic contact and determinant resource audit

Date: 2026-11-28

## 0. Verdict

Several scalar objects with contact fractions `C_l -> 0` can, in principle,
produce a determinant whose total vanishing order is much larger than its
coefficient height.  Cauchy--Schwarz and Hadamard do **not** rule out this
height--multiplicity window.  They give the exact resource ledger

\[
 \operatorname{ord}_0W
 \ge\sum_lN_l-\binom L2,                             \tag{0.1}
\]

and

\[
 h(W)\le\sum_lh_l+\binom L2\log\Lambda+log L!.     \tag{0.2}
\]

The remaining obstruction is dimension, not height.  With
`Q=sum Q_l`, `M=sum N_l`,

\[
 \frac MQ\le\max_l\frac{N_l}{Q_l}\longrightarrow0. \tag{0.3}
\]

Thus every zero estimate charging a positive multiple of the ordinary
scalar coefficient dimension remains too expensive.  A viable route would
need a determinant-native or exterior-power zero estimate whose effective
dimension is `o(M)` and which never expands the determinant into one ordinary
scalar carrier.  Such a theorem cannot be universal: monomials give an exact
counterexample to every rank-only formulation.  It must use additional
marked-endpoint or arithmetic structure specific to the Schanuel auxiliary
objects.

```text
WRONSKIAN_CONTACT_LAW:                            SUM_N_MINUS_L_CHOOSE_2
WRONSKIAN_HEIGHT_LAW:                             SUM_HEIGHT_PLUS_HADAMARD_TAX
CAUCHY_SCHWARZ_HEIGHT_MULTIPLICITY_WINDOW:         EXISTS_ABSTRACTLY
STANDARD_DIMENSION_CHARGING_ZERO_ESTIMATE:         INSUFFICIENT
UNIVERSAL_RANK_ONLY_ZERO_ESTIMATE:                  FALSE_MONOMIAL_COUNTEREXAMPLE
DETERMINANT_NATIVE_LOW_EFFECTIVE_DIMENSION_GATE:   OPEN
INTEGRAL_INDEPENDENT_APPROXIMANT_FAMILY:           OPEN
SCHANUEL_PROVED:                                   FALSE
```

This is a conditional architectural window, not a construction of the
required integral approximants and not a proof of Schanuel's conjecture.

## 1. Abstract resources

For object `l`, write

\[
 Q_l=\text{coefficient dimension},\qquad
 N_l=\operatorname{ord}_0f_l,\qquad
 C_l=N_l/Q_l,qquad h_l=\log\|f_l\|_1.              \tag{1.1}
\]

The single-object scalar capacity rate predicts the unavoidable scale

\[
 B_l=Q_lG(C_l)
 =\frac{N_l^2}{2Q_l}\bigl(1+O(C_l^2)\bigr).          \tag{1.2}
\]

For the resource analysis, a *capacity-matched family* means an independently
constructed family satisfying

\[
 h_l\le K B_l+o(N_l)                                \tag{1.3}
\]

with one fixed `K`.  Nothing currently proves the existence of such an
integral, independent family.  Assumption (1.3) is stated explicitly so a
capacity lower bound is not misused as an upper construction theorem.

Let

\[
 Q=\sum_lQ_l,\qquad M=\sum_lN_l,qquad
 \delta=\max_lC_l.                                  \tag{1.4}
\]

Then

\[
 \sum_l\frac{N_l^2}{Q_l}
 \ge\frac{M^2}{Q}                                   \tag{1.5}
\]

by Cauchy--Schwarz, while also

\[
 \sum_l\frac{N_l^2}{Q_l}
 =\sum_lC_lN_l\le\delta M.                          \tag{1.6}
\]

There is no contradiction: when `delta->0`, both sides may be `o(M)` because
`M/Q<=delta->0`.  Cauchy--Schwarz permits height `o(M)` precisely by placing
the total contact at a submacroscopic fraction of the total dimension.

## 2. Wronskian consumes the sum of contacts

Assume `f_1,...,f_L` are linearly independent analytic germs and
`min_l N_l>=L-1`.  Their Wronskian

\[
 W=\det(D^{i-1}f_j)_{1\le i,j\le L}                \tag{2.1}
\]

is nonzero.  Every determinant term differentiates the columns by a
permutation of `0,...,L-1`; hence

\[
 \operatorname{ord}_0W
 \ge\sum_jN_j-\sum_{i=0}^{L-1}i
 =M-\binom L2.                                      \tag{2.2}
\]

The tax `binom(L,2)` is sharp.  For distinct integers `N_j`, the Wronskian
of the monomials `z^(N_j)` equals a nonzero Vandermonde constant times

\[
 z^{\sum_jN_j-\binom L2}.                           \tag{2.3}
\]

Thus the determinant genuinely consumes the sum of the separate contacts;
it does not replace it by their minimum or product.

## 3. Hadamard height tax

Work in a coefficient norm for which multiplication is submultiplicative,
and suppose differentiation on every active coefficient space has norm at
most `Lambda`.  Then

\[
 \|D^if_j\|_1\le e^{h_j}\Lambda^i.                 \tag{3.1}
\]

Expanding (2.1) over its `L!` permutations, each of total derivative degree
`binom(L,2)`, gives (0.2).  Therefore a capacity-matched family has

\[
 h(W)\le
 O\!\left(\sum_l\frac{N_l^2}{Q_l}\right)
 +\binom L2\log\Lambda+log L!+o(M).                \tag{3.2}
\]

If

\[
 \delta\to0,qquad
 L^2\log\Lambda=o(M),                               \tag{3.3}
\]

then (1.6), (2.2), and (3.2) yield

\[
 h(W)=o(M),\qquad \operatorname{ord}_0W=(1-o(1))M. \tag{3.4}
\]

Hence Hadamard is a design condition, not a no-go: each local contact must
be large enough that `M` dominates the quadratic rank tax.

## 4. Explicit nonempty parameter window

Let `t->infinity` and take

\[
 L=t,\qquad Q_l=t^4,\qquad C_l=t^{-1},qquad N_l=t^3. \tag{4.1}
\]

Then

\[
 Q=t^5,\quad M=t^4,\quad
 \sum_lQ_lG(C_l)=\tfrac12t^3(1+o(1)),quad
 \binom L2=O(t^2).                                  \tag{4.2}
\]

For any polynomially bounded derivative norm `Lambda=t^O(1)`, the Hadamard
tax is `O(t^2 log t)=o(M)`.  Thus this family satisfies every abstract
height--multiplicity inequality in (3.4).  The checker verifies these exact
scalings.

But

\[
 M/Q=t^{-1}\to0.                                    \tag{4.3}
\]

If each local rectangle has axes `m_l=d_l=t^2`, expanding the Wronskian as
one exponential polynomial gives axes of order `t^3` and an ordinary scalar
support dimension of order `t^6`; its contact fraction is only `t^{-2}`.
Scalar expansion therefore destroys, rather than improves, the resource
window.

## 5. Exact zero-estimate interface

Suppose a proposed zero estimate for the nonzero determinant has the form

\[
 \operatorname{ord}_0W
 \le A D_{\rm eff}+B h(W)+E,                        \tag{5.1}
\]

where `D_eff` is the complexity charged by that theorem.  The resource
window can contradict (5.1) only if

\[
 D_{\rm eff}=o(M),\qquad E=o(M),                    \tag{5.2}
\]

in addition to (3.3).  Standard scalar dimension charging has
`D_eff>=Q` or, after expansion, the still larger determinant support
dimension.  Equations (0.3) and (4.3) show that such a theorem cannot close.

The missing theorem must instead retain the exterior structure and make its
*additional* structural charge comparable to rank complexity
`O(L^2 polylog Lambda)`, which is `o(M)` in (4.1).  It must not, however,
discard every degree or arithmetic resource.

### 5.1 Rank alone can never control the zero order

Take distinct positive integers `N_1,...,N_L` and

\[
 f_l(z)=z^{N_l}.
\]

These are linearly independent integer polynomials with coefficient height
zero, but (2.3) gives

\[
 \operatorname{ord}_0W=\sum_lN_l-\binom L2.         \tag{5.3}
\]

The right side is arbitrarily large for fixed `L`.  Consequently no universal
inequality of the form

\[
 \operatorname{ord}_0W
 \le O(L^2\operatorname{polylog}\Lambda)+O(h(W))    \tag{5.4}
\]

can hold.  Endpoint normalization at a nonzero point does not by itself
remove the counterexample, since `z^N` may be normalized to have value one
at `z=1`.

A usable determinant-native theorem must therefore exploit a restriction
absent from arbitrary germs: for example, simultaneous marked exponential
anchors, a product-formula phase at several arithmetic points, or a global
degree term that becomes small only after a nontrivial exterior cancellation.
This is a sharper gate than merely asking for a low-rank zero estimate.

## 6. Remaining construction gates

The abstract parameter window becomes mathematically useful only after all
of the following are supplied:

1. `L` integral normalized approximants satisfying a common capacity-matched
   upper height bound, not merely the known capacity lower bound;
2. linear independence over the relevant coefficient field, so the
   Wronskian is nonzero;
3. a determinant-native arithmetic evaluation map preserving integrality
   and the marked endpoint phase;
4. a zero estimate of form (5.1) with `D_eff=o(M)`;
5. derivative and denominator norms satisfying (3.3).

No standard scalar Hermite--Pade dimension count provides item 4, and Section
5.1 rules out a universal rank-only replacement.  The audit therefore
identifies a genuine Cauchy--Hadamard parameter window and the stronger
arithmetic restriction its missing zero estimate must use, without claiming
that the window has already been realized.

## 7. Reproduction

Run

```powershell
python computations/check_t4_h3_cross_object_submacroscopic_determinant.py
```

The checker uses exact rational resource inequalities and exact
Vandermonde/Wronskian leading coefficients.  The displayed capacity values
are numerical evaluations of the already proved function `G`; no lattice or
large matrix enumeration is performed.
