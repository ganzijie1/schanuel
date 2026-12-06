# Arithmetic audit of the Hermite root retraction

## 1. Hensel-block expansion

Let `F(z)=product_(a in S)(z-a)` and let `delta_U=z-R_U` be defined in
note 261.  Since `delta_U` vanishes on `S`, it has a unique expansion
modulo `F^(U+1)` of the form

```text
delta_U=sum_(j=1)^U A_j(z)F(z)^j,          deg A_j<n.      (1.1)
```

The coefficients are obtained recursively by inverting the Taylor series
of `F(a+u)` at every root.  In particular

```text
A_1(a)=1/F'(a).                                           (1.2)
```

Thus the separated transverse parameter of note 261 already has the
`U`-layer Newton staircase anticipated in notes 257 and 260.  No
two-dimensional CRT is needed.

## 2. Exact small computations

For centered grids of size three one obtains

```text
R_1(z)=-z^3(3z^2-5)/2,
R_2(z)= z^3(15z^4-42z^2+35)/8.                            (2.1)
```

For grids `S={0,...,n-1}`, expansion in the binomial basis

```text
R_U(z)=sum_k c_k binom(z,k)                                (2.2)
```

gave the following exact denominator test:

```text
n=3, U=1,2,3: all c_k integral;
n=5, U=1,2:   all c_k integral;
n=5, U=3:     denominators divide 12;
n=7, U=1:     all c_k integral;
n=7, U=2:     denominators divide 5;
n=7, U=3:     denominators divide 15.                     (2.3)
```

These are symbolic rational computations, not floating-point tests.

## 3. Correction to the universal-ring target

The data disprove the naive expectation that the root retraction is always
integral in the ordinary binomial basis after inverting only a fixed set of
small primes.  Consequently the coefficient ring in equation (1.1) of
note 257 is too optimistic if interpreted literally for unbounded `U,V`.

The appropriate replacement is a divided-power/Newton lattice with
prime-by-prime valuation control.  The needed statement is not that every
transition coefficient is integral, but that its total denominator obeys

```text
sum_p v_p(denominator) log p = O(U n log n),               (3.1)
```

and that this cost occurs once per grid layer rather than once per entry of
the final collision determinant.

## 4. Revised arithmetic target

Use (1.1) and Legendre estimates for the consecutive-grid values

```text
F'(a)=(-1)^(n-1-a)a!(n-1-a)!                              (4.1)
```

to prove:

1. the common denominator of each `A_j` in the divided Newton lattice has
   logarithm `O(j n log n)`;
2. the layer exact sequence of note 262 charges these denominators through
   its determinant line only once; and
3. after primitive saturation, no `log n` factor multiplies the quadratic
   collision scale `D T^2`.

Item 3, rather than literal unit-ideal splitting over a fixed localization,
is the arithmetic assertion actually required by note 254.

## 5. Audit boundary

The geometric degree construction in note 261 is proved.  The valuation
bound (3.1) is strongly suggested by (1.2), factorial valuations, and the
small exact computations, but the determinant-line accounting in item 4.2
has not yet been proved.  It must not be replaced by a coefficientwise
height bound, which would repeat the same denominator far too many times.
