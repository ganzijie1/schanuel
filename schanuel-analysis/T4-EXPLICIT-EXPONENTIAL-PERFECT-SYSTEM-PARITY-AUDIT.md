# Explicit exponential perfect systems: integral height and parity audit

Date: 2026-11-28

## 0. Verdict

Let

```text
P(Z,W)=sum_(j=0)^B p_j(Z)W^j,       deg p_j<=A,
J_T(P)=((partial_Z+W partial_W)^h P(0,1))_(0<=h<T),
K_Z=ker(J_T:Z^D -> Z^T),            D=(A+1)(B+1).
```

At the active scales

```text
A=N^(6/5+o(1)),   B=N^(3/5+o(1)),
T=Theta(N^(27/20)/log N),   D=N^(9/5+o(1)),
```

Mahler's perfect-system theorem does provide canonical type-I rational
Hermite--Pade lines for the functions

```text
1,e^z,...,e^(Bz).
```

For every admissible degree profile of total coefficient count `T+1`, the
corresponding line lies in `K_Q=K_Z tensor Q`; its polynomial blocks have the
prescribed exact top degrees and are unique up to common scalar.  This is a
genuine rational normality theorem.

It does **not** presently provide the requested collection of integral exact
kernel vectors of height

```text
exp(N^(9/10+o(1)))
```

whose low-coefficient parity images contain `(0,0,1)`.  There are two
independent losses:

1. Direct integral cofactor normalization of one `T+1`-column perfect
   problem has logarithmic height bounded only on the scale
   `N^(27/10+o(1))`, not `N^(9/10+o(1))`.
2. Rational perfectness neither controls the index of the lattice generated
   by explicit integral circuits in `K_Z` nor its 2-primary part.  Hence it
   does not control any prescribed reduction modulo two.

The exponent `9/10` is recovered by Bombieri--Vaaler/Minkowski only after
using the full overcomplete kernel of rank `D-T` and dividing the determinant
charge among those directions.  That homogeneous argument does not select
the affine marked fibre

```text
pi(P)=(p_1(0),p_1'(0),p_1(1))=(0,0,1) mod 2.       (0.1)
```

Thus the explicit-perfect-system route is not closed.  This is a method-level
no-go, not a proof that the marked short vectors do not exist.

```text
MAHLER_RATIONAL_PROFILE_PERFECTNESS:              PROVED
PROFILE_INTEGRAL_COFACTOR_CONSTRUCTION:           PROVED
DIRECT_PROFILE_LOG_HEIGHT_POWER:                  27/10
FULL_KERNEL_HOMOGENEOUS_LOG_HEIGHT_POWER:         9/10
EXPLICIT_CIRCUIT_LATTICE_ODD_SATURATION:          OPEN
EXPLICIT_SHORT_PARITY_HIT_(0,0,1):                OPEN
REQUESTED_EXPLICIT_MARKED_COLLECTION:             NOT PROVED
SCHANUEL_PROVED:                                  FALSE
```

## 1. Exact jet matrix

Order coefficients by `(i,j)`, with `0<=i<=A` and `0<=j<=B`.  Then

```text
J_T[h;(i,j)]=(h)_i j^(h-i)       if h>=i,
             0                   if h<i,             (1.1)
```

where `(h)_i=h!/(h-i)!`.  Thus `J_T` is integral.  A vector in its literal
integer kernel gives an exponential polynomial

```text
sum_j p_j(z)e^(jz)
```

whose derivatives of orders `0,...,T-1` vanish at zero.

For all sufficiently large active `N`, `D>T+1`, so profiles

```text
rho=(rho_0,...,rho_B),
1<=rho_j<=A+1,       sum_j rho_j=T+1               (1.2)
```

exist.  Allowing zero `rho_j` simply deletes unused functions and changes
nothing below.

## 2. What Mahler perfectness proves

For a profile (1.2), type-I approximation asks for polynomials

```text
deg p_j<=rho_j-1
```

such that `sum_j p_j(z)e^(jz)` vanishes to order at least `T`.  There are
`T+1` coefficients and `T` homogeneous jet equations.

Mahler's 1968 paper defines a system as perfect when every polynomial block
has the exact prescribed degree for every profile.  He identifies the
exponential system as the simplest example and states that, for perfect
systems, the polynomial tuple is unique up to a common constant factor.
Consequently:

**Lemma 2.1 (profile perfectness).**  For every profile (1.2), the restricted
`T x (T+1)` jet matrix has rank `T`.  Its nullspace over `Q` is a single line,
and a generator has every prescribed top block coefficient nonzero.

The lemma is over the coefficient field.  Its invariant content survives
multiplication of a generator by any nonzero rational scalar.  It therefore
contains no primitive-integral normalization, denominator estimate, gcd of
maximal minors, Smith invariant, or reduction modulo two.

This distinction is already visible in Mahler's phrase “up to a common
constant factor”.  Transfer matrices organize adjacent rational profiles;
they do not by themselves turn those lines into a short saturated basis of
the active integer kernel.

## 3. What clearing denominators actually costs

There is a completely explicit integral generator for each profile.  For a
rank-`T` integer matrix `M` of size `T x (T+1)`, put

```text
c_k=(-1)^k det(M with column k deleted).             (3.1)
```

Laplace expansion gives `Mc=0`, and Lemma 2.1 makes `c` nonzero.  Dividing
all coordinates by their gcd gives the primitive generator of the rational
profile line.

**Lemma 3.1 (integral profile circuit bound).**  A profile circuit satisfies

```text
log ||c||_infinity
 <= (T/2)log(T+1)+A T log T+[T(T-1)/2]log B.         (3.2)
```

**Proof.**  In row `h`, (1.1) has absolute value at most `T^A B^h`.
The Euclidean norm of that row, restricted to `T` determinant columns, is at
most `sqrt(T+1)T^A B^h`.  Hadamard's inequality and multiplication over
`0<=h<T` give (3.2).  Primitive division can improve this estimate, but no
improvement follows from perfectness alone.  QED.

At the active scales, the dominant term in (3.2) is

```text
T^2 log B=N^(27/10+o(1)).                            (3.3)
```

This is far above both `N^(9/10+o(1))` and the downstream coefficient budget
`N^(1+o(1))`.  To reach the target by primitive division, one would need a
huge common divisor of all maximal minors.  Mahler normality proves that at
least one such minor is nonzero; it gives no lower bound for their gcd.

This is the precise denominator/content obstruction.  “The rational tuple
can be cleared to integers” is true, but it is not a useful height theorem.

## 4. Why the full kernel has exponent 9/10

For the full `T x D` matrix, row `h` has norm at most

```text
sqrt(D) T^A B^h.
```

The determinant of the saturated kernel is bounded by the product of these
row norms.  Applying the first minimum bound in rank `D-T` gives

```text
log lambda_1(K_Z)
 <=O(log D+[T^2 log B+A T log T]/(D-T)).             (4.1)
```

The two nontrivial powers are

```text
2*(27/20)-(6/5+3/5)=9/10,
6/5+27/20-(6/5+3/5)=3/4.                            (4.2)
```

Hence a nonzero homogeneous exact-kernel vector of logarithmic height
`N^(9/10+o(1))` exists.

The improvement from (3.3) to (4.2) is not a sharper formula for one perfect
profile.  It is the quotient by the `D-T` independent kernel directions.
A single profile uses `T+1` columns and has kernel rank one, so it has no such
amortization.  Any proposed explicit construction must reproduce the same
high-dimensional determinant sharing, not merely list many individually
large profile circuits.

## 5. Rational circuit bases and the missing lattice index

Fix any `T` independent columns of `J_T`.  Add one of the other `D-T` columns
at a time and take the cofactor circuit (3.1).  The resulting circuits are
linearly independent over `Q` and span `K_Q`.  This proves:

**Lemma 5.1 (rational circuit basis).**  The full exact kernel has an explicit
`Q`-basis of integral circuits.

Let `L_exp` be their integer span.  Then

```text
L_exp subset K_Z,        rank L_exp=rank K_Z=D-T,
[K_Z:L_exp]<infinity.                                    (5.1)
```

Nothing above bounds this index.  Lattice reduction inside `L_exp` may find
short vectors of that sublattice, but it cannot silently replace `L_exp` by
the saturation `K_Z`.  In particular, an even index can delete parity classes
that are present in `K_Z`.

Canonical Mahler profile circuits form a more structured family than these
pivot circuits, but the same issue remains: rational spanning does not imply
integral saturation.

## 6. Perfectness is parity-blind

Define the marked low-coefficient map

```text
pi:K_Z -> F_2^3,
pi(P)=(p_1(0),p_1'(0),p_1(1)) mod 2.                (6.1)
```

The required marker is `eta=(0,0,1)`.  Rational perfectness cannot decide
whether `eta` belongs to `pi(K_Z)`:

* a rational line has representatives `v` and `2v` with identical
  perfectness data and different raw reductions;
* choosing the primitive representative requires the gcd of its integral
  coordinates, equivalently the content of maximal minors;
* combining many rational lines requires knowing the 2-primary saturation of
  their integer span.

The exact transfer statement is elementary and useful.

**Lemma 6.1 (odd-saturation transfer).**  Let `L subset K` be full-rank
integer lattices.  If `[K:L]` is odd, then

```text
L/2L -> K/2K
```

is surjective.  Consequently `pi(L)=pi(K)` for every mod-two linear map
`pi` on `K`.  If the index is even, surjectivity need not hold.

**Proof.**  Tensor `0 -> L -> K -> K/L -> 0` with `F_2`.  An odd finite group
has zero tensor product with `F_2`, so the induced map is onto.  QED.

Therefore an explicit-perfect-system proof needs, at minimum,

```text
OddSaturation: [K_Z:L_exp] is odd,                  (6.2)
```

or an equivalent computation of the 2-primary Smith data that directly
places `eta` in the image.  Neither Mahler perfectness nor the cofactor height
bound proves (6.2).

## 7. A parity hit also needs a short representative

Even `eta in pi(K_Z)` does not imply that the marked affine fibre has the
homogeneous first-minimum bound.  Consider

```text
K=ker([M,1,0,...,0]:Z^(d+1)->Z).                    (7.1)
```

The vectors in the last `d-1` coordinates have norm one, so the homogeneous
minimum is one.  But every vector whose first coordinate is odd has second
coordinate `-M` times an odd integer and hence norm at least `M`.

Thus two distinct statements are required:

```text
ParityHit:          eta in pi(K_Z),
MarkedShortness:    min{log ||P||:P in K_Z, pi(P)=eta}
                    <=N^(9/10+o(1)).                (7.2)
```

A short homogeneous basis would settle MarkedShortness if its mod-two images
span a subspace containing `eta`, with a controlled combination.  The usual
first-minimum Siegel lemma supplies only one short nonzero vector and does not
give this marked basis theorem.

## 8. Fixed-number-of-functions asymptotics do not close the active case

Explicit asymptotic work on diagonal type-I exponential Hermite--Pade
approximants, such as Wielonsky's treatment, fixes the number `m` of
exponential functions while the common degree grows.  Here

```text
m=B+1=N^(3/5+o(1))                                  (8.1)
```

also grows.  Constants, equilibrium problems, and determinant estimates from
the fixed-`m` regime cannot be imported without a new uniform-in-`m` theorem.
Even such a theorem would still have to address the integral saturation and
marked affine minimum in Sections 6--7.

Waldschmidt's expositions make the historical division explicit: Hermite's
formulas are replaced in Siegel's method by a box-principle construction of
small integer auxiliary functions.  That explains exactly the present
tradeoff.  The explicit formulas retain structure; Siegel's lemma retains
the overcomplete height gain.  A successful tool must retain both.

## 9. Conditional positive theorem

The following statement isolates a sufficient new tool.

**Theorem 9.1 (conditional marked explicit reduction).**  Suppose one can
construct integral exact-kernel vectors `v_1,...,v_r`, `r=D-T`, such that:

1. they generate a full-rank lattice `L_exp subset K_Z` of odd index;
2. after unimodular reduction inside `L_exp`, every reduced generator has
   logarithmic height `N^(9/10+o(1))`;
3. an independent 2-primary calculation proves `(0,0,1) in pi(K_Z)`.

Then there is `P in K_Z` with

```text
pi(P)=(0,0,1),
log ||P||_infinity<=N^(9/10+o(1)).                  (9.1)
```

**Proof.**  By Lemma 6.1, conditions 1 and 3 put `(0,0,1)` in `pi(L_exp)`.
The reduced generators in condition 2 are a basis of `L_exp`, so a mod-two
combination of at most `r` of them has the required image.  Take coefficients
`0` or `1`; the logarithmic cost of summation is at most
`log r=o(N^epsilon)` and is absorbed in (9.1).  QED.

Condition 1 can be weakened to explicit target inclusion in the 2-primary
Smith quotient.  Condition 2 can be weakened to a direct bound for the
marked affine minimum.  But some theorem of this kind is indispensable.

Combined with the prior Taylor-tail audit, (9.1) would also put this same
polynomial in the required Roy halo: exact order `T` plus this coefficient
height already pays the non-origin disks.  The unresolved issue is entirely
the integral marked construction, not the analytic tail.

## 10. New-tool target suggested by the audit

The natural missing object is a **2-saturated profile packet**:

```text
a family of adjacent type-I profile circuits whose Plucker coordinates
admit high-dimensional determinant sharing, while an explicitly tracked
odd minor certifies saturation at 2.                              (10.1)
```

This is stricter than a perfect system and weaker than computing the whole
Smith normal form.  A plausible proof architecture would have three separate
certificates:

1. Mahler normality for nonvanishing rational Plucker coordinates;
2. a Bombieri--Vaaler exterior-power estimate for packet height;
3. an odd Plucker chart or Bockstein calculation for the target parity.

No cited source proves this packet theorem in the active growing-`B` regime.
It is a precise research target, not an established tool.

## 11. Primary sources and scope

1. K. Mahler, *Perfect systems*, Compositio Mathematica 19 (1968), 95--166.
   Official NUMDAM scan:
   https://www.numdam.org/article/CM_1968__19_2_95_0.pdf
   The introductory statement on pages 95--97 supplies the definition,
   exponential example, and uniqueness up to common factor used here.
2. M. Waldschmidt, *Open Diophantine Problems* lecture material, section on
   Hermite--Pade approximation and Siegel's method:
   https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/AWSBeamer4.pdf
3. M. Waldschmidt, exposition on the Thue--Siegel method and auxiliary
   functions:
   https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/EID.pdf
4. F. Wielonsky, work on diagonal type-I Hermite--Pade approximants to
   exponential functions:
   https://www.i2m.univ-amu.fr/perso/franck.wielonsky/8.pdf

Only the rational perfectness statements are attributed to Mahler.  The
integral cofactor bounds, lattice-index separation, parity lemmas, and active
exponent audit are derived explicitly above.

## 12. Reproduction

Run

```powershell
python .\check_t4_explicit_exponential_perfect_system_parity.py
```

The checker performs no large search.  It verifies the exponent identities,
the direct-profile versus overcomplete-kernel separation, a finite exact
odd-index mod-two transfer model, the even-index failure model, and the
report's proof-status contract.
