# A Wronskian proof of positive-fraction presaturation

## 1. Statement

Retain the transformed Cartesian grid `(lambda_nu,mu_nu)` and the
directional jet relation

```text
partial_z^[b] h(lambda_nu,mu_nu)=0,
0<=b<=U.                                                   (1.1)
```

Assume `h` has `w`-degree `<n` and `z`-degree `d`.

### THEOREM 1.1

Over a characteristic-zero field, every nonzero `h` satisfying (1.1)
obeys

```text
d >= (n-1)(U+1-r)+(r-1)/2,                                (1.2)
```

where `r` is the tensor rank of `h` in
`K[z] tensor K[w]_<n`, equivalently the dimension of the span of its
coefficient polynomials in `z`.  In particular,

```text
d >= (n-1)(U+3/2-n).                                      (1.3)
```

whenever `U>=n-1`.

Thus for `U>=2n`, there is an absolute `c>0` such that no nonzero relation
exists with

```text
deg_z h < c U n.                                          (1.4)
```

For example any fixed `c<1/3` works uniformly for all sufficiently large
`n` under `U>=2n`.

## 2. The local Wronskian valuation

Write a minimal separated expression

```text
h(z,w)=sum_(j=1)^r q_j(z)f_j(w),                           (2.1)
```

where both the `q_j` and the `f_j` are linearly independent.  For a fixed
radial value `lambda`, let `E_lambda` be the span of the evaluation rows

```text
(f_1(mu),...,f_r(mu))                                     (2.2)
```

over all grid points with first coordinate `lambda`, and put
`rho_lambda=dim E_lambda`.

Condition (1.1) says that the first `U+1` Taylor coefficient vectors

```text
q^[0](lambda),...,q^[U](lambda)                            (2.3)
```

all lie in a fixed subspace of dimension `r-rho_lambda`.

### LEMMA 2.1

If `U+1>=r-rho_lambda`, then

```text
ord_lambda Wr(q_1,...,q_r)
 >= rho_lambda(U+1-r+rho_lambda).                         (2.4)
```

### Proof

The valuation of a Wronskian is the minimum sum of `r` independent Taylor
pivot orders minus `0+...+(r-1)`.  At most `r-rho_lambda` independent
pivots can occur among orders `0,...,U`.  Their smallest possible orders
are

```text
0,...,r-rho_lambda-1,                                    (2.5)
```

while the remaining `rho_lambda` pivots cannot occur before

```text
U+1,...,U+rho_lambda.                                    (2.6)
```

Subtracting `0+...+(r-1)` gives exactly (2.4). `square`

## 3. The simple-grid theorem supplies the missing total codimension

Consider the simple-value congruence module attached to the tangent
subspace `E=span(f_1,...,f_r)`.  Its local quotient dimension at `lambda`
is `rho_lambda`; hence its determinant degree is

```text
sum_lambda rho_lambda.                                   (3.1)
```

If this module had a nonzero vector relation of degree `<n-1`, equation
(2.1) would give a nonzero polynomial of `z`-degree `<n-1` and
`w`-degree `<n` vanishing on the simple transformed grid.  This is
excluded by Theorem 4.1 of note 258.  Therefore every one of its `r`
Forney indices is at least `n-1`, and

```text
sum_lambda rho_lambda >= r(n-1).                          (3.2)
```

This is the step that uses the Cartesian-grid coefficient-gap theorem; a
generic dimension count would not be uniform in the frame.

## 4. Proof of Theorem 1.1

Since the `q_j` are linearly independent and the characteristic is zero,
their Wronskian is nonzero.  Its degree satisfies

```text
deg Wr(q_1,...,q_r)
 <= sum_j deg q_j-r(r-1)/2
 <= r d-r(r-1)/2.                                        (4.1)
```

Summing Lemma 2.1 over all radial fibers, dropping the nonnegative
`rho_lambda^2` contribution, and using (3.2), gives

```text
r d-r(r-1)/2
 >= (U+1-r) sum_lambda rho_lambda
 >= (U+1-r)r(n-1).                                       (4.2)
```

Division by `r` proves (1.2).  For `1<=r<=n`, the right side of (1.2) is
decreasing in `r`; putting `r=n` gives (1.3). `square`

## 5. Consequence for the collision route

The minimal-envelope parameters in note 254 require

```text
n asymp L,          T=L^(3/2-o(1)),          U asymp L.   (5.1)
```

Their constant ratios were not fixed.  Choose, for example,

```text
U>=2n.                                                     (5.2)
```

Then Theorem 1.1 gives a relation-free radial range of order `L^2`, while
the required `T` is only `L^(3/2-o(1))`.  Hence the interpolation rank
needed for the full-row collision determinant follows with a power margin.

This removes the need to prove the sharp terminal claim
`delta_min>=N-1` in note 264.  That claim remains mathematically plausible
and is supported by the finite computations, but it is stronger than the
Schanuel route requires.

## 6. Remaining qualifications

1. The proof is geometric rank over characteristic zero.  It does not give
   the primitive arithmetic minor or its height.
2. The global section/Noether packet must permit the constant-ratio choice
   `U>=2n`; the parameter inequalities in note 254 must be rechecked with
   this choice rather than merely quoted asymptotically.
3. In dimensions above two, one may apply the argument after choosing one
   tangent polynomial coordinate and treating the remaining tangent packet
   as coefficients, but the resulting rank fraction and packet dimensions
   require a separate tensor audit.
