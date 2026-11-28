# Global half-quadratic primitive endpoint audit

Date: 2026-11-28

## 0. Verdict

There is a uniform global primitive theorem.  For every integer `s>=2`,

```text
d_s(floor(s^2/2))=1.                                (0.1)
```

Equivalently, the endpoint exponential `e^(sz)` is an integral linear
combination of the ordinary jets `z^m e^(jz)`, `0<=j,m<s`, through order
`floor(s^2/2)`, with endpoint multiplier exactly one.

The proof is local at each prime but uses a different nonuniform
multiplicity profile for each prime.  For `p<s`, let `q` be the largest
power of `p` not exceeding `s`, put `r=s mod q`, and assign multiplicity
one to `0,...,r-1` and multiplicity `s` to `r,...,s-1`.  An explicit
residue relation then has order

```text
N_p=r+s(s-r)>s^2/2                                  (0.2)
```

and all its old-node coefficients lie in `Z_(p)`.  Primes `p>=s` are
excluded by the unit confluent determinant.  Local membership at every
prime implies global integral membership.

```text
NONUNIFORM_MULTIPLICITY_RESIDUE_FORMULA:             PROVED
PRIME_LEVEL_COUNT_INEQUALITY:                        PROVED
P_LOCAL_ENDPOINT_MULTIPLIER_EXACTLY_ONE:             PROVED
P_LOCAL_ORDER_STRICTLY_ABOVE_HALF_S_SQUARED:         PROVED
GLOBAL_D_S_FLOOR_HALF_S_SQUARED_EQUALS_ONE:          PROVED
UNIFORM_PRIMITIVE_QUADRATIC_CONSTANT_ONE_HALF:       PROVED
GENERIC_CERTIFICATE_LOG_HEIGHT_O_S4_LOG_S:           PROVED
CERTIFICATE_LOG_HEIGHT_LITTLE_O_ACTIVE_ORDER:        OPEN
CONSTANT_STRICTLY_GREATER_THAN_ONE_HALF:             OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Nonuniform residue relation

Choose integers `1<=n_j<=s` for `0<=j<s`, and set

```text
N=sum_j n_j,
P(x)=product_(j=0)^(s-1)(x-j)^(n_j),
C=P(s)=product_j(s-j)^(n_j).                         (1.1)
```

The sum of finite residues

```text
C sum_(a in {0,...,s}) Res_(x=a) e^(xz)/((x-s)P(x)) (1.2)
```

has endpoint term exactly `e^(sz)`.  At an old node `k` it has the form
`A_k(z)e^(kz)` with `deg A_k<n_k<=s`.  The denominator in (1.2) has degree
`N+1`, so its moments below `N` have zero residue at infinity.  Therefore

```text
e^(sz)+sum_(k=0)^(s-1) A_k(z)e^(kz)=O(z^N).          (1.3)
```

Writing `A_k(z)=sum_(m<n_k) A_(k,m)z^m`, the exact coefficients are

```text
A_(k,m)=C/m! [y^(n_k-1-m)]
  1/((y+k-s) product_(j!=k)(y+k-j)^(n_j)).           (1.4)
```

After multiplication of the coefficient of `z^h` by `h!`, the term
`z^m e^(kz)` is precisely the ordinary derivative column
`(h)_m k^(h-m)`.  Thus (1.3), not a type-II dual approximation, is the
required type-I endpoint certificate.

## 2. The prime-adapted multiplicities

Fix a prime `p<s`.  Let

```text
b=floor(log_p s), q=p^b, r=s mod q,
n_j=1 for j<r, n_j=s for j>=r.                      (2.1)
```

Write `L=s-r`.  Since `L=floor(s/q)q`, the heavy interval `[r,s)` is a
union of complete residue blocks modulo every `d=p^h`, `1<=h<=b`.

The resulting order is

```text
N_p=r+sL.                                           (2.2)
```

Moreover `r<s/2`.  Indeed, if `q>s/2`, then `r=s-q<s/2`; if `q<=s/2`,
then `r<q<=s/2`.  Hence

```text
N_p=r+s(s-r)>s^2/2.                                 (2.3)
```

## 3. One-level counting lemma

For `d=p^h` define the contribution of level `d` to the constant part of
(1.4):

```text
B_d(k)=sum_j n_j 1_(d|s-j)
       -1_(d|s-k)-sum_(j!=k)n_j 1_(d|k-j).           (3.1)
```

Because `d|q|L` and `s` is congruent to `r` modulo `d`, the endpoint sum is

```text
sum_j n_j 1_(d|s-j)=floor(r/d)+sL/d.                 (3.2)
```

If `k<r`, its residue class occurs either `floor(r/d)` or
`floor(r/d)+1` times in the light interval and exactly `L/d` times in the
heavy interval.  Accounting for omission of `k` and for the endpoint
indicator gives

```text
B_d(k)>=0=n_k-1.                                    (3.3)
```

If `k>=r`, its class occurs exactly `L/d` times in the heavy interval.
The same two-valued count in the light interval gives

```text
B_d(k)>=s-1=n_k-1.                                  (3.4)
```

These estimates are levelwise; no cancellation between different powers
of `p` is required.

## 4. Full coefficient valuation

Summing (3.3)--(3.4) over `h=1,...,b`, the valuation of the constant scalar
in (1.4), before `m!` is divided out, is at least

```text
b(n_k-1).                                           (4.1)
```

After constants are extracted, every inverse factor has the form
`(1+y/a)^(-e)` with `0<|a|<=s`.  Its binomial-series numerators are
integers and `v_p(a)<=b`; hence every degree-`ell` product coefficient has
valuation at least `-b ell`.  With `ell=n_k-1-m`, (1.4) yields

```text
v_p(A_(k,m))
 >=b(n_k-1)-v_p(m!)-b(n_k-1-m)
 =bm-v_p(m!)>=0.                                    (4.2)
```

The final inequality is immediate from `b>=1` and `v_p(m!)<=m`.  Thus
(1.3) is a `Z_(p)` ordinary-jet certificate whose endpoint coefficient is
exactly one.

## 5. Local-to-global conclusion

Put `N_0=floor(s^2/2)`.  For each `p<s`, truncate its relation (1.3) from
order `N_p>N_0` to order `N_0`.  This proves that the endpoint vector lies
in the old jet lattice tensored with `Z_(p)`.

For `p>=s`, the full square confluent Vandermonde determinant is a
`p`-adic unit: all derivative factorials and all nonzero node differences
are strictly smaller than `s`.  Its first `N_0` rows therefore have full
row rank modulo `p`, so the old columns already span every endpoint vector
over `Z_(p)`.

The quotient of the saturated rational row space by the integral old
column lattice is finite.  An element of a finite abelian group that
vanishes in every primary component is zero.  Therefore the endpoint lies
in the integral lattice itself, proving (0.1).  This local-to-global step
does not multiply the endpoint: its coefficient remains one.

## 6. Relation to the suggested literature

Waldschmidt's Proposition 2.7 and Lemma 2.8 construct integral
second-type Hermite--Pade polynomials `Qe^(mu x)-P_mu` by differentiating an
integer polynomial.  Their integrality statement is correct but does not
by itself supply the present type-I endpoint relation, so it is not used as
a substitute for (1.3).

Bhargava's higher `p`-orderings and rings with integer-valued divided
differences explain why complete residue blocks modulo every `p^h` are the
natural objects.  However divided differences and ordinary derivatives
have different factorial content.  Equations (3.1)--(4.2) are the required
explicit map to this problem: the term `v_p(m!)` is retained, and the
endpoint multiplier is visible and equal to one.

References:

- Michel Waldschmidt, *Introduction to Diophantine Methods*, Proposition
  2.7 and Lemma 2.8:
  https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/IntroductionDiophantineMethods.pdf
- Manjul Bhargava, *On P-orderings, rings of integer-valued polynomials,
  and ultrametric analysis*, JAMS 22 (2009), 963--993,
  https://doi.org/10.1090/S0894-0347-09-00638-9

## 7. Height audit

The theorem is an existence theorem for a global integral certificate.
The local residue coefficients have product-and-series descriptions with
`O(s^2)` factors of size at most `s`; their rational numerator and
denominator logarithms are `O(s^2 log s)`.

Passing from local membership to one global integer solution by a generic
Hermite/Smith lattice construction loses much more.  The active matrix has
`N_0=O(s^2)` rows, and each entry has logarithm `O(s^2 log s)`.  Standard
minor and HNF bounds therefore give the conservative estimate

```text
log H=O(s^4 log s).                                 (7.1)
```

This is finite and effective, but it is not `o(N_0)`.  Neither the local
residue height nor the generic global lattice bound proves the
subcritical-height condition needed later.  Compressing the local
certificates into a short global Bezout combination is a separate open
problem.

## 8. Reproduction

Run

```powershell
python computations/check_t4_h3_global_half_quadratic_primitive.py
```

The checker verifies exact nonuniform residue identities in fixed small
cases, the levelwise inequalities over a broad scalar table, the common
half-order endpoint denominators in small dimensions, and the report
status markers.  It constructs no large Smith matrix.
