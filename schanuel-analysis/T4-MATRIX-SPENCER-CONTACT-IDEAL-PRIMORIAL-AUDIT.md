# Matrix Spencer multipliers: contact ideal, exact rank, and primorial obstruction

Date: 2026-11-28

## 0. Verdict

Put `u=X-e^Z` in the completed local ring `Q[[Z,u]]`.  The full
contact-`T` multiplier ideal is exactly

```text
I_T=(u,Z^T).                                       (0.1)
```

It therefore needs two local generators.  If `M_i` are contact-`T`, define

```text
a(M_i)=partial_X M_i(0,1),
b(M_i)=[Z^T]M_i(Z,e^Z).                            (0.2)
```

A family generates `I_T` locally if and only if the two rows `(a(M_i))`
and `(b(M_i))` have rank two.  This is the precise replacement for the
incorrect idea that many principal ideals automatically remove the common
factor obstruction.

There is a genuine rational-rank success.  For `T=4`, the two bidegree
`(1,2)` multipliers

```text
M0=X^2-4XZ+4X-2Z-5,
M1=X^2 Z-8XZ+12X-5Z-12                         (0.3)
```

generate the complete truncated contact ideal.  Moreover, with source box
`deg_Z<4, deg_X<3`, target box `deg_Z<5, deg_X<7`, and operator
`M_i partial_X delta`, their actual shifted differential outputs from the
source contact kernel have rank `31=5*7-4`.  Thus the multi-multiplier idea
is not killed by rational Toeplitz rank.

It is, however, killed in its direct **integral, subcritical-height** form by
a new Smith obstruction.  Let `Lambda=ker_Z A_T`, where `A_T` is the
derivative-normalized integer contact matrix, and let `ell(c)=a(M_c)`.  The
image is `ell(Lambda)=g Z`, with the exact determinantal-divisor formula

```text
g=Delta_(T+1)([A_T;ell])/Delta_T(A_T).             (0.4)
```

For every prime `p<T`, the row of derivative order `p`, reduced modulo
`p`, is exactly `ell`.  Hence

```text
prod_(p<T) p divides g.                             (0.5)
```

Consequently every integral transverse-active multiplier satisfies

```text
log ||M||_infty >= theta(T)-O(log q)=Omega(T).      (0.6)
```

At `T=N^(27/20+o(1))`, this is supercritical.  Any family that generates
`(u,Z^T)` must contain a transverse-active member, so adding more integral
multipliers cannot remove (0.6).  The only surviving Spencer variant is a
rational matrix whose denominator is cancelled by structured content in
the **actual differential-output lattice**; that cancellation is not proved.

```text
FORMAL_CONTACT_IDEAL:                               (u,Z^T)
LOCAL_MINIMUM_GENERATOR_NUMBER:                     2
LOCAL_CONORMAL_RANK_CRITERION:                       EXACT
FINITE_MULTIPLIER_IDEAL_HILBERT_CERTIFICATE:         EXACT_MACAULAY_RANK
SMALL_MULTI_SPENCER_ACTUAL_TOEPLITZ_FULL_RANK:       TRUE
TRANSVERSE_ONLY_NEEDS_NONZERO_CONSTANT:              TRUE
TRANSVERSE_SMITH_IMAGE_FORMULA:                      EXACT
TRANSVERSE_PRIMORIAL_DIVISIBILITY:                   PROVED
DIRECT_INTEGRAL_MATRIX_SPENCER_SUBCRITICAL_HEIGHT:   FALSE
RATIONAL_CONTENT_CANCELLATION_ESCAPE:                OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. The local contact ideal and its generators

Evaluation on the exponential curve followed by truncation is the
surjective homomorphism

```text
Q[[Z,u]] -> Q[[Z]]/(Z^T),   u |-> 0.                (1.1)
```

Its kernel is `(u,Z^T)`, proving (0.1).  This ideal is a codimension-two
complete intersection.  At the maximal ideal `m=(Z,u)`,

```text
I_T/m I_T = Q u direct_sum Q Z^T.                   (1.2)
```

Nakayama's lemma now gives both the minimum generator number and the exact
criterion (0.2): the images of the selected multipliers must span the two
conormal classes.  In particular, at least one selected multiplier must
have `a(M) != 0`.

The earlier transverse normalization
`e^Z M_X(Z,e^Z)=1+O(Z^r)` was unnecessarily strong.  If only
`a(M)!=0`, multiplication by `e^Z M_X(Z,e^Z)` is already an invertible
triangular operator on `Q[Z]/(Z^r)`.  One nonzero constant therefore restores
all first `r` transverse jets at the rational level.

## 2. Finite boxes and the exact Hilbert certificate

Let `V_(d,q)` be the multiplier box and let

```text
Lambda_(d,q,T)=ker_Q(A_T:V_(d,q)->Q^T).             (2.1)
```

Choose any basis `M_1,...,M_k`.  In a target rectangle
`deg_Z<m, deg_X<B+1`, form the Macaulay matrix whose columns are every
fitting monomial multiple `Z^i X^j M_l`.  Because all columns lie in the
global contact kernel, the multiplier ideal fills that kernel exactly iff

```text
rank_Q Mac(M_1,...,M_k)=m(B+1)-T.                  (2.2)
```

This is the exact finite Hilbert-function test.  Local conormal rank two is
necessary but not by itself sufficient: (2.2) also excludes extraneous
base points away from `(Z,X)=(0,1)`.

For (0.3),

```text
(a(M0),a(M1))=(6,12),
(4! b(M0),4! b(M1))=(4,12),                        (2.3)
```

whose determinant is `24`.  A Groebner reduction over `Q` gives

```text
(M0,M1)=(6X-Z^3-3Z^2-6Z-6, Z^4).                  (2.4)
```

Thus the quotient has basis `1,Z,Z^2,Z^3` and length exactly four.

## 3. Actual differential-output rank

Ideal rank alone does not certify a Spencer packet, because the quotient
factors must be produced by `partial_X delta^s` from a finite source contact
kernel.  The checker therefore builds the actual matrix, not an ideal-only
surrogate.

For the boxes in the verdict, the source kernel has dimension `4*3-4=8`.
Apply `M_i partial_X delta`, include every spectral shift that remains in
the seven-block target, and express the outputs in the target monomial
basis.  The resulting rational matrix has

```text
rank=31=5*7-4,  A_4 Output=0.                       (3.1)
```

This is a literal small certificate that two coupled Spencer multipliers
can remove the principal-ideal rank deficit.  It does not prove the same
rank at the active asymptotic schedule.

At the dimension level an active schedule is possible: reserve a source
additive width `a>T/W`, take `d=m-a`, and take `q<B-W`; then
`d<m`, `q<B`, the source contact kernel is nonzero, and the multiplier box
can still have `N^(9/5+o(1))` coefficients.  What is missing is a uniform
minor for the actual bilinear Macaulay/Spencer matrix.

## 4. The one-dimensional Smith image

In the monomial ordering `Z^i X^b`, the derivative-normalized contact
matrix is

```text
(A_T)_(h;i,b)=0                         if h<i,
(A_T)_(h;i,b)=h!/(h-i)! b^(h-i)         if h>=i.    (4.1)
```

The transverse constant row is

```text
ell_(i,b)=b if i=0, and 0 otherwise.                (4.2)
```

For any full-row-rank integer matrix `A` and an additional row `ell`
independent over `Q`, Smith normal form gives

```text
ell(ker_Z A)=g Z,
g=Delta_(T+1)([A;ell])/Delta_T(A).                  (4.3)
```

This supplies both an exact gcd and an exact preimage problem.  Once Smith
transformations are retained, a shortest preimage of `g` can be sought in
the affine lattice `A c=0, ell(c)=g`.  No generic determinant estimate is
needed to state the invariant.

Now fix a prime `p<T`.  In row `h=p`, every entry with `i>=1` contains the
factor `p!/(p-i)!`, hence is zero modulo `p`.  For `i=0`, Fermat gives

```text
b^p congruent b (mod p).                            (4.4)
```

Thus row `p` of `A_T` is congruent to `ell` modulo `p`.  If `A_T c=0`, then
`ell(c)=0 mod p`.  This proves (0.5) simultaneously for every prime below
`T`.

Since

```text
|ell(c)| <= q(q+1)/2 ||c||_infty,                   (4.5)
```

any nonzero transverse class obeys (0.6).  Chebyshev's bound for the first
Chebyshev function already gives `theta(T)>=cT`; the prime number theorem is
not needed for supercriticality.

Small exact Smith values from the checker are

```text
(T,d,q)=(3,1,2): g=2,
(4,1,2):         g=6,
(5,2,2):         g=6,
(6,2,2):         g=30.                             (4.6)
```

They attain the primorial lower bound in these cases.

## 5. Consequence for the active gate

The rational algebraic gate and the integral metric gate now separate
cleanly:

```text
rational local generation:       possible;
rational actual finite rank:     possible in a literal example;
direct integral active height:   impossible;
rational/content cancellation:   not decided.       (5.1)
```

The next legitimate test is not another family of integral Hermite--Pade
multipliers.  It is the Smith spectrum of the combined map

```text
(rational multipliers) tensor (integral source contact lattice)
   -> integral target contact lattice,                         (5.2)
```

asking whether source derivative content cancels the primorial before
primitive saturation.  Without such a cancellation theorem, the matrix
Spencer route cannot meet the rank-one theta height budget.

## 6. Reproduction

Run

```powershell
python computations/check_t4_matrix_spencer_contact_ideal_primorial.py
```

The checker verifies the local conormal determinant, Groebner/Hilbert
identity, actual differential-output rank, determinantal-divisor formula in
small cases, and the prime-row congruence.
