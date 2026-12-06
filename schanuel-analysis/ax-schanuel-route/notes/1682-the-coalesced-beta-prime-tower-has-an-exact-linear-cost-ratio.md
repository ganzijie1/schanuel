# Note 1682. The coalesced beta-prime tower has an exact linear-cost adjacent ratio

## 1. The large-depth question

The fixed-depth estimates of Notes 1679--1681 do not by themselves cover
the Schneider--Lang range.  There the extra-jet depth can satisfy

\[
 L\asymp T,
\]

so the complete Schur block has size \(d=SL\asymp T\).  A lower bound for
the whole \(d\)-by-\(d\) determinant can naturally have logarithm of order
\(T^2\).  The needed object is instead the adjacent Schur ratio
\(\Delta_{L+1}/\Delta_L\), for which the common bulk free energy should
cancel.

This note proves that cancellation exactly in the coalesced-node model.
It is a calibration theorem, not yet the distinct-node estimate needed by
the main argument.

## 2. An exact beta-prime alternant integral

For \(x>0\), integers \(d\geq1\), a real number \(A\), and

\[
 -1<\beta_1<\cdots<\beta_d<A-d,
\]

put

\[
 \begin{aligned}
 Z_d(A,x;\boldsymbol\beta)
  =\int_{0<s_1<\cdots<s_d}
  \Delta(s)\det(s_a^{\beta_j})_{a,j=1}^d
  \prod_{a=1}^d(x+s_a)^{-A}\,ds_a .
 \end{aligned}                                                   \tag{2.1}
\]

Both alternants have the same sign on the ordered chamber, so the
integrand is positive.  Andreief's identity gives

\[
 Z_d=\det\left(
 \int_0^\infty s^{\beta_j+i}(x+s)^{-A}\,ds
 \right)_{0\leq i<d,\ 1\leq j\leq d}.                         \tag{2.2}
\]

The moment in (2.2) is

\[
 \mu_i(\beta)=
 x^{\beta+i-A+1}
 {\Gamma(\beta+i+1)\Gamma(A-\beta-i-1)\over\Gamma(A)}.
                                                                    \tag{2.3}
\]

Writing both gamma factors relative to the two endpoints gives

\[
 \mu_i(\beta)=
 {x^{\beta-A+1}\Gamma(\beta+1)\Gamma(A-d-\beta)\over\Gamma(A)}
 x^i(\beta+1)_i(A-d-\beta)_{d-i-1}.                         \tag{2.4}
\]

The polynomials

\[
 p_i(\beta)=(\beta+1)_i(A-d-\beta)_{d-i-1},\qquad0\leq i<d,
\]

all have degree \(d-1\), and their coefficient determinant is

\[
 \det[p_i]_{\{1,\beta,\ldots,\beta^{d-1}\}}
 =\prod_{j=1}^{d-1}(A-j)^{d-j}.                              \tag{2.5}
\]

Consequently (2.2) has the exact closed form

\[
 \boxed{
 \begin{aligned}
 Z_d(A,x;\boldsymbol\beta)
  ={}&x^{\sum_j\beta_j+d(1-A)+d(d-1)/2}\Delta(\beta)\\
 &\times\prod_{j=1}^d
 {\Gamma(\beta_j+1)\Gamma(A-d-\beta_j)\over\Gamma(A)}
 \prod_{j=1}^{d-1}(A-j)^{d-j}.
 \end{aligned}}                                               \tag{2.6}
\]

Thus no uncontrolled determinant remains in the coalesced model.

## 3. Why the tower scaling is critical

For the \(S\)-centre tower, set

\[
 N=ST,\qquad d=SL,\qquad A=S(T+L)=N+d.                       \tag{3.1}
\]

Then the apparently moving terminal gamma factor in (2.6) is actually

\[
 \Gamma(A-d-\beta)=\Gamma(N-\beta),                          \tag{3.2}
\]

which is independent of \(L\).  Passing from \(L\) to \(L+1\) changes
\(d\) by only the fixed number \(S\).  Hence all old column gamma factors
cancel from the adjacent quotient.  The remaining contributions are:

1. the \(S\) new column gamma factors;
2. the cross-frequency product contributed by
   \(\Delta(\boldsymbol\beta_{d+S})/\Delta(\boldsymbol\beta_d)\);
3. the quotient of the explicit products in (2.5);
4. an explicit power of \(x\).

If the frequencies have polynomial size and inverse gaps in \(T\), and
stay a polynomial distance from the endpoint \(N\), Stirling's formula
therefore gives

\[
 -\log {Z_{d+S}(N+d+S,x;\boldsymbol\beta_{d+S})
          \over
          Z_d(N+d,x;\boldsymbol\beta_d)}
 =O_{S,x}(T\log T).                                         \tag{3.3}
\]

The important point is that (3.3) remains valid for \(L\asymp T\).
Although each partition function separately has a quadratic bulk
logarithm, its adjacent quotient has only the required linear-times-log
cost.

## 4. Relation to the genuine distinct-node tower

After the common base-pivot normalization, the exact Stieltjes formula is

\[
 {R_k(n,\beta)\over\binom\beta N}
 =(-1)^k A_N(\beta)
 \int_0^\infty {s^\beta\over(x_n+s)^{k+1}}
 \prod_{m=1}^S(x_m+s)^{-T}\,ds,                             \tag{4.1}
\]

where

\[
 A_N(\beta)={\Gamma(N+1)\over
 \Gamma(N-\beta)\Gamma(\beta+1)}.
\]

For rows \((n,k)\), \(1\leq n\leq S\), \(0\leq k<L\), the confluent
Cauchy determinant turns the full Andreief weight into

\[
 \prod_{m=1}^S(x_m+s)^{-(T+L)}.                             \tag{4.2}
\]

If all \(x_m\) coalesce, (4.2) is exactly the beta-prime weight in
(2.1) with \(A=S(T+L)=N+d\), so (2.6) applies.  For distinct nodes,
however, crude comparison with \((x+s)^{-A}\) can lose \(O(T^2)\) in
each partition function.  Such a comparison does not prove cancellation
in their quotient.

The next precise target is therefore:

> Prove a distinct-node analogue of (3.3), uniformly for
> \(L\leq cT\), directly for the adjacent biorthogonal partition ratio,
> rather than by separately bounding its numerator and denominator.

This target is narrower than an arbitrary selected-place measure.  It is
also still open here.  The exact coalesced calculation proves that large
tower depth itself does not force a quadratic loss; the unresolved issue
is stability of the adjacent ratio under a fixed finite splitting of the
Cauchy nodes, followed by the arithmetic projective-height passage.

`tools/check-coalesced-beta-prime-tower.py` verifies the polynomial-basis
determinant, the beta-moment determinant, and numerical instances of
(2.6).
