# T4 selected-prime derivative-conormal product-formula audit

Date: 2026-11-27

## 0. Verdict

Let `p>T` be one of the selected primes, put `c=p+1`, and let
`0<=h<=A`.  For the derivative conormal in
`T4-DERIVATIVE-TOPCONORMAL-MULTIPLICITY-AUDIT.md`, the exact finite statement
is

```text
p^(T-h) | gamma_(p+1,h)(P),
gamma_(p+1,h)(P)=a_(p+1,T) dot R_(p+1)(D^hP).         (0.1)
```

The selected-level rank theorem supplies a pair `(P,p,h)` for which this
integer is nonzero.  It does not supply the Archimedean upper bound needed
to contradict (0.1).

The former clearing `L_T^A` is unnecessarily large.  The exact coefficient
formula

```text
[X^r] log(1+X)^i=i! s(r,i)/r!                        (0.2)
```

shows that the single factorial `C_T=(T-1)!` clears every row `0<=i<T`.
Thus the raw clearing cost is `log C_T=T log T+O(T)`, not `Theta(AT)`.
This improvement is genuine but does not close the product formula.

At `p=N^(3+o(1))` and the active scales

```text
A=N^(6/5+o(1)),  B=N^(3/5+o(1)),  T=N^(27/20+o(1)),
```

the scalar ledger, normalized by `T log N`, is

```text
finite divisor log p^(T-h):                 3-o(1)
factorial clearing log (T-1)!:              27/20+o(1)
evaluation degree p^(T-1):                  3+o(1)
raw factorial-cleared conormal upper:        87/20+o(1)
primitive conormal height interval:          [3-o(1),87/20+o(1)]
centered balanced row upper:                 3-o(1)
Pade lower for its rational ratio:           3/2-o(1)
integer return-coordinate log size:          o(1)
Roy analytic negative log:                   1/log N+o(1/log N).
                                                               (0.3)
```

The primitive lower bound follows already from its first two coordinates:

```text
a_1/a_0=ell_T(p),
ell_T(p)=sum_(1<=r<T)(-1)^(r+1)p^r/r,
|ell_T(p)|>=p^(T-1)/(2(T-1))                 (p>=2T). (0.4)
```

Hence the exact primitive conormal consumes the full leading finite scale.
The Roy gain `exp(-N^u)` has logarithm `T`, whereas both sides of the finite
ledger have logarithm `Theta(T log N)`.  The return-coordinate bound before
applying a conormal is

```text
log ||R_(p+1)(D^hP)||_infinity
 <=N+O(B log p+h log(A+B)+log(AB))
 =N^(6/5+o(1))=o(T),                                  (0.4a)
```

so it is subcritical even against the unnormalized Roy gain.  The failure
is not the size of `v`; it is the absence of a transfer from the one small
real linear form to the p-adic conormal linear form.

A coordinatewise balanced representative modulo `m=p^(T-h)` has height at
most `m/2`, but it does not inherit Roy smallness.  Writing

```text
v=R_(p+1)(D^hP),
lambda_infty=(1,log(p+1),...,log(p+1)^A),             (0.5)
```

Roy controls `lambda_infty dot v`; divisibility controls `a dot v`.
Replacing `a` by `a+mz` preserves the finite residue but gives no bound for
`(a+mz) dot v` from the single small scalar `lambda_infty dot v`.  This is
the precise analytic-ownership gap.

The existing Pade obstruction rules out the most rigid repair.  If a
same-character representative were an exact rational moment row
`b_i=b_0 x^i`, then

```text
log H(x)>=(1/2-o(1))(T-h)log p,
H(x)^A<=H(b).                                         (0.6)
```

Thus its row height would be at least
`(A/2-o(A))(T-h)log p`, far above the finite divisor.  Pade does not rule
out a non-geometric balanced row close to the real analytic direction;
that would require a new simultaneous real/p-adic approximation theorem.

```text
FACTORIAL_CLEARING_REPLACES_LCM_POWER:              PROVED
RAW_CONORMAL_PRODUCT_FORMULA_SURPLUS:               FALSE
PRIMITIVE_CONORMAL_HAS_SUBFINITE_LOG_HEIGHT:        FALSE
ARBITRARY_BALANCING_PRESERVES_FINITE_CHARACTER:     TRUE
ARBITRARY_BALANCING_PRESERVES_ROY_SMALLNESS:         FALSE
EXACT_RATIONAL_MOMENT_BRIDGE:                        BLOCKED_BY_PADE
CONFLUENT_FACTORIAL_CANCELLATION_CLOSES_SCALAR:      FALSE
SELECTED_PRIME_DERIVATIVE_SURVIVAL:                  PROVED
PRODUCT_FORMULA_CLOSURE:                             OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Raw and primitive heights

Put `u_i(X)=log(1+X)^i mod X^T`.  Equation (0.2) implies

```text
tilde_b_i=(T-1)! u_i(p) in Z.                         (1.1)
```

For `i<=A<T`, the elementary Stirling bound gives

```text
log max_i |tilde_b_i|
 <=(T-1)log p+log((T-1)!)+A log A+O(log T).           (1.2)
```

Since `A log A=o(T log N)`, (1.2) gives the raw constant `87/20` in
(0.3).  Dividing the vector by its content can remove some or all of the
factorial term, but cannot remove (0.4): projective primitivization preserves
`a_1/a_0=ell_T(p)`, and the height of a reduced rational number is at least
its real absolute value.  Therefore

```text
log H(a)>=(T-1)log p-O(log T).                        (1.3)
```

The derivative makes the comparison strictly worse: the conormal remains
of order `T`, while the retained divisor is only `p^(T-h)`.  Replacing it by
an order-`T-h` conormal removes this mismatch but still leaves equal leading
scales, not a strict product-formula surplus.

## 2. What balancing does and does not preserve

Because `p>T`, the zeroth primitive coordinate is a p-adic unit.  Normalize
the projective row modulo `m=p^(T-h)` so that its zeroth coordinate is one,
and choose centered residues.  This gives

```text
||b||_infinity<=m/2,       b==u a mod m,       p does not divide u. (2.1)
```

For every origin-jet vector `v`, (2.1) preserves `m|b dot v`.  It does not
preserve the rational rank theorem over `Q`, and it does not preserve the
real analytic functional.  In particular, the implication

```text
|lambda_infinity dot v|<=exp(-T+o(T))
  => |b dot v|<=H(b)exp(-T+o(T))                      (2.2)
```

is false without a quantitative comparison between `b` and
`lambda_infinity`.  The kernel of the one real row in (0.5) has dimension
`A`; congruence to a p-adic moment row supplies no Archimedean angle bound.

Adding `m` to one coordinate can force a nonzero scalar after `P` is known,
but the added term is `m v_j`, not `m` times the Roy-small scalar.  Hence it
does not give the strict inequality `0<|gamma|<m`.

## 3. Why the confluent factorials do not cancel yet

The selected-level determinant contains derivative factorials and a
Vandermonde factor.  These prove rational nonvanishing.  They do not give a
scalar identity dividing the conormal clearing from both the finite and
Archimedean norms.  In fact the derivative factorial contribution is

```text
K sum_(h=0)^A log(h!)=Theta(K A^2 log A),             (3.1)
```

which is supercritical if charged naively.  A cancellation would have to be
fraction-free and occur on one saturated exterior line before taking norms.
No such identity is present in the current determinant descent.

Even if the one-time `(T-1)!` cost in (1.2) were cancelled completely, the
projective lower bound (1.3) would remain at the full `T log p` scale.  Thus
factorial cancellation alone cannot close the scalar product formula.

## 4. Minimal new interface

The missing statement should not ask merely for another balanced row.  It
must couple the finite character to the real Roy-small direction:

```text
PrimeDerivativeConormalAnalyticBridge(N):
  select the already audited P_N,p_N,h_N and an integral row b_N;
  b_N == u_N a_(p_N+1,T) mod p_N^(T-h_N), p_N does not divide u_N;
  I_N=b_N dot R_(p_N+1)(D^h_N P_N) is nonzero;
  the Roy analytic estimate controls this same I_N; and
  log |I_N| < (T-h_N)log p_N.                         (4.1)
```

An equivalent structural supplier may give a decomposition
`b_N=q_N lambda_infinity+e_N` with an explicit error norm strong enough to
bound `e_N dot v_N`.  Exact rational-moment decomposition is impossible by
(0.6), so any viable theorem must use controlled non-geometric error or an
exterior cancellation on a common saturated line.

This is the minimal new interface.  `DerivativeConormalExteriorContent`
becomes relevant only if several scalar divisors are to be multiplied; it
does not replace (4.1) for one selected nonzero scalar.

## 5. Reproduction

Run:

```powershell
python computations/check_t4_selected_prime_derivative_conormal_product_formula.py
```

The checker verifies factorial clearing, equality of the resulting
primitive projective row with the older clearing, the primitive height
lower bound, centered residue balancing, the moment congruences, and the
active exponent ledger.
