# Multiplicity polynomial to corner-weight bridge audit

Date: 2026-11-28

## 0. Verdict

The explicit multiplicity polynomial does give an exact bridge to the corner
weight, but the presently proved constants do not close it.  If

```text
c_*=A^t(AA^t)^(-1)b,       ||c_*||^2=b^t(AA^t)^(-1)b=K_s(s,s),
w_s=(c_*)_corner,
```

then every polynomial `p` of degree `<floor(s^2/2)` satisfies

```text
|w_s-p(s)/p_corner| <= sqrt(K_s(s,s)) rho_s,         (0.1)

rho_s^2=sum_other |p^(r)(j)/p_corner|^2.             (0.2)
```

For the explicit multiplicity polynomial, `p(s)/p_corner` is positive and
has logarithm `O(s log s)`.  Thus a strict exponent gap between the jet ratio
and `sqrt(K_s(s,s))` would prove both positivity and
`log(1/w_s)=o(s^2)`.

The available multiplicity theorem supplies only

```text
rho_s <= exp(-0.1 s^2+O(s log s)).                   (0.3)
```

The proposed complementary estimate
`sqrt(K_s(s,s))<=exp((0.1-epsilon)s^2)` is not supported: exact arithmetic
already gives `log sqrt(K_s(s,s))/s^2>0.1` at `s=9,...,12`.  At `s=9` the
strict rational comparison with `611/500>exp(1/5)` proves

```text
K_9(s,s)>(611/500)^(9^2)>exp(0.2*9^2).              (0.4)
```

Consequently the current `0.1` potential gap and this norm estimate cannot
be combined.  This does not disprove a different multiplicity density with
a larger gap, nor an asymptotic cancellation estimate sharper than
Cauchy--Schwarz.

```text
MULTIPLICITY_TO_WEIGHT_BRIDGE_IDENTITY:             PROVED
MULTIPLICITY_ENDPOINT_RATIO_LOG_O_SLOGS:            PROVED
MINIMUM_ENERGY_NORM_EXP_POINT_ONE_MINUS_EPS_S2:     FALSE_AS_FINITE_UNIFORM_BOUND
CURRENT_POINT_ONE_GAP_CLOSES_WEIGHT_BRIDGE:         NOT_PROVED
CENTRAL_BINOMIAL_ALL_S:                             OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Exact bridge

The minimum-norm Hermite representation gives, for every polynomial of
degree below the cutoff,

```text
p(s)=sum_(j,r) c_(j,r) p^(r)(j)
    =w_s p_corner+sum_other c_(j,r)p^(r)(j).         (1.1)
```

Divide by the nonzero corner derivative and apply Cauchy--Schwarz.  Since
deleting the corner coordinate only decreases the coefficient norm,

```text
|p(s)/p_corner-w_s|
 <=||c_other||_2 rho_s
 <=sqrt(b^t(AA^t)^(-1)b) rho_s.                     (1.2)
```

No sign or asymptotic assumption enters (1.1)-(1.2).

## 2. Size and sign of the main term

For the multiplicity polynomial

```text
p(x)=product_j (x-j)^(m_j),       m_(s-1)=s-1,
```

one has exactly

```text
p(s)/p_corner
 =1/(s-1)! product_(j<s-1)
   ((s-j)/(s-1-j))^(m_j)>0.                         (2.1)
```

All full multiplicities are `s`, with at most one parity-correction
multiplicity at most `s`.  Since

```text
product_(j=0)^(s-2) (s-j)/(s-1-j)=s,               (2.2)
```

the product over any selected subset lies between `1` and `s`; the possible
partial site costs at most another factor `s^s`.  Together with Stirling's
elementary bounds for `(s-1)!`, this proves

```text
|log(p(s)/p_corner)|=O(s log s).                    (2.3)
```

Therefore, if for some fixed `gamma>kappa>=0`

```text
rho_s<=exp(-gamma s^2+O(s log s)),
sqrt(K_s(s,s))<=exp(kappa s^2+O(s log s)),           (2.4)
```

then (1.2)-(2.3) imply

```text
w_s=(p(s)/p_corner)(1+exp(-(gamma-kappa)s^2
                           +O(s log s)))>0,
log(1/w_s)=O(s log s)=o(s^2).                       (2.5)
```

This is a proved conditional bridge.  The strict inequality
`gamma>kappa` is indispensable for the present Cauchy--Schwarz route.

## 3. Exact minimum-energy data

The following values are logarithms of exact rational energies, rounded only
for display:

| `s` | `log sqrt(K_s(s,s))/s^2` |
|---:|---:|
| 4 | 0.026394164914 |
| 5 | 0.018908532785 |
| 6 | 0.036215839935 |
| 7 | 0.065918377660 |
| 8 | 0.092836844079 |
| 9 | 0.100323094431 |
| 10 | 0.105828478580 |
| 11 | 0.109413052546 |
| 12 | 0.114327364566 |

This finite table is not an asymptotic lower bound.  It does rigorously
refute use of `exp((0.1-epsilon)s^2)` as a uniform finite estimate beginning
at small `s`, and shows that even the coefficient `0.1` has already been
crossed.  The observed trend is consistent with an exponent near or above
the actual continuum gap `0.1094...`, but no limiting exponent is claimed.

## 4. Consequences for the two current routes

The multiplicity bridge can still be closed in either of two ways:

1. optimize the zero-density potential so its rigorous corner gap exceeds
   an independently proved upper exponent for `sqrt(K_s(s,s))`;
2. replace global Cauchy--Schwarz by a signed or reflection-block estimate
   for the actual correlation with the non-corner jet vector.

The central-binomial target remains separate:

```text
w_s>=1/binom(s,floor(s/2)).                          (4.1)
```

It is exactly verified only for `2<=s<=14`.  The stronger even/odd block
bounds are exactly verified only for `3<=s<=14`.  Neither is an all-`s`
theorem.  If (4.1) were proved, it would directly give
`log(1/w_s)<=s log 2=o(s^2)` without using (0.1).

## 5. Reproduction

Run

```powershell
python computations/check_t4_h3_corner_multiplicity_weight_bridge.py
```

The checker verifies the exact minimum-energy values through `s=12`, the
rational strict countercomparison (0.4), and the exact identity and squared
Cauchy--Schwarz bound for representative multiplicity polynomials.

