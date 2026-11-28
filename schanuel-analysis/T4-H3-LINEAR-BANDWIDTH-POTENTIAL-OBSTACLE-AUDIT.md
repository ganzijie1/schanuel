# Linear-bandwidth weighted-potential obstacle audit

Date: 2026-11-28

## 0. Verdict

Put

\[
 \mu_\alpha(x)=\min(1,1+\alpha-x),\qquad
 \mathcal A_\alpha=\{\nu:0\leq\nu\leq\mu_\alpha,
                              \ \int_0^1\nu=1/2\},
\]

and, with inequalities understood almost everywhere,

\[
 U_\nu(\beta)=\int_0^1\nu(x)
       \log {1-x\over|\beta-x|}\,dx,
 \qquad
 \Lambda(\alpha)=\sup_{\nu\in\mathcal A_\alpha}
       \mathop{\rm ess\,inf}_{\{\nu<\mu_\alpha\}}U_\nu .       \tag{0.1}
\]

The number `0.181675018786785...` in the sublinear-bandwidth report is
only the zero of the **prefix-hole competitor**.  It is not the zero of
`Lambda`.  In particular, at the other endpoint one has the rigorous
bound

\[
                         \Lambda(1)>1/10.             \tag{0.2}
\]

Thus there is no monotone argument by which increasing the band to the
full square makes this potential obstruction disappear.  The complete
square itself has a positive potential witness.

The exact value of `Lambda(alpha)` and a proof of positivity for every
`0<alpha<1` remain open.  Cell-averaged computations find positive
competitors throughout that interval, but those computations are not a
proof and are not reported as an optimized maximum.

```text
PREFIX_ZERO_IS_OPTIMIZED_THRESHOLD:                 FALSE
RIGOROUS_FULL_SQUARE_GAP:                            > 1/10
EULER_LAGRANGE_COMPLEMENTARITY_SYSTEM:               DERIVED
NUMERICAL_POSITIVITY_ON_SAMPLED_ALPHA_GRID:          OBSERVED
EXACT_LAMBDA_ALPHA:                                  OPEN
GLOBAL_CRITICAL_ALPHA:                               NOT ESTABLISHED
SCHANUEL_PROVED:                                     FALSE
```

## 1. Deficit and obstacle formulations

The total capacity is

\[
 \int_0^1\mu_\alpha={1\over2}+d_\alpha,
 \qquad d_\alpha=\alpha-\alpha^2/2.
\]

Writing `rho=mu_alpha-nu`, admissibility is equivalently

\[
 0\leq\rho\leq\mu_\alpha,qquad \int\rho=d_\alpha.   \tag{1.1}
\]

For a proposed level `t`, feasibility of the max-min problem is the
nonlinear complementarity condition

\[
 \begin{cases}
 0\leq\nu\leq\mu_\alpha,\quad \int\nu=1/2,\\
 U_\nu\geq t &\text{on }\{\nu<\mu_\alpha\},\\
 \nu=\mu_\alpha&\text{on }\{U_\nu<t\}.
 \end{cases}                                           \tag{1.2}
\]

Equivalently,

\[
 (\mu_\alpha-\nu)(t-U_\nu)_+=0.                       \tag{1.3}
\]

This explains why optimizing only the location of a prefix deficit is
not variationally complete: the unknown saturated set is itself selected
by the potential.

## 2. Frostman/KKT equation

Assume an optimizer exists in a regularized problem and let

\[
 C=\{\beta:\nu(\beta)<\mu_\alpha(\beta),\ U_\nu(\beta)=t\}
\]

be its contact set.  The subgradient of the minimum is a probability
measure `sigma` supported on `C`.  For a mass-preserving variation `h`,

\[
 \int_C \delta U_\nu(\beta)\,d\sigma(\beta)
 =\int_0^1h(x)G_\sigma(x)\,dx,                       \tag{2.1}
\]

where

\[
 G_\sigma(x)=\log(1-x)-\int_C\log|\beta-x|\,
                                      d\sigma(\beta). \tag{2.2}
\]

Consequently there is a constant `lambda` such that

\[
 \begin{array}{c|c}
 \nu(x)=0&G_\sigma(x)\leq\lambda\\
 0<\nu(x)<\mu_\alpha(x)&G_\sigma(x)=\lambda\\
 \nu(x)=\mu_\alpha(x)&G_\sigma(x)\geq\lambda.
 \end{array}                                           \tag{2.3}
\]

Equations (1.2), (2.2), and (2.3), together with
`supp(sigma) subset C`, are the appropriate Euler--Lagrange/Frostman
obstacle system.  There are two measures: the root density `nu` and the
contact measure `sigma`.  Replacing them by one equilibrium measure loses
the max-min constraint.

## 3. Why the prefix zero is not critical

The prefix construction takes `rho` to be all available capacity on
`[0,d_alpha]`.  Its minimum potential is the explicit function

\[
 C_{\rm pre}(\alpha)=
 \int_{d_\alpha}^{\alpha}\log{1-x\over x}\,dx+
 \int_\alpha^1(1+\alpha-x)\log{1-x\over x}\,dx,     \tag{3.1}
\]

whose first zero is `0.181675018786785...`.  This proves only

\[
 \Lambda(\alpha)\geq C_{\rm pre}(\alpha)
\]

while the right side is positive.  A negative value of this particular
competitor says nothing about `Lambda`.

For example, a much better numerical family starts with

\[
 a(x)=\begin{cases}
 1,&x\in[0,1/10]\cup[9/10,1],\\
 3/8,&x\in(1/10,9/10),
 \end{cases}                                           \tag{3.2}
\]

clips it to `mu_alpha`, and adds a common water level until the mass is
`1/2`:

\[
 \nu_{\alpha,\lambda}(x)=
 \min\{\mu_\alpha(x),\ \min(a(x),\mu_\alpha(x))+\lambda\}.
                                                               \tag{3.3}
\]

The unique `lambda>=0` is found by monotonicity of the mass.  This is an
explicit feasible competitor, not a claim of optimality.

## 4. A rigorous positive endpoint

At `alpha=1`, `mu_1=1`, and (3.2) itself has mass `1/2`.  Its unsaturated
set is exactly the open middle interval.  The calculus/Sturm certificate
in `T4-H3-CORNER-EXPLICIT-MULTIPLICITY-UPPER-BOUND.md` proves

\[
 \int_0^1a(x)\log|1-x|\,dx-
 \int_0^1a(x)\log|\beta-x|\,dx>1/10
 \quad(1/10\leq\beta\leq9/10).                       \tag{4.1}
\]

The left side is precisely `U_a(beta)`.  Hence (0.2) follows.  This is a
strict theorem, not numerical evidence.

The same density discretizes to a degree-`N-1` multiplicity polynomial
for the full square.  Putting the one-unit parity correction at a middle
site leaves every surviving jet in the positive-gap middle region.  The
usual derivative estimate costs only `O(s log s)`, so every anchored full
square relation satisfies

\[
                 \log H\geq {1\over10}s^2-O(s\log s). \tag{4.2}
\]

Indeed, if

\[
 e^{sz}+\sum_{0\leq j,r<s}c_{j,r}z^re^{jz}=O(z^N),
\]

then every polynomial `P` of degree below `N` gives the exact dual
identity

\[
 P(s)+\sum_{0\leq j,r<s}c_{j,r}P^{(r)}(j)=0.         \tag{4.3}
\]

For even `s=2n`, take `n` selected sites, give one middle selected site
multiplicity `s-1`, and all other selected sites multiplicity `s`; the
degree is `ns-1=N-1`.  For odd `s=2n+1`, take `n` full selected sites and
one additional middle site of multiplicity `n-1`; again the degree is
`ns+n-1=N-1`.  Full sites kill all jets of order below `s`.  At the
partial site, deletion of the self-interaction and differentiation change
the logarithm by only `O(s log s)`.  Abel summation applied to (4.1)
therefore gives, uniformly over every surviving jet,

\[
 { |P^{(r)}(j)|\over |P(s)|}
 \leq \exp\{-s^2/10+O(s\log s)\}.                    \tag{4.4}
\]

There are at most `s^2` terms in (4.3), so the triangle inequality gives
(4.2).  This argument is over the rationals and hence is stronger than an
integral-only lower bound.

Thus (4.2) is also a direct warning: linear-band enlargement cannot rescue
the present `o(s^2)` height criterion, because its maximal `s by s`
carrier is already obstructed.

## 5. Numerical diagnostic

The cell-averaged checker gives the following values for the feasible
water-filled competitor (3.3).  They are lower bounds for a discretized
problem only.

```text
alpha       discretized minimum potential
0.001       0.707
0.05        0.605
0.10        0.527
0.18        0.388
0.20        0.358
0.30        0.223
0.40        0.156
0.60        0.147
0.80        0.132
1.00        0.110
```

Fixed-support linear programming raises several of these values, as it
should, but it is only a local active-set calculation.  No row in this
table certifies the continuum maximum or positivity between sample
points.

## 6. Reproduction

Run

```powershell
python computations/check_t4_h3_linear_bandwidth_potential_obstacle.py
```

The checker verifies the prefix zero, feasibility and mass of (3.3),
cell-averaged diagnostic potentials, and the strict full-square numerical
margin corresponding to the independently proved calculus lemma.  It
labels all mesh results as diagnostics.
