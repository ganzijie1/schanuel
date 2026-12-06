# Note 1612. A shared-root Newton envelope removes the component union but not the sampling complexity

## 1. The common-denominator block

Retain

\[
 P=(a,b)=(a,e^a)\in V,
 \qquad q_j=1+{j\over Q},\qquad 0\leq j<N.                    \tag{1.1}
\]

Choose the standard analytic roots

\[
 z_i=e^{a_i/Q},\qquad z_i^Q=b_i.                              \tag{1.2}
\]

Then the whole block has the shared form

\[
 [q_j]P=\left(\left(1+{j\over Q}\right)a,
                    (b_i z_i^j)_{i=1}^n\right).              \tag{1.3}
\]

Treating the $N$ points separately gives the union bound of Note 1606 and
pays one full root packet for every $j$.  There is an exact shared-root
construction which removes that component union and keeps dimension at most
$n$.  Its cost is instead the degree of a polynomial interpolation in the
selector $j$.

## 2. The Newton orbit interpolant

Define

\[
 L_N(T,Z)=\sum_{k=0}^{N-1}{T(T-1)\cdots(T-k+1)\over k!}(Z-1)^k. \tag{2.1}
\]

The empty product for $k=0$ is one.  For every integer $0\leq j<N$, the
binomial theorem gives

\[
                              L_N(j,Z)=Z^j.                    \tag{2.2}
\]

Let

\[
 X_Q(V)=\{(v,w,z):(v,w)\in V,\ z_i^Q=w_i\ (1\leq i\leq n)\}. \tag{2.3}
\]

It is a finite cover of $V$, of dimension $n-1$.  On
$X_Q(V)\times\mathbf A^1_T$ consider the algebraic map

\[
 \Phi_{Q,N}(v,w,z,T)=
 \left(\left(1+{T\over Q}\right)v_i,
              w_iL_N(T,z_i)\right)_{i=1}^n.                  \tag{2.4}
\]

Let $W_{Q,N}$ be the Zariski closure of its image.

### Theorem 2.1 (one shared low-dimensional envelope)

The variety $W_{Q,N}$ is defined over the same algebraically closed
coefficient field as $V$, satisfies

\[
                              \dim W_{Q,N}\leq n,              \tag{2.5}
\]

and contains all $N$ points in (1.3).  In particular, the common denominator
does permit one algebraic envelope rather than the union of $N$ separate
correspondence packets.

### Proof

The source in (2.4) has dimension $(n-1)+1=n$, proving (2.5).  Insert
$(v,w,z,T)=(a,b,(e^{a_i/Q})_i,j)$ and apply (2.2); the image is exactly
(1.3).  Although the selected source point is transcendental, the full
root cover (2.3), the polynomial (2.1), and the image closure are all
algebraic over the field of definition of $V$.  $\square$

This is the strongest direct positive result from sharing the roots.  It
meets the required dimension threshold without assuming a toric equation.

## 3. Degree and Chow-height bounds

Fix product projective compactifications.  Put

\[
 D=\deg V,\qquad H_V=h_{\rm Ch}(V).
\]

There are constants depending only on $n$ and the compactifications such
that

\[
 \deg X_Q(V)\leq C_nDQ^n.                                    \tag{3.1}
\]

After clearing the common denominator $(N-1)!Q$, the map (2.4) is represented
by forms of degree at most $2N+2$ and logarithmic coefficient height at most

\[
                         C\bigl(N\log(2N)+\log(2Q)\bigr).      \tag{3.2}
\]

The standard degree-of-image and arithmetic graph estimates therefore give

\[
 \boxed{\deg W_{Q,N}\leq C_nDQ^n(2N+2)^n}                    \tag{3.3}
\]

and

\[
 h_{\rm Ch}(W_{Q,N})
 \leq C_nQ^n(2N+2)^n
 \left(H_V+D\bigl(N\log(2N)+\log(2Q)\bigr)\right).            \tag{3.4}
\]

For the restriction block of Note 1606, $N=N_R=O_n(R^{n+1})$.  Hence

\[
 \deg W_{Q,N_R}=O_{V,n}\left(Q^nR^{n(n+1)}\right),            \tag{3.5}
\]

with a polynomial Chow-height bound of the same geometric scale.  Formula
(3.5) has no extra sum of $N_R$ independent packet degrees: there is one
$Q^n$ root cover and one interpolation graph.

This is not, however, a numerical improvement over the elementary union
bound in the worst case.  The latter is linear in $N$, whereas the safe
graph bound (3.3) is $N^n$.  Sharing removes repeated root covers at the
level of construction, but standard projective degree sees the high-degree
selector graph.

## 4. The selector degree is sharp for polynomial graph interpolation

The $T$-degree in (2.1) cannot be reduced while retaining the identities
(2.2) as polynomial identities in $Z$.

### Proposition 4.1

Suppose $A(T,Z)\in\mathbf C[T,Z]$ satisfies

\[
                         A(j,Z)=Z^j\quad(0\leq j<N).           \tag{4.1}
\]

Then

\[
                              \deg_T A\geq N-1.                \tag{4.2}
\]

### Proof

Take the coefficient of $Z^{N-1}$.  It is a polynomial $c(T)$ satisfying

\[
 c(0)=\cdots=c(N-2)=0,\qquad c(N-1)=1.                        \tag{4.3}
\]

Therefore $c$ has degree at least $N-1$, and so does $A$.  $\square$

Thus no polynomial graph $Y=A(T,Z)$ can turn all powers $Z^j$ into a
bounded-degree continuous selector.  Rational graphs have the same generic
constraint after clearing a denominator nonzero at the $N$ integer slices.
One may lower degrees by adding state variables and the recurrences

\[
 Y_{j+1}=ZY_j,qquad
 Y_jY_{j+2}-Y_{j+1}^2=0,                                     \tag{4.4}
\]

but those equations live in the product configuration space with separately
labelled $Y_j$.  Projection back to one copy of $G_n$ either restores the
finite selector, hence its sampling complexity, or frees a new orbit
parameter.

## 5. Why the continuous interpolation is not an exponential branch

For nonintegral $T$,

\[
                              L_N(T,Z)\ne Z^T                  \tag{5.1}
\]

in general.  In fact, differentiating (2.1) at $T=0$ gives a polynomial in
$Z$ of degree $N-1$, whereas the derivative of $Z^T$ is the transcendental
function $\log Z$.  Consequently the curve supplied by the extra parameter
in (2.4) leaves the standard exponential graph between the sampled fibres.

This is why Theorem 2.1 does not contradict Note 1602 or prove Schanuel.  It
constructs exactly the allowed case: an $n$-dimensional algebraic envelope
through finitely many anchored points, with no positive-dimensional anchored
graph germ.

Nor do the Hankel relations in (4.4) descend to equations on a single sample
$(x,y)$.  They compare different labelled indices.  Forgetting those labels
forgets the recurrence.

## 6. An exact finite-degree obstruction

The preceding cost cannot be made uniform in $N$ along accumulating blocks.
Let $Q_N$ be chosen so that the points (1.3) approach $P$, as in Note 1606.
If varieties $W_N/\overline{\mathbf Q}$ of dimension at most $n$ contained
the blocks and had uniformly bounded degree, Note 1605 would produce a fixed
finite block escaping that bound; equivalently, Chow compactness plus a
nested construction would yield a fixed envelope containing an accumulating
subsequence, contradicting the radial Ax--Schanuel bound.

The Newton envelope makes the location of the necessary escape explicit:
it occurs in the selector polynomial, not in repeated root extraction.
One cannot simultaneously have

\[
 \dim W_{Q,N}\leq n,\qquad
 \deg W_{Q,N}=O_V(Q^n)\text{ independent of }N,
\]

for the accumulating sequence by merely invoking the common roots.  The
$Q^n$ term pays for the root packet; it does not pay for interpolation among
an increasing number of scalar fibres.

For a fixed denominator and infinitely many indices, there is an additional
sharp diagnostic.  The Zariski closure of

\[
 j\longmapsto\left(\left(1+{j\over Q}\right)a,bz^j\right)     \tag{6.1}
\]

over $\mathbf C$ has dimension

\[
                         1+\operatorname{rank}_{\mathbf Z}(z), \tag{6.2}
\]

where the rank means the dimension of the algebraic torus generated by
$z$.  Indeed, a polynomial restriction is an exponential polynomial in
$j$; independence of distinct torus characters leaves the additive line
times the torus orbit closure.  If $z$ has full toric rank $n$, (6.2) is
$n+1$, so no fixed dimension-$n$ envelope contains the infinite block.  If
the toric rank is $n-1$, a dimension-$n$ infinite envelope can exist; hence
the common-root method alone cannot promise an $n+1$ contradiction without
using the toric-character ledger of Notes 1610--1611.

## 7. Exact remaining target

The shared-root construction answers the finite algebraization question:

\[
 \boxed{
 \text{one dimension-}\leq n\text{ envelope exists with degree }
 O_{V,n}(Q^nN_R^n).}
\]

What remains is a compression theorem improving its selector dependence
enough to conflict with the degree lower bound from analytic sampling, or an
arithmetic height theorem on the shared Newton graph.  Such a theorem must
use more than the recurrences (4.4), because those only constrain the
labelled product configuration.  It must descend one relation to the target
$G_n$ while preserving the standard branch among the $Q^n$ roots.

The checker `tools/check-shared-root-newton-envelope.py` verifies the Newton
identities, sharp selector degree, recurrence equations, dimension ledger,
and degree/height exponents.
