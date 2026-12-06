# Note 1683. A distinct-node scalar edge reduces to one compact-mass bound

## 1. The correct edge is one row and one column

Put \(N=ST\).  After \(L\) complete jet layers the full block has
\(d=SL\) nonpivot columns.  Its positive biorthogonal partition function is

\[
 Z_d(\boldsymbol\ell;\boldsymbol\beta)
 =\frac1{d!}\int_{(0,\infty)^d}
 \mathcal V_d(\mathbf s;\boldsymbol\beta)
 \prod_{i=1}^d\prod_{m=1}^S(x_m+s_i)^{-(T+\ell_m)}\,d\mathbf s,       \tag{1.1}
\]

where

\[
 \mathcal V_d(\mathbf s;\boldsymbol\beta)
 =|\Delta(\mathbf s)|\,|\det(s_i^{\beta_j})|,
\qquad \ell_1+\cdots+\ell_S=d.
\]

At a complete layer \(\ell_m=L\).  The actual Bareiss/Schur step adds
one row at one node \(x_n\) and one frequency \(\beta_{d+1}\).  Thus it
changes

\[
 (d,\boldsymbol\ell)\longmapsto(d+1,\boldsymbol\ell+e_n),            \tag{1.2}
\]

not immediately \(d\mapsto d+S\).  Cycling (1.2) through the \(S\)
nodes gives \(L\mapsto L+1\).  If the auxiliary column budget is
\(M\leq(1+\delta)ST\), then \(d=M-N\leq\delta ST\), hence
\(L\leq\delta T\).  All constants below are uniform in this range for
fixed \(S,\delta\).

This note proves the following reduction.

> If the old ensemble puts at least \(\exp(-CT\log T)\) mass on a
> polynomial annulus \([T^{-K},T^K]^d\), then every scalar ratio in
> (1.2) is at least \(\exp(-C'T\log T)\).

The compact-mass assertion itself is isolated in Section 4 and remains
unproved.

## 2. Exact scalar conditional insertion

Let \(\mu_d^{\boldsymbol\ell}\) be the probability measure obtained by
normalizing (1.1), and abbreviate

\[
 w_{\boldsymbol\ell}(s)=
 \prod_m(x_m+s)^{-(T+\ell_m)}.
\]

Symmetry and Fubini give the exact identity

\[
 \frac{Z_{d+1}(\boldsymbol\ell+e_n;\boldsymbol\beta_{d+1})}
      {Z_d(\boldsymbol\ell;\boldsymbol\beta_d)}
 =\frac1{d+1}\,
 \mathbb E_{\mu_d^{\boldsymbol\ell}}\!\left[
  \prod_{i=1}^d(x_n+s_i)^{-1}\,\mathcal I_n(\mathbf s)\right],      \tag{2.1}
\]

where

\[
 \mathcal I_n(\mathbf s)=
 \int_0^\infty
 \frac{\mathcal V_{d+1}(\mathbf s,y;\boldsymbol\beta_{d+1})}
      {\mathcal V_d(\mathbf s;\boldsymbol\beta_d)}
 \frac{w_{\boldsymbol\ell}(y)}{x_n+y}\,dy.                           \tag{2.2}
\]

Coincident variables are interpreted by continuity.  On the polynomial
annulus,

\[
 \prod_{i=1}^d(x_n+s_i)^{-1}
 \geq(x_n+T^K)^{-d}=\exp[-O_{S,\delta,K}(T\log T)].                  \tag{2.3}
\]

This is the bulk cancellation sought in Note 1682: increasing one knot
multiplicity charges every old particle only once.  Multiplying \(S\)
successive scalar ratios recovers the balanced adjacent-layer ratio.

## 3. The insertion integral has edge-size cost

Write \(t_i=\log s_i\).  With normalized Haar measure, HCIZ says

\[
 \frac{\det(e^{t_i\beta_j})}
      {\Delta(\mathbf t)\Delta(\boldsymbol\beta)}
 =\frac1{G_d}\int_{U(d)}
 e^{\operatorname{tr}(TUBU^*)}\,dU,
 \qquad G_d=\prod_{j=1}^{d-1}j!.                                   \tag{3.1}
\]

Choose \(y\) in a fixed interval whose logarithm \(u\) lies a fixed
distance above \(K\log T\) and is still \(O(\log T)\).  We use the
following elementary scalar tube lemma.

**Haar tube lemma.**  For Haar \(V\in U(d+1)\), the squared modulus
\(|V_{d+1,d+1}|^2\) has the \(\operatorname{Beta}(1,d)\) law.  Therefore

\[
 \Pr\{1-|V_{d+1,d+1}|^2\leq\epsilon^2\}=\epsilon^{2d}.               \tag{3.2}
\]

On this event a stabilizer decomposition of Haar measure writes \(V\),
up to operator-norm \(O(\epsilon)\), as
\(\operatorname{diag}(U,e^{i\theta})\), where \(U\) is Haar in \(U(d)\).
Indeed, the last column of a Haar unitary is uniform on the complex
unit sphere; its squared coordinates have the Dirichlet
\((1,\ldots,1)\) law.  Conditioning on the last column leaves Haar
measure on its orthogonal complement.  This proves both (3.2) and the
stated disintegration, with no dimension-dependent chart constant.

Take \(\epsilon=T^{-C_0}\).  The trace perturbation from the block
diagonal matrix is at most

\[
 O\!\left(\epsilon
 \|\operatorname{diag}(\mathbf t,u)\|_F
 \|\operatorname{diag}(\boldsymbol\beta_{d+1})\|_F\right).          \tag{3.3}
\]

In the Hermite range \(-1<\beta_j<N\), this is \(O(1)\) after increasing
the fixed \(C_0\), while (3.2) costs only \(O(d\log T)=O(T\log T)\).
The quotient \(G_d/G_{d+1}=1/d!\), the \(d\) old--new factors in each
of \(\Delta(\mathbf s)\), \(\Delta(\mathbf t)\), and
\(\Delta(\boldsymbol\beta)\), the interval length, and the one
new-particle weight also have logarithm \(O_{S,\delta,K}(T\log T)\).
Polynomially small frequency gaps cost only \(O(d\log T)\).
Consequently,

\[
 \inf_{\mathbf s\in[T^{-K},T^K]^d}\mathcal I_n(\mathbf s)
 \geq\exp[-C_1T\log T].                                            \tag{3.4}
\]

The normalized HCIZ quotient has a confluent limit, so collisions among
the old particles do not invalidate (3.4).  Combining (2.1), (2.3),
and (3.4) proves the reduction in Section 1.

## 4. The one missing distinct-node inequality

What has **not** been proved is the uniform tightness estimate

\[
 \boxed{\quad
 \mu_d^{\boldsymbol\ell}
 \{T^{-K}\leq s_i\leq T^K\ (1\leq i\leq d)\}
 \geq e^{-CT\log T},
 \quad d\leq\delta ST.
 \quad}                                                            \tag{4.1}
\]

**Status warning (Note 1693).**  This assertion may be false under only
the frequency-window and polynomial-gap hypotheses used below.  In the
coalesced Muttalib--Borodin subfamily
\(\beta_j=(j-1)/\sqrt d\), fixed-parameter hard-edge theory formally
predicts a polynomial-threshold gap much smaller than
\(e^{-CT\log T}\).  That prediction is not yet a rigorous counterexample,
because the available asymptotics are not uniform as
\(\theta=d^{-1/2}\to0\).  Consequently (4.1) must not be used as a
generic pending lemma: a successful replacement must exploit the actual
two-dimensional economical frequency set or prove an anti-collapse
property excluding this shrinking-theta regime.

Note 1694 gives the preferred replacement: after the projective change
\(r=s/(x_n+s)\), \(z=y/(x_n+y)\), the outside product cancels exactly
against the ordinary insertion Vandermonde.  The scalar edge reduces to
a weighted Müntz-residual integral and no longer intrinsically requires
any lower bound on \(s_{\min}\).  Thus future work should target that
residual inequality rather than try to prove (4.1) in its current
generality.

Crude comparison with one coalesced beta-prime weight loses
\(O(T^2)\).  A loop equation would prove (4.1) if it supplied suitable
polynomial tail bounds for the smallest and largest particles.  Since
all intermediate particles lie between those two, only the two edge
tails need control; (4.1) is narrower than a full large-deviation
theorem.

The exact Feynman--Dirichlet identity

\[
 \prod_{m=1}^S(s+x_m)^{-a}
 =\mathbb E_{U\sim\operatorname{Dir}(a,\ldots,a)}
 (s+\textstyle\sum_mU_mx_m)^{-Sa}                                  \tag{4.2}
\]

does not by itself prove (4.1): different particles carry independent
Dirichlet variables, so replacing them by one common random centre is
invalid.  Multiple-orthogonal-polynomial edge estimates or a direct
loop equation are the most precise remaining options.

## 5. Finite checks

tools/check-distinct-node-adjacent-ratio.py verifies (4.2), the moment
determinant representation of (1.1), agreement with the coalesced
closed formula, and positivity of finite distinct-node scalar ratios.
Those computations support edge-size logarithms but do not prove
(4.1).
