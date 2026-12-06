# Note 1606. The rational scalar grid has an exact confluent Vandermonde, but no number-field determinant height

## 1. Setup and strongest unconditional statement

Retain the minimal-counterexample notation

\[
 P=(a,e^a),\qquad C_P(t)=(ta,e^{ta}),
\]

where the coordinates of $a=(a_1,\ldots,a_n)$ are
$\mathbf Q$-linearly independent.  Let $E_R$ be the finite-dimensional
restriction space in Note 1605.  In a standard affine Laurent chart, collect
equal toric frequencies.  Then $E_R$ has a basis

\[
 f_{m,k}(t)=t^k e^{\lambda_m t},\qquad
 \lambda_m=m\mathbin\cdot a,\qquad 0\leq k<d_m,               \tag{1.1}
\]

where the finite exponent set $M_R\subset\mathbf Z^n$ and the positive
integers $d_m$ are determined by the chosen degree filtration.  The set of
allowed $k$ is an initial interval because the monomial filtration is
downward closed in additive degree.  Put

\[
 N_R=\sum_{m\in M_R}d_m,\qquad
 S_R={N_R(N_R-1)\over2}.                                      \tag{1.2}
\]

Distinct $m$ give distinct $\lambda_m$ by the rational independence of
$a_1,\ldots,a_n$.

### Theorem 1.1 (explicit consecutive-grid unisolvence)

For an integer $Q\geq1$, set

\[
 q_j=1+{j\over Q},\qquad 0\leq j<N_R.                         \tag{1.3}
\]

Order the columns first by $m$ and then by $k$, and set

\[
 \Delta_R(Q)=\det\bigl(f_{m,k}(q_j)\bigr)_
                  {0\leq j<N_R,\ (m,k)}.                     \tag{1.4}
\]

Writing $z_m=e^{\lambda_m/Q}$ and
$u_m=d_m(d_m-1)/2$, one has the exact identity

\[
\boxed{
 \Delta_R(Q)=
 e^{\sum_m d_m\lambda_m}
 Q^{-\sum_m u_m}
 \left(\prod_m z_m^{u_m}\right)
 \left(\prod_m\prod_{k=0}^{d_m-1}k!\right)
 \left(\prod_{m<m'}(z_{m'}-z_m)^{d_md_{m'}}\right).
}                                                               \tag{1.5}
\]

In particular,

\[
 Q>{1\over2\pi}\max_{m\ne m'}|\lambda_m-\lambda_{m'}|
 \quad\Longrightarrow\quad \Delta_R(Q)\ne0.                 \tag{1.6}
\]

Thus the consecutive rational grid (1.3) is unisolvent for $E_R$ for every
integer $Q$ satisfying (1.6).  If all samples are required to lie in
$|q-1|<\varepsilon$, it is enough also to impose

\[
                              Q>{N_R-1\over\varepsilon}.       \tag{1.7}
\]

This replaces the nonconstructive rational sampling in Note 1605 by one
explicit denominator and consecutive numerators.

## 2. Proof of the determinant formula

Factor $e^{\lambda_m}$ from every column in the $m$-block.  The remaining
matrix has entries

\[
                         (1+j/Q)^k z_m^j.                      \tag{2.1}
\]

Inside a fixed block, the triangular change from $(1+j/Q)^k$ to $j^k$
has determinant

\[
                              Q^{-u_m}.                        \tag{2.2}
\]

The triangular Stirling change from powers $j^k$ to falling factorials
$(j)_k$ has determinant one.  Finally,

\[
 (j)_kz_m^j=z_m^k\left({d\over dz_m}\right)^k z_m^j.          \tag{2.3}
\]

The ordinary confluent Vandermonde determinant for the derivative columns
in (2.3) equals

\[
 \left(\prod_m\prod_{k=0}^{d_m-1}k!\right)
 \prod_{m<m'}(z_{m'}-z_m)^{d_md_{m'}}.                         \tag{2.4}
\]

The factors $z_m^k$ in (2.3) contribute $z_m^{u_m}$.  Combining these
factors proves (1.5).

If $z_m=z_{m'}$, then

\[
 {\lambda_m-\lambda_{m'}\over Q}\in2\pi i\mathbf Z.          \tag{2.5}
\]

Under (1.6), the left side has modulus strictly below $2\pi$, so (2.5)
would force $\lambda_m=\lambda_{m'}$, which is impossible.  This proves
unisolvence.

## 3. The confluent limit is exactly the Wronskian

The cross-block powers of $Q^{-1}$ in (1.5), together with (2.2), have total
exponent

\[
 \sum_m u_m+\sum_{m<m'}d_md_{m'}=S_R.                         \tag{3.1}
\]

Since

\[
 e^{\lambda_{m'}/Q}-e^{\lambda_m/Q}
 ={\lambda_{m'}-\lambda_m\over Q}+O_R(Q^{-2}),                \tag{3.2}
\]

formula (1.5) gives

\[
 \Delta_R(Q)=Q^{-S_R}W_R(P)\bigl(1+O_{P,R}(Q^{-1})\bigr),     \tag{3.3}
\]

where

\[
 W_R(P)=
 e^{\sum_m d_m\lambda_m}
 \left(\prod_m\prod_{k=0}^{d_m-1}k!\right)
 \prod_{m<m'}(\lambda_{m'}-\lambda_m)^{d_md_{m'}}             \tag{3.4}
\]

is the Wronskian of the ordered basis (1.1) at $t=1$.  Hence the finite
determinant and the confluent Wronskian carry exactly the same nonvanishing
information.  Formula (1.5) is stronger than a perturbative Wronskian
argument: no lower bound for the smallest frequency separation is needed
to certify nonvanishing.

## 4. Rational denominator and packet complexity

The rational parameters have elementary height

\[
 H(q_j)\leq Q+N_R-1,\qquad
 h(q_j)\leq\log(Q+N_R),                                      \tag{4.1}
\]

even after reducing the fraction.  There is also a uniform algebraic packet
containing the distinguished analytic sample.  For $q=r/s$ in lowest terms,
consider the correspondence

\[
 sx_i=rv_i,\qquad y_i^s=w_i^r,
 \qquad (v,w)\in V.                                          \tag{4.2}
\]

Its projection to $(x,y)$ is a
$\overline{\mathbf Q}$-subvariety $\mathcal P_{r,s}(V)$ of dimension
$n-1$ containing $[r/s]P$.  Let $D=\deg V$, let $H_V$ be the normalized
Chow height in a fixed projective compactification, and put
$L=\max(|r|,s)$.  Projective Bezout and arithmetic Bezout give constants
depending only on the compactification and $n$ such that

\[
 \deg\mathcal P_{r,s}(V)\leq D L^n,
 \qquad
 h_{\rm Ch}(\mathcal P_{r,s}(V))
 \leq L^n\bigl(H_V+C_nD\log(2L)\bigr).                        \tag{4.3}
\]

Indeed, the additive equations in (4.2) are linear and the $n$ toric
binomials have degree at most $L$; iterative arithmetic Bezout gives (4.3),
and linear projection changes only the compactification constant.

For the grid (1.3), $L\leq Q+N_R$.  The union of the $N_R$ full packets is
therefore defined over a fixed number field of definition of $V$ and obeys

\[
 \deg\bigcup_j\mathcal P_{Q+j,Q}(V)
 \leq N_RD(Q+N_R)^n,                                        \tag{4.4}
\]

with the analogous sum of the bounds in (4.3) for its Chow height.  This is
a genuine unconditional upper bound for the moving algebraic envelopes.
It is fully consistent with Note 1605: both degree and height escape as the
grid denominator or the number of samples grows.

## 5. Why this still does not give the arithmetic compression

The determinant (1.5) is explicit but is generally not an algebraic number.
Indeed,

\[
 z_m=e^{(m\cdot a)/Q}=\prod_i\left(e^{a_i/Q}\right)^{m_i}.    \tag{5.1}
\]

Over the transcendental field

\[
 K=\overline{\mathbf Q}(a_1,\ldots,a_n,e^{a_1},\ldots,e^{a_n}),
\]

adjoining the selected roots $e^{a_i/Q}$ has algebraic degree at most
$Q^n$.  But $K$ is not a number field, so (1.5) has no Weil height to which
the product formula or a Liouville lower bound can be applied.  The exact
factorization proves nonvanishing, not an arithmetic lower bound for its
absolute value.

There are two equivalent branch costs:

1. retaining the full packet (4.2) keeps a fixed field of definition but
   pays degree of order $Q^n$;
2. selecting the component containing the standard analytic roots can pay
   field degree up to $Q^n$ through the torsion-root choices.

Neither cost is uniformly bounded, so Northcott compactness from Note 1603
does not apply.  Moreover, interpolation by inverting (1.4) introduces
$\Delta_R(Q)^{-1}$, whose exact factors $z_{m'}-z_m$ depend on the
transcendental anchor $P$.  The rational height (4.1) and the packet Chow
bound (4.3) do not control these inverse factors.

## 6. Quantitative strengthening of Note 1605 and exact remaining target

For every $R$ and every $\varepsilon>0$, choose an integer

\[
 Q_R>\max\left\{{N_R-1\over\varepsilon},
 {1\over2\pi}\max_{m\ne m'}|(m-m')\cdot a|\right\}.          \tag{6.1}
\]

Then the explicit block

\[
 \left\{1,{Q_R+1\over Q_R},\ldots,
              {Q_R+N_R-1\over Q_R}\right\}                  \tag{6.2}
\]

has the sampling property (2.2) of Note 1605.  Taking shrinking
$\varepsilon_R$ produces its degree-escape sequence with completely
specified consecutive rational blocks.  Thus the analytic sampling and
confluent determinant parts of the quantitative route are finished.

The remaining theorem must compare the two different quantities that the
present calculation deliberately separates:

\[
 \boxed{
 \text{an arithmetic lower bound for the anchored factors }
 e^{(m'-m)\cdot a/Q}-1
 \quad\text{versus}\quad
 \text{a sub-}Q^n\text{ Chow/field-degree compression.}}
                                                                    \tag{6.3}
\]

Ordinary Wronskian nonvanishing, rational denominator control, and standard
Bezout height estimates do not supply either side of (6.3).  A useful new
input would be a product-formula object over one fixed number field whose
norm contains the selected determinant but cancels the other root branches,
or a strict lower bound on the degree/height of every packet envelope that
beats (4.3).

The checker `tools/check-rational-grid-confluent-vandermonde.py` verifies the
exact determinant for several multiplicity profiles, its Wronskian exponent,
the collision threshold, and the rational-height/packet-degree ledger.
