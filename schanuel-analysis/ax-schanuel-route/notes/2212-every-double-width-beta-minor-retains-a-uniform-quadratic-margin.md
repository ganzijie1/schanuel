# Note 2212. Every double-width beta minor retains a uniform quadratic margin

## 1. Generalized Hankel minors

Let

\[
 0\le j_0<\cdots<j_{m-1}\le2m-1
\]

and consider the product-moment minor

\[
 H_J=\det(\nu_{n+i+j_k}^{(\ell)})_{0\le i,k<m},
 \qquad \nu_r^{(\ell)}=I_r^\ell.
\]

Write the associated partition in the usual reversed convention, so

\[
 |\lambda|=\sum_{k=0}^{m-1}(j_k-k).                 \tag{1.1}

Andreief's identity and the alternant formula give

\[
 H_J=\frac1{m!}\int
 \prod_{a=1}^m x_a^n
 \Delta(x)^2s_\lambda(x)
 \prod_a d\sigma_\ell(x_a),                        \tag{1.2}

where (d\sigma_\ell) is the positive product-moment measure and
(0\le x_a\le\rho^\ell),
(ho=(\sqrt2-1)^2).  Therefore

\[
 0<H_J\le s_\lambda(1^m)\rho^{\ell|\lambda|}H_{J_0}, \tag{1.3}

where (J_0=(0,1,\ldots,m-1)) and (H_{J_0}) is the principal Hankel
minor bounded in Note 2168.

## 2. The extra lcm cost is paired with extra decay

Clear selected column (j_k) by

\[
 D_{n+m-1+j_k}^\ell.
\]

Uniformly for (0\le j_k\le2m-1) and (n=\lambda_0m+O(1)), the prime
number theorem gives

\[
 \ell\sum_k\bigl(
 \psi(n+m-1+j_k)-\psi(n+m-1+k)\bigr)
 =\ell|\lambda|+o(m^2).                             \tag{2.1}

Combining (1.3) and (2.1), the net partition weight is

\[
 \tau_\ell^{|\lambda|},
 \qquad
 \tau_\ell=(e\rho)^\ell<1.                         \tag{2.2}

## 3. A uniform Schur bound over all redundant minors

Littlewood's identity

\[
 \sum_\lambda s_\lambda(x_1,\ldots,x_m)
 =\prod_i(1-x_i)^{-1}
  \prod_{i<j}(1-x_ix_j)^{-1}                        \tag{3.1}

implies, on setting every (x_i=\tau_\ell),

\[
 s_\lambda(1^m)\tau_\ell^{|\lambda|}
 \le(1-\tau_\ell)^{-m}
     (1-\tau_\ell^2)^{-m(m-1)/2}.                  \tag{3.2}

Hence every cleared (m\)-minor among the (2m) columns satisfies

\[
 \log|Q_J(\log2)|
 \le-\eta_\ell(\lambda_0)m^2+o(m^2),               \tag{3.3}

where

\[
 \boxed{
 \eta_\ell(\lambda_0)
 =\ell\mu(\lambda_0)
  -\frac12\log\frac1{1-(e\rho)^{2\ell}}.}          \tag{3.4}

The worst case is (ell=1,lambda_0=0), and numerically

\[
 \rho=0.171572875\ldots,
 \qquad
 \boxed{\eta_1(0)=0.1401078676\ldots>0.}           \tag{3.5}

Thus every redundant minor, not merely one favorable minor, remains
exponentially small after its own larger lcms are cleared.

## 4. The saturated exterior line

The \(m\)-th exterior vector of the \(m\times2m\) beta matrix has
\(\binom{2m}{m}\) Pluecker coordinates.  Passing from the maximum
coordinate bound to its Euclidean norm costs only

\[
 \tfrac12\log\binom{2m}{m}=O(m),                    \tag{4.1}

which is subquadratic.  Note 2211 shows that saturating this exterior
line costs at most (m\log2), also subquadratic.  Consequently the
saturated beta determinant line obeys

\[
 \boxed{
 \log\|\wedge^m Z^{(m,2m)}(\log2)\|_{\rm sat}
 \le-0.1401078\,m^2+o(m^2).}                        \tag{4.2}

This avoids constructing a high-height Bezout combination of individual
minors.  The intrinsic Pluecker line is both saturated and uniformly
small.

## 5. Global implication and remaining gate

The factor-two redundancy therefore has two controlled effects only:

1. a linear increase in ambient column supply, (m\mapsto2m);
2. a reduction of the strict quadratic margin from (0.262747\ldots) to
   the still positive (0.140107\ldots).

It does not create a quadratic basis-transition loss.  Together with
the critical theta cancellation of Note 2185, the remaining scale
conditions are still

\[
 K=O(m),\qquad K\log K=o(m^2),                       \tag{5.1}

with enough room for a fixed positive density of beta/Ferrers packets.

The unresolved global gate is now narrower: embed this saturated
Pluecker line and the confluent theta line into one weighted-simplex
minor while bounding the non-beta Cayley/theta operator height by
(o(m^2)).  The beta redundancy itself is no longer part of that
operator-height obstruction.

## 6. Verification

Run

```text
python tools/check-note2212-uniform-redundant-minors.py
```

The checker verifies the partition accounting, Littlewood bound on
finite partitions, all numerical margins, and representative generalized
Andreief determinants.
