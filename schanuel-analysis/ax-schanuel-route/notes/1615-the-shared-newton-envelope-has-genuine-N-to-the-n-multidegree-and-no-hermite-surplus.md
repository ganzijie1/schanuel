# Note 1615. The shared Newton envelope has genuine $N^n$ multidegree and no Hermite surplus

## 1. Question and verdict

Note 1612 constructs a single dimension-$\leq n$ envelope for

\[
 q_j=1+{j\over Q},\qquad 0\leq j<N,
\]

using

\[
 L_N(T,Z)=\sum_{k=0}^{N-1}\binom Tk(Z-1)^k,
 \qquad L_N(j,Z)=Z^j.                                       \tag{1.1}
\]

Its ordinary projective bound is $O(Q^nN^n)$. Keeping the multigrading and
the sparse Newton polytope improves constants and separates the sources of
growth, but it does not lower the worst exponent of $N$:

> The shared Newton construction has examples with genuine multidegree
> $(N-1)(Q+N-1)^{n-1}$. For fixed $Q$ this is $\Theta(N^n)$, not an
> artefact of homogenizing every coordinate to one total degree.

Moreover, on every fixed root fibre the interpolation curve has degree
exactly $N-1$. The $N$ simple evaluation conditions use all of that
capacity. Confluent Hermite conditions behave identically: total
multiplicity $M$ requires selector degree $M-1$. Consequently the
Ferrers/Hermite determinant from Note 1606 certifies unisolvence but supplies
no excess condition with which to cut the envelope.

## 2. The exact Newton polygon

For $N\geq2$, the support of $L_N$ contains

\[
 (0,0)\quad\text{and every}\quad(r,s),
 \qquad 1\leq r\leq N-1,\quad0\leq s\leq N-1.                \tag{2.1}
\]

Indeed, the last summand

\[
 {T(T-1)\cdots(T-N+2)\over(N-1)!}(Z-1)^{N-1}                \tag{2.2}
\]

has nonzero signed-Stirling coefficients in every $T^r$, $1\leq r<N$,
and nonzero binomial coefficients in every $Z^s$, $0\leq s<N$. No
summand has larger exponents. Therefore

\[
 \operatorname{Newt}(L_N)=
 \operatorname{conv}\{(0,0),(N-1,0),(N-1,N-1),(1,N-1)\}.     \tag{2.3}
\]

Its Euclidean area is

\[
                       {(N-1)(2N-3)\over2}.                  \tag{2.4}
\]

Thus sparsity removes only the missing vertical edge at $T=0$; the polygon
still has quadratic area. Multiplication by $Z^Q$ merely translates this
polygon in the $Z$-direction. In particular, for generic fixed $T$,

\[
                 \deg_Z\bigl(Z^QL_N(T,Z)\bigr)=Q+N-1,        \tag{2.5}
\]

and for fixed $Z=c\ne1$,

\[
                              \deg_TL_N(T,c)=N-1.             \tag{2.6}
\]

## 3. A model realizing the full multidegree

Fix $Q\geq1$ and an algebraic number $c\ne0,1$. Consider

\[
 S=\mathbf P^1_T\times
   \mathbf P^1_{u_1}\times\cdots\times\mathbf P^1_{u_{n-1}}. \tag{3.1}
\]

It occurs as a component of a shared-root cover of a
$\overline{\mathbf Q}$-variety of dimension $n-1$: on its affine chart take

\[
 v_i=u_i,\quad w_i=u_i^Q\quad(i<n),
 \qquad v_n=1,\quad w_n=c^Q,                                 \tag{3.2}
\]

and select the root component $z_i=u_i$, $z_n=c$. The Newton map has

\[
 x_i=(1+T/Q)u_i,\qquad y_i=u_i^QL_N(T,u_i)\quad(i<n),         \tag{3.3}
\]

and

\[
                 x_n=1+T/Q,\qquad y_n=c^QL_N(T,c).           \tag{3.4}
\]

The $x$-coordinates make this map generically injective: $x_n$ recovers
$T$, and then $x_i$ recovers every $u_i$.

Let $H_T,H_1,\ldots,H_{n-1}$ be the hyperplane classes of the factors in
(3.1). Pulling back a point divisor from the $y_n$-factor gives

\[
                         D_n=(N-1)H_T.                        \tag{3.5}
\]

For $i<n$, a generic point divisor from the $y_i$-factor has class

\[
                  D_i=(N-1)H_T+(Q+N-1)H_i.                  \tag{3.6}
\]

Since $H_T^2=H_i^2=0$, their intersection is exactly

\[
\boxed{
 D_nD_1\cdots D_{n-1}
  =(N-1)(Q+N-1)^{n-1}H_TH_1\cdots H_{n-1}.
}                                                            \tag{3.7}
\]

Generic injectivity transfers (3.7) to a genuine target multidegree of the
image. Therefore no universal multihomogeneous or sparse refinement of the
Note 1612 construction can replace $N^n$ by $N^{n-1}$ or by $N$. The
example is not a Schanuel counterexample; it is an exact obstruction to that
proposed complexity inference.

For fixed $Q$, (3.7) is asymptotic to $N^n$. For $Q\gg N$, it separates
the costs more accurately as $NQ^{n-1}$. This improves the crude
$Q^nN^n$ bookkeeping in that regime, but the full root cover can still
contribute a separate degree $Q^n$ before selecting a component. Neither
refinement is uniform enough to produce the compression required by
Note 1603.

## 4. Fibre degree and the absence of an interpolation surplus

Fix a point $(v,w,z)$ of the root cover for which some $z_i\ne1$. The
selector curve

\[
 T\longmapsto\Phi_{Q,N}(v,w,z,T)                              \tag{4.1}
\]

has degree $N-1$ in the corresponding $y_i$-coordinate. Its values at
$T=0,\ldots,N-1$ are the prescribed powers $w_i z_i^j$. These $N$
conditions determine a polynomial of degree at most $N-1$ exactly.

Equivalently, evaluation on

\[
                    \langle1,T,\ldots,T^{N-1}\rangle          \tag{4.2}
\]

has the ordinary Vandermonde determinant

\[
 \det(j^k)_{0\leq j,k<N}=\prod_{0\leq i<j<N}(j-i)\ne0.       \tag{4.3}
\]

Nonvanishing says that interpolation is exact; it does not produce a
relation among the $N$ values.

The same statement holds confluently. At distinct nodes
$t_1,\ldots,t_s$ with multiplicities $\mu_1,\ldots,\mu_s$, put

\[
                              M=\sum_{r=1}^s\mu_r.             \tag{4.4}
\]

The Hermite evaluation map from polynomials of degree $<M$ to the $M$ jets
is an isomorphism, with determinant, up to factorial normalization,

\[
             \prod_{r<r'}(t_{r'}-t_r)^{\mu_r\mu_{r'}}\ne0.   \tag{4.5}
\]

Hence total jet multiplicity $M$ is absorbed by selector degree $M-1$.
Passing from simple samples to Ferrers/Hermite samples does not create a
condition surplus unless an independent theorem bounds the selector degree
strictly below $M-1$.

## 5. Why the exponential-polynomial determinant does not cut the envelope

The determinant in Note 1606 uses the restricted functions

\[
                         t^ke^{\lambda_mt}.                   \tag{5.1}
\]

On the selected integer slices, the Newton envelope reproduces the same
values through $L_N(j,z_m)=z_m^j$. Its nonzero confluent Vandermonde is
therefore compatible with, rather than contradictory to, the Newton
envelope: it proves that no lower-dimensional evaluation space accidentally
annihilates the block.

There are two independent full-rank matrices:

1. the exponential-polynomial matrix proves that $N_R$ samples detect the
   $N_R$-dimensional restriction space $E_R$;
2. the scalar Vandermonde/Hermite matrix proves that the same $N_R$ samples
   are carried by a selector polynomial of degree $N_R-1$.

The second matrix exactly pays for the first. In the standard affine
filtration $N_R=\Theta(R^{n+1})$, the realized multidegree (3.7) has size

\[
                         \Theta(N_R^n)
                         =\Theta(R^{n(n+1)})                  \tag{5.2}
\]

for fixed $Q$. This lies far above the degree-$R$ escape forced by the
sampling theorem. Sparse mixed volumes therefore do not reverse the
quantitative inequality.

## 6. What remains usable

The multigrading gives the sharper directional ledger

\[
 \text{one selector direction of degree }N-1,\qquad
 n-1\text{ root directions of degree }Q+N-1.                 \tag{6.1}
\]

A future argument could improve Note 1612 only by proving special
cancellation tied to the actual minimal locus $V$, for example:

1. the $n-1$ root-direction classes are algebraically dependent in the
   Chow ring of the selected component;
2. a toric equation reduces $Q+N-1$ to a bound independent of $N$ in at
   least one root direction; or
3. the anchored branch forces selector degree $o(N)$, contrary to generic
   polynomial interpolation.

None follows from the common denominator, the Hankel recurrence, the sparse
Newton polygon, or the Ferrers/Hermite determinant alone. The required
improvement must use a new relation specific to the minimal Schanuel locus,
not a more careful degree convention.

The checker tools/check-shared-newton-multidegree.py verifies the exact
support polygon, its area, the realized multidegree, and the simple and
confluent interpolation ledgers.
