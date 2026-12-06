# Growing Rankin--Cohen order erases the known Kummer filtration

## Status

`THEOREM` for the finite-difference loss and its critical matching.
`BARRIER` for claiming the double-Kummer coefficient from ordinary
Rankin--Cohen integrality.  A covariant unitriangular jet theorem is isolated
as the exact missing replacement.

## 1. Input normalization is factorable, output normalization is not

For constants `A_i,B_j`, bilinearity gives

\[
 [f_i/A_i,g_j/B_j]_r=(A_iB_j)^{-1}[f_i,g_j]_r.          \tag{1.1}
\]

Thus independent Bernoulli normalizations of the two input towers are legal
row and column operations.  This does not apply to a primitive content indexed
by the output weight `k_i+l_j+2r`.  A sequence `C_m` can be written
`C_{u+v}=R_uS_v` exactly when

\[
 C_mC_{m+2}=C_{m+1}^2                                  \tag{1.2}
\]

throughout the relevant range.  Bernoulli contents are not geometric, so an
output normalization retains the antidiagonal obstruction of Note 474.

## 2. Polynomial weights consume finite differences

Let `Delta` be the forward difference along one Kummer branch and suppose

\[
 \Delta^hf\in p^hL\qquad(h\ge0)                         \tag{2.1}
\]

in an integral lattice `L`.  If `P` is an integer-valued polynomial of degree
at most `d`, the discrete Leibniz rule gives

\[
 \Delta^h(Pf)=
 \sum_{u=0}^{\min(h,d)}{h\choose u}
 (\Delta^uP)(\text{shift})\,\Delta^{h-u}f.              \tag{2.2}
\]

Consequently the general guarantee is only

\[
 \boxed{\Delta^h(Pf)\in p^{(h-d)_+}L.}                 \tag{2.3}
\]

For one scalar column on a packet of length `L`, the guaranteed triangular
volume drops from `binom(L,2)` to

\[
 \sum_{h=0}^{L-1}(h-d)_+
 ={(L-d-1)_+(L-d)_+\over2}.                             \tag{2.4}
\]

No stronger bound follows from (2.1) alone: the high differences of `P` can
be `p`-adic units.

## 3. The critical RC packet has zero unconditional volume

For the standard bracket, one jet factor is

\[
 U_{ia}={k_i+r-1\choose r-a}D^af_i,
 \qquad 0\le a\le r.                                   \tag{3.1}
\]

Its weight polynomial has degree `d_a=r-a`; hence at `r=n-1` the column
degrees are exactly the permutation

\[
 0,1,\ldots,n-1.                                       \tag{3.2}
\]

After applying row differences of orders `h=0,...,n-1`, (2.3) gives the
entrywise valuation matrix

\[
 v_p(U'_{h,a})\ge(h-d_a)_+.                             \tag{3.3}
\]

The determinant lower bound obtained by tropical matching is

\[
 \min_{\sigma\in S_n}
 \sum_{h=0}^{n-1}(h-d_{\sigma(h)})_+=0,                 \tag{3.4}
\]

because one may match `d=h`.  Thus precisely at the first order which permits
full complex rank, the known Kummer-difference argument permits zero finite
volume.  The same holds for the second tower.

This does not prove that every special RC determinant is a `p`-adic unit.  It
proves that the double-Kummer coefficient, including the desired global
coefficient four, is not a consequence of the scalar Kummer congruences plus
the standard RC formula.

## 4. Integrality has three distinct meanings

For integer weights, the binomial coefficients in the standard RC formula
are integers and `D=q d/dq` preserves integral Fourier expansions.  Their
operator height is only `O(n^2)` when `k,l,r=O(n)`.  This q-expansion
integrality is much weaker than preservation of the branch filtration (2.1).

Passing between ordinary and divided complete jets contributes, per tower,

\[
 \Delta_n=\prod_{a=0}^{n-1}a!,
\]

and hence for two towers

\[
 \log\Delta_n^2
 =n^2\log n-{3\over2}n^2+O(n\log n).                   \tag{4.1}
\]

For half-integral theta weights, even the RC coefficients require a separate
denominator audit.  Writing `k=m/2`, a binomial coefficient of depth `d` has
denominator dividing `2^d d!`; an order-`r` bracket can be cleared uniformly
by a factor of scale `2^r r!`.  With `r` and determinant size both comparable
to `n`, this can add another `n^2 log n+O(n^2)` Pluecker comparison cost.
Integer Eisenstein and half-integral theta towers therefore cannot share one
unqualified integrality claim.

## 5. Exact missing theorem

### TARGET 5.1 (covariant Kummer jet triangularity)

Construct an integral covariant derivative basis `nabla^[a]`, together with
primitive source and target jet lattices, such that on every Kubota--Leopoldt
weight branch through order `n`, the transform from scalar Kummer differences
to

\[
 {k+r-1\choose r-a}\nabla^{[a]}f_k
\]

is `p`-adically unitriangular uniformly in `p`, `a`, and `n`.

Only such a theorem could restore one complete Kummer volume in each factor
of the critical determinant from Note 475.  It must also show that the
ordinary/divided comparison and any half-integral clearing factor disappear
after simultaneous source and target saturation.  Standard Fourier
integrality of Rankin--Cohen brackets proves none of these assertions.

### BARRIER 5.2

The factorable two-tower construction currently has the following sharp
dichotomy: fixed order preserves most scalar Kummer depth but has bounded
rank; growing order supplies full complex rank but its weight-polynomial
columns admit a zero-cost tropical matching.  Therefore it cannot yet supply
the finite coefficient four needed at the endpoint.

