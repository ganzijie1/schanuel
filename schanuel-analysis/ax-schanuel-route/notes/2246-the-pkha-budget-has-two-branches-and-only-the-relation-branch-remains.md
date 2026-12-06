# Note 2246. The PKHA budget has two branches, and only the relation branch remains

## 1. The exact reference dichotomy

Proposition 12.3 of arXiv:2611.39117 bounds every selected minor by

\[
 \frac{\log|\Delta_H|}{M_HH}
 \le E_{\rm an}+o(1)+
 \max\{-\Gamma_H,-\Psi_H\}.                       \tag{1.1}
\]

In the source, \(\Psi_H=\nu(A(1-\eta)-\bar b_H)\).  The maximum is not a
cosmetic feature: it is the output of the occupancy dichotomy.  Thus a
large collision constant \(\Gamma_H\) cannot pay a weak second branch.

For a relation packet the necessary replacement is

\[
 \Psi_H\rightsquigarrow\Psi_{P,\mathbf N,H},       \tag{1.2}
\]

coming from the shifted-Ferrers relation border and its shared
Kummer--Hankel reservoir.

## 2. Exact norm criterion

Let \(A_{P,\mathbf N}\) be the normalized sum of the arithmetic lower-bound
cost, analytic error, Hilbert clearing, center factors and completion
costs for a fixed border and cutoff.  If

\[
 \liminf_H\Gamma_H>A_{P,\mathbf N}+\delta,
 \qquad
 \liminf_H\Psi_{P,\mathbf N,H}>A_{P,\mathbf N}+\delta              \tag{2.1}
\]

for some \(\delta>0\), then every cleared complete bordered Pluecker
coordinate has norm at most

\[
 \exp\bigl(-\delta M_HH+o(M_HH)\bigr)<1,           \tag{2.2}
\]

and hence is zero.  Both inequalities in (2.1) are necessary for this
argument.

## 3. The collision branch is quantitatively available

Lemma 13.2 of the source gives

\[
 \frac{K\theta^m}
 {(m+1)\cdots(m+k+1)v^{k+1}A^mN}
 \ge \frac{\varrho^m}
 {2^{z+k+1}c_N(m+1)\cdots(m+k+1)},
 \qquad \varrho>1.                                \tag{3.1}
\]

Consequently \(\Gamma\), the positive \((k+1)\)-st root of this ratio
times a fixed occupancy factor, is unbounded as the auxiliary dimension
parameter \(T\) grows.  Once the finite packet ledger
\(A_{P,\mathbf N}\) is known, the first inequality of (2.1) can therefore
be met.  This conclusion uses the source's genuine every-selection
quantifier.

This does **not** finish PKHA, because (3.1) says nothing about the
second inequality.

## 4. The remaining local theorem

Write \(\epsilon_{\mathbf N}\) for the vector of anisotropic logarithm
tails.  The missing statement is now the following relation-border
Hankel valuation theorem (RBHV).

> For every fixed first nonzero Taylor border \((P,r,k)\), there is a
> cofinal anisotropic family \(\mathbf N\) and width-\(m\) shared
> Kummer--Hankel packets such that, uniformly for every low-occupancy
> column selection,
> \[
>  \log|\Pi_{m,\mathbf N,J}|_{\sigma}
>  -\log|\Pi^{\rm pivot}_{m,\mathbf N,J}|_{\sigma}
>  \le-\kappa_{P,\mathbf N}m^2+o(m^2),             \tag{4.1}
> \]
> after exact finite-place content is included, and the packed normalized
> rate satisfies
> \(\Psi_{P,\mathbf N}>A_{P,\mathbf N}+\delta\).

The phrase "after exact finite-place content" is essential.  Note 2244
shows that an isolated algebraic Hilbert block cannot satisfy (4.1) with
a strict all-place surplus.  The surplus must be a *relative valuation*
of the relation border against the shared pivot reservoir.

## 5. Why cofinal cutoffs, not every cutoff

For \(0<\rho<1\), the logarithm tail obeys

\[
 0<\sum_{j>N}\frac{\rho^j}{j}
 \le \frac{\rho^{N+1}}{(N+1)(1-\rho)}.             \tag{5.1}
\]

Thus the analytic part of a genuine relation valuation can grow linearly
with \(N\).  But its lcm and conjugate costs also grow linearly with
\(N\); the sign of the *net* coefficient is precisely what RBHV must
compute.  No argument presently justifies a surplus for an arbitrary
small fixed cutoff.

The closure order is therefore:

1. fix \((P,r,k)\);
2. establish RBHV on a cofinal cutoff family;
3. for each such cutoff choose the reference parameters so that the
   collision branch also beats its complete ledger;
4. let the outer interpolation height tend to infinity, extract exact
   zeros, discard the amplifier, and only then apply anisotropic tail
   rigidity.

This leaves one local, relation-aware determinant valuation, rather than
an unspecified global nonvanishing problem.

## 6. Verification

Run `python tools/check-note2246-two-branch-budget.py`.

Primary source: <https://arxiv.org/html/2611.39117>, Lemma 12.2,
Proposition 12.3 and Lemma 13.2.
