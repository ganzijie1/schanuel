# Note 1971. Higher complementary Hankel signs need a compound multiplier theorem

## 1. Exact complementary reduction

Fix a truncation `0,...,n`, put

\[
 w_k=(-1)^k\rho_k,\qquad n=m+d-1,qquad d=2r,
\]

and define the signed `m`-particle Gram determinant

\[
 D_m^{(n+1)}=
 \det\left(\sum_{k=0}^n w_k k^{i+j}\right)_{0\leq i,j<m}.   \tag{1.1}
\]

For a subset `S` of size `m`, let `T` be its complement.  The full-grid
Vandermonde factorization is

\[
 \Delta(S)^2={\Delta(0,1,\ldots,n)^2\Delta(T)^2
 \over\prod_{t\in T}t!^2(n-t)!^2}.                          \tag{1.2}
\]

Since

\[
 {1\over w_t t!^2(n-t)!^2}
 ={(-1)^t\binom nt^2\over\rho_t(n!)^2},                     \tag{1.3}
\]

Cauchy--Binet gives the exact complementary identity

\[
 \boxed{
 D_m^{(n+1)}=
 {\Delta(0,\ldots,n)^2\prod_{k=0}^n w_k\over(n!)^{2d}}
 \det(\nu_{i+j})_{0\leq i,j<d},}                            \tag{1.4}
\]

where

\[
 \nu_j=\sum_{k=0}^n{(-1)^k\binom nk^2\over\rho_k}k^j.
                                                                    \tag{1.5}
\]

For the endpoint weights,

\[
 {1\over\rho_k}=(K)_k^{\rm fall}\left(1-{k\over c}\right),
 \qquad K=66N,\quad c=118N,                                 \tag{1.6}
\]

and therefore

\[
 \nu_j=(\theta^jQ_n)(1),
\]

\[
 Q_n(z)=\left(1-{\theta\over c}\right)
 \sum_{k=0}^n(-1)^k\binom nk^2(K)_k^{\rm fall}z^k.          \tag{1.7}
\]

Because `d=2r` and `n=m+2r-1`, comparison of the explicit sign of
`prod w_k` with the desired sign of (1.1) reduces every pair to

\[
 \boxed{
 \operatorname{sgn}
 \det\left((\theta^{i+j}Q_n)(1)\right)_{0\leq i,j<2r}
 =(-1)^r.}                                                   \tag{1.8}
\]

Thus (1.8) is exactly the global higher-Turan form of the local paired
Riccati factor in Note 1968.

## 2. Positive simple roots and root counts do not suffice

Note 1969 proves that every target `Q_n` has positive simple roots.
That fact alone does not imply (1.8), even if the number of roots on
each side of the evaluation point is prescribed.

Consider the two monic quartics

\[
Q_+(z)=\prod_{a\in\{1/3,2/3,3/2,5/2\}}(z-a),
\]

\[
Q_-(z)=\prod_{a\in\{2/5,3/5,9/5,11/5\}}(z-a).          \tag{2.1}
\]

Both have four distinct positive roots, exactly two below `1` and two
above `1`, and neither vanishes at `1`.  Nevertheless their Euler
moment determinants satisfy

\[
 H_2(Q_+)=-{499\over1296},\qquad
 H_4(Q_+)={79775\over54}>0,
\]

\[
 H_2(Q_-)=-{7632\over15625},\qquad
 H_4(Q_-)=-{20705328\over78125}<0.                           \tag{2.2}
\]

Here `H_d(Q)=det((theta^(i+j)Q)(1))`.  The two second-order signs agree,
as forced by logarithmic curvature, while the fourth-order signs are
opposite.  Hence neither positive-rootedness, simplicity, nor the root
count relative to `1` determines the first genuinely higher sign.

## 3. The Poisson-binomial interpretation isolates the missing data

If

\[
 Q(z)=Q(0)\prod_{a=1}^n(1-z/s_a),\qquad s_a>0,
\]

then the positive coefficients of `Q(-z)/Q(-1)` are the law of a sum
of independent Bernoulli variables with

\[
 p_a={1\over1+s_a}.
\]

If `X` denotes this Poisson-binomial variable, then, up to the positive
factor `Q(-1)`,

\[
 (\theta^jQ)(1)=Q(-1)\,\mathbb E[(-1)^X X^j].                \tag{3.1}
\]

Thus the higher determinant is the Gram determinant of
`1,X,...,X^(d-1)` for a parity-twisted, indefinite Poisson-binomial
functional.  Ordinary total positivity of a Poisson-binomial law does
not control this parity twist; (2.2) is the minimal simple-root witness.

For the special family, the positive coefficient ratio is

\[
 {c_{k+1}\over c_k}
 =\left({n-k\over k+1}\right)^2(K-k)
   {c-k-1\over c-k}.                                         \tag{3.2}
\]

This four-factor Pearson law is additional information not encoded by
the root locations.  It is where any proof beyond `d=2` must enter.

There is a precise hypergeometric classification.  Writing falling
factorials as rising Pochhammer symbols gives

\[
 (-1)^k c_k=
 {(-n)_k(-n)_k(-K)_k(1-c)_k\over
  (1)_k(-c)_k}\,{1\over k!}.                                \tag{3.3}
\]

Thus the signed zeroth moment is a terminating
`_4F_2(-n,-n,-K,1-c;1,-c;1)`.  Its discrete Pearson equation has
numerator degree four and denominator degree three.  In the standard
semiclassical terminology this is class three.  In particular it is
not a classical Hahn weight, not generalized Hahn type I (the `_2F_1`
level), and not generalized Hahn type II (the `_3F_2` level).  The
general Pearson--Toda theory therefore identifies (4.2) as a
hypergeometric tau function, but does not evaluate it as the classical
Hahn/Selberg product of squared norms.

## 4. A Christoffel split and a proved asymptotic chamber

Remove the last Euler factor and put

\[
 \lambda_k=(-1)^k\binom nk^2(K)_k^{\rm fall},\qquad
 \mu_j=\sum_{k=0}^n\lambda_k k^j,
\]

\[
 \Delta_d^0=\det(\mu_{i+j})_{i,j<d}.
\]

Whenever `Delta_d^0` is nonzero, let `P_d` be the monic formal
orthogonal polynomial for this signed functional.  The standard
bordered-determinant proof of the Christoffel formula gives the exact
factorization

\[
 \boxed{
 H_d(Q_n)={1\over c^d}\Delta_d^0P_d(c).}                    \tag{4.1}
\]

Indeed the modified moment matrix is
`mu_(i+j)-mu_(i+j+1)/c`; the two signs from factoring `-1/c` and from
the Christoffel determinant cancel.  Hence the full `r=2` problem is
equivalent to

\[
 \Delta_4^0P_4(c)>0\qquad(K\ge n,\ c>n).                   \tag{4.2}
\]

This is a useful reduction but not yet a proof: the signed formal
orthogonal polynomial can have nonreal zeros, so positive-measure Hahn
interlacing is unavailable.  Exact experiments suggest the stronger
coefficient statement that `P_4(n+x)` has positive coefficients for
`K>=n`; proving it together with `Delta_4^0>0` would settle `r=2`.
There is compatible two-parameter evidence before dividing into those
two factors: after putting `K=n+u`, `c=n+v`, the polynomial

\[
 (n+v)^4H_4(n,n+u,n+v)
\]

has strictly positive coefficients in `u,v` for `n=4,5,6,7`.  The
respective supports contain `51,71,91,111` monomials.  This points to a
possible direct coefficientwise proof of the whole `r=2` assertion,
but the finite list is evidence only; no recurrence preserving this
coefficient cone has yet been proved for arbitrary `n`.

One genuine parameter chamber is already rigorous.  For fixed `n`,
even `d<=n`, and `c>n`, (5.2)'s Cauchy--Binet sum is a polynomial in
`K`.  Since

\[
 (K)_k^{\rm fall}=K^k+O(K^{k-1}),
\]

there is a unique term of maximal degree, indexed by

\[
 S_*=\{n-d+1,\ldots,n\}.
\]

Its non-sign factors are strictly positive and

\[
 (-1)^{\sum_{k\in S_*}k}
 =(-1)^{dn-d(d-1)/2}=(-1)^{d/2}.                            \tag{4.3}
\]

Consequently, for every fixed `n,d,c>n`, the conjectured sign holds
for all sufficiently large `K`.  This eventual-`K` theorem does not
yet supply the uniform threshold `K>=n` required by the endpoint
specialization.

## 5. What ordinary multiplier theory misses

The proof of Note 1969 is a one-particle argument.  The finite symbol

\[
 \sum_{k=0}^n\binom nk(K)_k^{\rm fall}z^k
 =n!z^nL_n^{(K-n)}(-1/z)                                    \tag{5.1}
\]

has simple negative roots, so strict Schur--Szego composition controls
the zeros of `Q_n`.  In contrast, Andreief expands (1.8) as

\[
 H_d(Q_n)=
 \sum_{0\leq k_1<\cdots<k_d\leq n}
 \left(\prod_{a=1}^d(-1)^{k_a}c_{k_a}\right)
 \Delta(k_1,\ldots,k_d)^2.                                  \tag{5.2}
\]

The induced exterior-power multiplier is `prod_a (K)_(k_a)`, and the
linear Euler factor also acts on every selected particle.  The ordinary
Polya--Schur theorem gives no sign theorem for the alternating compound
sum (4.2).  What would close the route is a strict compound multiplier
theorem asserting that these two diagonal multipliers preserve the
orientation of every even exterior Hankel sector.

Extensive exact checks suggest the following chamber, which is stronger
than the required specialization.

> **Compound Legendre--Laguerre conjecture.**  If `K>=n`, `c>n`, and
> `d<=n` is even, then the polynomial (1.7) satisfies
> `sgn H_d(Q_n)=(-1)^(d/2)`.

Exact scans cover every `n<=14`, all even `d<=n`,
`K=n,...,n+4`, and several integer and rational `c>n`; randomized exact
tests extend through `n=22`.  No counterexample occurs in this chamber.
These checks are evidence, not a compound multiplier theorem.

## 6. Status of the arbitrary-pair route

The complementary reduction (1.4) is exact and includes every global
sign.  The first pair `d=2` is proved by Note 1969.  At `d>=4`, generic
positive-root and root-count arguments fail by (2.2).  The target family
has two genuine extra structures:

1. the reciprocal-Laguerre strict multiplier symbol (5.1);
2. the four-factor discrete Pearson ratio (3.2), including the hard
   endpoints `0` and `n`.

No standard higher Laguerre inequality located here directly applies
to the raw Euler-Wronskian/Hankel determinant in (1.8); classical higher
Laguerre inequalities use different derivative combinations.  A proof
must establish the compound conjecture, evaluate the multivariate
terminating sum (4.2), or recover its sign from the paired Cauchy
Riccati dynamics.  Consequently Note 1971 sharpens the arbitrary-pair
target but does not complete it.

The hypergeometric classification above follows the general discrete
Pearson framework of Ma\~nas--Fern\'andez-Irisarri--Gonz\'alez-Hern\'andez,
*Pearson Equations for Discrete Orthogonal Polynomials I* (2021), and
the class-one Hahn taxonomy of Dominici--Marcell\'an.  These sources
provide structure and nonlinear recurrences, not the missing signed
product evaluation.

Run

    python tools/check-note1971-higher-complementary-hankel.py
