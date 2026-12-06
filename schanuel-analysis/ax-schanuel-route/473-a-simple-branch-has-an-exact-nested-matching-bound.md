# A simple branch has an exact nested matching bound

## Status

`THEOREM` for one Weierstrass branch and `REDUCTION` of the aggregate
Fitting target to a weighted average of Weierstrass degrees and maximum
zero proximity.

## 1. Weierstrass sampling

On one Teichmuller branch write

\[
 F_\beta(T)=U_\beta(T)
 \prod_{\nu=1}^{\lambda_\beta}(T-\alpha_\nu)^{m_\nu},
\]

after Ferrero--Washington removes the `mu` factor.  Roots in the sampling
disc may be written as `(1+p)^{chi_nu}-1`.  Along the compatible integer
weights, LTE gives

\[
 a_j=v_p(F_\beta(T_j))
 =c_\beta+
  \sum_\nu m_\nu(1+v_p(j-\chi_\nu)),
\]

up to bounded contributions from roots outside the disc.

## 2. Layer matching

For `S_h={r:a_r>=h}`, tropical assignment satisfies

\[
 \tau_p=max_\sigma\sum_h
 \#\{i:i+\sigma(i)\in S_h\}.
\]

If one layer is the congruence class `r congruent c mod q`, let

\[
 L_x=\#\{0\le i<n:i\equiv x\pmod q\}.
\]

Its exact matching number is

\[
 M_n(q,c)=\sum_x\min(L_x,L_{c-x})
 =n-\frac12\sum_x|L_x-L_{c-x}|.
\]

For one simple root the layer classes are nested with moduli
`q_h=t_pp^{h-h_0}`.  Consequently

\[
 \tau_{p,\beta}\le\sum_hM_n(q_h,c_h).
\]

The inequality rather than equality is essential: one permutation must
serve every layer simultaneously.

## 3. Low layers and the terminal spike

Set

\[
 H_p=1+\left\lceil
 \log_p\frac{2n-1}{t_p}\right\rceil_+.
\]

Above `H_p`, a nested class contains at most one integer sum `m` in the
Hankel window.  With

\[
 \ell_m=\min(m+1,2n-1-m,n),
\]

one obtains the sharp structural bound

\[
 \boxed{
 \tau_{p,\beta}
 \le nH_p+\ell_m(D_{p,\beta}-H_p)_+.}
\]

The reverse permutation attains `nD` for a central terminal spike, so the
factor `n` multiplying maximum proximity cannot be improved in the square
Hankel design.  A Legendre estimate `n/p^h` is invalid because a
permutation may repeat the same central sum in every row.

For several roots, tropical subadditivity gives

\[
 \tau_{p,\beta}
 \le nc_\beta+
 \sum_\nu m_\nu
 \left[nH_p+\ell_{m_\nu}(D_\nu-H_p)_+\right].
\]

## 4. The exact missing average theorem

Writing `Lambda_p` for the relevant Weierstrass degree and
`E_p^root` for the total excess depth above `H_p`, an aggregate quadratic
loss would follow from

\[
 \boxed{
 \sum_{p:t_p<n}
 (c_p+\Lambda_pH_p+E_p^{\rm root})\log p=O(n).}
\]

A coarser sufficient condition is

\[
 \sum_{p:t_p<n}
 \max_{0\le r\le2n-2}a_{p,r}\log p=O(n).
\]

Current Bernoulli height gives only `O(n^2 log n)` for the latter sum.
Thus the unresolved statement is now an explicit varying-prime average
theorem for Weierstrass degree and p-adic zero proximity.  Simplicity
controls the shape of every layer but not this average; no further
matching lemma can supply it.

