# Exact amplitude rectangle on the global hyperbola

## 1. From the triangle to a rectangle

Eliminate `R` from the global hyperbola by

```text
R=UV-1.                                         (1.1)
```

For an amplitude label `(e,r)`, define

```text
i=r+max(e,0),       j=r+max(-e,0).              (1.2)
```

Then `0<=i,j<=L`, and `(e,r)<->(i,j)` is a bijection between

```text
-L<=e<=L,       0<=r<=L-|e|                    (1.3)
```

and the full square `[0,L]^2`.

The exact amplitude functions of note 129 are

```text
U^e R^r=U^(i-j)(UV-1)^j       if i>=j,
V^(-e)R^r=V^(j-i)(UV-1)^i    if j>=i.           (1.4)
```

## 2. Integral unitriangularity

Expanding (1.4) gives, for `i>=j`,

```text
U^(i-j)(UV-1)^j
 =sum_(s=0)^j (-1)^(j-s) binom(j,s) U^(i-j+s)V^s.
                                                        (2.1)
```

Its top term is `U^iV^j`; the reflected formula has the same property.
Order the square by `min(i,j)` and then by `i-j`.

### THEOREM 2.1 -- GLOBAL AMPLITUDE-RECTANGLE BASIS

The functions (1.4) form an integral basis of

```text
span_Z {U^iV^j:0<=i,j<=L}.                      (2.2)
```

The change-of-basis determinant is `+1` or `-1`.  Its inverse is obtained
from

```text
(UV)^r=(1+R)^r.                                 (2.3)
```

### Proof

Formula (2.1) is triangular in the diagonal depth `min(i,j)` and has
diagonal coefficient one.  The labels (1.2) hit every square monomial
exactly once.  Therefore the matrix is integral unitriangular and (2.3)
gives its integral inverse.

This is the global-coordinate form of the Newton confluence in note 104.
It makes the full two-dimensional rectangle visible rather than treating
each angular diagonal separately.

## 3. Rectangle Koszul and duality

The finite amplitude module is now the ordinary complete intersection

```text
Z[U,V]/(U^(L+1),V^(L+1))                        (3.1)
```

as a filtered lattice.  It has the standard two-generator Koszul
resolution and perfect pairing

```text
<U^iV^j,U^(L-i)V^(L-j)>=1.                      (3.2)
```

Thus the triangle Cech description of note 149 and the rectangle Koszul
description are two integral bases of the same amplitude lattice.  The
rectangle version supplies the desired global gluing map explicitly, with
no denominator or 3-adic height loss.

## 4. What remains coupled

The complete column also contains

```text
tanh(a(UV-1)U/2)^k tanh(a(UV-1)V/2)^ell.        (4.1)
```

Therefore Theorem 2.1 does not make the full source a naive tensor product:
the spectral factors still depend on the product `UV`.  This is precisely
the coupling noted in note 125.

However, the amplitude part of `SPECTRAL-TORIC TENSOR COMPATIBILITY` is now
closed.  The remaining comparison is one filtered spectral statement:

### TARGET SPECTRAL-RECTANGLE TRIANGULARITY

After the unitriangular amplitude change (2.1), prove that the simultaneous
tanh gauge acts triangularly on the rectangle Koszul resolution and that
the selected terminal rows contain its standard monomial duals.  Note 142
proves this on the first Cartier page; notes 146--148 prove it on every
local boundary component.

## 5. Verification

The exact integer checker

```text
tools/verify-hyperbola-amplitude-rectangle.py    (5.1)
```

constructs (2.1), verifies the square leading labels, and computes the
determinant over the integers.
