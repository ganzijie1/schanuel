# Kummer--CommonRoy q=2 rank compatibility audit

Date: 2026-11-27

## 1. Exact finite criterion

Let `R: Z^12 -> Z^10` be the primitive active coefficient map of the
CommonRoy q=2 Walsh window.  In its certified HNF coordinates,

```text
Rz=(z0-z9,z1-z10,z2,z3,z4,z5,z6,z7,z8,z11).
```

Its reduction `R_2` over `F_2` has rank ten and

```text
ker R_2=<e0+e9,e1+e10>.                              (1.1)
```

Now choose twelve algebraic labels `beta_j in K^x` and let

```text
kappa_2:F_2^12 -> K^x/(K^x)^2,
          z |-> product_j beta_j^(z_j) mod squares.  (1.2)
```

The CommonRoy Walsh tests can be identified with the Kummer square-class
tests without changing their kernel if and only if

```text
ker kappa_2=ker R_2.                                 (1.3)
```

Equivalently, `beta_0 beta_9` and `beta_1 beta_10` are squares and the ten
square classes represented by

```text
beta_0,beta_1,beta_2,...,beta_8,beta_11
```

are linearly independent over `F_2`.  Under this condition there is a unique
linear isomorphism from `im R_2` to `im kappa_2` carrying every CommonRoy
source label to its Kummer class.  This is the exact finite label map missing
from the earlier group-ring audit.

```text
COMMONROY MOD-2 ACTIVE RANK                         10 EXACT
COMMONROY MOD-2 FALSE KERNEL                        rank 2 EXACT
KUMMER IDENTIFICATION CRITERION                     ker kappa_2 = ker R_2
UNIVERSAL IDENTIFICATION FOR ARBITRARY LABELS       FALSE
```

## 2. Fixed-rank obstruction

If all `beta_j` are monomials in an input tuple
`a_1,...,a_s`, then the image of (1.2) has dimension at most the dimension of
the square-class span of the `a_i`, hence at most `s`.  Therefore (1.3) is
impossible whenever that span has dimension below ten.  In particular, the
fixed ten-mode CommonRoy packet cannot be a universal label-sensitive Kummer
realization for tuples of size `s<10`.

Even when `s>=10`, multiplicative independence over `Z` does not by itself
assert the required square-class rank for an arbitrarily prescribed twelve
labels.  The rank-ten condition must be proved for the actual labels emitted
by the relation packet.

Adding ten independent auxiliary primes can force rank ten, but those primes
are label-independent.  Without a based return map proving that their
Kummer rows descend to the original `a_i`, they repair only the abstract
finite rank and violate the same-object contract.

## 3. Adaptive repair

The valid interface must be rank-adaptive.  Put

```text
r_K=dim_F2 span([a_1],...,[a_s]) in K^x/(K^x)^2.
```

A label-sensitive finite packet may use an `r_K`-dimensional Kummer character
window and then add label-independent directions only as a separately owned
metric completion.  Those completion directions cannot be credited with
finite Kummer gain.  To consume the existing ten-mode CommonRoy block it must
provide one of:

1. an actual rank-ten label packet satisfying (1.3); or
2. a based factorization of the ten-mode map through the `r_K`-dimensional
   Kummer quotient, with the complementary kernel and every denominator paid;
   or
3. a redesigned CommonRoy active window whose rank is `r_K`.

The first option is restricted, and the second and third are open.

## 4. Consequence for the bridge

`LabelledKummerCommonRoyBridge` must therefore include the square-class map,
its exact kernel, and a based comparison with `R_2`.  Merely observing that
both sides use elementary order-two characters is insufficient.

```text
RESTRICTED RANK-TEN KUMMER/WALSH LABEL MAP           EXACT CRITERION
ARBITRARY-RANK BASED FACTORIZATION                   OPEN
ADAPTIVE COMMONROY WINDOW                            OPEN
POSITIVE THETA/DWORK NET GAIN                        OPEN
GATE I / SCHANUEL                                    OPEN
```

This is a finite linear-algebra theorem and obstruction.  It does not claim
that a rank-ten label packet has the needed archimedean Gram, multiplicity
gain or height contradiction.

## Reproduction

```powershell
python computations/check_kummer_commonroy_q2_rank_compatibility.py
```
