# Stepanov multiplicity versus the real exponential Chebyshev system

## 0. Verdict

Stepanov's architecture is relevant, but its classical finite-field gain
does not transfer automatically to the active characteristic-zero
exponential-polynomial space.  Put

```text
V_(A,B)=span_R {x^i/i! exp(jx):0<=i<=A,0<=j<=B},
D=(A+1)(B+1).                                        (0.1)
```

Every nonzero member of `V_(A,B)` has at most `D-1` real zeros counted with
multiplicity.  More strongly, ordinary jet conditions at distinct real
points are independent whenever their total multiplicity is at most `D`.
Thus naive auxiliary-function dimension and Stepanov zero counting meet at
exactly the same threshold.  There is no characteristic-zero multiplicity
surplus to spend.

The transferable target is narrower: a theta construction must prove a
rank compression for arithmetic divisibility conditions while retaining a
single Roy-height owner.  It cannot reinterpret the resulting valuations as
additional geometric zero multiplicity of the same exponential polynomial.

## 1. The classical Stepanov ledger

The method constructs a nonzero auxiliary function in a space of dimension
`D_aux`, forces order at least `M` at every point of a set `S`, and then uses
a degree or pole-divisor bound `L`:

```text
rank(forced jet conditions)<D_aux,                   (1.1)
M |S| <= L.                                          (1.2)
```

The method gains only when algebraic structure makes the left side of
(1.1) cheaper than the geometric multiplicity charged in (1.2).  Over a
finite field, Frobenius identities, equations such as `x^t=1` on a
multiplicative subgroup, and Hasse derivatives provide exactly such a
compression.  The degree/pole count then remains honest.

This feature, rather than the words "auxiliary polynomial", is the part
that must be reproduced for Schanuel.

## 2. Exact real zero bound

### Theorem 2.1

If `0<=lambda_0<...<lambda_B` are real and

```text
f(x)=sum_(j=0)^B p_j(x) exp(lambda_j x),
deg p_j<=A,                                           (2.1)
```

then a nonzero `f` has at most `(A+1)(B+1)-1` real
zeros, counted with multiplicity.

### Proof

Induct on `B`.  For `B=0`, divide by the nowhere-zero exponential and use
the polynomial zero bound.  For `B>0`, set

```text
g(x)=exp(-lambda_B x) f(x).                           (2.2)
```

Applying `D_x^(A+1)` kills `p_B`.  The remaining function has `B`
exponential blocks with polynomial degrees at most `A`.  Repeated Rolle,
with multiplicities, gives

```text
Z_R(g)<=Z_R(D_x^(A+1)g)+(A+1),                       (2.3)
```

unless the derivative vanishes identically, in which case `g` is a
polynomial of degree at most `A` and the result is immediate.  Induction
then yields

```text
Z_R(f)=Z_R(g)<=B(A+1)-1+(A+1)=D-1.                  (2.4)
```

This is the extended complete Chebyshev property of the real exponential
polynomial system.

### Corollary 2.2

Let `x_1,...,x_s` be distinct real points and let `m_r>=1` with
`M=sum_r m_r<=D`.  The Hermite jet map

```text
V_(A,B) -> direct_sum_r R^(m_r),
f |-> (f^(h)(x_r))_(0<=h<m_r)                        (2.5)
```

has rank `M`.

Indeed, extend the conditions to total multiplicity `D`.  A singular
square interpolation matrix would give a nonzero `f` with at least `D`
real zeros counted with multiplicity, contradicting Theorem 2.1.  Every
subset of its rows is independent.

## 3. Consequence for the current theta proposal

At the active parameters, `D=(A+1)(B+1)` is the literal coefficient-space
dimension.  If theta levels were claimed to produce ordinary exact zeros of
one `P(x,exp x)` at distinct real nodes, Corollary 2.2 says that the imposed
conditions cost one dimension per unit of multiplicity until the entire
space is exhausted.  The terminal zero count charges the same units.  This
is a tautological Stepanov ledger, not an amplification.

Accordingly:

```text
THETA_SIMULATED_MULTIPLICITY_IS_GEOMETRIC: FALSE.     (3.1)
```

The already identified interpretation as a chain of local arithmetic
valuations is the only viable one.  A useful Stepanov analogue must supply
a strict arithmetic compression ratio

```text
kappa_arith
 = rank(actual same-map divisibility constraints)
   / total terminal valuation charged
 <1                                                   (3.2)
```

with a uniform margin, while the coefficient height, mod-16 mark, local
divisibility and terminal product-formula consumer remain attached to the
same map.  Bost's all-quotient inequality is a natural compiler for such a
family, but neither Stepanov nor the Chebyshev theorem supplies (3.2).

## 4. Where group-variety zero estimates enter

Wuestholz's multiplicity estimates and the Masser--Wuestholz/Philippon
zero-estimate framework are the characteristic-zero relatives of the
Stepanov endpoint.  They say that excessive multiplicity on a commutative
algebraic group forces an algebraic subgroup obstruction.  For
`G_a x G_m`, this is useful for classifying degeneracy and for proving
nonvanishing of auxiliary functions.

It does not prove Schanuel's conjecture.  The missing statement is not a
zero estimate for one auxiliary polynomial: it is the construction of an
arithmetically compressed, Roy-small, marked family on every relevant
quotient.  The analytic subgroup theorem controls linear/one-parameter
subgroup degeneracy, whereas Schanuel asks for the full transcendence-degree
lower bound for arbitrary tuples.

## 5. New callable interface

The exact useful Stepanov-style target is:

```text
ArithmeticStepanovCompression(N):
  construct one actual family of theta/divisibility observations with
  terminal valuation V_N and independent-condition rank R_N;
  prove R_N <= (1-epsilon)V_N for fixed epsilon>0;
  prove its Roy height, denominators, mod-16 mark and all-HN quotient
  detection on the same maps;
  exclude algebraic-subgroup degeneracy by a group-variety zero estimate.
                                                               (5.1)
```

Without the strict inequality, Stepanov only repackages the existing
Hermite--Pade dimension count.  With it, the method could provide the
single-level net gain required before a multilevel theta cascade is valid.

## 6. Exact audit

The checker verifies, for bounded exact examples, the full confluent
Wronskian determinant, ranks of arbitrary real rational-node Hermite jet
conditions up to dimension `D`, and the equality of the naive construction
and zero-count thresholds.

```powershell
python computations/check_stepanov_exponential_chebyshev_schanuel.py
```

## 7. Status

```text
REAL_EXPONENTIAL_CHEBYSHEV_ZERO_BOUND:               PROVED
REAL_HERMITE_JET_CONDITIONS_FULL_RANK_TO_D:          PROVED
NAIVE_STEPANOV_MULTIPLICITY_SURPLUS_IN_CHAR_ZERO:    NONE
FINITE_FIELD_FROBENIUS_COMPRESSION_TRANSFERS:        FALSE
THETA_SIMULATED_MULTIPLICITY_IS_GEOMETRIC:           FALSE
ARITHMETIC_STEPANOV_COMPRESSION:                     OPEN
STEPANOV_SUPPLIES_ALL_HN_QUOTIENT_SLOPE:             FALSE
SCHANUEL_PROVED:                                     FALSE
```

## References

1. E. Bombieri, *Counting points on curves over finite fields (d'apres
   Stepanov)*, Seminaire Bourbaki 1972/73, no. 430:
   https://www.numdam.org/item/SB_1972-1973__15__234_0.pdf
2. G. Wuestholz, *Multiplicity estimates on group varieties*, Annals of
   Mathematics 129 (1989), 471--500:
   https://annals.math.princeton.edu/1989/129-3/p02
3. Yu. V. Nesterenko, *Measures of algebraic independence of numbers and
   functions*, Asterisque 147--148 (1987), 141--149:
   https://www.numdam.org/article/AST_1987__147-148__141_0.pdf

The finite-field references provide the architecture; the characteristic-
zero Chebyshev theorem and its consequence above are proved directly.
