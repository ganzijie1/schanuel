# Note 2038. The exact e-plus-pi mixed kernel is nonzero at all three weight returns

## 1. Exact target

Put

\[
                         s=e+\pi.
\]

The Catalan machine uses the single mixed functional

\[
 \Lambda_S(P)=S A(P)-B(P),
 \quad
 A(P)={1\over e}\int_{-\infty}^{1}P(x)e^x\,dx,
 \quad
 B(P)=\int_{-\infty}^{0}P(x)e^x\,dx.                  \tag{1.1}
\]

This is a genuine mixed kernel: every matrix entry contains the same two
endpoint channels, with the selected coefficient $S=s$.  No value such as
$e+\pi$ is inserted as an algebraic coefficient.

The purpose of this note is twofold.

1. Give an exact all-order nonvanishing, integerization, sign, and size
   ledger for a strict Catalan/Laguerre determinant family.
2. Separately test whether the same object also contributes to Note 2042's
   stronger finite-weight target.

The answer to the second, stronger test is negative.  The kernel collapses $(e,\pi)$
to the one coordinate $S=e+\pi$.  Scaling it produces evaluations at
$mS$, not propagation of an arbitrary two-variable polynomial
$F(e,\pi)$.  In the all-order Hankel subfamily the three scaled determinant
values are in fact strictly positive and exponentially large after the
natural factorial normalization.  This does **not** obstruct the stated
$e+\pi$ irrationality route: for that weaker endpoint, collapsing to
$S=e+\pi$ is exactly the desired scalarization.  Irrationality needs MKAS
(a small nonzero integerized signed determinant), not weight propagation.

## 2. Exact mixed-kernel identities

At $S=e+\pi$, split the first integral at zero.  Since

\[
 eA(P)=B(P)+\int_0^1P(x)e^x\,dx,
\]

one obtains the exact identity

\[
 \boxed{
 \Lambda_{e+\pi}(P)
 ={\pi\over e}\int_{-\infty}^{1}P(x)e^x\,dx
  +\int_0^1P(x)e^x\,dx.}                               \tag{2.1}
\]

Equivalently, separating the two intervals,

\[
 \Lambda_{e+\pi}(P)
 ={\pi\over e}\int_{-\infty}^{0}P(x)e^x\,dx
 +\left(1+{\pi\over e}\right)\int_0^1P(x)e^x\,dx.     \tag{2.2}
\]

For every positive integer weight $m$ the same calculation gives

\[
 \boxed{
 \Lambda_{m(e+\pi)}(P)
 ={m\pi\over e}\int_{-\infty}^{1}P(x)e^x\,dx
 +(m-1)\int_{-\infty}^{0}P(x)e^x\,dx
 +m\int_0^1P(x)e^x\,dx.}                               \tag{2.3}
\]

All three measures in (2.3) are positive for $m\ge1$.  In particular

\[
                         d\nu_m\ge m\pi\,dA             \tag{2.4}
\]

as positive measures, where $dA=e^{x-1}dx$ on $(-\infty,1]$.

For monomials the moment identity is also exact:

\[
 \mu_k(S)=\Lambda_S(x^k)=(-1)^k(!k\,S-k!),              \tag{2.5}
\]

and

\[
 \sum_{k\ge0}\mu_k(S){z^k\over k!}={Se^z-1\over1+z}.  \tag{2.6}
\]

These are the requested mixed-kernel identities.  They simultaneously
encode the $e$ endpoint through derangements and the $\pi$ channel through
the coefficient $S=e+\pi$.

## 3. The all-order Catalan/Laguerre determinant

Set

\[
 H_N(S)=(\mu_{i+j}(S))_{0\le i,j<N},
 \qquad \Delta_N(S)=\det H_N(S),                        \tag{3.1}
\]

and

\[
                         \mathcal F_N=\prod_{j=0}^{N-1}(j!)^2. \tag{3.2}
\]

The monic integral Laguerre basis gives

\[
 \det(A(x^{i+j}))=\det(B(x^{i+j}))=\mathcal F_N.        \tag{3.3}
\]

Andreief and (2.3) give

\[
 \Delta_N(m(e+\pi))
 ={1\over N!}\int_{\mathbf R^N}
 \prod_{r<t}(x_t-x_r)^2\prod_r d\nu_m(x_r)>0.          \tag{3.4}
\]

The Loewner inequality (2.4) and monotonicity of determinant on positive
definite matrices yield the stronger bound

\[
 \boxed{
 \Delta_N(m(e+\pi))\ge(m\pi)^N\mathcal F_N>0
 \quad(m=1,2,3,\ldots).}                                \tag{3.5}
\]

Thus the sign is positive in every order and at all three weights required
by the first quadratic return packet.  After divided-power normalization,

\[
                         {\Delta_N(m(e+\pi))\over\mathcal F_N}
 \ge(m\pi)^N.                                           \tag{3.6}
\]

There is no small analytic remainder in this subfamily: its normalized
logarithm has the rigorous lower slope $\log(m\pi)>0$.

## 4. Exact integerization and content ledger

Equation (2.5) gives

\[
                         H_N(S)\in M_N(\mathbf Z[S]),
 \qquad \Delta_N(S)\in\mathbf Z[S],\quad\deg\Delta_N=N.\tag{4.1}
\]

The endpoint coefficients are

\[
 [S^N]\Delta_N(S)=\mathcal F_N,
 \qquad [S^0]\Delta_N(S)=(-1)^N\mathcal F_N.           \tag{4.2}
\]

Let $c_N=\operatorname {cont}\Delta_N$ and
$f_N=\Delta_N/c_N\in\mathbf Z[S]$ primitive.  The exact finite audit
supports

\[
 c_N=\prod_{j=0}^{N-1}\left(\left\lfloor{j\over2}\right\rfloor!\right)^2,
                                                               \tag{4.3}
\]

verified through $N=10$ but not used as an all-order theorem.  The proved
uniform endpoint divisor is (3.3).

If hypothetically $s=a/b$ in lowest terms, then

\[
                         b^N\Delta_N(a/b)\in\mathbf Z.  \tag{4.4}
\]

But (3.5) shows that this determinant is large rather than small.  The raw
Hankel kernel supplies exact nonvanishing and integerization, not an
irrationality contradiction.  Signed Ferrers/Catalan rows are needed to
seek cancellation; Notes 1999--2002 show that their known content gain and
audited low-complexity energies have not yet crossed the required threshold.

## 5. The exact two-channel Catalan extension

The larger two-full-functional packet has entries

\[
 C_{rk}(S)=\sum_{q<L}\Lambda_S(P_rx^q)V_{qk}
          +\sum_{q<L}\Lambda_S(D_rx^q)W_{qk},           \tag{5.1}
\]

with beta-integral coefficients $V_{qk},W_{qk}$.  With
$K_L(z)=\sum_{q=0}^{L-1}z^q$, it has the exact mixed identity

\[
 \boxed{
 C_{rk}(S)=\int_0^1\!\int_{-\infty}^{1}
 y^k(1-y)^hK_L(xy)
 \bigl(y^{b_P}P_r(x)+y^{b_D}D_r(x)\bigr)
 \,d\nu_S(x)\,dy.}                                    \tag{5.2}
\]

Andreief then gives one determinant integral with a Vandermonde in the
$y$ variables.  Unlike (3.4), its row determinant is signed, so positivity
does not prove nonvanishing.  Columnwise beta-denominator clearing produces
$F_N(S)\in\mathbf Z[S]$, and reflection gives the all-order coefficientwise
divisor

\[
                         2^{g^2}\mid F_N(S).            \tag{5.3}
\]

This is the legitimate place where Catalan cancellation might beat the
positive Hankel lower bound.  The exact missing estimate is still a negative
quadratic upper bound for the signed Andreief determinant after subtracting
the beta-denominator cost and adding the proved content (5.3).

## 6. Separate stronger test against Note 2042

Note 2042 concerns a polynomial relation

\[
                         F(U,V)=0                       \tag{6.1}
\]

at a two-period point and requires the **same** $F$ to vanish at
$(mU,mV)$ for $m=1,2,3$ in the quadratic case.  Applied formally to
$(e,\pi)$, this would require

\[
 F(e,\pi)=F(2e,2\pi)=F(3e,3\pi)=0.                    \tag{6.2}
\]

The Catalan functional factors through the addition map

\[
                         (U,V)\longmapsto S=U+V.        \tag{6.3}
\]

Consequently it can only construct one-variable polynomials $G_N(S)$.
Replacing $S$ by $mS$ gives $G_N(m(e+\pi))$; it says nothing about a
general $F(me,m\pi)$.  Even if the hypothetical relation itself had the
special form $F(U,V)=G(U+V)$, the implication

\[
                         G(s)=0\Longrightarrow G(2s)=G(3s)=0 \tag{6.4}
\]

is precisely the unproved weight propagation, not a consequence of the
integral identity.

For the actual determinant polynomials the situation is opposite:

\[
 \boxed{
 f_N(m(e+\pi))\ne0\quad(m=1,2,3),}                     \tag{6.5}
\]

by (3.5).  These are three nonzero evaluations of the same polynomial,
not three returns of a selected zero.

For the stronger two-variable weight-propagation program, the minimum
missing object is therefore exact and small:

> Given the putative minimal quadratic $F(U,V)$ with $F(e,\pi)=0$, construct
> from one Catalan packet an algebraic operation retaining the two variables
> separately and proving $F(2e,2\pi)=F(3e,3\pi)=0$.

Neither the addition-collapsed kernel (1.1) nor its signed extension (5.2)
does this.  A two-parameter pencil
$U A_e(P)+V A_\pi(P)-B(P)$ would only rename the problem unless its two
channels have separate algebraic functorial realizations and the same
$F$ is shown to propagate.

This failure is irrelevant to the direct implication

\[
 \mathrm{MKAS}\Longrightarrow e+\pi\notin\mathbf Q.    \tag{6.6}
\]

Under the hypothesis $s=a/b$, the one-variable identity already gives
integerized determinants.  One only needs a nonzero signed packet whose
primitive real size beats its exact denominator cost.  No relation at
$(2e,2\pi)$ or $(3e,3\pi)$ is required.

## 7. Verdict

The exact $e+\pi$ mixed kernel is mathematically strong: it has integral
moments, an exact Cauchy--Andreief extension, all-order positive Hankel
nonvanishing, Laguerre Smith factors, and an explicit content divisor in
the signed Catalan packet.

It does not meet the separate Note 2042 return requirement: it forgets the
individual $e$ and $\pi$ coordinates, and its own determinant polynomial is
strictly nonzero at $m=1,2,3$.  The positive Hankel subfamily has the
all-order lower bound (3.5), so it is rigorously excluded as a
small-remainder route.

For the user-selected first goal $e+\pi\notin\mathbf Q$, however, the
surviving Catalan route has only the MKAS gate: a signed determinant with
winning denominator-adjusted negative quadratic energy and certified
nonvanishing on an infinite subsequence.  A two-variable weight-propagation
mechanism would be needed only for a later algebraic-independence upgrade.

Run

    python tools/check-note2038-e-plus-pi-weight-returns.py

to verify the mixed identities, moments, determinant positivity and lower
bound, integer coefficients and endpoint determinants, finite contents,
and the $m=1,2,3$ same-polynomial failure ledger.
