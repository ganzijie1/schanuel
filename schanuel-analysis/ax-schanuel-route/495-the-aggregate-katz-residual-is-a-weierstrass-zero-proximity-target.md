# The aggregate Katz residual is a Weierstrass zero-proximity target

## Status

`THEOREM` for fixed-prime sampling of a nonzero Katz--Mahler Amice
determinant. `REDUCTION` of the aggregate residual to Iwasawa degree plus
zero proximity. `AUDIT`: completing cycles or Hasse pages restores a unit
pivot exactly when an induced kernel--cokernel pairing is nonzero.

## 1. The analytic determinant

Fix `Q`, put `n=Q^2-1`, and let `p` be good ordinary with

\[
 t_p=\frac{p-1}{\gcd(6,p-1)}<n.                                 \tag{1.1}
\]

After removing the Pascal and Kummer factors of Note 487, write
`B_(Q,p)(K)` for the residual Katz--Mahler matrix and

\[
 \delta_{Q,p}(K)=v_p\det B_{Q,p}(K).                             \tag{1.2}
\]

On one Teichmuller component write `K=K_0+(p-1)s`. Each entry is analytic
in `s in Z_p` because it is a finite combination of

\[
 \int_{\mathbf Z_p^\times}\omega(x)^{K_0}
 \langle x\rangle^{(p-1)s}q_{p,e}(x)^h\,d\mu_v(x).               \tag{1.3}
\]

For odd `p`, the series `(1+p)^((p-1)s)` is integral analytic in `s`.
We may therefore take the normalized integral coordinate `Z=s`, and obtain

\[
 {\cal D}_{Q,p}(Z_s)=\det B_{Q,p}(K_0+(p-1)s).                   \tag{1.4}
\]

We assume this determinant is not identically zero. Identical vanishing is
a persistent dependence of primitive Amice transforms, not a finite set of
bad weights, and no Weierstrass degree controls it.

## 2. Fixed-prime bad weights

Over a finite extension, Weierstrass preparation gives

\[
 {\cal D}_{Q,p}(Z)=p^{\mu_{Q,p}}U_{Q,p}(Z)
 \prod_{\nu=1}^r(Z-\alpha_\nu)^{m_\nu},\qquad
 \lambda_{Q,p}=\sum_\nu m_\nu,                                  \tag{2.1}
\]

where `U` is a unit on the sampling disc. Hence

\[
 \boxed{\delta_{Q,p}(K_s)=\mu_{Q,p}
 +\sum_\nu m_\nu v_p(Z_s-\alpha_\nu).}                           \tag{2.2}
\]

At depth `a`, the bad samples for one root are empty or occupy one residue
class modulo a corresponding power of `p`. In an interval `I` of `M`
consecutive samples,

\[
 \#\{s\in I:v_p(Z_s-\alpha_\nu)\ge a\}
 \le\left\lceil M/p^a\right\rceil+1.                             \tag{2.3}
\]

Define

\[
 \rho_{Q,p}(I)=\max_{s\in I,\nu}
 \bigl(1+v_p(Z_s-\alpha_\nu)\bigr)_+ .
\]

Layer counting gives

\[
 \sum_{s\in I}(\delta_{Q,p}(K_s)-\mu_{Q,p})
 \ll\lambda_{Q,p}
 \left(\frac{M}{p-1}+\rho_{Q,p}(I)\right),                       \tag{2.4}
\]

with an absolute implied constant. Set `rho=0` when `lambda=0`. Thus
`lambda` controls the number of nested bad classes, while `rho` controls
terminal depth.

## 3. Lambda alone is insufficient

For `D(Z)=Z-\alpha` one has `mu=0` and `lambda=1`, but `alpha` can be
arbitrarily close to one sampled weight. Its valuation there is then
arbitrarily large. This is the p-adic Liouville obstruction of Note 466.
Global height excludes its most extreme form for genuine rational moments
(Note 469), but still gives no varying-prime average. Therefore a lambda
bound alone cannot imply the aggregate target.

## 4. A sufficient aggregate theorem

Only primes with `t_p<n` carry a nontrivial Kummer staircase, and

\[
 p\le6n+1.                                                       \tag{4.1}
\]

### THEOREM 4.1

For the chosen moving weight `K=K(Q)`, if

\[
 \sum_{\substack{p\ {\rm good}\\t_p<n}}\mu_{Q,p}\log p
 =o(n^2\log n)                                                   \tag{4.2}
\]

and

\[
 \sum_{\substack{p\ {\rm good}\\t_p<n}}
 \lambda_{Q,p}\rho_{Q,p}(K)\log p=o(n^2\log n),                  \tag{4.3}
\]

and the complementary contribution

\[
 E_Q=\sum_{\substack{p\ {\rm bad,\ supersingular}\\
                     \text{or }t_p\ge n}}
 \delta_{Q,p}(K)\log p=o(n^2\log n),                             \tag{4.4}
\]

then

\[
 \boxed{\sum_p\delta_{Q,p}(K)\log p=o(n^2\log n).}               \tag{4.5}
\]

Normalization primes outside (1.4) are included in `E_Q`; they cannot be
hidden in `lambda`. In particular, `t_p>=n` only removes the forced Kummer
row repetition. Such a prime can still divide the evaluated residual
determinant, so its contribution is not zero by formal periodicity and must
remain in `E_Q`.

A stronger convenient package is

\[
 \rho_{Q,p}(K)\ll1+\log_p n,\qquad
 \sum_{t_p<n}\lambda_{Q,p}=o(n^2),                               \tag{4.6}
\]

together with (4.2). Indeed `rho log p << log n`. In particular, under
this separation hypothesis the uniform bound

\[
 \lambda_{Q,p}=O(n)                                             \tag{4.7}
\]

is sufficient: the prime number theorem and (4.1) give
`sum_(p<=6n+1) lambda_(Q,p)=O(n^2/log n)`, so (4.3) is `O(n^2)`.
The sharp input is the weighted average (4.3), not pointwise lambda alone.

For a selectable interval `I` of `M` starting weights, (2.4) gives

\[
 \begin{split}
 \sum_{s\in I}\sum_{t_p<n}\delta_{Q,p}(K_s)\log p
 \ll{}&M\sum_{t_p<n}\mu_{Q,p}\log p\\
 &+\sum_{t_p<n}\lambda_{Q,p}
 \left(\frac{M}{p-1}+\rho_{Q,p}(I)\right)\log p.                 \tag{4.8}
 \end{split}
\]

One weight is no worse than the average. A reservoir averages nested bad
classes but does not remove terminal zero proximity.

## 5. Completion and unit pivots

Let `B:O^N -> O^N` over a DVR have residual rank `N-1`, with left and right
kernel generators `ell` and `r`. Adjoin a column, row, and corner:

\[
 \widetilde B=\begin{pmatrix}B&u\\v&d\end{pmatrix}.              \tag{5.1}
\]

Since `adj(bar B)=a r ell` for a nonzero residual scalar `a`,

\[
 \det\overline{\widetilde B}=-a(\bar v r)(\ell\bar u).           \tag{5.2}
\]

Therefore

\[
 \boxed{\widetilde B\text{ has a unit determinant}
 \Longleftrightarrow(\bar v r)\ne0\text{ and }(\ell\bar u)\ne0.} \tag{5.3}
\]

For several rows and columns, the criterion is invertibility of the induced
Schur differential on old kernel--cokernel cohomology. It follows that:

1. a split complementary pivot restores a unit, as in Notes 490--491;
2. columns in `im B` or rows annihilating `ker B` do not; and
3. cyclic balance or equivariance only block-diagonalizes the pairing by
   characters; it does not force the defect-character scalar to be nonzero.

Completing all `C_t` orbits and Hasse pages therefore does not formally
force a unit pivot. The defect pairing must be computed.

## 6. The level-five completion

At `Q=5`, `p=41`, `K=48`, the truncated parity column of Note 493 has
`ell F_alt=0` and retains the residual. Round 22 restores the first divided
moments of the matching Tate frequency `m=9` and finds

\[
 \ell F_9=36\ne0\pmod {41}.                                     \tag{6.1}
\]

That natural completion restores a unit maximal minor. This is an exact
instance of (5.3), not a theorem that every complete Hasse packet is a unit.
The packet symmetric and antisymmetric columns have zero pairing only
because they are `Bv`, so they remain in the old image and yield no nonsplit
extension.

A viable character construction must be complete on every page, external
to the old image, and still have zero defect pairing. Neither cycle balance
nor the missing leading character supplies all three properties.

## 7. Refined target

The Katz residual problem separates into:

1. analytic aggregate control through (4.2)--(4.3), preferably a
   varying-prime resultant or zero-density theorem;
2. a complete external theta--exponential column whose induced defect
   pairing vanishes without becoming an old-image column.

The first bounds residual Smith length. The second prevents the framed
coupling from erasing it. Lambda controls only branch count; complete-cycle
character bookkeeping solves neither problem without zero proximity and
kernel--cokernel pairing estimates.
