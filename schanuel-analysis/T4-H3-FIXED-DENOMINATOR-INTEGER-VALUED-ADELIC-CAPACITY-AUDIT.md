# Fixed-denominator integer-valued and adelic-capacity audit

Date: 2026-11-28

## 0. Verdict

For the exact rational model

```text
Q_s(z)=prod_(j=0)^(s-1)(z-j)^s,
R_s(z)=n(z)/Q_s(z),
deg n < M_s=ceil(s^2/2),                              (0.1)
```

Bhargava's `p`-orderings and generalized factorials are useful local
bookkeeping devices, but the ordinary theory does not describe the relevant
confluent principal-part lattice.  The 2009 removed-ordering theory gives a
rigorous one-sided comparison, not equality.  It can therefore certify local
denominator bounds and screen primes, but it does not supply a uniform marked
`p`-adic content.  In fact, the already proved unit-ideal result for the
relative marked maximal minors rules out any positive forced content common to
the marked anchor class.

Cantor--Rumely capacity is genuinely compatible with rational functions having
several allowed poles.  Sectional capacity is genuinely compatible with
adelically normed spaces of sections.  Neither theorem, as published, applies
directly to (0.1): the pole divisor

```text
D_s=s([0]+[1]+...+[s-1])                              (0.2)
```

moves with `s`, the numerator cutoff selects only about half of
`H^0(P^1,O(D_s))`, and the desired conclusion concerns one marked primitive
coordinate rather than the volume of the entire unit ball.  No checked source
therefore proves

```text
there exists a marked primitive n/Q_s with log-height o(s^2). (0.3)
```

The most defensible next target is a **marked moving-divisor sectional
capacity theorem** with a uniform `o(s^2)` remainder and an exact comparison
between its finite-place unit balls and the weighted principal-part lattice.

```text
P_ORDERINGS_CONTROL_VALUE_INTEGER_LATTICES:           YES
REMOVED_ORDERINGS_EQUAL_THE_PRINCIPAL_PART_LATTICE:    NO
GENERALIZED_FACTORIALS_GIVE_LOCAL_ONE_SIDED_BOUNDS:    YES
UNIFORM_FORCED_MARKED_P_ADIC_CONTENT:                  NO
CANTOR_RUMELY_ALLOWS_MULTIPLE_POLES:                   YES
SECTIONAL_CAPACITY_GIVES_GRADED_VOLUME_LIMITS:          YES
CURRENT_SPACES_FORM_POWERS_OF_ONE_FIXED_LINE_BUNDLE:   NO
CAPACITY_CURRENTLY_IMPLIES_MARKED_o(s^2)_HEIGHT:        NO
```

## 1. Exact arithmetic object to be controlled

Write the partial fractions of (0.1) as

```text
n(z)/Q_s(z)=sum_(0<=j<s,1<=m<=s) a_(j,m)/(z-j)^m.     (1.1)
```

Under the proved Cauchy--apolar transform, the integral jet coordinates and
their Euclidean norm are

```text
c_(j,r)=a_(j,r+1)/r!,
||c||^2=sum_(j,m) |a_(j,m)|^2/((m-1)!)^2.             (1.2)
```

Thus the finite-place lattice is not simply
`Int({0,...,s-1},Z_p)`.  It is the numerator lattice obtained by imposing
integrality on repeated-node, factorial-weighted principal parts.  Equivalently,
it is a confluent Hermite/Hasse lattice after applying the exact
`p -> N_p` transform.

Any imported theorem must therefore control all three features simultaneously:

1. repeated nodes through orders `0,...,s-1`;
2. the factorial weights in (1.2);
3. the distinguished marked endpoint/anchor coordinate.

Controlling values alone, or the determinant of the unmarked lattice alone,
does not meet this interface.

## 2. Bhargava 1997: exact interface and mismatch

Let `R` be a Dedekind domain, `S subset R`, and `P` a nonzero prime ideal.  A
`P`-ordering chooses `a_k in S` minimizing

```text
v_P(prod_(i<k)(a_k-a_i)).                              (2.1)
```

Bhargava proves that the resulting `P`-sequence is independent of the choices.
Combining the local sequences gives generalized factorial ideals.  These
characteristic ideals determine the possible leading coefficients of degree
`k` polynomials in `Int(S,R)` and give an explicit regular basis whenever the
regular-basis criterion holds.  This is the exact useful interface:

```text
ordinary p-orderings <-> characteristic ideals of value-integer polynomials.
                                                                  (2.2)
```

It does **not** imply an interface with (1.1).  Values at `j` do not encode the
coefficients of `(z-j)^(-m)` for `m>1`; the latter are repeated-node Hermite
data.  A proof applying (2.2) to the current problem must first construct an
integral, height-controlled isomorphism between the principal-part numerator
lattice and an integer-valued polynomial lattice.  The rational vector-space
isomorphism alone is insufficient because its determinant may contain exactly
the factorial height being estimated.

There is a second global obstruction.  A `p`-ordering is local and normally
depends on `p`.  The generalized factorial ideal records the compatible ideal
of denominators, but it does not furnish one simultaneous global basis with
small Archimedean coefficients.  Local optimality at every prime is therefore
not yet a small primitive integer numerator.

## 3. Bhargava 2009: removed orderings give only a lower comparison

Bhargava's generalized/removed `P`-orderings construct Polya-style regular
bases for rings defined by integrality of divided differences and also give
orthonormal interpolation bases for differentiability classes over local
fields.  For a finite node set `S` and order `r=s-1`, define

```text
Int^{\{r\}}(S,Z_p)
 = {f: every divided difference through order r is in Z_p},       (3.1)

H_S^s
 = {f: f^[i](a) in Z_p for a in S and 0<=i<s},                    (3.2)
```

where `f^[i]` is the Hasse derivative.  Specializing all arguments of a divided
difference to the same node proves

```text
Int^{\{s-1\}}(S,Z_p) subset H_S^s.                 (3.3)
```

The inclusion is generally strict: (3.1) tests mixed-node divided differences,
while (3.2) tests only repeated-node jets.  Consequently a removed-ordering
factorial exponent is a certified lower bound for the exact confluent/Hasse
characteristic exponent, not its value.  The exact exponent for the present
finite Hasse lattice remains a consecutive determinantal-divisor increment of
the confluent evaluation matrix.

This still has two concrete uses:

* cheaply lower-bound local denominator exponents before a Smith calculation;
* identify primes and layers where factorial cancellation is even possible.

It cannot certify the marked endpoint content.  The relative marked
maximal-minor ideal of the current projected kernel is already the unit ideal
for every `s`.  Hence for each prime there is no unavoidable positive valuation
shared by the marked affine class.  Any useful finite-place cancellation must
be chosen jointly with an Archimedean-small Bezout combination; generalized
factorials alone do not make that choice.

## 4. Cantor--Rumely capacity: multiple poles are allowed, but the output is wrong

Cantor's extended transfinite diameter, and Rumely's corrected/generalized
capacity theory on curves, attach a global capacity to an adelic set `E`
relative to a finite pole set or effective divisor `X`.  The theory therefore
does allow rational functions whose poles are supported at several prescribed
points.  This is closer to (0.2) than ordinary polynomial capacity.

The arithmetic Fekete--Szego output is nevertheless about existence or
finiteness of algebraic points with all conjugates constrained by adelic sets.
The patching construction produces a global rational function, usually of much
higher degree, from compatible local functions.  It does not preserve the
specific denominator `Q_s`, the half-degree numerator space, or a prescribed
principal-part coordinate.  It also gives no uniform coefficient-height
remainder of the form `o(s^2)` for the moving family (0.2).

There is a source-level caution.  Rumely records that Cantor's 1980 proof of
the splitting-condition part contains errors.  Cantor remains the source of the
multiple-pole capacity, but any existence theorem used here should be taken
from Rumely's corrected theory rather than inferred from the disputed part of
Cantor's proof.

Thus Cantor--Rumely capacity supplies the right **local/global language for
several poles**, not the required fixed-denominator marked-height theorem.

## 5. Sectional capacity: volume theorem, not marked minimum theorem

Rumely--Lau--Varley consider an equidimensional geometrically reduced
projective variety `X/K`, an ample line bundle `L`, and adelic norms on

```text
K_v tensor_K H^0(X,L^n).                              (5.1)
```

They prove existence of the sectional-capacity limit.  In Arakelov language,
`-log S_gamma(Lbar)` generalizes the top arithmetic self-intersection number;
the result is equivalent to an arithmetic Hilbert--Samuel theorem for the
allowed singular metrics.  It controls the normalized logarithmic volume of
the full adelic unit ball in a multiplicative graded section algebra.

The current family fails that theorem's input and output interfaces:

```text
input mismatch:
  D_s=s sum_(j=0)^(s-1)[j] is not nD for one fixed D;
  the support and multiplicities both move;
  deg(n)<M_s selects a non-obviously multiplicative half-space.

output mismatch:
  sectional capacity controls total log-volume / average slope;
  the target asks for one primitive vector in a specified marked affine class.
                                                                  (5.2)
```

Even after identifying `n/Q_s` with sections of a line bundle on `P^1`, a
volume estimate can tolerate a small number of very bad successive minima.
The marked endpoint can lie precisely in that exceptional tail.  Minkowski
could extract some small nonzero section from a sufficiently favorable volume,
but it neither normalizes the required marked coordinate nor controls its phase.

Accordingly, no checked capacity theorem converts the local factorial savings
of Sections 2--3 into (0.3).

## 6. What a usable new theorem must say

A capacity route becomes actionable only after proving all four interfaces
below.

### 6.1 A multiplicative replacement for the moving family

Embed the spaces in a two-parameter semigroup, for example indexed by pole
support length and pole multiplicity, with multiplication maps that preserve
the numerator cutoff up to a controlled boundary.  A one-parameter diagonal
restriction may then admit a Fekete/subadditive limit.

### 6.2 Exact integral comparison

At every finite place, identify the adelic unit ball with the saturation of the
weighted principal-part lattice (1.2), with comparison determinant
`exp(o(s^2))`.  Ordinary or removed `p`-ordering bounds are useful here but do
not establish equality.

### 6.3 Uniform moving-divisor remainder

Prove a Hilbert--Samuel/capacity expansion along the diagonal family with an
error `o(s^2)`, uniformly while the support contains `s` points.  Existence of a
limit for powers of one fixed line bundle does not supply this uniformity.

### 6.4 Marked successive-minimum upgrade

Replace total volume by a relative or marked Chebyshev constant controlling
the affine slice

```text
{section: marked endpoint coordinate = 1}.            (6.1)
```

Equivalently, bound the first minimum of the quotient by the unmarked kernel,
not merely the determinant of the full lattice.  This is the genuinely missing
step after the unit-ideal theorem.

If 6.1--6.4 are proved, capacity could plausibly yield `o(s^2)`.  Without any
one of them, the deduction is invalid.

## 7. Most useful primary sources

1. M. Bhargava,
   [P-orderings and polynomial functions on arbitrary subsets of Dedekind rings](https://doi.org/10.1515/CRLL.1997.490.101),
   *J. Reine Angew. Math.* **490** (1997), 101--127.
   Use: exact characteristic ideals, generalized factorials, and regular bases
   for value-integer polynomial lattices.

2. M. Bhargava,
   [On P-orderings, rings of integer-valued polynomials, and ultrametric analysis](https://doi.org/10.1090/S0894-0347-09-00638-9),
   *J. Amer. Math. Soc.* **22** (2009), 963--993.
   Use: removed/generalized orderings, divided-difference integral rings, and
   local differentiability interpolation.  This is the closest published
   `p`-ordering interface to confluent jets, but only one-sided here.

3. D. Cantor,
   [On an extension of the definition of transfinite diameter and some applications](https://doi.org/10.1515/crll.1980.316.160),
   *J. Reine Angew. Math.* **316** (1980), 160--207; and R. S. Rumely,
   [Capacity Theory on Algebraic Curves](https://doi.org/10.1007/BFb0084525),
   LNM 1378, Springer, 1989.
   Use: adelic capacity relative to several poles/effective divisors.  Use
   Rumely for the corrected curve-level existence theory.

4. R. Rumely, C. F. Lau and R. Varley,
   [Existence of the Sectional Capacity](https://doi.org/10.1090/memo/0690),
   *Mem. Amer. Math. Soc.* **145**, no. 690 (2000).
   Use: existence of the full graded adelic volume limit and its arithmetic
   Hilbert--Samuel interpretation.

## 8. Final routing decision

The local branch should retain Bhargava orderings as a fast lower-bound and
prime-screening layer around the exact confluent Smith invariants.  It should
not search for a universal marked `p`-adic gain, which is excluded by the
unit-ideal result.

The global branch should not invoke classical or sectional capacity as a black
box.  Its concrete research target is now:

```text
MarkedMovingCapacity(s):
  exact weighted-principal-part finite metrics
  + moving divisor D_s
  + half-degree filtered section space
  + marked affine normalization
  -> log minimum <= o(s^2).                            (8.1)
```

At present (8.1) is a new theorem specification, not a consequence of the four
sources above.  Therefore these theories add useful structure and a plausible
framework, but they do not yet close the integer-height inequality.

