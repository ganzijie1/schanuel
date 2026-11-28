# Kawashima k=1 multilevel short-Bezout audit

Date: 2026-11-28

## 0. Verdict

For the endpoint-normalized `k=1` row at layer `q`, the exact local formula
already gives a closed finite expression for `v_p(g_(s,q))`.  This audit adds
two uniform upper envelopes.  Put

```text
a_p(q)=floor(log_p q),       m=s-j-1.               (0.1)
```

Then

```text
v_p(g_(s,q)) <= B_p(s,q) <= U_p(s,q),              (0.2)

B_p(s,q)=max_(0<=h<q,0<=j<s)
 [a_p(q)m+v_p(j!)-s v_p(binomial(q,h))
                    -(s-1)v_p(q-h)]_+,

U_p(s,q)=max_(0<=j<s)
 [a_p(q)(s-1-j)+v_p(j!)].                          (0.3)
```

`B_p` retains the local numerator gain and vanishes at every prime-full
layer.  `U_p` is cruder but depends only on `(s,q,p)` and is cheap to sum.
It implies

```text
log g_(s,q)
 <=(s-1) psi(q)+log((s-1)!),                       (0.4)
```

where `psi(q)=log lcm(1,...,q)`.  The same argument bounds the lcm of all
admissible grades by

```text
log lcm_q g_(s,q)
 <=(s-1) psi(s-1)+log((s-1)!)
 =(1+o(1))s^2.                                     (0.5)
```

Thus local coordinates improve the naive `Theta(s^2 log s)` transition
clearing to a critical `O(s^2)` scalar modulus.  They do not give
`o(s^2)`.

Prime indexing is arithmetically unavoidable: any scalar grade-one relation
must use every layer `q=p` with `s/2<p<s`.  Balanced product trees can reduce
intermediate expression swell but cannot, from grade data alone, improve the
minimal Bezout coefficients.  Multivariable CRT likewise has the critical
modulus (0.5) unless a new correlation between different row coordinates is
used.

Most importantly, a short scalar grade relation is not a short integral row.
The primitive rows themselves can have quadratic logarithmic height, and the
triangle inequality preserves that cost.  The remaining theorem must control
the whole cross-layer row combination, not just its endpoint.

```text
EXACT_LOCAL_VALUATION_FORMULA:                       PROVED_PREVIOUSLY
SHARP_TERM_ENVELOPE_B_P:                             PROVED
COARSE_CLOSED_ENVELOPE_U_P:                          PROVED
GLOBAL_SCALAR_MODULUS_O_S2:                          NOT_PROVED
MANDATORY_PRIME_LAYER_SUPPORT:                       PROVED
FIXED_FEW_LAYER_BEZOUT:                              IMPOSSIBLE
PRODUCT_TREE_GRADE_ONLY_o_S2:                        DOES_NOT_FOLLOW
MULTIVARIABLE_CRT_GRADE_ONLY_o_S2:                   DOES_NOT_FOLLOW
SCALAR_SHORT_IMPLIES_SHORT_INTEGRAL_ROW:             FALSE_AS_AN_INFERENCE
VECTOR_CONVOLUTION_BEZOUT_o_S2:                      OPEN
```

## 1. Exact local coordinate

For `0<=h<q`, `0<=j<s`, and `m=s-j-1`, the endpoint-normalized local
coordinate is, up to sign,

```text
c_(s,q;h,j)
 =binomial(q,h)^s (q-h)^(s-1)/j!
  [z^m](1-z/(q-h))^(-1)
  product_(0<=r<q,r!=h)(1+z/(h-r))^(-s).           (1.1)
```

The local-to-monomial change is integral unimodular.  Hence the primitive
endpoint grade satisfies the exact closed formula

```text
v_p(g_(s,q))
 =max_(h,j) max(0,-v_p(c_(s,q;h,j))).              (1.2)
```

This is already a finite all-`s` formula, but evaluating the coefficient in
(1.1) still involves a signed sum.  The point of (0.2)--(0.3) is to remove
that cancellation from an upper bound.

## 2. Proof of the valuation envelopes

Every nonzero distance occurring in (1.1) has absolute value at most `q`.
Therefore

```text
v_p(distance)<=a_p(q).                              (2.1)
```

Expand all reciprocal factors as binomial series.  Their generalized
binomial coefficients are integers.  Each monomial contributing to `z^m`
has total reciprocal-distance degree `m`, so its denominator loses at most

```text
a_p(q)m.                                            (2.2)
```

The prefactor in (1.1) gains exactly

```text
s v_p(binomial(q,h))+(s-1)v_p(q-h)                 (2.3)
```

and division by `j!` loses `v_p(j!)`.  Hence every individual summand has
valuation at least the negative of the bracket defining `B_p(s,q)`.  The
valuation of a sum is at least the minimum valuation of its summands, which
proves

```text
v_p(g_(s,q))<=B_p(s,q).                             (2.4)
```

Dropping the two nonnegative terms in (2.3) proves `B_p<=U_p`.

The envelope includes primes `p>q`: then `a_p(q)=0`, but `v_p(j!)` can still
be positive because `j` ranges up to `s-1`.  Omitting this factorial branch
would give a false bound.

The estimate is sharp in at least one known nontrivial case:

```text
v_5(g_(12,6))=B_5(12,6)=U_5(12,6)=11.              (2.5)
```

Thus a blanket bound such as `2s/(p-1)` cannot replace (0.3).

## 3. Prime-full vanishing is visible before cancellation

Suppose `p^a<=q<p^(a+1)` and `p^a|q`.  Then `a=a_p(q)=v_p(q)`.  For
`t=v_p(q-h)`,

```text
v_p(binomial(q,h))>=a-t.                            (3.1)
```

Consequently the positive part (2.3) is at least

```text
s(a-t)+(s-1)t=sa-t>=a(s-1).                        (3.2)
```

Since `m+j=s-1` and `v_p(j!)<=j<=aj`, the loss is at most

```text
am+v_p(j!)<=a(s-1).                                (3.3)
```

Therefore every bracket in `B_p(s,q)` is nonpositive:

```text
B_p(s,q)=0.                                         (3.4)
```

This recovers the all-`s` prime-full theorem as a direct property of the new
upper envelope, not as cancellation between local coefficients.

## 4. Summed grade and lcm bounds

From (0.3),

```text
U_p(s,q)
 <=(s-1)a_p(q)+v_p((s-1)!).                        (4.1)
```

Every prime divisor of `g_(s,q)` is at most `s-1`.  Summing (4.1) against
`log p` gives

```text
log g_(s,q)
 <=(s-1) sum_p floor(log_p q)log p
    +sum_p v_p((s-1)!)log p
 =(s-1)psi(q)+log((s-1)!),                         (4.2)
```

which is (0.4).

For

```text
M_s=lcm_(floor(s/2)<=q<s) g_(s,q),                 (4.3)
```

take the maximum valuation over `q` before summing.  Since
`a_p(q)<=floor(log_p(s-1))`, the same calculation gives (0.5).  By the prime
number theorem, `psi(s-1)=s+o(s)`.  Hence the natural scalar CRT modulus has
quadratic, rather than subquadratic, logarithm.

This is a real improvement over separately clearing adjacent full-packet
transitions, whose cost is `s log(s!)=Theta(s^2 log s)`.  It still misses the
required scale by a full leading-order term.

## 5. Mandatory support in every scalar Bezout relation

Let

```text
sum_(q=floor(s/2))^(s-1) A_q g_(s,q)=1.            (5.1)
```

For a prime `s/2<p<s`, the large-prime witness proves

```text
p|g_(s,q) for q!=p,       p does not divide g_(s,p). (5.2)
```

Reducing (5.1) modulo `p` gives

```text
A_p g_(s,p)=1 mod p.                                (5.3)
```

Thus `A_p` is nonzero and the layer `q=p` must occur.  Every scalar
endpoint-one relation has support at least

```text
pi(s-1)-pi(floor(s/2)) ~ s/(2 log s).               (5.4)
```

This lower bound does not force large coefficients: (5.3) alone permits a
representative of size at most `p/2`.  Its role is architectural.  Any valid
construction is genuinely many-layer and prime-indexed.

Indeed the mandatory large primes by themselves are subcritical:

```text
sum_(s/2<p<s) log p=theta(s)-theta(s/2)=(1/2+o(1))s=o(s^2).             (5.5)
```

Thus the support theorem does not rule out a short certificate.  Any
quadratic obstruction must come from powers of small primes or from the
nonendpoint coordinates of the primitive rows.

## 6. Why a product tree does not close the estimate

A balanced gcd/product tree replaces a long sequential Euclidean chain by
`O(log s)` depth.  This controls algorithmic depth and may reduce accidental
intermediate growth.  It does not change the set of integer solutions of
(5.1), so it cannot by itself bound the smallest Bezout coefficients.

There is an elementary grade-only counterexample.  Put

```text
x_A=2^A+1,       y_A=2^(A+1).                      (6.1)
```

They are coprime.  In every relation

```text
u x_A+v y_A=1,                                    (6.2)
```

reduction modulo `x_A` gives

```text
-2v=1 mod x_A,
v=(x_A-1)/2 mod x_A.                               (6.3)
```

The least absolute representative has size `2^(A-1)`.  Therefore every
Bezout representation has a coefficient with at least `A-1` bits.  A
product tree with two leaves is already subject to this lower bound.  Taking
`A=Theta(s^2)` shows that gcd one and balanced combination alone cannot imply
`o(s^2)` scalar height.

This is a generic no-go, not a lower bound for the actual Kawashima grades.
It proves that a successful argument must use their explicit cross-layer
structure beyond (0.1) and gcd one.

## 7. Why scalar CRT is still critical-scale

Prime-indexed CRT can select, for every prime power dividing `M_s`, a layer
whose grade is a unit.  Standard centered lifting then controls residues by
a modulus dividing `M_s` (or a small power of it, depending on the chosen
multi-coordinate lift).  Equation (0.5) yields only

```text
log |A_q|=O(s^2).                                   (7.1)
```

Introducing separate CRT variables for different primes does not alter the
exact equation (5.1).  Upon specializing them to integers, the same
simultaneous congruences and the same product of prime-power moduli return.
To improve (7.1), one needs a correlation that makes many local residues
cancel in the same small integer coefficient.  Neither prime-fullness nor
the valuation envelope supplies that correlation.

This audit does not prove that the actual Kawashima scalar coefficients must
have quadratic height.  It proves the narrower and rigorous statement that
the standard prime-indexed/product-tree/multivariable-CRT deductions stop at
`O(s^2)` with the currently known data.

## 8. Scalar grade versus whole-row height

Let `z_(s,q)` be the primitive integral row with endpoint `g_(s,q)`.  Even a
hypothetical scalar relation with `max log|A_q|=o(s^2)` would give only

```text
log ||sum_q A_q z_(s,q)||_infinity
 <=max_q log||z_(s,q)||_infinity
   +max_q log|A_q|+O(log s).                        (8.1)
```

The first term is not known to be `o(s^2)`; the endpoint coordinate alone is
`g_(s,q)`, and computed best single-layer grades are already quadratic-scale.
Therefore a short scalar Bezout vector is insufficient.  The desired bound
must come from cancellation in every nonendpoint coordinate of the complete
rows.

The adjacent-layer convolution is potentially relevant precisely here: it
relates the whole local-coordinate arrays before primitive normalization.
Clearing each row or transition first destroys that information.

## 9. Minimal missing lemma

The smallest statement that would close this branch is the following
vector, not scalar, theorem.

> **Prime-full convolution Bezout lemma.**  For every `s`, there are integers
> `A_q`, supported on the admissible `k=1` layers and necessarily including
> every prime layer in `(s/2,s)`, such that
>
> ```text
> sum_q A_q g_(s,q)=1,
> log ||sum_q A_q z_(s,q)||_infinity=o(s^2).        (9.1)
> ```
>
> The proof must perform fraction-free cross-layer convolution before
> normalization and give a common Archimedean bound for every logarithmic
> channel.

A stronger but more modular supplier would construct local combinations
`Z_p` and prove both

```text
sum_(p<s) lambda_p log p=o(s^2)
```

and an adelic-to-Archimedean comparison showing that their CRT gluing has the
second property in (9.1).  Merely proving the displayed local budget is not
enough unless the whole-row comparison is included.

## 10. Reproduction

Run:

```powershell
python computations/check_t4_h3_kawashima_short_bezout_envelope.py
```

The low-memory checker:

1. compares exact `v_p(g_(s,q))` with `B_p` and `U_p` for `3<=s<=10`;
2. verifies that the coarse product bound is divisible by every exact grade;
3. verifies `B_p=0` on every prime-full layer in that range;
4. checks the sharp equality (2.5);
5. checks the scalar no-go family (6.1)--(6.3).
