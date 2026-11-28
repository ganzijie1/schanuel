# Anchored Pluecker nondegree invariant

Date: 2026-11-28

## 0. Verdict

There is a basis-invariant exterior diagnostic that separates a generic
low-contact kernel family from the shifted-monomial and common-factor
counterexamples to rank-only zero estimates.  It combines:

1. the Fitting content of the coefficient exterior class;
2. the proportion of nonzero Pluecker coordinates;
3. renewal of full rank in the first `L` jets after the forced contact order.

For the window `Q=t^4`, `N=t^3`, `L=t`, the contact kernel contains a rational
`L`-plane whose saturated integer lattice has invariant

\[
 I=O(t^3)=o(t^4).                                   \tag{0.1}
\]

A coordinate monomial family has `I>=3t^4 log t`, while any family with an
extra common factor after the forced contact has `I=+infinity`.

```text
ANCHORED_NONDEGREE_INVARIANT:                     DEFINED
FITTING_CONTENT_TERM:                             GL_L_Z_INVARIANT
LOW_CONTACT_RATIONAL_SUBSPACE_I_o_Q:             PROVED_EXISTENTIAL
SHORT_SATURATED_FRAME_FITTING_CONTENT_ONE:        PROVED
SHIFTED_COMMON_FACTOR_FAMILY:                    INFINITE_ANOMALY
COORDINATE_MONOMIAL_FAMILY:                      SUPEREXTENSIVE_ANOMALY
SIMULTANEOUS_SHORT_HEIGHT_AND_SMALL_FULL_I:      OPEN
SCHANUEL_PROVED:                                  FALSE
```

The invariant does not use polynomial degree.  It is anchored to the forced
contact order and to the fixed exponential-polynomial coefficient basis.

## 1. Definition

Let `X in Z^(L by Q)` have row rank `L`.  Its maximal minors are the Pluecker
coordinates

\[
 p_J(X)=\det X_J,\qquad J\subset\{1,\ldots,Q\},quad |J|=L. \tag{1.1}
\]

Define

\[
 \Delta_L(X)=\gcd_J|p_J(X)|,qquad
 S_L(X)=\#\{J:p_J(X)\ne0\}.                         \tag{1.2}
\]

`Delta_L` is the top Fitting content and the index of the row lattice in its
saturation.  Both `Delta_L` and `S_L` are unchanged by left multiplication
by `GL_L(Z)`.

Let `A_<N` be the first `N` jet rows of the exponential-polynomial carrier,
and let

\[
 B_{N,L}=\text{jet rows }N,N+1,\ldots,N+L-1.        \tag{1.3}
\]

For a contact family `A_<N X^T=0`, define

\[
 I_{N,L}(X)=
 \begin{cases}
 Q\log\Delta_L(X)
 +\dfrac QL\log\dfrac{\binom QL}{S_L(X)},
 &\det(B_{N,L}X^T)\ne0,\\[6pt]
 +\infty,&\det(B_{N,L}X^T)=0.
 \end{cases}                                        \tag{1.4}

The determinant condition is invariant up to sign under `GL_L(Z)`.  Thus
`I` depends on the integral row lattice, the coefficient coordinate frame,
and the contact anchor `N`, not on a chosen row basis.

The three terms have distinct ownership:

- `Delta_L` detects nonprimitive exterior content;
- `S_L` detects concentration in a few coordinate wedges;
- `B_{N,L}` detects failure to renew after the mandatory common zero of
  order `N`.

## 2. Low-contact existence theorem

Let `A=A(m,d,N)` be the full-row-rank jet matrix from the independent-family
audit and put

\[
 K=\ker_{\mathbf Q}A,qquad R=\dim K=Q-N.            \tag{2.1}

Choose pivot columns for `A`.  Projection to the remaining `R` free
coefficient coordinates identifies `K` with `Q^R`.  The first `N+L` jet
rows are independent whenever `N+L<=Q`, so

\[
 B_{N,L}|_K:K\longrightarrow\mathbf Q^L            \tag{2.2}

has rank `L`.

Consider the Grassmannian `Gr(L,K)`.  For every `L`-subset of the free
coordinates, nonvanishing of its Pluecker coordinate is a nonempty Zariski
open condition.  Nonvanishing of the determinant in (2.2) is another
nonempty open condition.  The Grassmannian is irreducible, so the finite
intersection of these opens is nonempty.  Since all equations are over
`Q`, it contains a rational point `V`.

Let

\[
 \Gamma=V\cap\mathbf Z^Q.                            \tag{2.3}

Then `Gamma` is a saturated rank-`L` lattice, so any basis `X` has
`Delta_L(X)=1`.  At least all Pluecker coordinates supported on the `R` free
coordinates are nonzero:

\[
 S_L(X)\ge\binom RL.                                \tag{2.4}

The renewal determinant is nonzero.  Therefore

\[
 I_{N,L}(X)
 \le\frac QL\log\frac{\binom QL}{\binom RL}
 \le Q\log\frac{Q}{R-L+1}.                         \tag{2.5}

For `Q=t^4`, `N=t^3`, `R=Q-N`, and `L=t`, the last expression is

\[
 t^4\log\frac{t^4}{t^4-t^3-t+1}
 =t^3+O(t^2)=o(t^4).                                \tag{2.6}

This theorem controls the exterior invariant but not the height of a basis
of `Gamma`.  Intersecting the Zariski-open conditions with the short-body
Minkowski construction from the prior audit is a separate quantitative
avoidance problem.

## 2.1 Short saturated frames: the Fitting part is compatible with height

The preceding warning concerns the **full** invariant, not its Fitting
content.  The latter can be made primitive without losing the short-height
scale.

Let `x_1,...,x_L in Lambda` be the independent vectors supplied by the
successive-minima argument of the independent-family audit, and put

\[
 V_0=\operatorname{span}_{\mathbf Q}\{x_1,\ldots,x_L\},\qquad
 S=V_0\cap\mathbf Z^Q.                              \tag{2.7}
\]

Then `S` has rank `L` and `S\subset\Lambda`: every vector of `V_0` is killed
by the rational linear map `A`, and an integral such vector lies in the
integer kernel.  Moreover `S` is saturated in `Z^Q`, since for `k!=0` and
`y in Z^Q`, the implication `ky in V_0` gives `y in V_0`.

We use the standard successive-minima basis lemma for the Euclidean ball:
if `mu_1<=...<=mu_L` are the successive minima of a rank-`L` lattice, it has
a lattice basis `b_1,...,b_L` satisfying

\[
 \|b_i\|_2\le \max(1,i/2)\,\mu_i.                  \tag{2.8}
\]

This is the usual primitive-flag basis construction: at stage `i`, lift a
short vector that enlarges the primitive rank-`i-1` flag and reduce its
coefficients into intervals of length one; the triangle inequality gives
the factor `i/2`.  Applying (2.8) to `S`, the original `x_i` show that
`mu_L(S)<=H_0` whenever `max_i ||x_i||_2<=H_0`.  Hence a basis matrix `X_0`
of `S` satisfies

\[
 \log\|X_0\|_\infty
 \le \log H_0+\log\max(1,L/2).                    \tag{2.9}
\]

Using the explicit earlier bound,

\[
 \log H_0\le
 \frac{N(\log B+\tfrac12\log Q)+\tfrac12R\log R}
      {R-L+1},                                     \tag{2.10}
\]

so for `Q=t^4`, `N=t^3`, `R=Q-N`, and `L=t`, equation (2.9) is still

\[
 \log\|X_0\|_\infty=O(t^2\log t)=o(t^3).          \tag{2.11}
\]

Finally, Smith normal form identifies the gcd of the maximal minors with
the index of the row lattice in its saturation.  Since the row lattice is
exactly `S`,

\[
 \Delta_L(X_0)=[S^{\rm sat}:S]=1.                 \tag{2.12}
\]

This does **not** say that a maximal minor is `+/-1`.  For example,

\[
 X=\begin{pmatrix}3&-2&0\\1&1&-1\end{pmatrix}     \tag{2.13}
\]

has maximal minors `5,-3,2`: their gcd is one, but none is a unit.  Its row
lattice is the saturated kernel of `(2,3,5)`.

Thus shortness and Fitting primitivity are now simultaneous.  What remains
open is simultaneous shortness with the **support** and **renewal** clauses
of the full invariant (1.4); saturation changes neither the rational plane
nor which Pluecker coordinates vanish.

## 3. Anomaly theorems

### 3.1 Coordinate monomials

Let the rows of `X` be `L` distinct coordinate unit vectors.  Then

\[
 \Delta_L(X)=1,qquad S_L(X)=1.                     \tag{3.1}

Even if the renewal determinant is nonzero,

\[
 I_{N,L}(X)=\frac QL\log\binom QL
 \ge Q\log(Q/L).                                   \tag{3.2}

In the proposed window this is at least `3t^4 log t`.  Thus the exact
monomial/Vandermonde counterexample to a rank-only zero estimate is
superextensively anomalous.

### 3.2 Extra common factor or common shift

After factoring the mandatory `z^N`, suppose every family member still has
a common factor `z^a` with `a>=1`.  Then jet row `N` vanishes on the whole
family, so

\[
 \det(B_{N,L}X^T)=0,qquad I_{N,L}(X)=+\infty.       \tag{3.3}

The same applies to a coordinate monomial family shifted entirely beyond
the first post-contact jet.  This flag is independent of how small the
coefficient height is.

Consecutive unshifted residual monomials `1,z,...,z^(L-1)` pass the renewal
test but remain anomalous by (3.2).  Hence the support and renewal clauses
are both necessary.

## 4. What the invariant does and does not prove

Small `I` certifies four facts simultaneously:

1. the exterior coefficient class is primitive;
2. it occupies exponentially many coordinate wedges rather than one
   monomial wedge;
3. the forced contact does not hide an additional common zero;
4. the first post-contact jet block separates all `L` objects.

These are precisely the properties missing from the monomial counterexample.
They do not by themselves imply an arithmetic zero estimate.  In particular,
the current work does not prove:

- a basis of `Gamma` with the previous `O(t^2 log t)` height;
- a preassigned unit marked minor;
- product-formula control of the nonzero renewal determinant;
- a determinant-native lower bound whose constants depend on `I`.

Here `Gamma` denotes the generic Zariski-open lattice from Section 2; Section
2.1 separately proves a short saturated lattice, not that this generic
lattice is short.  The next exact problem is a quantitative integral
avoidance theorem:
find a short primitive `L`-frame in the contact kernel outside all free-minor
and renewal determinant hypersurfaces, with total avoidance cost `o(t^3)`.

## 5. Reproduction

Run

```powershell
python computations/check_t4_h3_anchored_plucker_nondegree.py
```

The checker verifies the invariant on monomial and shifted families, builds
and saturates an exact `t=2` contact-kernel example, verifies a primitive
Pluecker class with no unit minor, and checks both asymptotic costs through
`t=256`.  It performs no large-dimensional enumeration.
