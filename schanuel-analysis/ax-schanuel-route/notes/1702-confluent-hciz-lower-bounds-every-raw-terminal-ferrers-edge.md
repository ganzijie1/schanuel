# Note 1702. Confluent HCIZ lower-bounds every raw terminal Ferrers edge

## 1. The theorem

Fix distinct real logarithmic nodes \(z_1,\ldots,z_S\).  Let a Hermite
Ferrers shape contain rows

\[
 (m,\ell),\quad 0\leq\ell<q_m,\qquad \sum_mq_m=N.
\]

Every first surviving edge is \((a,q_a)\), with no balance assumption.
For \(B_0=\{\beta_1<\cdots<\beta_N\}\) and \(e>\beta_N\), put

\[
 D_{\mathbf q}(B_0)=
 \det(\beta_j^\ell e^{z_m\beta_j})_{(m,\ell),j},\qquad
 R_{e,a}^{B_0}=
 {D_{\mathbf q+\mathbf1_a}(B_0\cup e)\over D_{\mathbf q}(B_0)}. \tag{1.1}
\]

For real vectors define

\[
 H_d(\mathbf t,\boldsymbol\gamma)=
 \int_{U(d)}\exp\{\operatorname{tr}(T U\Gamma U^*)\}\,dU.       \tag{1.2}
\]

Repeated row parameters are allowed by continuity.  If
\(\mathbf z^{\mathbf q}\) contains \(q_m\) copies of \(z_m\), then

\[
 \boxed{
 |R_{e,a}^{B_0}|=
 q_a!\prod_{m\ne a}|z_a-z_m|^{q_m}
 {\,\prod_{j=1}^N(e-\beta_j)\over N!}
 {H_{N+1}(\mathbf z^{\mathbf q}\cup z_a,B_0\cup e)
  \over H_N(\mathbf z^{\mathbf q},B_0)}.}                      \tag{1.3}
\]

For every fixed \(0<\delta\leq1/4\), the last quotient obeys

\[
 {H_{N+1}\over H_N}\geq
 \delta^{2N}\exp\{ez_a-C_0\delta
 \|\mathbf z^{\mathbf q}\cup z_a\|_2
 \max(|e|,\max_j|\beta_j|)\}.                                 \tag{1.4}
\]

Assume the economical frequencies have

\[
 |\gamma-\gamma'|\geq(T+2)^{-C_\alpha},\qquad
 |\gamma|\leq C_\alpha\sqrt{T+1},\qquad N=ST.                 \tag{1.5}
\]

For fixed \(S,z,\alpha\), uniformly over all Ferrers shapes, all first
edges, and all terminal \(e\),

\[
 \boxed{|R_{e,a}^{B_0}|\geq
 \exp\{-O_{S,z,\alpha}(T\log(T+2))\}.}                         \tag{1.6}
\]

Thus the individual raw selected-place residual lower bound is closed.
Cancellation among several residuals is a separate arithmetic problem.

## 2. Distinct rows and the dimension jump

Set \(G_d=\prod_{p=1}^{d-1}p!\).  The HCIZ formula reads

\[
 \det(e^{t_i\gamma_j})=
 {\Delta(\mathbf t)\Delta(\boldsymbol\gamma)\over G_d}
 H_d(\mathbf t,\boldsymbol\gamma).                            \tag{2.1}
\]

For distinct \(t_1,\ldots,t_N,y\), division of the \(N+1\) formula by
the \(N\) formula, using \(G_{N+1}/G_N=N!\), gives

\[
 \left|{\det(e^{s_i\gamma_j})_{s=\mathbf t\cup y,\,
 \gamma=B_0\cup e}\over\det(e^{t_i\beta_j})}\right|
 =\prod_i|y-t_i|\,
 {\prod_j(e-\beta_j)\over N!}\,{H_{N+1}\over H_N}.            \tag{2.2}
\]

There are exactly \(N\) new frequency gaps, not a quadratic number.

## 3. Arbitrary Ferrers confluence

Approximate old rows by
\(t_{m,\ell}=z_m+\varepsilon\xi_{m,\ell}\), and the new row by
\(y=z_a+\varepsilon\xi_{a,q_a}\), with distinct offsets.  The usual
confluent expansion is

\[
 {\det(e^{t_{m,\ell}\beta_j})\over
  \varepsilon^{\sum_m\binom{q_m}{2}}\prod_m\Delta(\xi_m)}
 \longrightarrow
 \det\left({\beta_j^\ell\over\ell!}e^{z_m\beta_j}\right).     \tag{3.1}
\]

The new within-node row factors are

\[
 \varepsilon^{q_a}\prod_{\ell<q_a}
 (\xi_{a,q_a}-\xi_{a,\ell}),                                  \tag{3.2}
\]

and conversion from the factorial-normalised new jet to the raw jet
multiplies by \(q_a!\).  All other row insertion factors tend to

\[
 \prod_{m\ne a}|z_a-z_m|^{q_m}.                               \tag{3.3}
\]

Since HCIZ integrals are continuous and positive at collisions, the
limit of (2.2) is exactly (1.3).  This also proves that the local
factorial is \(q_a!\) for every nonrectangular Ferrers shape.

## 4. Haar last-column tube

Disintegrate Haar measure on \(U(N+1)\) by its last column \(v\) and
conditional Haar \(W\in U(N)\) on \(v^\perp\).  The projective cap

\[
 {\cal C}_\delta=\{v:1-|v_{N+1}|^2\leq\delta^2\}
\]

has exact mass

\[
 \Pr({\cal C}_\delta)=\delta^{2N}.                             \tag{4.1}
\]

After removing the irrelevant phase, a two-plane unitary \(V(v)\)
sends the last coordinate vector to \(v\) and satisfies
\(\|V-I\|_F\leq C_0\delta\).  Put

\[
 Y_W=\operatorname{diag}(W\operatorname{diag}(B_0)W^*,e),
 \quad T_+=\operatorname{diag}(\mathbf t,y).
\]

Uniformly in \(W\), the Frobenius trace inequality gives

\[
 |\operatorname{tr}T_+(VY_WV^*-Y_W)|
 \leq C_0\delta\|T_+\|_2\max(|e|,\max_j|\beta_j|).             \tag{4.2}
\]

At \(V=I\), the exponent is exactly

\[
 ey+\operatorname{tr}(\operatorname{diag}(\mathbf t)
 W\operatorname{diag}(B_0)W^*).                              \tag{4.3}
\]

Restricting the last-column integral to the cap and then integrating
\(W\) proves

\[
 H_{N+1}(\mathbf t\cup y,B_0\cup e)\geq
 \delta^{2N}e^{ey-C_0\delta\|\mathbf t\cup y\|_2L_\beta}
 H_N(\mathbf t,B_0),                                          \tag{4.4}
\]

where \(L_\beta=\max(|e|,\max_j|\beta_j|)\).  Passing to row collisions
proves (1.4).

## 5. Ledger and scope

Polynomial separation makes the frequency product cost
\(O(N\log T)\).  Since \(q_a!/N!\geq1/N!\), its factorial cost is also
\(O(N\log N)\).  Fixed distinct nodes make (3.3) cost \(O_z(N)\), and
the fixed cap costs \(O(N)\).  Finally

\[
 \|\mathbf z^{\mathbf q}\cup z_a\|_2=O_z(\sqrt N),\qquad
 L_\beta=O_\alpha(\sqrt T),
\]

so the trace perturbation is \(O_{S,z,\alpha}(T)\).  This proves (1.6)
uniformly over every composition \(\sum q_m=N\).

Together with Note 1701, the lowest chart now has controlled
conditioning and individually controlled raw terminal residuals.  The
remaining selected-place obstruction is the possible cancellation in

\[
 \sum_{e\in E_0}c_eR_{e,a}^{B_0}.
\]

The accompanying checker verifies the dimension factorial, exact
unbalanced confluence constants, all edge positions of a small Ferrers
shape, the cap exponent, and the linear frequency-gap count.
