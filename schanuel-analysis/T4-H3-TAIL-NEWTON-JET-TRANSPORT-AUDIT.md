# Tail-Newton jet transport for the monic contact recursion

Date: 2026-11-28

## 0. Verdict

The tail contact matrix at every PM split has an exact integral
channel-mixing factorization.  Write

\[
 A_{h;(j,r)}=(h)_rj^{h-r}=\partial_j^r j^h.
\]

For a prefix length \(m\), apply the unimodular Newton row transform to the
tail rows \(h=m,m+1,\ldots\).  Then

\[
 \sum_{u=0}^q(-1)^{q-u}\binom qu A_{m+u;(j,r)}
 =\partial_j^r\{j^m(j-1)^q\}.                       \tag{0.1}
\]

Consequently the transformed tail block is a shifted-node confluent
Vandermonde block multiplied by an explicit upper-triangular jet block
\(T_m(j)\).  This is the matrix-valued recurrence absent from scalar
\(q\)-layer convolution.

The same theorem also exposes an obstruction: for a jet block of height
\(d\),

\[
 \det T_m(j)=j^{md}.                                 \tag{0.2}
\]

Thus clearing or inverting these node blocks independently pays the large
prime powers already seen in the PM factor grades.  The factorization is a
correct carrier for cross-node Smith/Fitting saturation, not by itself a
subquadratic height estimate.

```text
TAIL_NEWTON_CHANNEL_MIXING_FACTORIZATION:            PROVED
NODE_JET_BLOCK_DETERMINANT_J_TO_MD:                  PROVED
ROW_NEWTON_TRANSFORM_UNIMODULAR:                     PROVED
SEPARATE_NODE_BLOCK_INVERSION_SHORT:                 FALSE_AS_STRATEGY
CROSS_NODE_MARKED_SATURATION_BOUND:                  OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Prefix-zero translation

For any sequence \(f(h)\), its \(q\)-th forward difference at zero is

\[
 \Delta_h^qf(0)=\sum_{u=0}^q(-1)^{q-u}\binom quf(u).
\]

Since finite differences in \(h\) commute with derivatives in \(j\),

\[
 \Delta_h^q\partial_j^rj^h\big|_{h=0}
 =\partial_j^r\Delta_h^qj^h\big|_{h=0}
 =\partial_j^r(j-1)^q
 =(q)_r(j-1)^{q-r}.                                 \tag{1.1}
\]

The signed Pascal matrix implementing this transform is integral lower
unitriangular.  Hence translating every exponential node by \(-1\) costs no
finite-place content and no Archimedean coefficient growth in the equation
lattice.

## 2. Exact tail factorization

At a split after row \(m-1\), apply the same transform to
\(f(u)=A_{m+u;(j,r)}\).  The scalar identity

\[
 \Delta_u^qj^{m+u}=j^m(j-1)^q
\]

and Leibniz's rule give

\[
 \partial_j^r\{j^m(j-1)^q\}
 =\sum_{b=0}^r
   \binom rb(m)_{r-b}j^{m-r+b}
   (q)_b(j-1)^{q-b}.                                \tag{2.1}
\]

Let \(V(j-1)_{q,b}=(q)_b(j-1)^{q-b}\), and define

\[
 T_m(j)_{b,r}=
 \begin{cases}
 \binom rb(m)_{r-b}j^{m-r+b},&b\le r,\\
 0,&b>r.
 \end{cases}                                       \tag{2.2}
\]

Whenever the displayed powers are interpreted through the polynomial
derivative in (2.1), all entries are integers, including at \(j=0\).  Then

\[
 \operatorname{NewtonTail}_m(A_j)=V(j-1)T_m(j).     \tag{2.3}
\]

For \(j\ne0\), (2.2) is upper triangular with diagonal \(j^m\), proving
(0.2).  At \(j=0\), multiplication by \(j^m\) on the truncated jet algebra
is singular: it shifts derivative order by \(m\).  This boundary singularity
must be retained rather than inverted.

## 3. Consequence for marked PM recursion

The marked PM audit gives the affine update

\[
 b_{\rm new}=b_2K_1+b_1.
\]

Formula (2.3) identifies the exact residual operator from which \(K_1\) and
\(b_2\) are built.  A viable integral algorithm should therefore:

1. keep all node blocks together;
2. use the triangular \(T_m(j)\) only inside a global Smith/Fitting update;
3. cancel prime powers across nodes and rows before primitive normalization;
4. retain the singular \(j=0\) block as boundary data.

Treating each \(T_m(j)\) separately incurs
\(m d\log|j|\) determinant cost.  Summed over \(s\) nodes in the diagonal
regime, this is again of order \(s^2\log s\), so independent node-block
inversion cannot prove the required \(o(s^2)\) height.

## 4. Reproduction

Run

```powershell
python computations/check_t4_h3_tail_newton_jet_transport.py
```

The checker verifies (0.1), (2.1)--(2.3), unimodularity of the row transform,
and the determinant formula by exact integer arithmetic.
