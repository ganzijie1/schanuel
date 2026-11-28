# Mahler balanced gauge versus the fixed ordinary coefficient lattice

Date: 2026-11-28

## 0. Verdict

The balanced gauge in `MAHLER-ADJACENT-RANK-ONE-FACTORIZATION.md` is an
exact and useful determinant-line cancellation.  It does **not** construct
`ActiveAdjacentPrimitiveSmallSplitting` in the fixed ordinary coefficient
lattice.

For the equal profile `rho=(n,...,n)` on the nodes `0,...,B`, put

```text
d_j=(-1)^(B-j)j!(B-j)!,
w_j=n! d_j^n.                                      (0.1)
```

The balanced transfer `S^(-1)PS` has only harmonic denominators, but the
conversion matrix `S=diag(w_j)` has

```text
log |w_0|=log(n!)+n log(B!)=Theta(nB log B),        (0.2)
```

and its projectively invariant endpoint-to-centre condition number, for
even `B`, is

```text
log |w_0/w_(B/2)|
 =n log binom(B,B/2)=Theta(nB).                     (0.3)
```

At the origin-jet scale `n asymp T/(B+1)`, these are respectively

```text
Theta(T log B),       Theta(T).                     (0.4)
```

Both have power `27/20`, above the allowed individual logarithmic height
power one.  A common primitive rescaling can remove the absolute size in
(0.2), but cannot remove the ratio (0.3).

The same obstruction is visible without mentioning gauges.  In the
ordinary basis, an adjacent Mahler transfer at endpoint `c=0` contains,
for `h=B/2`,

```text
gamma_h=-binom(B,B/2)^(-n),
beta_h=-(n/(B/2)) binom(B,B/2)^n.                  (0.5)
```

Their product is the small harmonic entry `n/(h-c)`, so exterior and Schur
determinants can cancel the binomial powers exactly.  But their ratio has
logarithmic projective height `Theta(nB)=Theta(T)`.  Therefore primitive
determinant cancellation is not an individual-lift height bound.

```text
BALANCED_CONJUGATED_TRANSFER_HAS_ONLY_HARMONIC_DENOMINATORS: PROVED
ABSOLUTE_ENDPOINT_GAUGE_LOG_COST:                           Theta(T log B)
PROJECTIVE_GAUGE_SPREAD_LOG_COST:                           Theta(T)
PRIMITIVE_COMMON_SCALAR_REMOVES_PROJECTIVE_SPREAD:          FALSE
PAIRED_SHEAR_DETERMINANT_CANCELLATION:                      PROVED
DETERMINANT_CANCELLATION_BOUNDS_INDIVIDUAL_LIFTS:           FALSE
BALANCED_GAUGE_CLOSES_ACTIVE_SMALL_SPLITTING:               FALSE
SCHANUEL_PROVED:                                            FALSE
```

## 1. Absolute gauge size

For an equal profile, formula (7) of the rank-one factorization report is

```text
w_j=n! product_(ell!=j)(j-ell)^n=n! d_j^n.          (1.1)
```

At the endpoint,

```text
|w_0|=n!(B!)^n.                                    (1.2)
```

Stirling's formula gives `log(B!)=B log B-B+O(log B)`, proving (0.2).
Since `(B+1)n` is the coefficient count of the equal profile and is the
relevant contact scale, `nB=Theta(T)`.

Equation (0.2) is the cost of realizing the balanced basis absolutely in
the ordinary coefficient lattice.  Determinant-line arguments are allowed
to discard a common scalar, so (0.2) alone is not the decisive obstruction.
The invariant spread in the next section is.

## 2. Primitive scaling leaves a supercritical spread

Let `B=2m`.  Then

```text
|d_0|=(2m)!,        |d_m|=(m!)^2,
|w_0/w_m|=binom(2m,m)^n.                           (2.1)
```

The elementary central-binomial bounds

```text
2^B/(B+1)<=binom(B,B/2)<=2^B                      (2.2)
```

give

```text
n(B log 2-log(B+1))
 <=log |w_0/w_m|<=nB log 2.                        (2.3)
```

Thus the spread is `Theta(nB)=Theta(T)`.  Multiplication of all gauge
coordinates by one rational scalar leaves every ratio `w_j/w_k` unchanged.
Taking primitive content is exactly such a projective normalization, so it
cannot lower (2.3).

This remains supercritical even though it is one `log B` smaller than the
absolute endpoint gauge.  At `T=N^(27/20+o(1))`, either cost exceeds the
target `N^(1+o(1))`.

## 3. Entry height versus determinant height

For the endpoint move `c=0`, the exact equal-profile formulas are

```text
gamma_h=-(d_h/d_0)^n,
beta_h=n/(0-h)(d_0/d_h)^n.                         (3.1)
```

At `h=m`, (3.1) is (0.5).  The product

```text
beta_h gamma_h=n/h                                 (3.2)
```

contains no binomial power.  This is why the two shears around the rank-one
`z` modification have a small coupled determinant and why the balanced
conjugation is correct.

However, a fixed-lattice matrix or an individual coefficient lift must
represent the entries, not only their product.  The projective ratio is

```text
|beta_h/gamma_h|=(n/m) binom(2m,m)^(2n),           (3.3)
```

up to reducing the harmless rational factor `n/m`.  Its logarithm retains
`2n log binom(2m,m)+O(log(n+m))=Theta(T)`.  No
primitive common divisor shared by the full matrix removes this ratio.

Hence the balanced gauge can be used inside a primitive adjacent Pluecker
or determinant calculation, but one may not infer from that calculation
that the corresponding ordinary-coordinate representatives have small
height.  Such an inference would identify determinant content with the last
successive minimum, which is precisely the unresolved integer-height gate.

## 4. What would make the gauge usable

One of the following additional statements would be needed:

1. a fixed-lattice block construction in which large reciprocal entries
   occur inside the same integral vectors and cancel before coefficient
   height is measured;
2. a short integral extension theorem converting the balanced determinant
   line to ordinary representatives without paying the condition number;
3. a multi-profile packet whose primitive Smith minors certify both the
   determinant cancellation and bounded individual successive minima.

The rank-one factorization alone supplies none of these.  In particular,
the moving balanced lattice is not the fixed ordinary coefficient lattice
used by the Roy auxiliary polynomial.

## 5. Reproduction

Run

```powershell
python schanuel-analysis/computations/check_t4_mahler_balanced_gauge_fixed_lattice_height.py
```

The checker verifies the exact gauge and paired-shear formulas, the central
binomial ratio, the absolute and projective active exponents, and the
proof-status contract.
