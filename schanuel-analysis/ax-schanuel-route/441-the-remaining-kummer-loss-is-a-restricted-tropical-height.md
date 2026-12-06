# The remaining Kummer loss is a restricted tropical height

## 1. The Bernoulli matching denominator

For the moving weights \(k_r=K+6r\), put

\[
 a_{p,r}=v_p(N_{k_r}).                                \tag{1.1}
\]

The worst denominator occurring among the Leibniz monomials of the
normalized Hankel determinant is

\[
 \tau_p(n)=\max_{\sigma\in S_n}
 \sum_{i=0}^{n-1}a_{p,i+\sigma(i)}.                   \tag{1.2}
\]

This is the tropical determinant of the antidiagonal valuation matrix.  By
assignment duality,

\[
 \tau_p(n)=\min\left\{
 \sum_i x_i+\sum_jy_j:
 x_i+y_j\ge a_{p,i+j}\right\}.                        \tag{1.3}
\]

Globally it is the p-adic valuation of

\[
 \mathfrak D_n=
 \operatorname {lcm}_{\sigma\in S_n}
 \prod_iN_{k_{i+\sigma(i)}}.                          \tag{1.4}
\]

For the 103-adic counterexample of Note 438,

\[
 a_{103,14}=1,qquad a_{103,31}=2,                    \tag{1.5}
\]

and exact assignment gives

\[
 \tau_{103}(18)=21,quad\tau_{103}(19)=23,quad
 \tau_{103}(20)=25.                                  \tag{1.6}
\]

The observed determinant reaches this worst denominator exactly.

## 2. Two independent deficits

Let \(A_n\) be the raw Euler-restored evaluated Hankel determinant and
\(H_n\) its primitive normalized version.  Prime by prime,

\[
 (2E_p-v_p(H_n))_+
 \le(2E_p-v_p(A_n))_++(-v_p(H_n/A_n))_+.              \tag{2.1}
\]

The first term is the failure of q-expansion Kummer divisibility to pass
through integral Hasse evaluation and source saturation.  The second is the
Bernoulli tropical/Pluecker loss.  Note 438 shows that both can be active;
controlling only \(N_k\) is insufficient.

## 3. Present unconditional bound

For \(K=O(n)\), Note 403 gives uniformly

\[
 \log N_{k_r}=O(n\log n),
 \qquad0\le r\le2n-2.                                 \tag{3.1}
\]

If \(\ell_r=\min(r+1,2n-1-r,n)\) is the number of entries on the r-th
antidiagonal, then

\[
 \log\mathfrak D_n
 \le\sum_{r=0}^{2n-2}\ell_r\log N_{k_r}
 =O(n^3\log n).                                       \tag{3.2}
\]

No cited classical theorem improves (3.2) to \(O(n^2)\) on the relevant
small-prime set.  Von Staudt--Clausen concerns Bernoulli denominators, whereas
the loss comes from numerators.  Kummer congruences propagate a known zero
but do not bound its first occurrence or multiplicity.  Ferrero--Washington
\(\mu=0\) is pointwise in a fixed p-adic branch and supplies no summable
uniform bound as \(p\) varies with \(n\).  The product formula does not
isolate the negative part at \(p\le6n+1\).

## 4. A p-adic resultant formulation

On a Teichmuller branch write the regularized p-adic zeta function as

\[
 F_{p,\chi}(T)=U_{p,\chi}(T)W_{p,\chi}(T)             \tag{4.1}
\]

by Weierstrass preparation.  Let \(T_r\) be the sampled weights and define

\[
 Q_{p,\chi,n}(T)=
 \prod_{r\in I_{p,\chi}}(T-T_r)^{\ell_r}.             \tag{4.2}
\]

Then the valuation of
\(\operatorname {Res}(W_{p,\chi},Q_{p,\chi,n})\)
is the weighted proximity of the sampled weights to the p-adic zeta zeros
and dominates the corresponding tropical denominator.  A sufficient new
theorem is

\[
 \sum_{t_p<n}\sum_\chi
 v_p\operatorname {Res}(W_{p,\chi},Q_{p,\chi,n})
 \log p=O(n^2).                                       \tag{4.3}
\]

This is not a consequence of \(\mu=0\); it is a uniform, varying-prime
zero-proximity estimate.

## 5. Revised finite-place target

The viable statement is the pair of aggregate estimates

\[
 \sum_{t_p<n}(2E_p-v_p(A_n))_+\log p=O(n^2),          \tag{5.1}
\]

\[
 \sum_{t_p<n}(-v_p(H_n/A_n))_+\log p=O(n^2).          \tag{5.2}
\]

Together they imply the aggregate deficit target of Note 438.  Current data
through size 20 are compatible with these bounds, but existing height theory
proves only the much coarser scale (3.2).  Thus the coefficient-four route
now depends on a genuinely new restricted tropical-height theorem, not on a
formal application of standard Iwasawa results.
