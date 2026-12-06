# Note 1700. The terminal scalar weight has only fixed-\(S\) linear cost

## 1. Statement

Use the adjacent scalar insertion of Notes 1683 and 1694. Thus

\[
 N=ST,\qquad d=\sum_{m=1}^S\ell_m,\qquad
 q_m=T+\ell_m,\qquad \sum_mq_m=N+d,
\tag{1.1}
\]

and the distinguished node is \(a=x_n\). Assume that the nodes are
\(x_m=b^{n_m}>0\), and put

\[
 H_S=\max_m|n_m|.
\tag{1.2}
\]

Fix \(J=[z_0,z_1]\Subset(0,1)\). For every old particle configuration and
every terminal economical insertion
\(\beta_1<\cdots<\beta_d<\gamma\), with polynomial frequency gaps and
range as in Note 1696,

\[
 \boxed{
 \prod_{i=1}^d(a+s_i)^{-1}{\cal I}_n(\mathbf s)
 \ge
 \exp\{-O_{J,\alpha}(d\log T)-O_{J,S,b}(T)\}.}
\tag{1.3}
\]

Consequently the actual adjacent partition-function ratio satisfies

\[
 {Z_{d+1}(\boldsymbol\ell+e_n;\boldsymbol\beta,\gamma)
  \over Z_d(\boldsymbol\ell;\boldsymbol\beta)}
 \ge
 \exp\{-O_{J,\alpha}(d\log T)-O_{J,S,b}(T)\}.
\tag{1.4}
\]

This is configuration-uniform and contains no compact-mass event.

## 2. Exact weight lower bound

Equation (1.4) of Note 1694 is

\[
 \prod_i(a+s_i)^{-1}{\cal I}_n(\mathbf s)
 =\int_0^1 p_{\mathbf r}(z)\,W(z)
 \left|R_{\mathbf s}\!\left({az\over1-z}\right)\right|dz,
\tag{2.1}
\]

where

\[
 p_{\mathbf r}(z)=\prod_i|z-r_i|,\qquad
 r_i={s_i\over a+s_i},
\tag{2.2}
\]

and

\[
 W(z)=(1-z)^{N-1}
 \prod_{m=1}^S\{x_m(1-z)+az\}^{-q_m}.
\tag{2.3}
\]

Let \(c_J=1-z_1\). Since \(x_m(1-z)+az\) is a convex combination of
\(x_m\) and \(a\), for every \(z\in J\),

\[
 W(z)\ge e^{-\Omega_J},
\tag{2.4}
\]

with the completely explicit choice

\[
 \Omega_J=(N-1)\log(c_J^{-1})
 +\sum_{m=1}^Sq_m\log^+\!\max(x_m,a).
\tag{2.5}
\]

For \(x_m=b^{n_m}\) and \(a=x_n\),

\[
 \log^+\!\max(x_m,a)\le H_S|\log b|,
\tag{2.6}
\]

so

\[
 \Omega_J\le
 (N-1)\log(c_J^{-1})+(N+d)H_S|\log b|.
\tag{2.7}
\]

In the working range \(d\le\delta ST\), this is
\(O_{J,S,b}(T)\) for fixed \(S\).

The dependence on \(S\) must not be hidden. For the standard node packet
with \(H_S=O(S)\), (2.7) is in general

\[
 O_J(ST)+O_b(S^2T).
\tag{2.8}
\]

It is not an \(S\)-uniform \(O(ST)\) bound. The project ledger fixes \(S\)
first and then takes \(T\) large; in that order

\[
 {S^2T\over ST\log T}={S\over\log T}\longrightarrow0.
\tag{2.9}
\]

Thus the scalar weight is strictly below the leading
\(O(ST\log T)\) scale in the required \(S\)-then-\(T\) ledger.

## 3. Scaling the Müntz remainder

Put

\[
 u={y\over a}={z\over1-z},\qquad u_i={s_i\over a}.
\tag{3.1}
\]

The terminal residual from Note 1694 has the form

\[
 R_{\mathbf s}(y)=y^\gamma+\sum_{j=1}^dc_jy^{\beta_j}.
\tag{3.2}
\]

Therefore

\[
 R_{\mathbf s}(au)=a^\gamma\widetilde R_{\mathbf u}(u),
\qquad
 \widetilde R_{\mathbf u}(u)
 =u^\gamma+\sum_{j=1}^dc_ja^{\beta_j-\gamma}u^{\beta_j}.
\tag{3.3}
\]

The scaled remainder is again monic, has the same frequencies, and vanishes
at every \(u_i\). Moreover

\[
 \prod_i{u-u_i\over1+u_i}
 =(1-z)^{-d}\prod_i(z-r_i),
\tag{3.4}
\]

so

\[
 p_{\mathbf r}(z)
 =(1-z)^d\left|\prod_i{u-u_i\over1+u_i}\right|.
\tag{3.5}
\]

The map \(z\mapsto u=z/(1-z)\) sends \(J\) to a fixed positive interval
and has Jacobian bounded above and below by constants depending only on
\(J\). The factor \((1-z)^d\) costs only \(e^{-O_J(d)}\).

Applying Note 1696 on the \(u\)-interval gives

\[
 \int_Jp_{\mathbf r}(z)
 \left|\widetilde R_{\mathbf u}\!\left({z\over1-z}\right)\right|dz
 \ge \exp\{-O_{J,\alpha}(d\log T)\}.
\tag{3.6}
\]

The factor \(a^\gamma\) in (3.3) contributes at worst

\[
 \exp\{-\gamma|\log a|\}
 \ge\exp\{-\gamma H_S|\log b|\}.
\tag{3.7}
\]

For the economical order \(\gamma=O_\alpha(\sqrt d)\), this is absorbed
by the right side of (3.6), or by the fixed-\(S\) linear term.

Combining (2.4), (3.3), and (3.6) proves (1.3).

## 4. From the conditional insertion to the actual adjacent ratio

The exact Fubini identity of Note 1683 is

\[
 {Z_{d+1}\over Z_d}
 ={1\over d+1}\,
 {\mathbb E}_{\mu_d}\left[
 \prod_i(a+s_i)^{-1}{\cal I}_n(\mathbf s)\right].
\tag{4.1}
\]

The lower bound (1.3) holds for every configuration, including collision
limits. Taking the expectation preserves it. The extra factor \(1/(d+1)\)
costs only \(O(\log T)\), proving (1.4).

Cycling through all \(S\) nodes would sum these scalar costs. Note 1700
asserts the single scalar adjacent ratio (4.1); any balanced-layer use must
retain that additional sum and the already stated order of limits.

## 5. Scope

This closes the scalar-weight condition left in Note 1696 for a terminal
increasing-frequency insertion. It does not address the nonterminal
base-exchange factor isolated in Notes 1698--1699, nor the projective
coefficient-height problem. Hence it is a terminal scalar theorem, not a
proof of the full selected-place lemma or Schanuel's conjecture.

tools/check-terminal-scalar-weight.py verifies the projective scaling
identities, the pointwise weight bound, the explicit \(\Omega_J\) ledger,
and the absence of a concealed claim that the possible \(S^2T\) term is
\(S\)-uniformly linear.
