# Constant-index bound from a fixed Groebner denominator

Date: 2026-11-26

## 1. Theorem

Let `p subset Q[X_1,...,X_n]` be one fixed proper prime.  Fix a monic normal-
form package over `Z[1/D_p]`.  Suppose every monomial of production degree at
most `T` reduces to the standard-monomial lattice with common denominator
dividing

```text
D_p^(c_p T+c_p).                                          (1.1)
```

Let `R_T` be the actual image of the integral labelled monomial lattice in
`Q[X]/p`, let `1_T` be its labelled constant, and let

```text
Sat_R(Z 1_T)=Z f_T,       1_T=kappa_T f_T.                (1.2)
```

Then

```text
kappa_T divides D_p^(c_p T+c_p),
log kappa_T <=(c_p T+c_p) log D_p.                        (1.3)
```

Indeed the normal form embeds every element of `R_T` in
`D_p^(-c_p T-c_p)` times the standard integral lattice.  Since `f_T` belongs
to `R_T` and lies on the rational constant line, its constant coordinate
`1/kappa_T` has denominator dividing (1.1), proving (1.3).

The hypothesis (1.1) is exactly the fixed-prime denominator statement already
supplied by the global saturated Groebner/Schreyer route: fixed polynomial
matrices and degree-`T` reduction paths require one `D_p^O_p(T)` clearing
factor.  No Hilbert-rank multiplier occurs in (1.3).

## 2. Roy-scale consequence

For the active parameter tuple

```text
T=N^(t_0+o(1)),       t_0=6/5,
u=27/20,
u-t_0=3/20>0.                                           (2.1)
```

The relation prime is fixed before `N`, so `D_p,c_p` are fixed constants.
Consequently

```text
log kappa_N=O_p(N^(6/5+o(1)))=o(N^(27/20)).              (2.2)
```

Thus non-primitivity of the labelled constant is a once-paid, subcritical
finite-place cost.  A proof may localize the constant line at `kappa_N` and
charge (2.2); it may not silently call the original constant primitive.

This closes the constant-index growth estimate after the actual finite
relation kernel has been emitted.  It does not emit the production/four-face
labels, control the complete Smith basis, construct the augmented endpoint,
or identify the weighted T2 metric.

## 3. Sharp family

For the prime

```text
p_m=(mU-1),       m>=2,
```

the degree-`T` image lattice is

```text
R_T=Z<1,m^(-1),...,m^(-T)>=m^(-T) Z.
```

With primitive generator `f_T=m^(-T)` one has

```text
1=m^T f_T,       kappa_T=m^T.                            (3.1)
```

Hence linear-in-`T` logarithmic growth cannot be improved in general.  It is
nevertheless strictly below the Roy exponent by (2.1).

Homogeneous linear primes `(aV-bU)` have `kappa_T=1`; the cost is caused by
affine arithmetic denominators, not by saturation itself.

## 4. Status

```text
finite constant index kappa_N                              COMPUTABLE;
kappa_T | D_p^O_p(T) for a fixed normal-form package       PROVED;
log kappa_N=o(N^u) on the active Roy tuple                 PROVED;
linear-in-T exponent is sharp                             PROVED;
uniform actual relation kernels and complete labels        OPEN;
full Smith-basis and lowering-transition height             OPEN;
same-object weighted T2 metric                              OPEN;
CRC-1 / Gate I                                              OPEN;
Schanuel                                              NOT CLAIMED.
```

Run

```text
python computations/check_constant_index_grobner_denominator_bound.py
```

for the exact exponent comparison and the sharp family through degree 20.

