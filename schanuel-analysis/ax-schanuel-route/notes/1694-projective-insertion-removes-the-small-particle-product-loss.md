# Note 1694. Projective insertion removes the small-particle product loss

## 1. Exact projective insertion identity

Use (2.1)--(2.2) of Note 1683.  Put \(a=x_n\),
\(Q=\sum_mq_m=N+d\), and define

\[
 r_i=\frac{s_i}{a+s_i},\qquad z=\frac y{a+y},qquad
 p_{\mathbf r}(z)=\prod_{i=1}^d|z-r_i|.                         \tag{1.1}
\]

Let

\[
 A_d(\mathbf s;\boldsymbol\beta)=\det(s_i^{\beta_j})_{i,j=1}^d,
\]

and let \(A_{d+1}(\mathbf s,y;\boldsymbol\beta,\gamma)\) append the
new frequency \(\gamma\).  A direct change of variables gives

\[
 \frac{|y-s_i|}{a+s_i}=\frac{|z-r_i|}{1-z},\qquad
 \frac{dy}{a+y}=\frac{dz}{1-z},                                 \tag{1.2}
\]

and

\[
 w(y)=(1-z)^Q
 \prod_m\{x_m(1-z)+az\}^{-q_m}.                                \tag{1.3}
\]

Therefore the complete random integrand in the scalar edge ratio—not
merely its insertion part—has the exact form

\[
 \boxed{
 \begin{aligned}
 &\prod_{i=1}^d(a+s_i)^{-1}\mathcal I_n(\mathbf s)\\
 &=\int_0^1p_{\mathbf r}(z)(1-z)^{N-1}
 \prod_m\{x_m(1-z)+az\}^{-q_m}
 \left|\frac{A_{d+1}(\mathbf s,az/(1-z);
               \boldsymbol\beta,\gamma)}
 {A_d(\mathbf s;\boldsymbol\beta)}\right|dz.
 \end{aligned}}                                                 \tag{1.4}
\]

This is the main unconditional conclusion.  The apparently dangerous
factor \(\prod(a+s_i)^{-1}\) is exactly cancelled projectively against
the ordinary Vandermonde insertion.  In particular, a particle tending
to zero sends \(r_i\) to zero and is not intrinsically harmful.

## 2. The ordinary polynomial needs no compact-mass event

For every monic real polynomial \(p\) of degree \(d\) and every fixed
interval \(J\) of length \(\ell\), Chebyshev's extremal theorem and
Markov's inequality give

\[
 \int_J|p(z)|dz
 \geq\frac{\ell}{4d^2}\left(\frac\ell4\right)^d.               \tag{2.1}
\]

Indeed \(\|p\|_{L^\infty(J)}\geq2(\ell/4)^d\), while
\(\|p'\|_\infty\leq2d^2\ell^{-1}\|p\|_\infty\); an interval of
length at least \(\ell/(2d^2)\) adjacent to a maximum retains half the
maximum (the displayed constant is deliberately weaker).  Applying
(2.1) to \(p_{\mathbf r}\) costs only \(e^{O(d)}d^2\), uniformly for
all roots \(0<r_i<1\).  Thus neither \(s_{\min}\) nor
\(s_{\max}\) is needed to control the first factor in (1.4).

The remaining alternant quotient cannot simply be removed from the
integral.  It vanishes at the same insertion points and may concentrate
on a different part of \((0,1)\).  Multiplying a lower bound for
\(\int|p|\) by a separate lower bound for the quotient would repeat the
invalid product-integral step audited in Note 1688.

## 3. A solved model edge

If

\[
 \boldsymbol\beta=(0,1,\ldots,d-1),\qquad\gamma=d,              \tag{3.1}
\]

then

\[
 \frac{A_{d+1}(\mathbf s,y)}{A_d(\mathbf s)}
 =\prod_i(y-s_i)
 =a^d(1-z)^{-d}\prod_i(z-r_i).                                 \tag{3.2}
\]

Hence (1.4) contains \(p_{\mathbf r}(z)^2\), and on every fixed
\(J\Subset(0,1)\), Cauchy--Schwarz and (2.1) give

\[
 \int_Jp_{\mathbf r}(z)^2dz
 \geq |J|^{-1}\left(\int_J|p_{\mathbf r}(z)|dz\right)^2
 \geq e^{-O_J(d\log(d+1))}.                                    \tag{3.3}
\]

All node-linear factors in (1.4) are bounded above and below by fixed
constants on \(J\), and \((1-z)^{N-1}\geq e^{-C_JN}\).  Thus this
model scalar edge has the desired \(e^{-O(T\log T)}\) lower bound for
every configuration \(\mathbf s\), with no event at all.

This proves that all-particle compact mass was an artefact in the
ordinary consecutive-frequency case.

## 4. General frequencies: the precise residual

When \(\gamma>\beta_d\), the quotient

\[
 R_{\boldsymbol\beta,\gamma}(y;\mathbf s)
 =\frac{A_{d+1}(\mathbf s,y;\boldsymbol\beta,\gamma)}
       {A_d(\mathbf s;\boldsymbol\beta)}                         \tag{4.1}
\]

is the monic Müntz--Chebyshev residual

\[
 y^\gamma+\sum_{j=1}^dc_jy^{\beta_j},\qquad R(s_i)=0.           \tag{4.2}
\]

Thus a configuration-uniform weighted inequality

\[
 \int_J |p_{\mathbf r}(z)|
 \left|R_{\boldsymbol\beta,\gamma}(az/(1-z);\mathbf s)\right|dz
 \geq e^{-C d\log T}                                           \tag{4.3}
\]

would directly replace compact mass.  Equation (4.3), not tightness of
all particles, is the right Chebyshev target.

At present (4.3) is not proved for an arbitrary economical frequency
set.  A differential annihilator
\(\prod_j(D-\beta_j)\), \(D=d/d\log y\), extracts the leading term with
factor \(\prod_j(\gamma-\beta_j)\), but converting this into an
\(L^1\) lower bound requires a dimension-uniform Markov inequality for
Müntz exponentials.  A naive iterated derivative bound can lose
\(e^{O(d^2\log T)}\).

There is also a combinatorial restriction: (4.2) is monic only when the
new frequency is larger than every old frequency.  Sorting all columns
allows this for a nested initial segment, but arbitrary economical
column deletions in the Bareiss/Ferrers boundary do not automatically
produce only such edges.  Nonterminal insertions require the analogous
coefficient-normalised residual and must be included in any final
theorem.

## 5. A weaker event that already avoids polynomial compact mass

For a terminal insertion, one may still use the HCIZ scalar tube only
on a \(z\)-interval lying above all \(r_i\).  Choosing the tube radius
adaptively gives a conditional lower bound of the form

\[
 e^{-C d\log T}
 (1+\|\log\mathbf s\|_2)^{-2d}
 (1+s_{\max})^{-C N},                                          \tag{5.1}
\]

assuming polynomial frequency gaps.  The derivation is the same Haar
last-column tube as Note 1683, with radius

\[
 \eta\asymp
 \{(1+\|\log\mathbf s\|_2)(1+\|\boldsymbol\beta\|_2)\}^{-1},  \tag{5.2}
\]

so the trace perturbation is bounded and the tube mass is
\(\eta^{2d}\).

Consequently it is enough—not yet proved, but much weaker than (4.1) of
Note 1683—to find an event of mass \(e^{-O(T\log T)}\) on which only

\[
 s_{\max}\leq T^K,qquad
 \log(1+\|\log\mathbf s\|_2)\leq K\log T                        \tag{5.3}
\]

hold.  The second condition permits
\(s_{\min}\geq\exp(-T^K)\), far below every polynomial threshold and
compatible with the shrinking-theta warning in Note 1693.  Small
particles are favourable in (1.4); they enter (5.1) only through the
technical HCIZ tube radius.

The priority is therefore (4.3).  If a Müntz--Markov inequality fails,
(5.3) is the fallback involving only one upper extreme and one
logarithmic linear statistic, never all-particle compact mass.

## 6. Checks

`tools/check-projective-insertion.py` verifies (1.2)--(1.4) numerically,
the exact consecutive-frequency residual (3.2), the Chebyshev--Markov
bound (2.1) on random root configurations, and the terminal monic
Müntz residual in small dimensions.  It does not assert the open
general inequality (4.3) or the probability estimate for (5.3).
