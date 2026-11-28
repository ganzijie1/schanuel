# Schanuel active frontier

Date: 2026-11-28

## 0. Status

Schanuel's conjecture is not proved.  The current program has a reproducible
Roy-smallness source, several exact integral and metric reductions, and a
numerically viable exterior-power ledger.  It still lacks a theorem that
returns the same primitive exterior section through the literal relation
endpoint with subcritical contact height.

The present status should therefore be read as

```text
SOURCE OF MANY INDEPENDENT ROY-SMALL POLYNOMIALS:       PROVED
RANK-r ARCHIMEDEAN DETERMINANT GAIN:                    PROVED
LARGE MULTIPLIER CUTOFF IMPLIES SHORT RETURN:           FALSE
SATURATION PLUS ORDINARY SIEGEL IMPLIES SHORT RETURN:   FALSE
EXTERIOR POWER AUTOMATICALLY AMORTIZES CONTACT:         FALSE
SHARED-CONTACT EXTERIOR LEDGER:                         NUMERICALLY VIABLE
JOINT ALTERNATING CONTACT RETURN:                       OPEN
SAME-OBJECT ADELIC CLOSURE:                             OPEN
SCHANUEL PROVED:                                        FALSE
```

## 1. Exact remaining object

For independent Roy-small auxiliary polynomials

```text
P_1,...,P_r,                  r=N^(3/5+o(1)),
```

the complete raw evaluation map has a nonzero adaptive minor satisfying

```text
-log |det E_I(P_1,...,P_r)|
 >=r N^(27/20+o(1))-O(r log r).                       (1.1)
```

The leading analytic exponent is therefore `39/20`.  To use (1.1), one must
construct one primitive determinant section on the literal relation/Hasse/
four-face endpoint and prove a shared-plus-linear upper bound

```text
log Cost_N
 <=N^(38/25+o(1))+r N^(c+o(1)),       c<27/20.        (1.2)
```

All terms must belong to that same section: prescribed-row survival, finite
Smith content, curve normal form, contact divisor, T4 return, T2 metric, and
the distinguished Roy pairing.  Primitive content may be charged only once.

The minimal theorem package is called `JointAlternatingContactReturn`.
It consists of:

1. a fixed production/Hasse row set with nonzero exterior pairing on the
   selected Roy-small subspace;
2. survival of that primitive exterior through the literal T4 relation
   quotient;
3. a contact bound of the form (1.2), rather than one `AB/K` charge for each
   auxiliary direction;
4. a based comparison with the actual weighted T2 determinant line;
5. a product-formula comparison on this one integral metrized object.

## 2. Why this is the frontier

Three tempting substitutes are now excluded by exact counterexamples.

First, a saturated kernel does not make a nonzero return short.  Chain
matrices can have unit determinantal divisor and arbitrary return height;
the relevant quantity is a relative last minimum, not the ordinary first
minimum controlled by Siegel's lemma.

Second, increasing the multiplier cutoff crosses the Bezout degree threshold
but not the Bezout height threshold.  The same-polynomial adjacent-jet model

```text
q_1=1-HV,       q_2=V^d
```

has adjacent index one for every sufficiently large cutoff while its quotient
covolume remains `Theta(H^d)`.  At the active scale this is `N^(2.2)` in the
logarithm.

Third, exterior independence alone does not share contact.  A block-diagonal
direct sum has nonzero top exterior but raises the scalar contact divisor to
its `r`-th power.  Hence a positive theorem must exploit a special correlation
among the actual common Roy sampling operator and the chosen auxiliary
subspace; sharing a curve or merely using independent small vectors is not
enough.

## 3. Numerical margin

On the CommonRoy schedule

```text
t0=6/5, t1=3/5, kappa=32/25, u=27/20, r=N^(3/5+o(1)),
```

the exponent ledger is

| term | exponent |
|---|---:|
| rank-r Roy gain | `39/20` |
| shared contact | `38/25` |
| coefficient exterior | `8/5` |
| per-column structural height | `47/25` |
| normal/readout cost | `6/5` |

The largest known positive cost is `47/25`, leaving margin `7/100`.  This is
a conditional budget, not evidence that the shared-contact theorem is true.

## 4. Research assessment

The archive is substantially further than a list of analogies: the active
claim has an exact integral object, a closure inequality, a parameter ledger,
and sharp counterexamples to several broader false versions.  It is not close
in the theorem-completeness sense, because `JointAlternatingContactReturn`
contains the central new arithmetic statement rather than a routine technical
lemma.

A reasonable internal assessment is:

```text
METHODOLOGY / DIAGNOSTIC TOOLCHAIN MATURITY:   about 70 percent
CURRENT PROOF-CHAIN COMPLETENESS:              about 25--35 percent
SUBJECTIVE CHANCE THIS CURRENT ROUTE CLOSES:   about 8--20 percent
```

These percentages are not statistical estimates.  They are planning numbers
that reflect a viable exponent window but one genuinely new same-object
height theorem.  Discovery of a counterexample to shared contact would lower
the route probability sharply; a proved prescribed-row rank theorem plus a
shared contact bound would raise it sharply.

## 5. Immediate decision tests

The next work should answer, in order:

1. Does the fixed literal production/Hasse map have rank more than the
   codimension of the Roy-small subspace by at least `N^(3/5+o(1))`?
2. Can the joint contact divisor be bounded before exteriorization by a
   bounded-rank common subresultant or mapping-cone object?
3. Does that bound survive primitive normalization and the actual T4/T2
   comparison without changing the metric or the row labels?

A negative answer to either of the first two questions ends the present
exterior route.  A positive answer to both makes the product-formula closure
the next exact gate.
