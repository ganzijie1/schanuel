# Genuine Galois period and logarithm descent audit

Date: 2026-11-27

## 1. Verdict

Replacing the artificial signed-permutation orbit by the genuine conjugate
orbit of an algebraic node changes the arithmetic ledger in an important but
limited way.

Let `K/Q` be a finite separable field of degree `d`, `O` an order in `K`, and
`Sigma=Hom_Q(K,C)`.  Genuine semilinear descent of an algebraic object over
`K` can be integral.  It does **not** intrinsically require the group-order
projector `1/d`.

However, recovering one specified embedding or one ordered logarithm branch
from the descended conjugate package is not a descent-invariant operation.
Its integral linear algebra is controlled by the trace-dual lattice

```text
O^#={x in K:Tr_(K/Q)(xO) subset Z}.                       (1.1)
```

For the maximal order,

```text
O_K^#=Different_(K/Q)^(-1),
[O_K^#:O_K]=|D_K|.                                       (1.2)
```

Thus true descent replaces the artificial orbit denominator by the more
precise different/discriminant cost.  Away from primes dividing `D_K`, the
trace pairing is perfect and no degree denominator is needed.  At ramified
primes, specified-embedding recovery necessarily enters the inverse
different.

Choose an integral basis `omega_1,...,omega_d` and let

```text
B=(sigma_i(omega_j))_(i,j),
T=B^T B=(Tr(omega_i omega_j))_(i,j)                       (1.3)
```

in the totally real case.  Then

```text
det T=D(O),
B^(-1)=T^(-1)B^T.                                        (1.4)
```

The Smith factors of `T` give the exact finite recovery denominators; their
product is `|D(O)|`, and the largest factor is the exponent of `O^#/O`.

The analytic embedding frame and the arithmetic trace-dual cost are
different invariants.  A field may have a well-conditioned embedding matrix
and still have a nontrivial different.  Exact examples are:

```text
K=Q(sqrt(5)), basis (1,(1+sqrt(5))/2):
  T=[[2,1],[1,3]],  SNF(T)=(1,5),  D_K=5,
  kappa(B)=golden ratio approximately 1.618;

K=Q(alpha), alpha^3+alpha^2-2alpha-1=0:
  T=[[ 3,-1, 5],
     [-1, 5,-4],
     [ 5,-4,13]],
  SNF(T)=(1,7,7),  D_K=49,
  kappa(B) approximately 4.523.                           (1.5)
```

The cubic field is cyclic Galois of degree `3`.  It demonstrates the exact
improvement over artificial group averaging: no denominator `3` occurs in
the trace-dual lattice; specified-embedding recovery instead pays exponent
`7`, supported at the ramified prime.

For logarithms there is an additional branch issue.  Algebraic Galois
automorphisms permute the endpoints `sigma(c)`, but do not canonically act on
chosen transcendental complex logarithm values.  After a geometric/path
transport rule is declared, transported branches satisfy

```text
transport_g(ell_sigma)
 =ell_(g sigma)+2*pi*i k(g,sigma),       k(g,sigma) in Z. (1.6)
```

The integers `k` form a cocycle; changing branches changes it by a
coboundary.  An equivariant logarithm frame exists only after this cocycle is
trivialized or explicitly retained.  For totally positive real conjugates,
the real logarithms give the favorable special case `k=0`.

The positive Minkowski frame can be near-tight, as the quadratic example
shows.  Nevertheless, if the full degree grows, the determinant height is
unavoidable:

```text
covol(j(O_K))=2^(-r_2)sqrt(|D_K|).                        (1.7)
```

Minkowski's discriminant bound gives

```text
sqrt(|D_K|) >= (pi/4)^r_2 d^d/d!,                        (1.8)
```

so the full determinant charge is exponential in `d` and its logarithm is
`Omega(d)`.  If a proposed gain is only the Hadamard `sqrt(d)` recovery, its
logarithmic gain is `(1/2)log d`, far smaller than the full discriminant
height.  Whether all of (1.7) must be charged in a particular terminal
depends on the actual certificate map, but it cannot be omitted from a full
trace/resolvent descent.

Frobenius/Verschiebung are unchanged under scalar restriction/extension:

```text
F_K V_K=pI.                                               (1.9)
```

At unramified primes the trace lattice adds no loss; at ramified primes the
different adds recovery cost, never p-adic gain.  The original exterior
return remains.

Therefore:

> Genuine Galois descent can integrally avoid the artificial group-order
> denominator.  It cannot integrally recover a specified embedding or branch
> without the trace-dual/different and branch-cocycle data.  Near-tight
> archimedean embeddings can exist in small degree, but no general
> discriminant-free `sqrt(d)` terminal follows.

```text
GENUINE_ALGEBRAIC_DESCENT_REQUIRES_1_OVER_d: FALSE
CONSTANT_TRACE_PROJECTOR_REQUIRES_1_OVER_d: TRUE
SPECIFIED_EMBEDDING_IS_DESCENT_INVARIANT: FALSE
TRACE_DUAL_LATTICE: INVERSE_DIFFERENT
TRACE_DUAL_QUOTIENT_ORDER: |D_K|
TRACE_DUAL_QUOTIENT_EXPONENT: MAX_SMITH_FACTOR_OF_TRACE_GRAM
UNRAMIFIED_LOCAL_TRACE_PAIRING: PERFECT
RAMIFIED_LOCAL_RECOVERY_COST: DIFFERENT_EXPONENT
LOG_BRANCH_GALOIS_ACTION_CANONICAL: FALSE
LOG_BRANCH_TRANSPORT_COCYCLE: INTEGER_2PII_COCYCLE
TOTALLY_POSITIVE_REAL_BRANCH_COCYCLE: ZERO
Q_SQRT5_FRAME_CONDITION: GOLDEN_RATIO
Q_SQRT5_DIFFERENT_EXPONENT: 5
CYCLIC_CUBIC_DEGREE: 3
CYCLIC_CUBIC_DIFFERENT_EXPONENT: 7
CYCLIC_CUBIC_GROUP_ORDER_DENOMINATOR: AVOIDED
GROWING_DEGREE_FULL_DISCRIMINANT_LOG_COST: OMEGA(d)
F_V_RETURN_CHANGED: FALSE
GALOIS_NEAR_TIGHT_ARITHMETIC_TERMINAL: NOT_CONSTRUCTED
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. Finite etale linear model

For a finite etale `Q`-algebra

```text
A=product_nu K_nu                                       (2.1)
```

and an order `O subset A`, the trace pairing is

```text
<x,y>_Tr=Tr_(A/Q)(xy).                                   (2.2)
```

Its dual lattice is (1.1), factor by factor.  If `omega` is a `Z`-basis,
the Gram matrix is

```text
T_omega=(Tr(omega_i omega_j)).                           (2.3)
```

The homomorphism

```text
O -> Hom_Z(O,Z),      x |-> (y |-> Tr(xy))               (2.4)
```

has cokernel with Smith factors equal to those of `T_omega`.  Hence

```text
|coker(2.4)|=|det T_omega|=|D(O)|.                       (2.5)
```

This is the correct integral replacement for an abstract finite-orbit
projector.  It detects ramification and order index, not merely degree.

For a nonmaximal order `O`,

```text
D(O)=[O_K:O]^2 D_K.                                      (2.6)
```

Choosing a smaller order can only increase the discriminant cost.

## 3. Embedding and resolvent matrices

List the embeddings `sigma_1,...,sigma_d`.  The embedding matrix in (1.3)
maps coefficient vectors to conjugate values:

```text
a=(a_j) |-> (sigma_i(sum_j a_j omega_j))_i=B a.          (3.1)
```

For a totally real field, `B^T B=T`.  Therefore coefficient recovery is
(1.4).  The rows of `T^(-1)` are the trace-dual basis coordinates, so every
denominator in the algebraic inverse is recorded by the different.

For fields with complex places, the algebraic trace matrix can be
indefinite.  The positive Minkowski/Hermitian Gram uses one real coordinate
per real place and two real coordinates per complex place.  Its covolume is
(1.7), while the algebraic trace-dual lattice is still the inverse different.
Thus positivity and finite integrality remain separate ledgers.

If `K=Q(alpha)` and one uses the power basis, `B` is a Vandermonde matrix in
the conjugates `sigma(alpha)`.  Its determinant is

```text
product_(sigma<tau)(tau(alpha)-sigma(alpha)),             (3.2)
```

whose square is the power-basis discriminant.  Primitive embedding
idempotents obtained by Lagrange interpolation divide by the factors in
(3.2).  The resultant/Vandermonde cost is therefore exactly the same
different ledger in another basis.

## 4. Descent without averaging

Let `L/Q` be a finite Galois extension containing the normal closure of `K`.
A genuine descent datum on an object `M/L` consists of semilinear
isomorphisms

```text
phi_g:g^*M -> M,
phi_(gh)=phi_g o g^*(phi_h).                              (4.1)
```

Faithfully flat descent constructs an object over `Q` from (4.1).  It does
not form `(1/|G|)sum g`.  This is why degree primes need not appear in the
integral trace dual.

For example, in the cyclic cubic of (1.5), degree `3` is unramified and the
trace pairing is perfect over `Z_3`.  Its only different prime is `7`.

The projector

```text
x |-> Tr(x)/d                                             (4.2)
```

onto the constant `Q`-line still contains `1/d`.  Formula (4.2) is not the
descent construction; it is a rational splitting of the unit inclusion
`Q->K`.  Confusing these two operations recreates the artificial orbit
denominator.

## 5. Recovering a specified embedding

The descended `Q`-object remembers the conjugate package functorially.  A
specific embedding

```text
sigma_0:K -> C                                             (5.1)
```

is extra archimedean data.  It is not fixed by `Gal(L/Q)`.

There are three choices:

```text
keep all embeddings:
  retain rank d and the full Minkowski/Weil-restriction object;

take trace or norm invariants:
  descend integrally but lose individual labels;

recover sigma_0 by a resolvent/idempotent:
  use B^(-1), the inverse different, and branch data.     (5.2)
```

For `G_m`, algebraic descent naturally uses the Weil restriction torus
`Res_(K/Q) G_m`, whose character lattice is the permutation lattice on
embeddings.  Its invariant character is the norm.  On logarithms,

```text
sum_sigma ell_sigma = log Norm_(K/Q)(c) mod 2*pi*i Z.     (5.3)
```

Formula (5.3) is integral and invariant, but it collapses the ordered
conjugate labels.  Character resolvents separate them only after the
coefficient field and different are restored.

## 6. Logarithm branches and semilinearity

An algebraic automorphism acts on `c` and its conjugates.  It has no canonical
continuous action on a chosen number `log sigma(c)` in `C`.  To discuss a
semilinear period action one must also choose paths, tangential basepoints, or
a comparison torsor.

Once such transport is fixed, the discrepancy between the transported lift
and the chosen endpoint lift is (1.6).  Coherence gives the cocycle rule

```text
k(gh,sigma)=k(g,h sigma)+k(h,sigma)                       (6.1)
```

with the appropriate permutation convention.  Replacing

```text
ell_sigma -> ell_sigma+2*pi*i b_sigma                    (6.2)
```

changes `k` by the coboundary `b_sigma-b_(g sigma)`.

Therefore an equivariant branch exists exactly when the relevant cocycle is
trivial in the declared permutation module, or when the cocycle itself is
kept as part of the framed object.  Algebraic Galois descent alone does not
choose it.

If every conjugate `sigma(c)` is positive real, choosing the real logarithm
gives a canonical lift in `R`, and all transported permutations preserve it.
This is the cleanest test case and the one used for the positive trace Grams
below.

## 7. Exact quadratic cases

### 7.1 `Q(sqrt(2))`

With basis `(1,sqrt(2))`,

```text
T=diag(2,4),
SNF(T)=(2,4),
D_K=8.                                                     (7.1)
```

The inverse trace Gram has denominators dividing `4`.  Both the degree and
different are supported at `2`, so this case does not distinguish the two
ledgers.

### 7.2 `Q(sqrt(5))`

Put `phi=(1+sqrt(5))/2`.  In the integral basis `(1,phi)`,

```text
T=[2 1],           T^(-1)=(1/5)[ 3 -1],
  [1 3]                           [-1  2].                (7.2)
```

Thus the exact trace-dual exponent is `5`, not the degree `2`.  The eigenvalues
of `T` are `(5+sqrt(5))/2` and `(5-sqrt(5))/2`, so

```text
kappa(B)=sqrt(kappa(T))=(1+sqrt(5))/2.                    (7.3)
```

This is a genuinely near-tight archimedean embedding with nontrivial
different cost.

## 8. Exact cyclic cubic

Let

```text
f(x)=x^3+x^2-2x-1.                                       (8.1)
```

It is irreducible, has square discriminant `49`, and defines the cyclic real
cubic subfield of the seventh cyclotomic field.  The power basis is integral.
Its trace Gram and inverse are

```text
T=[ 3 -1  5],                T^(-1)=[ 1   -1/7 -3/7],
  [-1  5 -4],                         [-1/7 2/7  1/7],
  [ 5 -4 13]                          [-3/7 1/7  2/7].    (8.2)
```

The Smith form is `(1,7,7)`.  Hence

```text
[O_K^#:O_K]=49,
exponent(O_K^#/O_K)=7.                                   (8.3)
```

Numerically, the positive embedding matrix has condition approximately
`4.523`.  The degree-three descent is integral at `3`; the specified-embedding
resolvent is nonintegral at `7`.

This is the decisive small example: genuine Galois descent really can avoid
the group-order denominator.  It does not avoid arithmetic recovery cost;
it relocates it to the different.

## 9. Near-tight frame decision

For a totally real integral basis, the frame operator is `T=B^TB`.  Its
condition is determined by the shape of the Minkowski lattice, while its
determinant is `D_K`.

```text
near-tight condition:        eigenvalue ratio of T;
integral recovery:           Smith factors of T;
global height/covolume:       sqrt(|D_K|).                (9.1)
```

No one of these determines the other.  In particular, determinant alone
does not force a bad condition number: all singular values can grow together.
Conversely, whitening `B` does not saturate the trace-dual lattice.

For a growing degree family, Minkowski's bound (1.8) shows that the full
determinant height cannot remain bounded.  Stirling gives

```text
log sqrt(|D_K|) >= d+O(log d)+r_2 log(pi/4).              (9.2)
```

Thus a full embedding/resolvent terminal has at least linear-in-degree
determinant cost.  A `sqrt(d)` analytic recovery advantage has only
`(1/2)log d` logarithmic size.  It cannot by itself pay (9.2).

A specialized certificate might use only a low-dimensional saturated slice
of the trace lattice and pay less than the full discriminant.  That is the
only plausible escape, and it requires an explicit slice theorem; it does not
follow from Galois descent.

## 10. F/V and local arithmetic

Scalar restriction of the Kummer realization gives

```text
T_K=O_K tensor T(O_c).                                    (10.1)
```

At a good unramified prime, `O_K tensor Z_p` is etale and the trace pairing is
perfect.  Extending the operators gives

```text
F_K=I_d tensor F,
V_K=I_d tensor V,
F_K V_K=pI.                                               (10.2)
```

Trace, Galois permutation, and coefficient recovery commute with F/V where
the trace lattice is integral.  At a ramified prime, the inverse different
is larger than `O_K`; returning a specified embedding/resolvent pays its
local exponent.

No new Frobenius slope is created.  The existing exterior return is repeated
over `d` conjugate channels if all embeddings are kept; selecting one channel
uses the different.  In both cases the corrected net gain remains zero at
this stage.

## 11. Smallest surviving candidate and missing fields

The strongest genuine candidate is a totally real Galois field with positive
conjugate nodes and a well-conditioned Minkowski lattice:

```text
field/order:              K, O_K, D_K;
owner:                    Res_(K/Q) O_c or its descended motive;
branch frame:             real logs of all positive conjugates;
analysis frame:           embedding matrix B;
integral recovery:        trace-dual basis in Different^(-1);
local models:             unramified trace-perfect places and explicit
                          ramified different exponents.
```

To become a CommonRoy terminal it still needs:

```text
geometric_descent_datum:
  semilinear cocycle on the actual Kummer motive, not only coefficient
  restriction;

branch_cocycle_control:
  a proof of k=0 or a charged integral monodromy cocycle;

specified_embedding_owner:
  a typed reason the desired complex embedding is part of the same object;

saturated_certificate_slice:
  an explicit low-discriminant slice containing the returned CommonRoy
  certificate, if the full |D_K| cost is to be avoided;

near_tight_uniformity:
  singular bounds for the chosen integral bases as degree grows;

different_height_budget:
  every ramified local exponent, covolume, and resolvent coefficient;

typed_FV_return:
  the unchanged p and exterior return over all conjugate channels;

net_gain:
  an inequality exceeding discriminant/different, branch, Vandermonde, and
  F/V costs.
```

The quadratic and cubic examples show that the analytic candidate is not
empty.  They do not supply the growing-degree uniform theorem or the
certificate slice.

## 12. Reproduction

Run

```text
python computations/check_t4_galois_period_descent.py
```

The low-memory checker verifies:

```text
trace Gram matrices from exact multiplication matrices;
discriminants and Smith factors for Q(sqrt2), Q(sqrt5), and the cyclic cubic;
trace-dual inverse denominators and quotient exponents;
positive embedding Grams and conditions in the totally real examples;
Tr o unit=d and the rational constant projector;
the branch-cocycle coboundary identity;
scalar-extended F/V return.
```
