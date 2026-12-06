# Arbitrary rational-curve Hermite Ferrers shapes preserve the two Airy Smith layers

## Status

- **THEOREM:** every ordinary Ferrers multiplicity shape on distinct points
  of a rational parameter curve has a nonzero Hasse--Hermite determinant,
  with an exact confluent Vandermonde formula.
- **THEOREM:** its sign is explicit after node and column ordering; no hidden
  cancellation remains.
- **THEOREM:** tensoring this Hermite carrier with the two-level Airy Krylov
  block preserves the two successive Smith layers.  At a place where all
  node differences are units, the Hermite carrier contributes no Smith
  content at all.
- **OPEN:** prove that the associated graded of the actual selected-circuit
  comparison matrix is this tensor carrier up to fixed triangular gauges.

## 1. Every multiplicity Ferrers shape

Let `t_1,...,t_s` be distinct points of a characteristic-zero field and let
`m_i>=1`.  Put

\[
 \Gamma=\{(i,r):1\le i\le s,\ 0\le r<m_i\},
 \qquad M=|\Gamma|=\sum_i m_i.                             \tag{1.1}
\]

The columns of the Ferrers diagram above node `t_i` have height `m_i`.
No monotonicity assumption on the sequence `(m_i)` is needed.  Define the
Hasse--Hermite matrix with rows ordered first by increasing node label and
then by increasing derivative order, and columns by increasing degree:

\[
 H_{(i,r),k}
 =D_t^{[r]}t^k\big|_{t=t_i}
 =\binom{k}{r}t_i^{k-r},
 \qquad 0\le k<M.                                          \tag{1.2}
\]

### Theorem 1.1 -- arbitrary Ferrers Hermite determinant

\[
 \boxed{
 \det H=\prod_{1\le i<j\le s}(t_j-t_i)^{m_i m_j}.
 }                                                           \tag{1.3}
\]

### Proof

The determinant vanishes to order at least `m_i m_j` when `t_i=t_j`,
because the two packets of Hasse evaluation functionals then have a common
flag of total length `m_i+m_j`.  Hence the right side of (1.3) divides the
left side.  Both sides are homogeneous of degree

\[
 \sum_{i<j}m_i m_j.
\]

The quotient is therefore constant.  Confluence from distinct formal
variables, or successively taking the leading coefficient as the last node
tends to infinity, gives constant one in the Hasse normalization.  This
proves (1.3).

Equivalently, (1.2) is the Chinese-remainder isomorphism

\[
 k[t]_{<M}\xrightarrow{\sim}
 \bigoplus_i k[t]/(t-t_i)^{m_i},                            \tag{1.4}
\]

and (1.3) is its determinant in monomial and divided local-power bases.

## 2. Exact sign after ordering

If the nodes are real and

\[
 t_1<t_2<\cdots<t_s,
\]

then every factor in (1.3) is positive, so

\[
 \operatorname{sign}\det H=+1.                             \tag{2.1}
\]

Interchanging two node packets of sizes `m_i,m_j` changes the row order by
`(-1)^(m_i m_j)` and changes the corresponding factor in (1.3) by the same
sign.  Reversing or otherwise sorting the polynomial columns by a
permutation `tau` multiplies the determinant by exactly `sgn(tau)`.

For later use, if `r` coefficient channels are interleaved by degree and
then regrouped by channel, the perfect-shuffle permutation has sign

\[
 (-1)^{\binom M2\binom r2}.                                \tag{2.2}
\]

For the two Airy channels this is `(-1)^(M(M-1)/2)`.  Thus every sign caused
by the column convention is explicit before any determinant expansion.

## 3. Local integral content

Let `O` be a DVR containing the nodes.  Formula (1.3) gives

\[
 v(\det H)=\sum_{i<j}m_i m_jv(t_j-t_i).                    \tag{3.1}
\]

If the reductions of the nodes are pairwise distinct, every difference is
a unit and `H` is an integral lattice automorphism.  For colliding nodes,
(3.1) is the complete confluent Vandermonde charge; it is independent of
the Airy Frobenius level `N` unless the nodes themselves are allowed to vary
with `N`.

## 4. Tensoring with the two-level Airy block

Let `K_N` be the `2x2` cyclic Krylov block of Note 806.  In degree-first
ordering the rational-curve/Airy carrier is

\[
 \mathcal H_{\Gamma,N}=H_\Gamma\otimes K_N.                 \tag{4.1}
\]

The determinant is

\[
 \det\mathcal H_{\Gamma,N}
 =(\det H_\Gamma)^2(\det K_N)^M,                            \tag{4.2}
\]

up to the explicit shuffle sign (2.2) if channels are regrouped.

At a place where `H_Gamma` is unimodular, left and right multiplication by
its Smith equivalences turn (4.1) into a direct sum of `M` copies of `K_N`.
Consequently the Smith multiset is

\[
 \{s_1(N),s_2(N)\}\quad\text{repeated `M` times}.           \tag{4.3}
\]

At an ordinary cubic fibre this is

\[
 \{N/3+O(1),\ 2N/3+O(1)\}\quad\text{repeated `M` times}.   \tag{4.4}
\]

In particular, Hermite confluence does not average the two slopes.  After
saturating the `M` first-layer divisors, the quotient retains `M` copies of
the second `2N/3` layer.

## 5. Filtered perturbations

Suppose the actual comparison matrix has a filtration whose associated
graded, after fixed row and column gauges, is (4.1), and all off-graded
terms are strictly triangular for a linear extension of the Ferrers order.
Then its determinant has the same nonzero leading term and the same column
sorting sign.  Over a DVR, if the triangular gauges and their inverses have
level-independent bounded denominators, they change each Smith exponent by
only `O(1)`.

Thus no further abstract Ferrers nonvanishing theorem is required.  The
remaining problem is the concrete symbol identity

\[
 \operatorname{gr}(\mathrm{Comp}_{N,T})
 \simeq H_{\Gamma_T}\otimes K_N                              \tag{5.1}
\]

on the selected circuit line, together with a comparison bound independent
of `N,T`.

## 6. Verdict

`PROVED`: arbitrary rational-curve Hermite multiplicities give a nonzero
Ferrers determinant and completely controlled ordering sign.

`PROVED`: such a carrier preserves, rather than recombines, the first and
second Airy Smith layers.

`OPEN`: verify the associated-graded identification (5.1) for the actual
global circuit Hermite matrix.
