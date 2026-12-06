# Note 1954. Christoffel shifts require an exterior confluent polynomial flag

## 1. A moment shift is a confluent Christoffel transform

Let \({\cal L}(x^d)=\mu_d\) and

\[
 D_m(t)=\det(\mu_{t+i+j})_{0\leq i,j<m}.
\]

Assume that the unshifted Hankel determinants needed below are nonzero,
and let \(p_j\) be the monic formal orthogonal polynomials for
\({\cal L}\).  The signed Heine identity is algebraic and remains valid
for this signed functional.  For distinct \(z_1,\ldots,z_t\),

\[
 {\det\bigl({\cal L}[x^{i+j}\prod_{a=1}^t(x-z_a)]\bigr)_{i,j<m}
  \over D_m(0)}
 =(-1)^{mt}{\det[p_{m+j}(z_i)]_{0\leq i,j<t}
  \over\Delta(z_1,\ldots,z_t)}.                    \tag{1.1}
\]

Confluence at zero gives the exact shift formula

\[
 \boxed{
 {D_m(t)\over D_m(0)}=(-1)^{mt}
 \det\left[{p_{m+j}^{(i)}(0)\over i!}\right]_{0\leq i,j<t}.}
                                                               \tag{1.2}
\]

In particular,

\[
 {D_m(1)\over D_m(0)}=(-1)^mp_m(0).              \tag{1.3}
\]

There is an important domain condition in (1.2).  A direct \(t\)-fold
application uses \(p_m,\ldots,p_{m+t-1}\), and therefore requires
unshifted quasi-definiteness through degree \(m+t-1\).  On the sharp
triangle this degree can be \(10N-m-1\), substantially beyond the
order \(4N\) wall which is the original target.  Formula (1.2) cannot
silently manufacture those extra unshifted pivots.

## 2. The exact sufficient theorem is a flag theorem

The desired reversal sign of \(D_m(t)\) is independent of \(t\).
Consequently the sufficient Christoffel statement is

\[
 \boxed{(-1)^{mt}
 \det\left[{p_{m+j}^{(i)}(0)\over i!}\right]_{0\leq i,j<t}>0.} \tag{2.1}
\]

Thus the consecutive polynomial flag must be confluent sign regular at
the exterior point zero.  A stronger but familiar sufficient theorem
would say that the same orientation holds at every \(x\leq0\), making
the flag an exterior extended Chebyshev system.

For a positive measure on \((0,\infty)\), Jacobi oscillation and
interlacing imply this exterior sign.  They do not apply here.  Under
the target signs, the formal three-term recurrence has

\[
 \beta_j={D_{j+1}(0)D_{j-1}(0)\over D_j(0)^2}<0,                \tag{2.2}
\]

while a positive Jacobi measure has \(\beta_j>0\).  The product of the
two adjacent tridiagonal entries is invariant under real diagonal
similarity, so a checkerboard conjugation cannot repair this mismatch.

There is also an exact finite obstruction to the stronger zero claim.
At \(N=2\), the unshifted polynomial \(p_8\) has exactly six real
zeros, all positive, and one nonreal conjugate pair.  Nevertheless the
complete target certificate at \(N=2\) is positive.  Hence positive
real interlacing of every \(p_j\) is false and is not necessary for the
Hankel wall.  For \(t>1\), individual zero locations would in any case
be weaker than the confluent flag minor in (2.1).

## 3. One-step iteration avoids the high-degree overreach

Let \(p_m^{[u]}\) be the monic formal orthogonal polynomial for the
shifted functional \(x^u{\cal L}\).  Applying only one Christoffel
factor at a time gives

\[
 \boxed{{D_m(u+1)\over D_m(u)}=(-1)^mp_m^{[u]}(0).}            \tag{3.1}
\]

This requires only the pivots of the current shifted functional through
order \(m\).  It therefore respects the Ferrers geometry, but its exact
local target

\[
 (-1)^mp_m^{[u]}(0)>0                              \tag{3.2}
\]

is equivalent to positivity of the next cell once the current cell is
known.  Without an independent stability or continued-fraction bound,
(3.1) is an induction interface rather than a proof.

The familiar sufficient condition that every \(p_m^{[u]}\) have all
zeros in \((0,\infty)\) is again too strong.  A potentially relevant
weaker condition is left-half-plane stability of
\((-1)^mp_m^{[u]}(-x)\), which implies (3.2), but no such stability
theorem follows from the presently known signed Hankel pivots.

## 4. The lowest closed Christoffel layer

The first shift is exceptional.  In the continuous representation put

\[
 h_M(x)=(e^x-1)^M,
 \qquad z=e^x,
 \qquad \theta=z{d\over dz}.
\]

The identity

\[
 \theta(z-1)^M=Mz(z-1)^{M-1}                     \tag{4.1}
\]

reduces the first-shift flag to an unshifted one:

\[
 \theta^{i+1}(z-1)^M=Mz(\theta+1)^i(z-1)^{M-1}. \tag{4.2}
\]

The row change from \((\theta+1)^i\) to \(\theta^i\) is unit lower
triangular.  The alternant of Note 1950 therefore yields

\[
\det[\theta^{i+1}(z_j-1)^M]
 =(-1)^{\binom m2}M^m
 \left(\prod_{i=0}^{m-1}(M-1)_i^{\rm fall}\right)
 \Delta(z)\prod_{j=1}^m z_j(z_j-1)^{M-m}.        \tag{4.3}
\]

Inserted into the exact Andreief formula, (4.3) proves

\[
 \boxed{E_m(1)>0\quad\text{if}\quad M-m\equiv0\pmod2.}       \tag{4.4}
\]

Since \(M=59N-1\), this is

\[
 \boxed{E_m(1)>0\quad
 1\leq m\leq4N,\quad m\equiv N-1\pmod2.}         \tag{4.5}
\]

This is complementary to Note 1950's proof of \(E_m(0)>0\) for
\(m\equiv N\pmod2\).  Note 1955 independently develops (4.3) inside
the corrected endpoint convolution and shows that shift two already
has a sign-changing residual inside one geometric chamber.  Thus
shift one is the lowest closed new Christoffel layer, and shift two is
the first genuinely nonlocal target.

Run

    python tools/check-note1954-christoffel-shifts.py

