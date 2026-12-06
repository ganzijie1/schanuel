# Note 1685. Exact inversion isolates the critical hard edge

## 1. The unconditional content

Put (N=ST), (d\leq\delta N), and

\[
 w(s)=\prod_{m=1}^S(x_m+s)^{-(T+\ell_m)},\qquad
 \sum_m\ell_m=d,quad0\leq\ell_m\leq\delta T.                    \tag{1.1}
\]

The economical frequencies are an ordered subset of (i+j\alpha),
(0\leq i,j<r=O_S(\sqrt T)), so for fixed (A,B)

\[
 0\leq\beta_1<\cdots<\beta_d\leq B\sqrt T,qquad
 \min_{i\ne j}|\beta_i-\beta_j|\geq T^{-A}.                     \tag{1.2}
\]

This note proves unconditionally the exact inversion formula in Section 2
and the scalar endpoint obstruction in Section 4.  These reduce the two
tails in (4.1) of Note 1683 to one family of upper-edge estimates, but do
not prove either many-particle tail.  Section 3 records a sufficient
peeling estimate and audits the missing steps in the proposed proof.

## 2. Exact inversion

The ordered density is proportional to

\[
 |\Delta(\mathbf s)|\,|\det(s_i^{\beta_j})|
 \prod_iw(s_i)d\mathbf s.                                      \tag{2.1}
\]

Set (s_i=t_i^{-1}) and reverse both orders.  Since

\[
 |\Delta(\mathbf s)|=|\Delta(\mathbf t)|\prod_it_i^{-(d-1)},
 \qquad d\mathbf s=\prod_it_i^{-2}d\mathbf t,                    \tag{2.2}
\]

and

\[
 \prod_m(x_m+t_i^{-1})^{-(T+\ell_m)}
 =t_i^{N+d}\prod_mx_m^{-(T+\ell_m)}
  \prod_m(x_m^{-1}+t_i)^{-(T+\ell_m)},                           \tag{2.3}
\]

the remaining row power is

\[
 (N+d)-(d-1)-2=N-1.                                             \tag{2.4}
\]

Absorbing it into the alternant gives another ensemble of exactly the same
form, with nodes (x_m^{-1}) and ordered frequencies

\[
 \boxed{\quad\beta'_j=N-1-\beta_{d+1-j}.\quad}                  \tag{2.5}
\]

The omitted factor is configuration independent.  Hence

\[
 \Pr\{\min_i s_i<T^{-K}\}=\Pr\{\max_i t_i>T^K\},               \tag{2.6}
\]

and the two terminal gaps are

\[
 N-\beta_d\geq N-B\sqrt T,qquad
 N-\beta'_d=1+\beta_1.                                         \tag{2.7}
\]

Thus the original infinity edge is strongly subcritical, whereas the
inverted edge is critical.  Proving only the first does not prove compact
mass, but there is no longer any ambiguity about the second target.

## 3. Conditional peeling estimate and proof audit

The estimate which would settle the first edge is the following.

**Conditional peeling lemma.**  For

\[
 p(\mathbf s)=|\Delta(\mathbf s)|\,|\det(s_i^{\gamma_j})|
 \prod_{i,m}(a_m+s_i)^{-q_m},                                   \tag{3.1}
\]

put (Q=\sum_mq_m), assume
(-1<\gamma_1<\cdots<\gamma_d<Q-d), and let (h) be a lower bound
for the frequency gaps.  The desired bound is

\[
 \Pr\{s_d>R\}
 \leq \exp[C d\log((d+1)/h)]
 R^{-c(Q-d-\gamma_d)},                                         \tag{3.2}
\]

for fixed (c,C>0) and polynomially large (R), uniformly for nodes in
a fixed compact subset of ((0,\infty)).

If (3.2) holds, then (1.2) gives
(Q-d-\beta_d=N-\beta_d\geq N/2), and a sufficiently large fixed
(R=T^K) proves the original infinity-edge bound.  Applied after inversion,
however, it gives only

\[
 \exp(Cd\log T)T^{-cK(1+\beta_1)},                              \tag{3.3}
\]

which is useless when (d\asymp T).  The inverted edge needs a sharper
polynomial-prefactor version of (3.2).

The dyadic highest-cluster argument previously proposed for (3.2) is not
a proof.  A complete proof must still supply all four items below.

1. For every ordered dyadic cell, define a measurable halving map whose
   image remains ordered, including cells where the proposed top cluster
   lands in an occupied adjacent interval.
2. Bound the number of preimages of every image cell.  Merely saying that
   one interval is charged does not exclude exponentially many cluster
   histories.
3. Bound separately every cross factor of \(\Delta(\mathbf s)\) and, after
   the HCIZ rewrite,
   \(\Delta(\log\mathbf s)\).  The latter can approach zero when the
   halved cluster meets its predecessor, so rearrangement of the HCIZ
   exponential alone is insufficient.
4. Sum the boundary and collision cells with constants uniform in
   (d,h,R).  Reserving an unspecified fraction of the terminal gap does
   not establish the claimed dependence
   \(\exp[Cd\log((d+1)/h)]\).

Until these points are supplied, (3.2), the claimed infinity tail, and
compact mass (4.1) remain conditional.  This downgrade is substantive:
the positive HCIZ formula controls the normalized alternant, not the raw
determinant after an arbitrary partial shift of its logarithmic nodes.

The smallest precise remaining analytic target is therefore

> prove a polynomial-prefactor largest-particle bound for the inverted
> ensemble with frequencies
> (N-1-\beta_d<\cdots<N-1-\beta_1), or directly prove that its mass
> below (T^K) is at least \(\exp[-O(T\log T)]\).

A multiple-beta-prime Christoffel estimate or a hard-edge loop equation
which retains the ordered frequency gaps would suffice.

## 4. Endpoint obstruction

For (d=1,x=1,\beta=0), write the terminal gap as
\(\varepsilon=Q-1-\beta\).  The normalized density is proportional to
((1+s)^{-1-\varepsilon}), and therefore

\[
 \Pr\{s\leq R\}=1-(1+R)^{-\varepsilon}.                         \tag{4.1}
\]

If \(\varepsilon=e^{-T^2}\), this is only
\(\asymp e^{-T^2}\log R\).  Thus a compact-mass theorem stated for all
(-1<\beta<Q-1), without a quantitative endpoint condition, is false.
The economical grid avoids this scalar obstruction, but not yet the
many-particle critical estimate isolated above.

`tools/check-biorthogonal-edge-tightness.py` verifies (2.2)--(2.7) and
the exact scalar formula (4.1).  It does not check the conditional lemma.
