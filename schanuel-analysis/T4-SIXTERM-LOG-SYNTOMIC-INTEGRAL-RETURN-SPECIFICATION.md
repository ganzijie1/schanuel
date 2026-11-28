# T4 six-term log-syntomic integral-return specification

## 0. Verdict

The zero exceptional tame boundary of `xi={X,Y,Z}` is a necessary local
input, not an integral return theorem.  The available semistable syntomic
comparison machinery is rational unless an integral model and its lattices
are supplied separately.  Consequently none of the four auxiliary primes
may yet be deleted from the all-place height or theta/Roy comparison.

```text
COORDINATE_SYMBOL_EXCEPTIONAL_TAME: ZERO
RATIONAL_SEMISTABLE_SYNTOMIC_FRAMEWORK: AVAILABLE
EXPLICIT_SEMISTABLE_MODEL: NOT_SUPPLIED
INTEGRAL_HYODO_KATO_LATTICE: NOT_SUPPLIED
INTEGRAL_SYMBOL_REGULATOR_CLASS: NOT_SUPPLIED
HEIGHT_COMPATIBLE_COMPARISON: NOT_SUPPLIED
THETA_LATTICE_RETURN: NOT_SUPPLIED
SCHANUEL_PROVED: FALSE
```

## 1. Why tame zero is not the comparison

At an auxiliary ordinary node the functions `X,Y,Z` are units.  Hence the
Milnor boundary on the exceptional divisor is zero.  This proves that the
one symbol has no local motivic Picard--Lefschetz singularity.  It does not
choose a semistable arithmetic model, calculate its log-crystalline
cohomology, or identify an integral lattice inside the resulting rational
Hyodo--Kato module.

The semistable comparison object carries at least the following coupled
data:

```text
(D_HK, phi, N),  D_dR with Fil,  iota_HK,dR,
and the syntomic regulator image of xi.
```

The relation `N phi = p phi N`, the filtration, and the comparison map must
all refer to the same model and normalization.  A complex constant-term
series with coefficients in `Z[1/2]` does not determine this p-adic object.

## 2. Exact return record required by assembly

For every auxiliary prime `p in {11,13,1249,16844371}`, a usable theorem
must instantiate one record `InteriorSixTermSemistableReturn(p)` containing:

1. a proper log-smooth semistable model of the target fiber and the open
   toric pair carrying `xi`;
2. an integral or explicitly localized motivic class extending `xi`, with
   every horizontal, toric-boundary and exceptional residue listed;
3. a finite integral log-crystalline/Hyodo--Kato lattice stable under the
   required Frobenius and monodromy operations, including every index;
4. a syntomic regulator class mapping to the same etale and de Rham class;
5. an explicit comparison with the archimedean higher-height owner, with
   normalization and discriminant factors declared;
6. a based map from this lattice to the actual theta/CommonRoy lattice, so
   that Smith, boundary and auxiliary-prime costs are paid exactly once.

Rational existence of syntomic cohomology closes none of items 3, 5 or 6.
Zero tame boundary closes only the exceptional-residue part of item 2 for
the single class `xi`.

## 3. Literature boundary

Nekovar--Niziol construct syntomic cohomology and regulators for varieties
over p-adic fields, including the semistable logarithmic setting and period
maps to etale cohomology.  Hyodo--Kato supply the semistable log-crystalline
module with Frobenius and monodromy.  These are the correct frameworks for
the return, but invoking them abstractly gives rational comparison data, not
the explicit integral lattice and height identity required here.

Primary references:

- <https://arxiv.org/abs/1309.7620>
- <https://numdam.org/item/AST_1994__223__221_0.pdf>

## 4. Gate status

The next theorem is not another local unit calculation.  It is either an
explicit construction of `InteriorSixTermSemistableReturn(p)` at all four
primes, or a theorem showing that the one class factors through a common
integral lattice with a uniformly bounded and fully charged index.  Until
then the class-specific local tame subgate is closed but the integral
all-place return remains open.

Run:

```text
python computations/check_t4_sixterm_log_syntomic_integral_return_specification.py
```

