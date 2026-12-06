# Every Ferrers log-power Padé system has a confluent-Vandermonde Wronskian

## 1. The theorem

Let

\[
                         n_0\ge n_1\ge\cdots\ge n_d\ge-1             \tag{1.1}
\]

be integers.  Consider the exponential-polynomial family

\[
 \mathcal F(n_0,\ldots,n_d)=
 \{t^\ell(e^t-1)^u:0\le\ell\le d,\ 0\le u\le n_\ell\}.              \tag{1.2}
\]

Terms with `n_ell=-1` are absent.  Put

\[
 N=\sum_{\ell=0}^d(n_\ell+1),
 \qquad
 m_k=\#\{\ell:k\le n_\ell\}.                                      \tag{1.3}
\]

Then the first `N` Taylor functionals at zero are independent on
`mathcal F`.  More precisely, up to the sign caused by the chosen column
ordering, their Wronskian is

\[
 \boxed{
 \det\bigl(D^r[t^\ell(e^t-1)^u]_{t=0}\bigr)
 =\pm
 \left(\prod_{k\ge0}\prod_{j=0}^{m_k-1}j!\right)
 \left(\prod_{0\le k<h}(h-k)^{m_km_h}\right)\ne0.}                 \tag{1.4}
\]

The rows are `0<=r<N` and the columns are the pairs in (1.2).

## 2. Proof

For every fixed `ell`, the binomial identity

\[
                         (e^t-1)^u=\sum_{k=0}^u
 (-1)^{u-k}{u\choose k}e^{kt}                    \tag{2.1}
\]

is a unitriangular change from the columns indexed by `u=0,...,n_ell` to

\[
                         t^\ell e^{kt},\qquad0\le k\le n_\ell.       \tag{2.2}
\]

Because of (1.1), for a fixed node `k` the available powers are exactly

\[
                         1,t,\ldots,t^{m_k-1}.                       \tag{2.3}
\]

After grouping columns by `k`, the derivative matrix is therefore the
standard confluent Vandermonde at the distinct integer nodes
`0,1,...,max n_ell`, with multiplicities `m_k`.  Its determinant is (1.4).
This proves the theorem for arbitrary profile and arbitrary order; no
finite interpolation is involved.

Equivalently, with `z=e^t-1`, every type-I system

\[
 P_0(z)+\log(1+z)P_1(z)+\cdots+log(1+z)^dP_d(z),
 \qquad\deg P_\ell\le n_\ell,                    \tag{2.4}
\]

has the expected maximal order of vanishing.  Thus all Ferrers degree
profiles for powers of the logarithm are normal.

## 3. Application to the critical endpoint core

Note 1289 reduces the critical reflected quotient to:

* the explicit tail `T_L`, already triangular before old-row projection;
* a `j=1` block of size `a`;
* a `j=2` block of size `b`.

After writing `z=e^t-1`, Note 1051(3.10)--(3.13) identifies the endpoint
symbols with forms (2.4).  Consequently, once the global box compatibility
map is shown to send the quotient chains `K_1,K_2` to a Ferrers profile,
their nonvanishing is no longer an open analytic determinant: it follows
immediately from (1.4), with `d=2`.

This removes generic Hermite--Padé normality from the list of missing
inputs.  The remaining statement is the exact **filtered realization**:

> the old-row projection carries the explicit global source chains into
> the Ferrers coefficient chart of (2.4) by a triangular map with nonzero
> diagonal, simultaneously in both reflection parities.

Finite quotient data now support a one-parameter form of this statement.
If

\[
                         r=2s-L+2,                                  \tag{3.1}
\]

then the body orders are `(floor(r/2),ceil(r/2))`.  The audited triples
`(s,L)=(3,4),(4,6),(5,8)` all have `r=4` and the identical body block-zero
pattern.  Hence the original two-parameter determinant is reduced to a
filtered realization depending only on `r`, followed by the proved
Wronskian (1.4).

## 4. Exact audit

For a profile `(n_0,...,n_d)`, the derivative entry is the integer

\[
 {r!\over(r-\ell)!}\,u!S(r-\ell,u),               \tag{4.1}
\]

with the usual zero convention.  The checker constructs this integer
matrix, computes its determinant, and compares its absolute value with
(1.4):

```text
python tools/check-logpower-confluent-wronskian.py \
  8,5,3 10,7,4 12,8,8,2
```

The computation audits the formula.  The arbitrary-profile proof is the
unitriangular binomial change (2.1) and the confluent-Vandermonde formula.
