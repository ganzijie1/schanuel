# Fraction-free Popov/Krylov pivot-height audit

## 1. Question and answer

The active fixed-node scales are

```text
A=N^1.2,  B=N^0.5,  K=N^1.25,
D=partial_Z+W partial_W.
```

The question is whether fraction-free Popov/Hermite/Smith forms, minimal
approximant bases, or displacement-rank algorithms give a theorem in which
the arithmetic height of all pivots is charged only once, rather than as
`degree * input height`.

**Answer.** The literature contains a precise one-time charge for
**polynomial degree** and for the **product of invariant factors**, but not
for archimedean coefficient height.  Fraction-free algorithms express their
intermediate/output data by minors.  Hadamard then gives

```text
log |minor of order rho| <= rho(h_entry+0.5 log rho),       (1)
```

which retains the rank-times-height factor.  Popov and minimal approximant
basis theorems work over a field and count field operations or the number of
field coefficients; they do not bound the bit length of primitive integral
rows.  Displacement rank similarly controls representation and arithmetic
operation count, not determinant height.

No primary source located proves the required additive pivot-product bound
for a confluent same-`P` Krylov matrix.  Such a result would be new.

There is also an important scope correction.  A same-`P` additive theorem is
false in the balanced regime `B>=K-1`; the explicit Veronese construction in
`FIXED-NODE-DERIVATIVE-PRIMITIVE-CERTIFICATE-NOGO.md` has primitive defect
`A log H`.  It does not cover the active anisotropic regime `B<<K`.

## 2. What fraction-free elimination actually saves

Bareiss's integer-preserving elimination uses Sylvester identities and exact
division by the preceding pivot.  The resulting entries are minors of the
input matrix rather than products of all previously occurring denominators.
This prevents artificial exponential expression swell.

It does not make a `rho` by `rho` minor have one-entry height.  If input
entries have logarithmic height `h`, (1) is the direct bound.  Thus
fraction-free means “do not pay the same pivot repeatedly inside the
algorithm”; it does not mean “remove the intrinsic factor `rho` from the
final determinant.”

Primary source: [Bareiss, *Sylvester's Identity and Multistep
Integer-Preserving Gaussian Elimination*](https://www.ams.org/mcom/1968-22-103/S0025-5718-1968-0226829-0/S0025-5718-1968-0226829-0.pdf).

Beckermann--Labahn--Villard embed shifted normal-form computation into
matrix rational approximation and give a fraction-free method over integral
domains.  Their canonical/minimal multiplier results control polynomial
degrees.  The fraction-free construction again represents coefficients by
determinantal data; it does not prove a primitive integral coefficient bound
sublinear in minor order.

Primary source: [Beckermann--Labahn--Villard, *Normal forms for general
polynomial matrices*](https://cs.uwaterloo.ca/~glabahn/Papers/popovform2006.pdf).

## 3. Hermite and Smith forms

For an integer matrix of rank `rho`, the product of the nonzero Smith
invariant factors is the `rho`-th determinantal divisor

```text
Delta_rho=gcd(all rho by rho minors).                         (2)
```

Equation (2) is a genuine “charge the finite-place pivot product once”
identity.  It is exactly why primitive Plucker/Smith normalization is the
correct invariant.  But generic theory only gives

```text
log Delta_rho <= min_nonzero_minor log|minor|
              <= rho(h_entry+0.5 log rho).                  (3)
```

It supplies no lower bound on the gcd large enough to cancel the factor
`rho`.  Kannan--Bachem prove polynomially bounded algorithms and multiplier
matrices; polynomial bit size is much weaker than an additive one-height
bound.

Primary source: [Kannan--Bachem, *Polynomial Algorithms for Computing the
Smith and Hermite Normal Forms of an Integer Matrix*](https://epubs.siam.org/doi/10.1137/0208040).

Fast Smith algorithms with multipliers likewise measure bit complexity in
terms of matrix dimension, input bit length, and determinant size.  They do
not assert cancellation of the determinantal divisor ratio relevant here.

Primary source: [Birmpilis--Labahn--Storjohann, *A fast algorithm for
computing the Smith normal form with multipliers for a nonsingular integer
matrix*](https://arxiv.org/abs/2111.09949).

## 4. Minimal approximant bases and Popov form

The useful one-time theorem in approximant-basis theory is the predictable
degree/size statement.  For total interpolation order `sigma`, a shifted
Popov basis has total encoded polynomial size `O(m sigma)`, and its pivot
degree sum is governed by the determinant/order invariant.  This avoids a
quadratic number of **field elements**.

It says nothing about the logarithmic height of those field elements when
the base field is `Q`.  Normalizing pivots to one can introduce denominators
equal to minors; clearing them recovers (1).  Therefore

```text
O(m sigma) field elements != O(h_input+sigma) integer bits.  (4)
```

Primary sources:

- [Jeannerod--Neiger--Schost--Villard, *Fast Computation of Minimal
  Interpolation Bases in Popov Form for Arbitrary Shifts*](https://arxiv.org/abs/1602.00651).
- [Jeannerod--Neiger--Villard, *Fast computation of approximant bases in
  canonical form*](https://arxiv.org/abs/1801.04553).
- [Neiger--Vu, *Computing Canonical Bases of Modules of Univariate
  Relations*](https://arxiv.org/abs/1705.10649).

These results are highly relevant for choosing a degree-minimal certificate
row, but an additional adelic/primitive-height theorem is required.

## 5. Low displacement rank is not an arithmetic height bound

Kailath--Kung--Morf introduced displacement rank to explain fast structured
linear algebra.  Modern algorithms reduce structured solving to polynomial
matrix approximation.  Their bounds count base-field operations.

Primary sources:

- [Kailath--Kung--Morf, *Displacement ranks of matrices and linear
  equations*](https://doi.org/10.1016/0022-247X(79)90124-0).
- [Bostan--Jeannerod--Mouilleron--Schost, *On matrices with displacement
  structure: generalized operators and faster algorithms*](https://arxiv.org/abs/1703.03734).
- [Khichane--Neiger, *Matrices with displacement structure: a deterministic
  approach for linear systems and nullspace bases*](https://arxiv.org/abs/2603.02425).

The ordinary Vandermonde matrix already has displacement rank one, while

```text
det V(x_0,...,x_(n-1))=product_(i<j)(x_j-x_i).             (5)
```

For `x_i=iM`, (5) contains `M^(n(n-1)/2)`.  The largest entry has
logarithmic height `(n-1)log M+O(n log n)`, whereas the determinant contains
`n(n-1)log M/2`.  Thus even rank-one displacement structure permits
determinant height proportional to matrix dimension times entry height.

Confluence adds factorials and powers `(x_j-x_i)^(c_i c_j)`; it does not
create generic cancellation.  Low displacement rank can make the relevant
minor fast to compute, but only a common-factor theorem across **all**
maximal minors can make the primitive Plucker quotient small.

## 6. Subresultants

Subresultant polynomial remainder sequences are the correct fraction-free
replacement for Euclidean remainders: they have controlled specialization
and avoid repeated pseudo-division factors.  Their coefficients are still
Sylvester minors.  Generic coefficient-height control is therefore of
Hadamard type and retains degree times input height.

Primary source: [Lombardi--Roy--Safey El Din, *An elementary approach to
subresultants theory*](https://doi.org/10.1016/S0747-7171(02)00135-9).

For the present problem, subresultants identify the last nonzero differential
remainder and its principal coefficients.  What is missing is a theorem that
the common same-`P` Krylov factors occupy the determinantal divisor and hence
cancel after primitive normalization.  Standard subresultant theory does not
give that divisibility.

## 7. A provable spectral-descent plus Z-multiplier bound

Let

```text
C_B(T)=product_(j=0)^B(T-j),
t<=floor((K-s)/(B+1)),
P_t=C_B(D)^t P,
f_(t,l)(Z)=(D^l P_t)(Z,c),  0<=l<s.
```

Every `f_(t,l)` is an integral linear combination of the original jets of
order below `K`, and

```text
deg_Z P_t <= A-t.                                      (6)
```

On coefficient `l_1` norm, `||D||<=A+B` on the bidegree box and

```text
||C_B(D)|| <= product_(j=0)^B(||D||+j)
            <= (A+2B)^(B+1).
```

Consequently, for fixed nonzero integer `c`,

```text
h(f_(t,l))
 <= log H(P)+K log(A+2B)+B log max(1,|c|)+O(log(AB)).  (7)
```

Let `G_t=gcd_l f_(t,l)` and primitive `r_(t,l)=f_(t,l)/G_t`.  The
Landau--Mignotte factor bound adds only `O(A)` to (7).  Applying the
one-variable arithmetic Nullstellensatz to the `r_(t,l)` gives polynomial
`Z`-multipliers and a nonzero integer certificate of height

```text
O(d_t (h_t+log s+d_t)),                               (8)
d_t=A-t-deg G_t,
h_t=log H(P)+K log(A+2B)+B log max(1,|c|)+O(A).
```

This is an unconditional partial theorem for the **descended primitive
family**.  If `G_t=1`, it is also a certificate using the original jets,
because the `f_(t,l)` are integral combinations of them.  If `G_t!=1`, the
statement instead produces a lower-degree common factor, which may be passed
to the second elimination gate.

The strongest available descent takes

```text
t=floor((K-2)/(B+1))=N^(0.75+o(1)).                   (9)
```

Since `t=o(A)`, `d_t=N^(1.2+o(1))` in the worst case.  Equations (7)--(8)
therefore give

```text
log height certificate <= N^(2.45+o(1)),             (10)
```

with the secondary degree-square term `N^(2.4+o(1))`.  Compared with no
descent, (8) saves an additive term of scale at most

```text
t h_t = N^(2.0+o(1)),                                 (11)
```

but it does not improve the leading exponent `2.45`.

This is the clean boundary of the direct hybrid method: spectral descent and
fraction-free polynomial-`Z` elimination combine rigorously, but the active
jet budget lowers too few of the `A` Jordan levels to change the exponent.

## 8. Exact missing theorem

The desired improvement cannot be phrased as faster Popov computation.  It
must assert arithmetic cancellation:

> For the prolonged confluent Krylov coefficient matrix of one integral
> `P`, the maximal-minor vector and the adjacent constant-deleted
> maximal-minor vector have common determinantal divisors whose quotient
> leaves primitive Plucker height
> `O(log H(P)+K log(A+B)+A log(A+B))` in the anisotropic range `B<<K`.

Equivalently, the product of fraction-free pivots may be charged once only
**after** its common spectral/contact factors are placed in the Smith
determinantal divisor.  No cited Popov, approximant-basis, Smith, Bareiss,
subresultant, or displacement-rank theorem establishes this.

## 9. Reproducibility

Run

```text
python computations/check_fraction_free_popov_krylov_pivot_height.py
```

The checker uses exact integer arithmetic and constant memory per matrix row.
It verifies the exponent ledger, Bareiss minors, the Vandermonde
displacement-rank-one obstruction, and the spectral-descent degree ledger.
