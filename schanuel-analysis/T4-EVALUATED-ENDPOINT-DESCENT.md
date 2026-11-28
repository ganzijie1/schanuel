# Evaluated descent on the actual T4 endpoint

Date: 2026-11-25

## 1. Boundaries are not endpoint columns

Two objects must not be conflated.  A boundary lies in the image of the
relation/total differential and evaluation must kill it.  A retained
degree-zero face column is a column of the actual endpoint map; evaluation
need not kill it and instead must equal a multiplier times a Roy orbit jet.
The correct condition is

```text
evaluation kills total boundaries and the returned-error operator;
every retained degree-zero column evaluates to a Roy-box value.            (1.1)
```

## 2. Evaluation on the saturated relation target

Let `S_Z` be the ambient integral polynomial ring, `z` the selected
exponential point, and `p_Q` its fixed relation prime.  By definition,

```text
p_Q subset ker(ev_z:Q tensor S_Z -> C).              (2.1)
```

Evaluation therefore factors uniquely through `S_Q/p_Q` and restricts to
every finite saturated lattice

```text
R_T^sat subset S_Q/p_Q,
epsilon_z:R_T^sat -> C,       epsilon_z(1)=1.         (2.2)
```

No integrality or algebraicity of the image is asserted or needed.  If
`rho_T:C_0 -> R_T^sat` is the degree-zero augmentation of the based relation
resolution, then `rho_T d_1=0`, so

```text
epsilon_0=epsilon_z rho_T,       epsilon_0 d_1=0.     (2.3)
```

After signed totalization, the augmentation to `R_T^sat[0]` is a chain map;
hence every total boundary in degree zero, including every forward-closed
relation boundary, is killed.  Saturating the target does not alter this:
(2.2) is the restriction of a map already defined on the rational quotient.

## 3. The returned-error operator: exact conditional identity

Use the truncated homotopy identity

```text
d_T h_T+h_T d_T=1-pi_T-epsilon_T.                   (3.1)
```

If the truncated total differential is augmented and the transferred
endpoint projection preserves that augmentation, namely

```text
epsilon_0 d_T=0,       epsilon_0 pi_T=epsilon_0,      (3.2a)
```

then composing (3.1) with `epsilon_0` gives

```text
epsilon_0 epsilon_T=0.                               (3.2b)
```

Thus (3.2a) is the exact sufficient condition for evaluation to kill the
returned-error operator.  It does not kill every
coordinate cell through which that operator factors.  Those cells are kept
in the original-basis endpoint and are governed by the column ledger below.
No denominator of the localized `h_infty` enters (2.2) or the integral
endpoint.  In fact the infinite transferred projector satisfies (3.2a).
Extend `epsilon_0` by zero in nonzero chain degrees.  It is a chain map to
`C[0]`, so `epsilon_0 d=0` and `epsilon_0 h_infty=0`.  Applying it to
`pi_infty=1-dh_infty-h_infty d` gives

```text
epsilon_0 pi_infty=epsilon_0.                        (3.3)
```

Master-audit (2a) retains the constant, all low strands, the fixed relation
endpoint, the four faces, and the supports of their forward differentials.
These are precisely the support of the transferred endpoint located by the
localized homotopy.  Projection to the forward-closed coordinate endpoint
therefore acts identically on this support, and (3.3) gives
`epsilon_0 pi_T=epsilon_0`.  This is a support argument only; no coefficient
or denominator of `h_infty` enters the integral endpoint.

## 4. Raw-column identity and the quantitative gap

Before saturation and endpoint basis changes, a degree-zero orbit--jet cell
has
the form

```text
b tensor e_(j,k) tensor c,
```

where `b` is a multiplier monomial and `j` is a fixed axis node.  Equations
(1), (5), and (12) of `T4-LOWER-ORDER-SPENCER-LIFT.md` give the raw fold
identity

```text
ev_z Phi_raw(b tensor e_(j,k))
 =b(z) (D^k P_N)(y_j,alpha_j).                       (4.1)
```

At a general Roy node `m`, the final factor is

```text
(D^k P_N)(sum_i m_i y_i, product_i alpha_i^m_i).     (4.2)
```

This is an equality on raw original-basis columns, not only on the associated
graded.  The Spencer arrow (13) shows that its local coefficient changes are
integral binomial/derivative combinations.

The parameter support is controlled.  Section 6, equations (14)--(15), of
`T4-ROY-DIRECTION-COVER-AUDIT.md` proves that the axis packet uses `m=e_j`,
starts with `0<=k<=b<=B`, and that forward closure and filtered conversion
add jet displacement

```text
O(A+B)+O_p(1).                                       (4.3)
```

Roy's strict inequalities imply `s_0>t_0` and `s_0>2t_1`.  Since
`A=N^(t_0+o(1))` and `B=N^(t_1+o(1))`, every retained jet index is below
`N^(s_0+o(1))` for sufficiently large `N`, after choosing the interior
cutoff with this fixed halo.  The node index is unchanged.  Thus the
**support** of every raw term lies in Roy's box.

What is not proved by these support statements is the quantitative identity
for every column of the final saturated endpoint.  The master audit (2a)
constructs `E_A,E_B` by forward closure and (2b)--(2c) proves common-bulk
cancellation, but it does not display matrices expressing every residual
degree-zero column in the raw cells of (4.1).  In particular the current
documents do not bound

```text
log sum_r |a_r b_r(z) rho_T(c_r)(z)| = o(N^u)        (4.5)
```

for the coefficients arising from the saturated target basis, recursive
relation lift, and four-face closure.  The finite exponent `D_p^L_p` controls
torsion, not the archimedean height in (4.5).  A rational saturated basis can
introduce denominators, while an integral unimodular change can have large
coefficients.  Neither phenomenon is bounded merely by (2b)--(2c).

This is also the explicit evidence boundary in Section 5, items 1--4 and 6,
of `T2-T4-ENDPOINT-IDENTIFICATION.md`: the cell map, differential
compatibility, saturated lattice comparison, and relation-factor treatment
are still open.  Hence (4.1) closes raw-column evaluation and (4.3)--(4.4)
close box support, but the final endpoint estimate `B_eval(N)=o(N^u)` remains
open.

## 5. Certificate descent

Put `lambda_z=epsilon_z Phi_T`.  Then

```text
ker(Phi_T) subset ker(lambda_z),                     (5.1)
```

so `lambda_z` descends to

```text
Q_T=Phi_T^(-1)(Z*1)/ker(Phi_T).                      (5.2)
```

For the oriented generator with `Phi_T(q_T)=a_T*1`, one has

```text
bar(lambda_z)(q_T)=a_T.                              (5.3)
```

Equations (2.2), (2.3), (3.3), and (5.1) close **formal evaluation descent**
and transferred-projector compatibility for the fixed-relation T4 endpoint.
Equation (4.5) isolates the remaining quantitative change-of-basis
obligation.  The same missing change also prevents identification of this
endpoint and its Gram form with T2.

## 6. Quantitative `B_eval` ledger

Let `Phi_raw` use the original monomial/resolution source cells and let
`F_raw` be the selected axis packet with its multiplier window.  Directly on
this source basis,

```text
||epsilon_z Phi_raw||_2
 <=sqrt(rank F_raw)
   max_column |b(z) rho(c)(z)| exp(-N^u).             (6.1)
```

For fixed `ell`, fixed relation model `p`, and fixed selected point, the
available suppliers give the conservative logarithmic costs

```text
number of raw columns:       O_p(log(A+B+E+2));
multiplier evaluation:       O_(p,z)(E+ell*A+B+1);
mixed/Spencer conversion:    O((A+B)log(A+B+2));
Euler selector, Hadamard:    O(B^2 log(B+2));
coefficient row/content:     log H(P)+log g_a <=2N;
fixed relation clearing:     L_p log D_p=O_p(A);
fixed selectors:             log D_fixed=o(N^u).      (6.2)
```

The first two lines follow from the coordinate multiplier window and
evaluation of bounded-degree monomials at a fixed point.  The third is
equation (15) of `T4-ROY-DIRECTION-COVER-AUDIT.md`.  For the fourth, entries
of `b! V_b^(-1)` are bounded by minors of the power Vandermonde; Hadamard
gives logarithm `O(B^2 log(B+2))`.  This is coarser than the Smith exponent
`b!`, but `2t_1<u` makes it subcritical.  The fifth is (2) and Section 3 of
`T4-GLOBAL-COEFFICIENT-CECH-REES.md`.  The sixth is the master relation
ledger with `L_p=O_p(A)`.  The last is the separate T3 ledger.

Call the sum in (6.2) `B_raw(N)`.  With
`A=N^(t_0+o(1))`, `B=N^(t_1+o(1))`, and `E=N^(e+o(1))`,

```text
B_raw(N)
 =O_(p,z)(N+N^e+N^t_0 log N+N^(2t_1)log N)+o(N^u)
 =o(N^u),                                             (6.3)
```

because `u>1`, `e<u`, `t_0<u`, and `2t_1<u`.

No saturated-target basis occurs in (6.1): evaluation is applied to a
polynomial representative before coordinates are taken in `R_T^sat`.
Saturation denominators therefore do not contribute to `B_raw`; they remain
relevant to finite Smith and same-metric comparison.

The sole unbounded analytic term appears when the residual endpoint matrix
used by T4/T2 is obtained from `Phi_raw` through an undisplayed based chain
identification.  Denote its source change by `U_N` and set

```text
H_change(N)=log ||U_N||_(1->1)+log ||U_N^(-1)||_(1->1).   (6.4)
```

Then the final ledger is

```text
B_eval(N) <= B_raw(N)+H_change(N).                    (6.5)
```

The current documents prove support, Smith exponents, and common-bulk
cancellation, but do not construct `U_N`; hence they do not bound (6.4).
This is the same missing supplier as the cell map and pullback Gram map in
`T2-T4-ENDPOINT-IDENTIFICATION.md`, Section 5.  A sufficient minimal
quantitative supplier is

```text
an augmented based chain equivalence U_N from the residual T4 endpoint
to the active raw orbit--jet endpoint, fixing the constant class, with
log ||U_N^(+-1)||_(1->1)=o(N^u).                      (6.6)
```

Under (6.6), (6.3)--(6.5) prove the final-column Roy bound.  Without (6.6),
finite Smith control alone cannot do so.

## 7. Exact checker

`computations/t4_evaluated_endpoint_descent.py` verifies over exact integers
that evaluation at a point of `V-U^2=0` factors through a saturated normal
form, kills relation boundaries, evaluates endpoint columns as
multiplier-weighted orbit jets, and kills source syzygies.  It also exhibits
a retained endpoint column with nonzero evaluation, confirming the
boundary/column distinction.  The checker is a finite regression test; the
asymptotic box inclusion is supplied by the T4 parameter ledger.
`computations/t4_quantitative_endpoint_ledger.py` verifies the logical
exponent implications in (6.3) for an admissible Roy tuple and regresses the
unique `H_change` status.

## 8. Extension-block form of `H_change`

The unknown change in (6.4) has been reduced in
`T2-T4-AUGMENTED-EXTENSION-BLOCK-REDUCTION.md`.  After the proved core
Spencer/central-frame transport, write the actual residual endpoint as

```text
D_N=[P_N C_N;0 R_N],
```

where `P_N` is the raw Roy/T2 block and `R_N` retains all relation, Euler and
four-face cells.  If the augmented integer equation

```text
C_N=P_N X_N+Y_N R_N
```

has a constant/evaluation-preserving solution, then unitriangular source and
target shears split the extension and

```text
H_change(N)
 <=H_core(N)+2log(1+||X_N||_1)+2log(1+||Y_N||_1).
```

The already proved `H_core` is subcritical.  Hence the sole remaining
analytic-algebraic term is the height of an integral null-homotopy of the
actual coupling `C_N`.  The current T4 construction specifies the support of
this coupling but does not emit its coefficient matrix, so no vanishing or
height claim is made.

The correct general target allows a controlled isogeny:

```text
d_N C_N=P_N X'_N+Y'_N R_N,       d_N | D_fin(N).
```

Here the denominator is assigned to the already charged finite endpoint;
it is not multiplied into the certificate a second time.  The final
archimedean obligation is the subcritical height of `X'_N,Y'_N`.  A
polynomial local bound for the strictly lower-filtration recursive lift,
together with its `O_p(A)` depth, would give
`O_p(A log(A+B+2))=o(N^u)`.  Such a local coefficient bound is not yet in the
construction.
