# Cauchy extraction consumes the terminal-row formal order

## 1. Exact tail cofactor on a fixed disc

Use the Note 1431 convention

\[
 R_T(t)=\log(1+t)-G_T(t)=t^T h_T(t),
 \qquad T=D+2,                                         \tag{1.1}
\]

where `G_T` contains the terms of degrees below `T`.  The integral formula

\[
 h_T(t)=(-1)^{T+1}\int_0^1{u^{T-1}\over1+tu}\,du       \tag{1.2}
\]

gives, on `|t|<=rho<1`, the sharp-scale two-sided bounds

\[
 \boxed{{1\over T(1+\rho)}\leq |h_T(t)|\leq
        {1\over T(1-\rho)}.}                          \tag{1.3}
\]

For the lower bound, rotate by the constant sign in (1.2) and use
`Re(1/(1+tu))>=1/(1+rho u)>=1/(1+rho)`.  The upper bound is immediate.
At the positive real boundary, Laplace concentration at `u=1` gives

\[
                         T h_T(\rho)\longrightarrow {1\over1+\rho},  \tag{1.4}
\]

so no exponential-in-`T` improvement is hidden in `h_T`.

For a terminal row with tail exponent `a`, Cauchy extraction is exactly

\[
 |[t^s]R_T(t)^a f(t)|
 =|[t^{s-Ta}]h_T(t)^a f(t)|
 \leq \rho^{-(s-Ta)}[T(1-\rho)]^{-a}\|f\|_\rho.       \tag{1.5}
\]

Relative to the unshifted bound `rho^(-s)||f||`, its tail factor is

\[
 \left({\rho^T\over T(1-\rho)}\right)^a.              \tag{1.6}
\]

Thus the gross logarithmic gain per tail-order unit is at most

\[
 \kappa_{\rm tail}(\rho,T)
 =\log(1/\rho)+{\log(T(1-\rho))\over T}.               \tag{1.7}
\]

The second term is only `O(log T/T)`.

## 2. Terminal-row wedge with all constants exposed

Let a grouped determinant term have terminal counts `n_a`, total tail
power `A=sum a n_a`, collision order

\[
 C=\sum_a{n_a\choose2},\qquad W=TA+C,                 \tag{2.1}
\]

and total selected coefficient order `S=sum_r s_r`.  Applying the
exterior Taylor divisibility before Cauchy extraction gives the norm bound

\[
 |\mathcal W_{\boldsymbol a}|
 \leq \rho^{W-S}[T(1-\rho)]^{-A}
       \mathcal B_D(\rho).                            \tag{2.2}
\]

Here `mathcal B_D` is the product of the residual source-vector norms and
the harmless Hadamard dimension factor.  For the monomial triangle one may
take

\[
 \log\mathcal B_D(\rho)
 \leq I_D\log(1+|x|+M_\rho)
      +I_D\log(1+\rho)+{N\over2}\log N,               \tag{2.3}
\]

where

\[
 M_\rho=\|G_T\|_\rho\leq-\log(1-\rho),\quad
 I_D={D+2\choose3},\quad N={D+2\choose2}.             \tag{2.4}
\]

The torus-frequency factor in (2.3) is exact in scale:
`||(1+t)^j||_rho=(1+rho)^j`, and `sum j=I_D`.  Hence it costs
`I_D log(1+rho)=O(D^3)`, rather than changing the leading conclusion.

Equation (2.2) is an **upper** bound.  There is no norm-only positive lower
bound for the wedge: two terminal vectors may be linearly dependent, or a
required Taylor coefficient may vanish.  Any lower bound needs a separate
minor/nondegeneracy theorem.  The scalar inequalities (1.3) do not prevent
exterior cancellation.

## 3. The coefficient-extraction obstruction

For the mixed-radix triangle,

\[
 \boxed{S=\sum_{i+j\leq D}(i(D+1)+j)
          =(D+2)I_D={1\over6}D^4+O(D^3).}             \tag{3.1}
\]

The best forced terminal-row order from Note 1431 is

\[
 W\geq C_D={1\over3}D^{7/2}+O(D^3).                  \tag{3.2}
\]

Thus `W/S~2/sqrt(D)`.  On every fixed disc `rho<1`, (2.2) contains

\[
             \rho^{W-S}=\exp((S-W)\log(1/\rho)),      \tag{3.3}
\]

which is growth, not contraction.  The formal factor `rho^W` cannot be
quoted while silently discarding the larger extraction factor `rho^(-S)`.
The monomial `t^(s-W)` shows that the Cauchy exponent in (1.5) is sharp.

This disproves the existence of a `D`-independent positive effective
`kappa` from fixed-disc Cauchy norms alone.

## 4. Optimizing a radius that approaches one

Let `lambda=log(1/rho)`.  Before paying (2.3), coefficient extraction alone
costs `S lambda`.  To keep it within the Note 1425 arithmetic budget

\[
                         H_D=I_D\log(D+1),             \tag{4.1}
\]

one necessarily has

\[
 \boxed{\lambda\leq {H_D\over S}
                    ={\log(D+1)\over D+2}.}           \tag{4.2}
\]

The frequency and additive-source norms only reduce the available right
side.  Conversely, choosing `rho` with `lambda` a fixed fraction below
(4.2) keeps (2.3) lower order: its new cost is
`O(D^3 log log D)`.  Therefore the best gross collision constant allowed
by this ledger has the scale

\[
                         \kappa_{\rm best}\asymp {\log D\over D}.     \tag{4.3}
\]

The tail cofactor (1.7) has the same scale or a smaller correction, since
`log(T(1-rho))/T=O(log log D/D)` at this radius.

Note 1431 requires

\[
 \kappa>\rho_D={H_D\over C_D}
                  \sim {\log D\over2\sqrt D}.         \tag{4.4}
\]

The exact ratio of the optimistic extraction-limited ceiling to the
required threshold is

\[
 {H_D/S\over H_D/C_D}={C_D\over S}
                         \sim {2\over\sqrt D}\longrightarrow0.       \tag{4.5}
\]

Hence the optimized Cauchy constant misses the threshold by a factor
asymptotic to `sqrt(D)/2`.  This failure occurs before the frequency,
additive-growth and cancellation costs are charged.

## 5. Verdict

The `D^(7/2)` terminal-row order remains a correct formal divisibility
statement.  It does not become enough analytic smallness under a single
disc Cauchy estimate:

1. fixed `rho<1` gives no positive net contraction because `S=Theta(D^4)`
   exceeds `W=Theta(D^(7/2))`;
2. optimizing `rho -> 1` limits the usable constant to
   `Theta(log D/D)`, below the required `Theta(log D/sqrt D)`;
3. `h_T^a` and the frequencies `j` do not repair the missing half-power;
4. no analytic lower bound for the terminal wedge follows from norms alone.

A viable proof would need an additional normalization that removes the
full coefficient-extraction cost `rho^(-S)` without paying its arithmetic
height, or a genuinely two-scale interpolation estimate whose contraction
ratio is independent of that normalization.  Ordinary one-radius Cauchy
theory does not supply it.

## 6. Verification

`tools/check-cauchy-terminal-row-contraction.py` verifies the exact tail
integral and bounds, the triangle sums, the sharp coefficient estimate,
the relaxed collision minimum, and the comparison (4.2)--(4.5).
