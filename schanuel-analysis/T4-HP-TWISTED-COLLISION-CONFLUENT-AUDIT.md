# H_p-twisted staircase: collision multiplicity and confluent p-adic lift

Date: 2026-11-28

## 0. Verdict

Fix a prime `p>M=max(m,B)` and write

```text
D=partial_Z+E,
H_p=(D^p-E)/p.                                    (0.1)
```

The naive first-lift claim that all active divided defects are independent
modulo `p` is **false**.  The exact failure mode is collision of Frobenius
exponents

```text
h=a+kp.                                            (0.2)
```

If `s` selected rows have the same `h`, their first divided defects have
rank one, not `s`.  However the full p-adic expansion is confluent: its
`r`-th graded symbol is

```text
binom(k,r) D^(h-pr) H_p^r.                         (0.3)
```

For distinct positive `k<p`, the binomial coefficient matrix is invertible
modulo `p`.  Subject only to external independence of the common symbols
`D^(h-pr)H_p^r` for different `(h,r)`, a collision group of size `s` has
successive p-adic orders `1,...,s` when `h<T`, and `0,...,s-1` when
`h>=T`.  In both cases its Smith excess beyond the squarefree active
baseline is exactly

```text
binom(s,2) log p.                                  (0.4)
```

For every dyadic block, including collisions with all previously imposed
levels, this entire incremental collision charge is unconditionally

```text
O(q_b^2).                                          (0.5)
```

Thus collision multiplicity does not break the desired budget.  The
remaining high-prime theorem is the external transversality of the symbols
in (0.3), equivalently a confluent `H_p`-Padé rank statement.  It is open.

```text
NAIVE_FIRST_HP_LIFT_FULL_RANK:                    FALSE_COLLISION_GROUPS
FIRST_LIFT_COLLISION_RANK:                        ONE
CONFLUENT_BINOMIAL_VANDERMONDE:                   PROVED
COLLISION_GROUP_EXPECTED_SMITH_EXCESS:            binom(s,2)_CONDITIONAL_EXTERNAL_RANK
DYADIC_WEIGHTED_COLLISION_CHARGE:                 O(q_b^2)_PROVED
EXTERNAL_HP_SYMBOL_TRANSVERSALITY:                OPEN
NONCOLLISION_HIGHER_P_SMITH_EXCESS:               OPEN
FULL_HIGHER_P_POWER_BLOCK_EXCESS_O_q2:            OPEN
SCHANUEL_PROVED:                                   FALSE
```

## 1. Exact confluent expansion

Since `p>m`, one has `partial_Z^p=0`.  Since the eigenvalues of `E` are the
integer nodes `0,...,B`, `E^p-E` is entrywise divisible by `p`.  Therefore
`H_p` in (0.1) is integral and

```text
D^p=E+pH_p.                                        (1.1)
```

For a selected pair `(k,a)`, put `h=a+kp`.  The base row `F_h` exists when
`h<T`, and the difference from the transverse row is

```text
F_h-ell_(k,a)
 =ev D^a ((D^p)^k-E^k)
 =sum_(r=1)^k p^r binom(k,r)
    ev D^a E^(k-r) H_p^r.                         (1.2)
```

Modulo `p`, `E=D^p`, so after dividing the `r`-th term by `p^r` its symbol is

```text
binom(k,r) ev D^(a+p(k-r)) H_p^r
 =binom(k,r) ev D^(h-pr)H_p^r.                    (1.3)
```

For fixed `h`, the vector following `binom(k,r)` is independent of `k`.
This proves that the first lift (`r=1`) of a collision group has rank one.

When `h>=T`, there is no base row to subtract.  Choose one member of the
collision group as the unit pivot; differences with the other rows have the
same expansion with the zeroth column removed.  This shifts the expected
orders from `1,...,s` to `0,...,s-1`.

## 2. Binomial Vandermonde

For distinct positive integers `k_1,...,k_s<p`,

```text
det[binom(k_i,r)]_(1<=i,r<=s)
 = (product_i k_i)
   (product_(i<j)(k_j-k_i))/(product_(r=1)^s r!).  (2.1)
```

Every factor in (2.1) is a p-adic unit when also `s<p`.  In the active
frontier

```text
k<=T/M=o(M)<p,                                     (2.2)
```

so these hypotheses hold.  Hence the internal coefficient matrix of every
collision group is invertible modulo `p`.

If the common vectors

```text
ev D^(h-pr)H_p^r,  1<=r<=s_h,                     (2.3)
```

are externally independent after quotienting by the base, the noncolliding
rows, and earlier symbols, elementary p-adic elimination gives orders
`1,...,s_h` for `h<T`.  Their certified squarefree contribution has order
`s_h`, leaving

```text
1+...+s_h-s_h=binom(s_h,2).                        (2.4)
```

For `h>=T`, the orders `0,...,s_h-1` give the same result.  Statement (2.4)
is conditional only because independence between different symbols (2.3)
is not yet proved; the binomial elimination inside each group is exact.

## 3. Dyadic collision budget

Take a dyadic block

```text
K<=k<2K,
0<=a<A_k,
A_k<=A=C T/(K log T),
q_b=Theta(KA)=Theta(T/log T).                      (3.1)
```

Two levels separated by `d=|l-k|` collide at prime `p` only when

```text
a-b=dp.                                            (3.2)
```

For fixed ordered levels and fixed `p`, the number of pairs satisfying
(3.2) is at most

```text
(A-dp)_+.                                          (3.3)
```

The identity

```text
sum_h binom(s_(p,h),2)
 =number of colliding unordered row pairs at p     (3.4)
```

turns multiplicity into pair counting.  Chebyshev's bound
`theta(x)<=C_0x` gives

```text
sum_(p<=A/d) (A-dp)_+ log p
 <=A theta(A/d)
 <=C_0 A^2/d.                                      (3.5)
```

There are at most `K` pairs of levels inside the current block with a fixed
gap `d`.  Summing (3.5),

```text
sum_p log p sum_h binom(s_(p,h),2)
 <=C K A^2 sum_(d<=K) 1/d
 =O(K A^2 log(2K)).                                (3.6)
```

Because `q_b` is comparable to `KA`,

```text
K A^2 log(2K)
 =q_b^2 O(log(2K)/K)
 =O(q_b^2).                                        (3.7)
```

For `K=1` there are no distinct-level collisions.  Unequal lengths `A_k`
only decrease the count.  Restricting to `p>M` also only decreases it.

It remains to count collisions with prior levels `1<=l<K`, because the
Smith quotient of the current block is successive.  For current
`K<=k<2K`, put `d=k-l`.  The old length satisfies

```text
A_l<=C T/(l log T)<=C K A/l.                       (3.8)
```

The number of colliding old--new pairs for fixed `(l,k,p)` is at most
`min(A_k,(A_l-dp)_+)`.  Therefore

```text
sum_p min(A_k,(A_l-dp)_+) log p
 <=A_k theta(A_l/d)
 <=C K A^2/(l(k-l)).                               (3.9)
```

For each current `k`,

```text
sum_(l<K) 1/(l(k-l))=O(log(2K)/K),                 (3.10)
```

by `1/(l(k-l))=(1/l+1/(k-l))/k`.  Summing (3.9) over the
`K` current levels gives another

```text
O(K A^2 log(2K))=O(q_b^2).                         (3.11)
```

Thus (0.5) is a genuine successive-block budget, not merely an isolated
block count.  The proof uses no prime number theorem and no numerical
extrapolation.

## 4. Exact remaining rank target

Over `F_p`, the evaluation covector is cyclic for `D`; its minimal
polynomial is

```text
P_D(x)=product_(j=0)^B (x-j)^m.                   (4.1)
```

Also `E=D^p`.  Thus (2.3) is a family in the one-variable cyclic algebra
`F_p[x]/(P_D)`.  Writing `eta_p(D)=H_p`, external failure is equivalent to
a nonzero confluent Padé relation among

```text
x^(h-pr) eta_p(x)^r.                               (4.2)
```

modulo the base monomials and earlier symbols.

For the first lift alone, a relation has the form

```text
f(x)eta_p(x)=A(x) mod P_D(x),                     (4.3)
```

with supports prescribed by the collision-free exponents.  When
`2T<deg P_D`, any two solutions `(f_1,A_1),(f_2,A_2)` satisfy

```text
f_1 A_2=f_2 A_1                                   (4.4)
```

as an ordinary polynomial identity: their difference is divisible by
`P_D` but has degree below `deg P_D`.  Hence the first Padé kernel is
generated by polynomial multiples of one primitive rational approximant.
This classifies the remaining failure but does not yet rule it out.

The next sufficient theorem is therefore: prove that no primitive
approximant compatible with (4.2) has the frontier support and degree, or
prove direct external independence of (2.3).  Collision counting itself is
already closed at the required block scale.

## 5. Reproduction

Run

```powershell
python computations/check_t4_hp_twisted_collision_confluent.py
```

The checker verifies the exact expansion, first-lift rank collapse inside
collision groups, the binomial determinant, and the finite pair-count form
of the dyadic budget using only fixed small matrices and integer arithmetic.
