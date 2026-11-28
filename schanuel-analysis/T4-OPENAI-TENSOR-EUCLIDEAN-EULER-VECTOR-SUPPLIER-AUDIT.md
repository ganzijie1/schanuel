# OpenAI tensor Euclidean geometry versus the Euler vector supplier

Date: 2026-11-27

## 0. Verdict

The Euclidean tensor-price theorem does not construct
`EulerThetaVectorSupplier`.  Its shared-label mean-width law is a useful
bookkeeping principle, but its invariant is blind to the archimedean size of
a nonzero scalar.  In particular it cannot distinguish a vector `v` from
`exp(-N^u)v`.

The rank obstruction also survives every Hilbert, Fourier, singular-value,
exterior-power and vector-valued Siegel repackaging.  On the `W`-polynomial
subspace the Euler packet has rank `B+1`.  Even the ideally conditioned
normalized Fourier realization has `B+1` singular values equal to one.  A
Euclidean small ball in these image directions loses volume as the
`(B+1)`-st power of its radius, and the top exterior power records the same
product.  Packaging the coordinates into one vector changes a max norm into
an `l2` norm at a cost at most `sqrt(B+1)`; it does not reduce rank.

For

```text
A=N^(6/5+o(1)),       B=N^(3/5+o(1)),       u=27/20,
```

ordinary volume balance permits transverse depth exponent only

```text
h_E < 1+6/5+3/5-2(27/20)=1/10,
```

not the required `3/5`.  Tensor Euclidean geometry supplies no theorem that
changes this balance.

```text
TENSOR_PRICE_DETECTS_NONZERO_SCALAR_SIZE:       FALSE
SHARED_Q_LABEL_COST_AT_Q_EQUALS_B_PLUS_ONE:     O(log(B+1)) TIMES MEAN_WIDTH
SHARED_LABEL_COST_IMPLIES_COMPLEX_SMALLNESS:    FALSE
EULER_PACKET_RANK:                              B+1
FOURIER_CONDITIONING_REMOVES_RANK_COST:         FALSE
EXTERIOR_POWER_CONVERTS_PRODUCT_TO_MAX:         FALSE
VECTOR_SIEGEL_SHARES_B_PLUS_ONE_CONSTRAINTS:     FALSE
AVAILABLE_EULER_DEPTH_EXPONENT:                 1/10
REQUIRED_EULER_DEPTH_EXPONENT:                  3/5
EULER_THETA_VECTOR_SUPPLIER:                    OPEN
SCHANUEL_PROVED:                                FALSE
```

No claimed Riemann-hypothesis proof is used anywhere in this audit.

## 1. Exact target and active parameters

Write

```text
P(Z,W)=sum_(i<=A,j<=B)c_(i,j)Z^iW^j,
E=W partial_W,                  D=partial_Z+E.
```

The missing supplier must attach to the same selected Roy polynomial and
control the rank-`B+1` vector

```text
Theta_E(P)=(binom(E,0)P,...,binom(E,B)P)             (1.1)
```

(or an invertibly equivalent Fourier/Euler vector) by one proved
archimedean norm estimate of size `exp(-N^(u+o(1)))`, while preserving the
integral lattice and the already constructed endpoint selector.  A theorem
about the organizational cost of a tensor label is not such an estimate.

The active exponent tuple is

```text
(t0,t1,s0,s1,u)=(6/5,3/5,32/25,33/50,27/20).       (1.2)
```

The coefficient box has dimension exponent `t0+t1=9/5`; the cheap final
Euler selector has logarithmic cost exponent `6/5<u`.  The missing item is
production of the vector smallness in (1.1).

## 2. What the tensor theorem actually proves

Theorem 1.1 (`Euclidean prices`) of the 24 November 2026 manuscript fixes a
field `k`, a real Hilbert space `K`, and placements of finite tensor indices
at sites of `K`.  It constructs compatible prices `H(T;x)` such that:

1. a binary wire between `a,b` costs `||a-b||`;
2. for a finite nonempty site set `S`,

   ```text
   H(Delta_S(q))=W(S) log_2 q,                       (2.1)
   ```

   where `Delta_S(q)` shares one `q`-valued label among all sites and `W(S)`
   is the normalized Gaussian mean width of `conv(S)`;
3. on every fixed finite positive-diameter site set, `H` is a positive
   multiple of the logarithm of a Strassen spectral point: local linear
   restrictions cannot increase it, tensor products add prices, and direct
   sums add before taking the logarithm;
4. the chosen price is convex and homogeneous in the positions of the
   tensor legs.  A contraction of the ambient Hilbert placement cannot
   increase it.

The paper itself distinguishes one shared label from independent labels.
For a triangle, its Figure 1 gives cost half the perimeter for one common
bit and the full perimeter for three independent edge bits.  Thus (2.1) is
not a general discount for a list of independent outputs.

Primary source: OpenAI, *Euclidean geometry in the asymptotic spectrum of
tensors*, Theorem 1.1, Figure 1, and Sections 1 and 2:
<https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf>.
The local source used here is
`../openai-math/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex`.

The local Lean scope document says that finite-dimensional Euclidean prices
and the normalized mean-width law are formalized, while the paper's
infinite-dimensional Hilbert extension is not.  Nothing in the present
argument needs the unformalized extension.

## 3. Decisive scalar-invariance obstruction

Let `F` be any spectral point used by the theorem.  If `L` is an invertible
local linear map, then both `T<=L(T)` and `L(T)<=T`; monotonicity in both
directions gives

```text
F(L(T))=F(T),       H(L(T))=H(T).                    (3.1)
```

For every nonzero scalar `lambda`, multiplication of one tensor leg by
`lambda` is such an invertible local map.  Therefore

```text
H(lambda T;x)=H(T;x),          lambda!=0.             (3.2)
```

In particular, for `lambda=exp(-N^u)`, the price cannot tell a unit-sized
tensor from an exponentially small one.  This is stronger than the absence
of a stated estimate: the spectral invariant has deliberately quotiented out
the datum required by `EulerThetaVectorSupplier`.

The singular-value argument in the paper concerns contractions of the
*placement* Hilbert space and convexity of `H(T;x)`.  It is not a singular-
value estimate for the coefficient-to-value operator, and (3.2) prevents it
from becoming an archimedean tensor norm.

## 4. Why a shared `q=B+1` label is only organizational

One may optimistically encode the level index `b=0,...,B` as a shared label
of alphabet size

```text
q=B+1.
```

Equation (2.1) then charges

```text
W(S) log_2(B+1)=W(S) O(log N).                       (4.1)
```

This can prevent repeated charging of the same finite level label.  It does
not assert any of the following:

* that the components of (1.1) are copies of one diagonal label;
* that the selected Roy polynomial is equivariant under a theta action;
* that its complex component vector has small Euclidean norm;
* that the label has an integral/adelic realization compatible with the
  endpoint selector.

Indeed `Delta_S(q)` encodes equality of one discrete label at several sites.
The Euler vector instead contains `B+1` independent linear functionals.
Even if (4.1) were zero, scalar invariance (3.2) would still leave complex
smallness completely undetected.

## 5. Exact rank, with the best possible Fourier conditioning

Restrict to `P(W)=sum_(j=0)^B c_jW^j` and fix `W_0!=0`.  The ordinary Euler
packet has matrix

```text
V_E[b,j]=j^b W_0^j,        0<=b,j<=B,
det V_E=W_0^(B(B+1)/2) product_(k=1)^B k! !=0.       (5.1)
```

The divided-power packet is related by an invertible triangular Stirling
change of rows, so it also has rank `B+1`.

This is not a conditioning artifact.  Choose `M=B+1` transverse root-of-
unity rotations and normalize their Fourier matrix:

```text
F[a,j]=M^(-1/2) zeta^(aj),        F^*F=I_M.           (5.2)
```

Every singular value of `F` is exactly one.  Fourier inversion therefore
has optimal Euclidean condition number, but it still has rank `M`.  It can
return all components cheaply *after* their values are controlled; it does
not make smallness at the `M` transverse nodes follow from smallness at one
curve node.

Norm packaging gives only

```text
||y||_infinity <= ||y||_2 <= sqrt(M)||y||_infinity.  (5.3)
```

Since `log sqrt(M)=O(log N)`, (5.3) has negligible height cost but no rank
gain.

## 6. Exterior powers and the sharp Euclidean-volume loss

Let `L:R^n->R^r` have rank `r` and nonzero singular values
`sigma_1,...,sigma_r`.  The top nonzero exterior power satisfies

```text
||wedge^r L||_op=product_(i=1)^r sigma_i.             (6.1)
```

After singular-value coordinates, an image ball `||Lx||_2<=epsilon` has
transverse volume proportional to

```text
vol(B_2^r) epsilon^r / product_i sigma_i.             (6.2)
```

Kernel directions may contribute a large box, but they do not change the
power `epsilon^r`.  Formula (6.2) is sharp already for the orthogonal
projection `L=[I_r 0]`.  For the unitary Fourier matrix (5.2), the product in
(6.1) is one and the small-radius loss remains exactly `epsilon^M`.

Thus neither an `l2` ball nor a determinant line changes a product of
independent smallness conditions into a maximum.  Exterior algebra records
the product; it does not erase it.  A rank-reducing algebraic identity would
be needed, and (5.1) rules out such an identity on the full Euler packet.

## 7. Vector-valued Siegel--Minkowski does not change the rank

For a full-row-rank integer matrix `A` of size `m` by `n`, `m<n`, let
`Delta_m(A)` be the gcd of its maximal minors.  Bombieri--Vaaler gives
`n-m` linearly independent integral vectors `x_i` in `ker A` with

```text
product_i ||x_i||_infinity
 <= sqrt(det(A A^t))/Delta_m(A).                      (7.1)
```

This sharp theorem controls the homogeneous kernel of the *stacked* system.
Stacking `B+1` independent Euler rows increases the row rank by `B+1`; writing
the right side as one vector-valued map does not alter `m`, `det(AA^t)`, or
the exterior row lattice.  Minkowski's successive-minimum product has the
same feature.  It may distribute a determinant budget among several short
kernel vectors, but it does not declare independent rows to be one row.

Primary source: E. Bombieri and J. Vaaler, *On Siegel's lemma*, Inventiones
Mathematicae 73 (1983), 11--32, DOI
<https://doi.org/10.1007/BF01393823>.

There is also no route from (7.1) to complex smallness via the tensor price:
the former is an arithmetic lattice-height statement, while the latter is
unchanged by every nonzero scalar as in (3.2).

## 8. Substitution of the active exponents

The existing Roy convex-body balance for Euler depth `H=N^(h+o(1))` is

```text
h < 1+t0+t1-2u.                                       (8.1)
```

Numerically,

```text
capacity exponent       1+t0+t1 = 14/5,
scalar demand exponent  2u       = 27/10,
scalar margin                      1/10,
full Euler demand       2u+t1    = 33/10,
full Euler deficit                 1/2.               (8.2)
```

Equivalently, (8.1) gives `h<1/10`, whereas full depth requires `h=3/5`.
The deficit is exactly `3/5-1/10=1/2`.

The apparently favorable costs remain useful but occur on the wrong side of
the construction:

```text
Fourier / norm conversion:       N^(o(1));
Euler selector and factorials:   N^(6/5+o(1)) < N^u;
coefficient box / full recovery: N^(9/5+o(1)) > N^u.
```

The first two make return cheap once a small vector exists.  They do not
change the rank-volume cost of producing it.

## 9. Exact missing enriched theorem

Tensor Euclidean geometry could enter only after a genuinely new arithmetic
and metric enrichment, for example:

```text
ArithmeticNormedEulerTensorSupplier(N):
  owner        the same selected Roy polynomial P_N;
  tensor       an actual rank-(B+1) theta/Fourier object attached to P_N;
  norm         an archimedean norm detecting multiplication by nonzero scalars;
  smallness    ||Theta_E(P_N)|| <= exp(-N^(u+o(1)));
  integral     one saturated lattice at all finite places;
  identity     a structural reason the construction pays less than rank B+1;
  return       the existing Fourier/Pascal selector at cost N^(6/5+o(1)).
```

The scalar-sensitive `norm` field cannot be the spectral price of Theorem
1.1 because of (3.2).  The `identity` field cannot be a change of basis
because of (5.1)--(6.2).  Neither field is supplied by the OpenAI tensor
paper, Bombieri--Vaaler, or ordinary Minkowski theory.  Therefore
`EulerThetaVectorSupplier` remains open.

## 10. Reproduction

Run

```text
python computations/check_t4_openai_tensor_euclidean_euler_vector_supplier.py
```

The checker verifies the Euler and Pascal ranks, unitary Fourier singular
values, exterior-product/volume identities, norm-conversion scale, active
exponent arithmetic, and the status anchors above.
