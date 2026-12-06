# Transcendental cofactor coordinates avoid every theta zero

## 1. The primitive carrier polynomials

For every even \(k\ge6\), Notes 410--416 define the integral balanced
Wronskian

\[
 P_kS_k'-S_kP_k'=d_kw_k,                               \tag{1.1}
\]

where \(w_k\in\mathbb Z[\lambda]\) is primitive.  Note 416 proves

\[
 w_k(-1/2)>0,                                           \tag{1.2}
\]

so \(w_k\) is a nonzero polynomial for every such \(k\).  Nonvanishing can
also be seen directly at the cusp, independently of the target-point
estimate.  In the moment notation of Note 416,

\[
 M_r(\rho)=\rho+(1+3^r)\rho^3+O(\rho^5),
\]

and hence the balanced column ratio satisfies

\[
 \frac{R_k}{C_k}
 =1+(8\cdot3^{k-3}-24)\rho^2+O(\rho^4).               \tag{1.3}
\]

The displayed coefficient is positive for every even \(k\ge6\), so the
ratio is nonconstant and its Wronskian is not identically zero.  The
all-weight integral theta-polynomial realization used here is the one
constructed in Note 374.

Let

\[
 t=\frac{C_i}{C_j}\in\overline{\mathbb Q}(W)           \tag{1.4}
\]

be the nonconstant cofactor coordinate constructed in Note 434.

## 2. Simultaneous nonvanishing in every weight

### THEOREM 2.1

At the selected generic point \(p\),

\[
 \boxed{w_k(t(p))\ne0\quad\hbox{for every even }k\ge6.} \tag{2.1}
\]

### Proof

Note 434 proves that \(t(p)\) is transcendental over
\(\overline{\mathbb Q}\).  Every \(w_k\) is a nonzero polynomial over
\(\mathbb Z\subset\overline{\mathbb Q}\).  Hence it cannot vanish at
\(t(p)\). \(\square\)

This is simultaneous over the infinite weight tower; no compactness,
positivity, or numerical zero search is needed.

### COROLLARY 2.2 (finite algebraic specialization)

For every weight cutoff \(K\), there is a nonempty
\(\overline{\mathbb Q}\)-open subset \(U_K\) of the finite-etale target open
in Note 434 such that every algebraic point \(b\in U_K\) and every lift
\(z\in\tau^{-1}(b)\) satisfy

\[
 w_k(t(z))\ne0
 \qquad(6\le k\le K,\ k\text{ even}).                  \tag{2.2}
\]

Indeed, shrink that target open by deleting the finitely many zero
hypersurfaces \(w_k(t_1)=0\) (an empty zero locus causes no deletion).  The
generic value \(\tau(p)\) lies in every \(U_K\), so
algebraic specializations can be chosen arbitrarily close to the selected
analytic branch while retaining (2.2).

Thus theta-zero avoidance is not a remaining gate in the universal circuit
interface.

## 3. What the product formula still charges

Nonvanishing alone gives no uniform metric estimate.  The elementary
product-formula bound makes the missing quantity explicit.  Let
\(P\in\mathbb Z[T]\) be nonzero of degree \(d\), let
\(\|P\|_1\) be its coefficient norm, and let \(\beta\) be algebraic in a
number field \(F\).  Use the ordinary real or complex modulus and local
degrees \(n_v=1\) or \(2\) at archimedean places.  If \(P(\beta)\ne0\), then
at a chosen archimedean place \(v_0\),

\[
 -\frac{n_{v_0}}{[F:\mathbb Q]}
   \log|P(\beta)|_{v_0}
 \le
 \log\|P\|_1+d\,h(\beta).                              \tag{3.1}
\]

### Proof

At every archimedean place,

\[
 |P(\beta)|_v
 \le\|P\|_1\max(1,|\beta|_v)^d,
\]

and at every nonarchimedean place, integrality of the coefficients gives

\[
 |P(\beta)|_v\le\max(1,|\beta|_v)^d.
\]

Insert these upper bounds at all \(v\ne v_0\) into the product formula and
use the definition of logarithmic height. \(\square\)

For \(P=w_k\) and \(\beta=t(z)\), Notes 412 and 421 show why the right-hand
side cannot be discarded: the primitive target norm still contains the two
Eisenstein source heights after the apparent Bernoulli divisor is saturated
away.

## 4. The corrected variable-theta target

The complex-rank condition in Note 414 now holds automatically on the
generic circuit.  The universal archimedean problem is not zero avoidance
but the metrized sum

\[
 \mathcal M_m(t)=
 \sum_{1\le s\le m/2}(m-2s+1)^2
 \log\left|w_{2s+4}(t)\right|,                         \tag{4.1}
\]

measured relative to the primitive two-input Pluecker lattice, not relative
to the unsaturated target polynomial alone.

At \(t=-1/2\), Note 416 controls signs and Note 420 shows that the standalone
metric still expands.  At the transcendental value \(t=t(p)\), Theorem 2.1
proves only that every summand is finite.  A universal proof needs one of:

1. a variable-\(t\) spectral upper bound for the source-normalized version of
   (4.1);
2. a conjugate/multicentre determinant in which the large individual
   \(w_k(t)\) values cancel without becoming an external tensor factor; or
3. an intrinsic cofactor Gauss--Manin connection whose primitive determinant
   has a smaller metric than the level-four balanced bracket.

The finite-place Kummer gain of Notes 424--427 can cross the critical wall
only after one of these variable-metric statements is proved.  Theorem 2.1
removes nonvanishing from that list; it does not supply the missing metric
contraction.
