# Kawashima prime-full integrality and all-order grade-one theorem

Date: 2026-11-28

## 0. Result

For the endpoint-normalized `k=1` Kawashima row at layer `q`, let
`g_(s,q)` be its primitive integral endpoint grade.  The local-coordinate
formula of the prime-full recurrence audit implies the following all-order
theorem.

> **Prime-full integrality.**  Let `p` be prime and suppose
> `p^a<=q<p^(a+1)` and `p^a|q`.  Then `p` does not divide `g_(s,q)`.

Consequently, for every `s>=2`,

```text
gcd_(floor(s/2)<=q<s) g_(s,q)=1.                   (0.1)
```

This closes the all-order finite-place grade-one question for this packet.
It does not provide a short Bezout combination: the previously proved
large-prime obstruction forces any grade-one layer set to contain every
prime in `(s/2,s)`, and the height of a simultaneous many-row lift remains
open.

```text
PRIME_FULL_INTEGRALITY_ALL_S:                      PROVED
K1_CROSS_LAYER_GCD_ONE_ALL_S:                      PROVED
K1_PACKET_ENDPOINT_GRADE_ONE_ALL_S:                PROVED
SHORT_SIMULTANEOUS_BEZOUT_LOG_HEIGHT_LITTLE_O_S2:  OPEN
SCHANUEL_PROVED:                                   FALSE
```

## 1. Local coefficient and the termwise estimate

Use the exact local coordinate from the preceding audit.  For `0<=h<q`,
`0<=j<s`, and `m=s-j-1`, it is, up to sign,

```text
c_(s,q;h,j)
 = binom(q,h)^s (q-h)^(s-1) / j!
   [z^m] (1-z/(q-h))^(-1)
   product_(0<=r<q,r!=h)(1+z/(h-r))^(-s).          (1.1)
```

Put `t=v_p(q-h)`.  Every nonzero node distance has absolute value at most
`q<p^(a+1)`, hence its `p`-valuation is at most `a`.  Each monomial
contributing to the coefficient of `z^m` in (1.1) therefore loses at most
`am` in its distance denominators.  All binomial-series numerators are
integers.

Since prime-fullness gives `v_p(q)=a`,

```text
binom(q,h)=q/(q-h) binom(q-1,h)
```

gives

```text
v_p(binom(q,h)) >= a-t.                            (1.2)
```

Also `0<=t<=a`.  Before the coefficient denominator and `j!` are paid, the
constant factor in (1.1) has valuation at least

```text
s(a-t)+(s-1)t=sa-t >= a(s-1).                     (1.3)
```

On the other hand,

```text
am+v_p(j!)
 <=a(s-1-j)+j
 <=a(s-1),                                         (1.4)
```

because `a>=1` and `v_p(j!)<=j`.  Equations (1.3)--(1.4) show that every
individual summand in (1.1) is `p`-integral.  Therefore every local divided
coordinate is `p`-integral.  The binomial change from local coordinates to
the logarithmic-channel monomial coefficients is integral unimodular, so
`v_p(g_(s,q))=0`.  This proves prime-full integrality without relying on
cancellation between summands.

The endpoint root has normalized coordinate one and is already integral.
The case `h=0` is included: then `t=a` and (1.3) is equality.

## 2. From prime-full layers to gcd one

The half-order cutoff is exactly

```text
ceil((floor(s^2/2)-s)/(s-1))=floor(s/2).           (2.1)
```

Every prime divisor of any `g_(s,q)` is at most `s-1`, since the only
denominators in (1.1) are node distances at most `q<s` and `j!` with
`j<s`.

Fix a prime `p<=s-1`, and let `d=p^a` be the largest power of `p` not
exceeding `s-1`.  Choose

```text
q_p=floor((s-1)/d)d.                               (2.2)
```

Then `d|q_p`, `d<=q_p<pd`, and `q_p>=floor(s/2)`.  Thus `q_p` is an
admissible prime-full layer, and the theorem gives `p` not dividing
`g_(s,q_p)`.  No prime can divide all endpoint grades, proving (0.1).

## 3. What remains

The theorem establishes an integral endpoint-one combination abstractly.
It does not control the Archimedean norm of Bezout coefficients.  Moreover,
the mandatory-layer theorem shows that a fixed-size combination is
impossible asymptotically.  The remaining arithmetic target is a balanced,
many-row, fraction-free Bezout lift with

```text
log H=o(s^2).
```

The adjacent-layer convolution and binomial-unimodular coordinates are the
natural data for that construction.

## 4. Reproduction

Run

```text
python computations/check_t4_h3_kawashima_primefull_alls.py
```

The checker verifies the elementary valuation inequalities and the
prime-full layer selection through a broad finite range.  The proof above is
uniform and does not depend on that finite check.
