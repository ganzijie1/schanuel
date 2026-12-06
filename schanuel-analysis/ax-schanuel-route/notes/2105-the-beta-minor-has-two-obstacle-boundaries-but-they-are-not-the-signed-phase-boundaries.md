# Note 2105. The beta minor has two obstacle boundaries, but they are not the signed phase boundaries

## 1. Exact continuum functional

For a feature set

\[
 M=\{m_0<\cdots <m_{n-1}\},\qquad v_i=m_i/n,
\]

the Pascal-filtered beta minor is

\[
 |\det H'_M|=\Delta(M)
 {\prod_i(m_i+b)!\prod_{a=0}^{n-1}(q+a)!\over
  \prod_i(m_i+b+q+n)!}.                              \tag{1.1}
\]

Assume

\[
 L/n\to\lambda,\qquad b/n\to\beta,\qquad q/n\to\gamma,
\]

and let the empirical feature measure converge to
\(d\mu(v)=\rho(v)dv\) on \([0,\lambda]\).  Distinct integer features
impose the essential obstacle

\[
 0\leq\rho\leq1,\qquad \int_0^\lambda\rho(v)dv=1.   \tag{1.2}
\]

Put \(f(t)=t\log t-t\), with \(f(0)=0\).  Stirling's formula in
(1.1) gives, up to \(o(n^2)\),

\[
 \boxed{
 \begin{aligned}
 \mathcal I_\beta[\mu]
 ={}&{1\over2}\iint\log|v-w|\,d\mu(v)d\mu(w)\\
 &+\int\{f(v+\beta)-f(v+\beta+\gamma+1)\}\,d\mu(v)\\
 &+\int_0^1 f(\gamma+t)dt .
 \end{aligned}}                                      \tag{1.3}
\]

The apparent \(n^2\log n\) terms cancel exactly:

\[
 {1\over2}-(\gamma+1)+(\gamma+{1\over2})=0.         \tag{1.4}
\]

Thus the beta side has a genuine finite logarithmic-energy limit; no
renormalization has been guessed.

## 2. Obstacle Euler--Lagrange equation

On every free interval where \(0<\rho<1\), the first variation is constant:

\[
 \int\log|v-w|\,d\mu(w)
 +f(v+\beta)-f(v+\beta+\gamma+1)=\ell.               \tag{2.1}
\]

Differentiating in the principal-value sense gives

\[
 \boxed{
 \operatorname {PV}\int {d\mu(w)\over v-w}
 +\log {v+\beta\over v+\beta+\gamma+1}=0.}          \tag{2.2}
\]

On saturated and void intervals (2.1) is replaced by the corresponding
KKT inequalities.  This is why an unconstrained one-cut equilibrium is the
wrong model: the feature lattice has macroscopic density one.

## 3. The actual Catalan ratios

For

\[
 (\lambda,\beta,\gamma)=\left({59\over48},{7\over48},{4\over48}\right),
                                                               \tag{3.1}
\]

a cell-integrated logarithmic-kernel discretization gives the stable
three-zone pattern

\[
 \rho=1\quad(0\lesssim v\lesssim0.495),
\]

\[
 0<\rho<1\quad(0.495\lesssim v\lesssim1.12),
\]

\[
 \rho=1\quad(1.12\lesssim v\leq59/48).               \tag{3.2}
\]

The free-zone potential is constant to about \(10^{-4}\) on grids of
120, 240, and 360 cells.  In the original feature coordinate \(m/L\),
the two obstacle boundaries are approximately

\[
 \boxed{0.403\quad\hbox{and}\quad0.911.}             \tag{3.3}
\]

These are the first two interfaces in this route derived from an actual
Euler--Lagrange problem rather than chosen from an affine grid.

## 4. They are not the signed Catalan interfaces

The nearest tenth-grid common phase is the exact two-jump mask
\((M_1/L,M_2/L)=(0.4,0.9)\).  Exact rational endpoint and beta data,
followed by Arb ball determinants, give

\[
 \mathcal E_1(0.4,0.9)=6.0876595838140854983\ldots,  \tag{4.1}
\]

\[
 \mathcal E_2(0.4,0.9)=7.2805541945415261489\ldots.  \tag{4.2}
\]

Both determinants are certified nonzero.  The score rises by more than
one unit and is substantially worse than the minima in Note 2096.

This does not contradict (3.2).  The beta minor is only one factor in each
Cauchy--Binet summand

\[
 \det U_{:,M}\,\det H_{M,:}.                         \tag{4.3}
\]

Its equilibrium boundaries describe where feature occupancy saturates;
they do not say where the signed \(P/D\) row action should change phase.

## 5. Correct next variational target

Before another nonlinear-interface determinant scan, one needs the
large-deviation rate of the signed Catalan row minor,

\[
 \mathcal I_{\rm row}[\mu,\sigma]
 =\lim {1\over n^2}\log|\det U_{:,M}^{\sigma}|,       \tag{5.1}
\]

where \(\sigma(u,v)\in\{\pm1\}\) is common on the reflected core but
may vary on the tail.  The genuine feature equilibrium maximizes

\[
 \mathcal I_\beta[\mu]+\mathcal I_{\rm row}[\mu,\sigma], \tag{5.2}
\]

subject to (1.2).  A phase boundary must additionally satisfy equality of
the two row actions, not merely the beta KKT equality.

This coupled paired-minor vector equilibrium (CPMVE) is the next analytic
gate.  Equation (1.3) supplies its complete beta component and (2.2)
supplies the exact term which must appear in its Euler--Lagrange equation.
The missing object is now only the signed row-minor rate (5.1).

## 6. Reproducibility

Run

```text
python tools/solve-note2105-beta-equilibrium.py --cells 120
python tools/solve-note2105-beta-equilibrium.py --cells 240
python tools/solve-note2105-beta-equilibrium.py --cells 360
python tools/check-note2105-beta-equilibrium.py
python tools/explore-note2096-two-jump-scale-trend.py --scale 1 --bits 2048 --only 4:9
python tools/explore-note2096-two-jump-scale-trend.py --scale 2 --bits 4096 --only 4:9
```

