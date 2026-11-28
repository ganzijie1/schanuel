# The 2-adic multilevel residue lift

Date: 2026-11-28

## 0. Verdict

The one-centre sufficient condition `E_2(s,N)<=K_2(s,N)` is not the right
endpoint criterion.  Its first endpoint-false-negative is already
`(s,N)=(3,7)`: there `E_2=2>K_2=1`, while the endpoint denominator is one.
It also fails at `(5,17)` and, importantly, at `(8,35)`, although the
endpoint remains 2-integral through the full order `64` for `s=8`.

A genuinely multilevel replacement is proved.  If `s=2^a`, every
coefficient in the full-order residue certificate is 2-integral.  Hence

```text
v_2(d_s(N))=0 for every N<=s^2, s a power of two.    (0.1)
```

The coefficient of the endpoint exponential is exactly one throughout;
no clearing of denominators is used.  Thus powers of two form an infinite
quadratic-order subsequence for the 2-local problem.  This does not remove
the odd-prime obstructions and does not prove a global primitive theorem.

```text
ONE_CENTRE_E2_LE_K2_ENDPOINT_CRITERION_NECESSARY:    FALSE
FIRST_ONE_CENTRE_FALSE_NEGATIVE_S3_N7:               PROVED
POWER_OF_TWO_FULL_ORDER_P2_INTEGRAL_RESIDUES:        PROVED
POWER_OF_TWO_ENDPOINT_MULTIPLIER_EXACTLY_ONE:        PROVED
POWER_OF_TWO_P2_NONOBSTRUCTION_THROUGH_S_SQUARED:    PROVED
P2_INFINITE_QUADRATIC_LOCAL_SUBSEQUENCE:             PROVED
UNIFORM_ALL_S_QUADRATIC_P2_NONOBSTRUCTION:            OPEN
GLOBAL_PRIMITIVE_QUADRATIC_SUBSEQUENCE:               OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Why the largest-Smith bound is too coarse

Let `J_s(N)` be the old `N` by `s^2` ordinary-jet matrix, let `E_2(s,N)`
be the largest 2-adic Smith exponent of `J_s(N)`, and put

```text
K_2(s,N)=min_(s<=r<N) (floor(log_2 s) r-v_2(r!)).    (1.1)
```

The previous one-centre Taylor argument proves

```text
v_2(d_s(N))<=max(0,E_2(s,N)-K_2(s,N)).               (1.2)
```

But `E_2` measures the worst direction in the whole cokernel, whereas the
endpoint is one special direction.  Small exact calculations exhibit the
gap:

```text
(s,N)   E_2   K_2   v_2(d_s(N))
(3,7)     2     1        0
(5,17)    8     7        0
(8,35)   18    17        0.                         (1.3)
```

Consequently failure of `E_2<=K_2` is not an endpoint obstruction.  For
`s=4` the inequality happens to survive through full order, but for `s=8`
it stops at `N=34`.  The full-order theorem below shows that this loss is
entirely an artefact of replacing the endpoint class by the exponent of the
whole cokernel.

## 2. The exact full-order certificate

At full order the previous residue computation gives

```text
e^(s z)+sum_(k=0)^(s-1) A_(s,k)(z)e^(kz)=O(z^(s^2)),
deg A_(s,k)<s.                                      (2.1)
```

Writing `A_(s,k)(z)=sum_m A_(s,k,m)z^m`, its exact coefficient formula is

```text
A_(s,k,m)
 =(s!)^s/m! [y^(s-1-m)]
   1/((y+k-s) product_(0<=j<s,j!=k)(y+k-j)^s).      (2.2)
```

The coefficient of `e^(sz)` in (2.1) is one.  Thus proving all
`A_(s,k,m)` 2-integral is exactly an endpoint-multiplier-one certificate
over `Z_(2)`.

## 3. Power-of-two valuation theorem

Assume `s=2^a`.  Put `ell=s-1-m`.  First pull all constant terms out of
the rational series in (2.2).  The valuation of the resulting scalar is

```text
C= s v_2(s!)-v_2(m!)-v_2(s-k)
   -s(v_2(k!)+v_2((s-1-k)!)).                       (3.1)
```

Every binomial coefficient `binom(s-1,k)` is odd, because the binary
expansion of `s-1` consists entirely of ones.  Therefore

```text
v_2(k!)+v_2((s-1-k)!)=v_2((s-1)!),
C=as-v_2(s-k)-v_2(m!).                              (3.2)
```

After the constants are removed, every factor has the form
`(1+y/d)^(-e)`, with `0<|d|<=s`.  Its power-series coefficients are an
integer binomial coefficient divided by a power of `d`.  Since
`v_2(d)<=a`, every degree-`ell` product term has valuation at least
`-a ell`; the same is true of their sum.  Equations (2.2) and (3.2) give

```text
v_2(A_(s,k,m))
 >=as-v_2(s-k)-v_2(m!)-a(s-1-m)
 =a(m+1)-v_2(s-k)-v_2(m!)
 >=am-v_2(m!)
 >=0.                                                (3.3)
```

This proves all coefficients in (2.1) lie in `Z_(2)`.  Truncating the same
identity proves the assertion for every prefix `N<=s^2`.

The estimate is sharp as a valuation majorant: at `k=m=0`, its lower bound
is zero.  No global determinant, Smith form, or denominator multiplication
enters the proof.

## 4. Multilevel interpretation

The normalized factors `(1+y/d)^(-e)` are local Mahler-type expansions.
At total level `ell`, their worst possible denominator costs `a ell`
2-adic digits.  The scalar in (3.2) supplies `as-v_2(s-k)-v_2(m!)`
digits, and (3.3) is the exact carry budget showing that every level lifts.

This is the useful replacement for the one-centre Smith inequality:

```text
worst-cokernel exponent E_2                 (too coarse),
endpoint residue split into ell levels      (direction-sensitive),
binary carry budget at each level           (nonnegative).          (4.1)
```

It may equivalently be viewed as an explicit all-level Bockstein lift of
the endpoint class.  Unlike a modulo-two rank check, it controls every
higher 2-adic layer, and unlike clearing denominators it never changes the
endpoint multiplier.

## 5. Scope and next obstruction

The theorem completely removes `p=2` at quadratic order along
`s=2,4,8,16,...`.  It does not imply that the full denominator is one:
odd primes below `s` may still divide it.  For example the full denominators
at `s=4` and `s=8` are odd but nontrivial.

For general `s`, the simplification in (3.2) acquires the Kummer term
`s v_2(binom(s-1,k))`.  That term is nonnegative and therefore helpful,
but `a=floor(log_2 s)` no longer equals `v_2(s)` and the endpoint distance
`s-k` is not uniformly aligned with one binary block.  A uniform all-`s`
quadratic theorem remains open; the next concrete target is a dyadic-block
decomposition that retains the favourable Kummer terms rather than taking
one worst Smith exponent.

## 6. Reproduction

Run

```powershell
python computations/check_t4_h3_p2_multilevel_residue_lift.py
```

The checker uses exact fractions only through `s=16`, tiny Smith examples
only for the three rows in (1.3), and scalar valuation checks through large
powers of two.  It constructs no large Smith matrix.
