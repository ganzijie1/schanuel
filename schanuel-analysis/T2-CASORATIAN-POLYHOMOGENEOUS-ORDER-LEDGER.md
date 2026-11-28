# T2 Casoratian polyhomogeneous order ledger

Date: 2026-11-26

## 1. Result

This note propagates a candidate entrywise order table through the exact
four-difference Casoratian.  It proves two conditional symbolic facts:

```text
1. A pure Laurent model starts no earlier than B^(-26).
2. A logarithmic polyhomogeneous model has tropical order B^(-23).
```

Therefore a genuine nonzero `B^(-25)` leading term cannot arise from the
pure Laurent model.  In the logarithmic model it requires the complete
exterior coefficients at orders `B^(-23)` and `B^(-24)` to vanish before a
nonzero order-25 coefficient appears.

The actual entrywise expansion of `A_B` has not yet been derived from the
nonlocal fundamental gauge.  Hence the order ledger is a rigorous
conditional calculation and an exact description of the missing work, not
an all-`B` asymptotic theorem.

Current status:
`ORDER LEDGER PROVED CONDITIONALLY; ACTUAL EXPANSION OPEN`.

## 2. Candidate graph weights

In the `(0,1)` chart write

```text
R_B=L_B[:,{0,1}]^(-1)L_B=[I_2 A_B].
```

For graph columns corresponding to ambient columns `2,...,9`, the candidate
base powers are

```text
q=(-2,-1,-1,-1,-1,-1,-1,-3),

A_B[0,c] = B^(q_c)     times a slowly varying factor,
A_B[1,c] = B^(q_c+2)   times a slowly varying factor.       (1)
```

Exact rational values at `B=63,64,79,80`, after division by these powers,
all lie strictly between `1/10` and `25`.  Several normalized entries grow
slowly rather than stabilizing.  For example the second-row first graph
coordinate grows from about `7.2` to `9.1`, while several second-row middle
coordinates divided by `B` track multiples of `log B` more closely than
constants.

Thus (1) is a finite order diagnostic.  It is compatible with logarithmic
coefficients and does not prove an asymptotic expansion or even boundedness
of the normalized factors.

## 3. Exact finite-difference rule

For integer `k>=1`, step-two forward difference gives formally

```text
Delta^k B^p
 =2^k (p)_(k) B^(p-k) + O(B^(p-k-1)),                (2)
```

where `(p)_(k)=p(p-1)...(p-k+1)`.  The checker proves (2) symbolically for
`k=1,...,4` by expanding

```text
sum_(j=0)^k (-1)^(k-j) binom(k,j)(1+2j/B)^p.
```

When `p` is one of `0,...,k-1`, the leading monomial is annihilated exactly.
For a pure Laurent series one must advance to the first lower power whose
falling factorial is nonzero.  A term `B^p log B`, by contrast, survives at
order `B^(p-k)` even at these polynomial resonances.

## 4. Pure Laurent ledger

Order rows as

```text
Delta row0, Delta row1, ..., Delta^4 row0, Delta^4 row1.
```

Using (1)--(2), the first generic `1/B` valuations for a pure Laurent model
are

```text
3 2 2 2 2 2 2 4
2 0 0 0 0 0 0 2
4 3 3 3 3 3 3 5
3 3 3 3 3 3 3 3
5 4 4 4 4 4 4 6
4 4 4 4 4 4 4 4
6 5 5 5 5 5 5 7
5 5 5 5 5 5 5 5.                                  (3)
```

The exact tropical determinant of (3) is `26`; 4320 permutations attain
the minimum.  Coefficient cancellation can only increase this valuation.
Consequently, under the weight ledger (1), a pure Laurent expansion cannot
have a nonzero `B^(-25)` determinant coefficient.

This is a strict conditional no-go.  It does not establish that the actual
entries possess pure Laurent expansions; the finite data in fact suggest
that they do not.

## 5. Logarithmic ledger

Allow terms `B^p log B` at the candidate base powers.  Their valuation after
`k` differences is simply `k-p`, including at polynomial resonances.  The
ledger becomes

```text
3 2 2 2 2 2 2 4
1 0 0 0 0 0 0 2
4 3 3 3 3 3 3 5
2 1 1 1 1 1 1 3
5 4 4 4 4 4 4 6
3 2 2 2 2 2 2 4
6 5 5 5 5 5 5 7
4 3 3 3 3 3 3 5.                                  (4)
```

Every one of the `8!` determinant permutations in (4) has total valuation
`23`.  Hence the determinant has the formal shape

```text
B^(-23) P_23(log B)
+B^(-24) P_24(log B)
+B^(-25) P_25(log B)+... .                          (5)
```

The observed effective power `25` can be promoted only after proving the
two polynomial identities

```text
P_23=0,     P_24=0,                                  (6)
```

and then proving that `P_25` has the required eventual parity sign and a
controlled remainder.  Numerical smallness cannot replace (6), because all
40320 order-23 permutation terms are eligible to cancel.

## 6. Exact obstruction in the current toolchain

The fundamental matrix is defined by a product whose length grows with `B`:

```text
F_B=R(d-1,e_(d-1))...R(2,e_2)E_B.
```

The zero-curvature identity trivializes transport between already formed
`F_B`, but it does not supply a fixed-order rational recurrence for the
entries of `L_B=K_BF_B`.  Existing rational-splitting results also show that
the relevant moving extensions cannot be replaced by one rational invariant
splitting.

The missing input is therefore a parity-specific summation theorem for this
growing nonautonomous product:

```text
A_B[r,c]=B^p sum_(n=0)^N sum_(ell=0)^d
           a_(r,c,n,ell) (log B)^ell B^(-n)
           + explicit remainder.                    (7)
```

It must reach far enough to compute (6) and `P_25`.  A formal expansion of
individual local steps is insufficient unless its accumulated remainder is
uniform through the growing chain.

This is the exact present obstacle, not lack of additional integer samples.

## 7. Separate central gate

All calculations above are conditional on legality of the `(0,1)` chart.
They concern the difference determinant in the five-plane Casoratian.
`rank(L_B J) remains independent`: it allows any of six first-four-column
minors, whereas this chart uses one particular minor.  Neither (3), (4), nor
a future proof of (6) establishes the central rank statement.

## 8. Evidence boundary

Proved symbolically:

```text
the monomial difference rule through order four;
the pure-Laurent valuation matrix and tropical order 26;
the logarithmic valuation matrix and tropical order 23;
the necessity of both cancellations (6) for an order-25 leading term.
```

Checked only at finite exact rational parameters:

```text
compatibility of the candidate base powers at B=63,64,79,80;
the previously recorded signs and B^25-scaled determinant values.
```

Not proved:

```text
the actual polyhomogeneous expansion (7);
either cancellation in (6);
a nonzero order-25 coefficient or its sign;
eventual chart legality;
det mathcal L_B != 0 or rank(L_BJ)=2 for all B.
```

## 9. Reproduction

Run

```text
python computations/check_t2_casoratian_asymptotic_order_ledger.py --deep
```
