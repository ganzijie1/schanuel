# T4 Hasse endpoint: the lcm derivation bridge

Date: 2026-11-27

## 0. Verdict

There is an exact source for the desired logarithmic depth
`floor(log_p T)`: on polynomials of degree at most `T`, one derivative is
obtained from forward differences by

```text
D=log(1+Delta)
 =sum_(k=1)^T (-1)^(k-1) Delta^k/k.                 (0.1)
```

Consequently `L_T=lcm(1,...,T)` clears the conversion, and
`v_p(L_T)=floor(log_p T)`.  This is rank-free and is exactly the size of the
extra term in `SaturatedLayerExchange`.

This does not yet prove the exchange lemma.  Farhi's theorem applies to
polynomials integer-valued on all of `Z`, so every translated difference in
(0.1) remains in the same lattice.  The T4 lattice imposes Hasse integrality
only on the finite window `E_-={0,...,B-1}`.  Terms `Delta^k f(a)` crossing
`B` are not owned by the old lattice; their saturated boundary class is the
quantity being estimated.  Johnson's shuffle theorem does apply to arbitrary
subsets, including finite sets.  However, its removed orderings compute the
characteristic sequence of the algebra in which all divided differences
through a fixed order are integral.  That is not the finite-window algebra in
which only the nodewise Hasse jets are integral.  Removed orderings can encode
repeated-node/confluent behavior, but simultaneously impose mixed divided
differences across distinct nodes.  Thus the source still does not compute the
finite-window saturated Hasse quotient.

Thus the literature supplies the correct one-logarithm operator but leaves
one precise compatibility statement open.

```text
TRUNCATED_LOG_DERIVATION_IDENTITY:                  PROVED
ONE_DERIVATIVE_COMMON_CLEARING:                     LCM_1_TO_T
ONE_DERIVATIVE_P_DEPTH:                             FLOOR_LOG_P_T
JOHNSON_REMOVED_ORDERING_RECURSION_ON_Z:            PROVED_IN_SOURCE
JOHNSON_FINITE_SET_SHUFFLE:                          PROVED_IN_SOURCE
REMOVED_ORDERING_ALGEBRA_EQUALS_NODEWISE_HASSE:      FALSE_IN_GENERAL
FINITE_WINDOW_STABLE_UNDER_FORWARD_DIFFERENCE:      FALSE
LCM_OPERATOR_DESCENDS_TO_SATURATED_ENDPOINT_QUOTIENT: OPEN
HASSE_SATURATED_LAYER_EXCHANGE_LOG_BOUND:           OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Exact operator identity

Let `tau f(x)=f(x+1)` and `Delta=tau-1`.  On `Poly_<=T`, `Delta^(T+1)=0`,
so the formal identity `log(tau)=log(1+Delta)` truncates and gives (0.1).
Since `tau=exp(D)` on polynomials, `log(tau)=D` exactly.  Multiplication by
`L_T` makes every coefficient `L_T/k` integral.  The exponent of its
`p`-part is

```text
v_p(L_T)=max_(1<=k<=T) v_p(k)=floor(log_p T).        (1.1)
```

Farhi proves that this clearing is optimal for the full integer-valued
polynomial module: testing on `binom(x,k)` at zero forces divisibility by
every `k<=T`.

The corresponding simultaneous clearing for all derivative orders is much
larger:

```text
lambda_T=product_(p prime) p^floor(T/p).             (1.2)
```

Therefore only a bridge using one derivation/difference comparison can fit
the residual budget.  Applying a common all-derivatives clearing would cost
linear `p`-depth and is unusable here.

## 2. Johnson's recursive supplier

For the algebra on all of `Z` whose divided differences through order `r`
are integer-valued, Johnson proves that the `r`-removed `p`-sequence obeys

```text
alpha_r(n)=alpha_r(floor(n/p))+floor(n/p)-r
            when n>=pr,                              (2.1)
```

and hence

```text
alpha_r(n)=sum_(i=1)^k floor(n/p^i)-kr,
k=floor(log_p(n/r)).                                 (2.2)
```

He also compares this with integer-valued finite differences and shows the
global characteristic discrepancy is at most `v_p(r!)`.  These formulas
explain both the factorial baseline and the appearance of logarithmic
recursion depth.  Proposition 2.2 in the same source gives the nondecreasing
residue-class shuffle for any subset, so finiteness alone is not the
obstruction.

The obstruction is the algebra being ordered.  An `r`-removed ordering gives
a basis for polynomials whose divided differences of every order at most `r`
are integral.  The T4 lattice asks only for nodewise Hasse integrality.  These
conditions differ already over `Z_2` on `E={0,2}`.  Put

```text
f(X)=(-X^3+3X^2)/4.
```

Then `f(0)=0`, `f(2)=1`, and `f'(0)=f'(2)=0`, so its value and first Hasse
jet are integral at both nodes.  But

```text
f[0,2]=(f(2)-f(0))/2=1/2
```

is not integral.  Thus the removed-ordering algebra is strictly smaller in
general.  Replacing the Hasse lattice by it would add unproved cross-node
conditions and can overestimate the endpoint depth.

The T4 endpoint problem has a different owner:

```text
Lambda_E(T+1)/(Lambda_E(T)+Z_p v_T(E)),              (2.3)
```

where `Lambda_E` is the saturation of a finite Hasse evaluation row
lattice.  Formula (2.1) cannot be asserted for (2.3) without proving that
the residue-class shuffle respects these saturated rank-one quotients.

## 3. The exact missing bridge

Write `Q_E(T)` for the rank-one quotient in (2.3).  A sufficient theorem is
a based map comparing the old and augmented quotients such that:

1. the factorial-quotient levels are carried by the removed-ordering
   recursion;
2. every remaining failure of residue-class shuffle is the image of one
   application of `D=log(1+Delta)`;
3. the induced cokernel exponent divides `L_T`.

Equivalently, the new interface is

```text
FiniteWindowSaturatedLogBridge(A,B,T,p):
 coker(Q_(E_-)(T) -> Q_(E_+)(T) after baseline)
 is killed by lcm(1,...,T).                          (3.1)
```

If (3.1) is proved, (1.1) gives

```text
alpha_(E_-)(T)-alpha_(E_+)(T)
 <=v_p(floor(T/B)!/floor(T/(B+1))!)+floor(log_p T),
```

which closes the small-prime weighted target.  At present (3.1) is open.
It must be proved on the saturated quotients; an identity on raw polynomial
rows is insufficient.

## 4. Why the full-set theorem cannot be restricted formally

The proof of Farhi's theorem uses that every `Delta^k f` is again
integer-valued on all integers.  On a finite window, `Delta^k f(a)` uses
`f(a+k)`.  Once `a+k>=B`, this exits `E_-`.  Even value integrality alone
shows the issue: a rational multiple of

```text
product_(j=0)^(B-1)(x-j)
```

vanishes on the old window but can have an arbitrary denominator at `B`.
The high-multiplicity Hasse hypotheses remove this elementary kernel, but
they do not make the forward-difference action preserve the old saturated
row quotient.  Establishing precisely that preservation up to (3.1) is the
remaining mathematical work.

## 5. Sources and reproduction

Primary sources:

- B. Farhi, *On the derivatives of the integer-valued polynomials*, 2018,
  arXiv:1810.07560, Theorem 2.1 and equation (2.2).
- K. Johnson, *Computing r-removed P-orderings and P-orderings of order h*,
  CIRM proceedings 2 (2010), Proposition 3.1, Proposition 3.2 and
  Corollary 3.16.

Run:

```powershell
python computations/check_t4_hasse_lcm_derivation_bridge.py
```

The checker proves the finite operator identity, optimal lcm depth, the
global removed-ordering formulas used above, and an explicit finite-window
escape.  It does not assert (3.1).
