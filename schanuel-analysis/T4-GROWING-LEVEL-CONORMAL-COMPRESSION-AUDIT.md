# T4 growing-level conormal-compression audit

Date: 2026-11-27

## 0. Verdict

Set

```text
c_n=3^n,       d_n=c_n-1,       L_T=lcm(1,...,T-1),
m_n=d_n^T/gcd(d_n^T,L_T^A).                              (0.1)
```

The truncated-log construction in
`T4-STABLE-RETURN-SMITH-SPECTRUM-AUDIT.md` gives a primitive quotient
character of order at least `m_n`.  For `n=Theta(log N)` and the active
scales

```text
A=N^(6/5+o(1)),       T=N^(27/20+o(1)),                (0.2)
```

its order satisfies the sharp leading-scale estimate

```text
log m_n = T n log 3-o(Tn).                              (0.3)
```

Thus the fixed-level estimate `log m=Theta(T)` is not the relevant target:
the growing-level finite gain is `Theta(Tn)`.

General Dirichlet or Minkowski reduction does not compress the same
projective character to logarithmic height `o(Tn)`.  Even after dropping
the essential unit condition, its generic exponent is

```text
log H <= (A/(A+1)+o(1)) log m_n,                        (0.4)
```

and `A/(A+1)->1`.

There is also a strict structural barrier.  Primewise, the normalized
truncated-log row is a moment row

```text
(1,lambda,lambda^2,...,lambda^A) mod m_n,
lambda=log_p(3^n) at every p|d_n.                       (0.5)
```

Consequently all adjacent Hankel minors of every same-character lift are
zero modulo `m_n`.  If a lift had height `H` with `2H^2<m_n`, the minors
would be zero as ordinary integers.  Its coordinates would then be an exact
rational geometric progression.  Writing its ratio as `P/Q` in lowest
terms gives

```text
max(|P|,Q)^A <= H.                                     (0.6)
```

Therefore a hypothetical `log H=o(Tn)` compression would imply a rational
number of height

```text
log H(P/Q)=o(Tn/A)                                     (0.7)
```

which simultaneously approximates `log_p(3^n)` to total prime-weighted
precision `Tn log 3-o(Tn)` over every `p|3^n-1`.  The follow-up audit
`T4-GROWING-ADELIC-LOG-PADE-OBSTRUCTION-AUDIT.md` now proves that this is
impossible: consecutive diagonal Pade pairs give
`log H(P/Q)>=(1/2-o(1))Tn log3`.

```text
GROWING-LEVEL QUOTIENT LOG ORDER:                 T n log 3-o(Tn)
GENERAL MINKOWSKI HEIGHT IS o(Tn):                FALSE
SUB-SQRT SAME-CHARACTER LIFT IS GEOMETRIC:        PROVED
RATIONAL RATIO HEIGHT UNDER o(Tn) LIFT:           exp(o(Tn/A))
SPECIAL TRUNCATED-LOG COMPRESSION:                NOT CONSTRUCTED
SPECIAL COMPRESSION IMPOSSIBILITY:                PROVED
GROWING ADELIC LOG-APPROXIMATION OBSTRUCTION:     PROVED BY PADE
QUOTIENT_CONORMAL_SUBCRITICALITY:                 OPEN
SCHANUEL PROVED:                                  FALSE
```

## 1. Exact gcd-loss ledger

For every prime `p|d_n`,

```text
v_p(gcd(d_n^T,L_T^A))
 <= A floor(log_p(T-1)).                              (1.1)
```

Hence, with `omega(d)` denoting the number of distinct prime divisors,

```text
log gcd(d_n^T,L_T^A)
 <= A sum_(p|d_n) floor(log_p(T-1))log p
 <= A omega(d_n) log T.                               (1.2)
```

The elementary bound `2^omega(d)<=d` gives

```text
omega(d_n)<=log d_n/log 2=O(n).                       (1.3)
```

Since `A log T=o(T)` at (0.2),

```text
A omega(d_n)log T=O(An log T)=o(Tn).                  (1.4)
```

Finally

```text
log d_n=n log 3+log(1-3^(-n))=n log 3+o(1),           (1.5)
```

and (0.3) follows from (0.1)--(1.5).  This estimate allows the worst
possible factorization of `3^n-1`; it does not assume typical values of
`omega(d_n)`.

For the cleared truncated-log row the loss at primes dividing `d_n` is in
fact exactly the right side of (0.1).  Indeed, the zeroth coordinate is
`L_T^A`, while every positive logarithmic power has positive `p`-adic
valuation.  Thus the zeroth coordinate realizes the minimum valuation
among the row coordinates at every `p|d_n`.

## 2. What geometry of numbers can and cannot give

Let `r=(r_0,...,r_A)` be a primitive row modulo `m`, with `r_0` a unit.
Allowed representatives of the same character are

```text
b_i == u r_i mod m,       gcd(u,m)=1.                  (2.1)
```

If one ignores `gcd(u,m)=1`, simultaneous Dirichlet approximation or
Minkowski applied after normalizing `r_0=1` gives a nonzero multiplier with

```text
max_i |b_i| <= C_A m^(A/(A+1)).                        (2.2)
```

This is already insufficient: with active growing `A`, its logarithm is
`(1-o(1))log m`, not `o(log m)`.  Moreover the multiplier delivered by the
homogeneous lattice argument may share a factor with `m`, which lowers the
order of the character.  The same-order unit requirement makes the generic
statement weaker, not stronger.  Therefore ordinary basis reduction,
successive minima, or a random multiplier cannot establish the desired
height clause.

This is a dimension effect.  Using all `A+1` coordinates does not improve
the exponent toward zero; it pushes `A/(A+1)` toward one.

## 3. Moment structure of the truncated-log character

Write

```text
ell_T(X)=sum_(1<=j<T)(-1)^(j+1)X^j/j,
u_i(X)=ell_T(X)^i mod X^T.                             (3.1)
```

After clearing by `L_T^A`, the projective coordinates are the evaluations
`u_i(d_n)`.  For every `p|d_n`, formal multiplication and the discarded
`X^T` tail show, at the modulus retained in (0.1),

```text
u_i(d_n) == u_1(d_n)^i mod p^v_p(m_n).                 (3.2)
```

In the active range (where, eventually,
`A floor(log_p(T-1))>=v_p(T)` for every relevant `p<=T`), the logarithm
tail also gives

```text
u_1(d_n) == log_p(1+d_n)=log_p(3^n) mod p^v_p(m_n).    (3.3)
```

For `p=2`, use the usual 2-adic logarithm on odd units; for odd `p` the
series converges because `p|d_n`.  The denominator allowance
`A floor(log_p(T-1))` in (0.1) is precisely large enough to absorb every
coefficient denominator occurring in (3.2).  Chinese remaindering gives
the moment row (0.5) modulo `m_n`.

Let `b` be any lift (2.1).  Equations (3.2) imply

```text
m_n | b_i b_(j+1)-b_(i+1)b_j                          (3.4)
```

whenever the indices occur.  If `|b_i|<=H` and `2H^2<m_n`, the absolute
value of each minor in (3.4) is less than `m_n`; hence every minor is zero
in `Z`.  Taking adjacent minors gives a rank-one Hankel sequence.  Since
`b_0` is coprime to `m_n`, it is nonzero, and

```text
b_i=b_0(P/Q)^i                                        (3.5)
```

for coprime integers `P,Q`.

Integrality of `b_A` forces `Q^A|b_0`; equation (3.5) also gives
`|P|^A<=|b_A|`.  Thus (0.6) follows.  In particular `log H=o(log m_n)`
automatically enters the rigid range `2H^2<m_n` and yields (0.7).

This theorem is stronger than saying that a generic row is hard to reduce:
it identifies the exact arithmetic object that any exceptional compression
must produce.

## 4. The resolved adelic approximation problem

Combining (3.3) and (3.5), a subcritical lift would give `x=P/Q` with
`gcd(Q,d_n)=1` and

```text
v_p(x-log_p(3^n))
 >= T v_p(d_n)-A floor(log_p(T-1))                    (4.1)
```

for every `p|d_n`, up to harmless bounded endpoint conventions.  Summing
with weights `log p` gives

```text
sum_(p|d_n) v_p(x-log_p(3^n))log p
 >= Tn log3-o(Tn).                                    (4.2)
```

At the same time, (0.7) requires

```text
log H(x)=o(Tn/A).                                      (4.3)
```

A theorem bounding the left side of (4.2) by

```text
C(n) log H(x)+o(Tn),       C(n)=o(A),                 (4.4)
```

would rule out the requested compression.  The follow-up Pade audit proves
the stronger aggregate estimate with `C(n)=2+o(1)`, hence (4.4).

Known p-adic logarithmic-form estimates are relevant but do not presently
supply (4.4) uniformly over the moving set `p|3^n-1`.  For example,
Palojarvi--Seppala, *A p-adic lower bound for a linear form in logarithms*
(arXiv:2107.00971), treats integer linear forms with a constant term and
p-adic logarithms, but its constants and applicability depend on the fixed
rational logarithm arguments and the chosen prime.  Applying a fixed-prime
statement separately does not control the aggregate growing-prime sum in
(4.2).  General Yu-type bounds have the same uniformity issue for this
purpose.

Kawashima, *Linear independence of values of logarithms revisited*
(arXiv:1904.01737), Theorem 2.4, is even closer in shape because it treats

```text
1, log_p(1+alpha), ..., log_p(1+alpha)^(r-1).          (4.5)
```

Its stated hypothesis is `delta_p(alpha)>0`.  For `K=Q`, integral
`alpha=d_n`, and `r=A+1`, the definitions in that theorem specialize to

```text
delta_p(d_n)
 = r v_p(d_n)log p
   -(r-1)(r(1+log 2)+log(1+d_n)).                      (4.6)
```

Since `v_p(d_n)log p<=log d_n<log(1+d_n)=n log3`,

```text
delta_p(d_n)
 < n log3-r(r-1)(1+log2)<0                            (4.7)
```

throughout the active range `r=A+1=N^(6/5+o(1))`, `n=Theta(log N)`.
Thus Theorem 2.4 is not merely missing a checked uniform constant here: its
positivity hypothesis fails, for every `p|d_n`, by a power-scale margin.
Taking fewer logarithm powers would discard the growing-coordinate rigidity
that produced (0.6), so it does not prove the required full-row compression.

Accordingly the interface introduced by the first version of this audit is
now discharged in the obstructive direction:

```text
GrowingAdelicLogApproximation(n,T,A): PROVED BY PADE;
same-character o(Tn) compression: IMPOSSIBLE.          (4.8)
```

This closes only the same-character compression candidate.  The distinct
`StableTopConormalShortBodySurvival` and Schanuel gates remain open.

## 5. Reproduction

Run:

```powershell
python computations/check_t4_growing_level_conormal_compression.py
```

The checker verifies the exact gcd-loss inequalities for bounded growing
levels, the Hankel-minor rigidity implication, the denominator/numerator
height collapse through `A+1` exact geometric coordinates, and the fact
that the general Minkowski exponent tends to one.  It deliberately does
not use fixed-`A` shortest-vector experiments as asymptotic evidence.
