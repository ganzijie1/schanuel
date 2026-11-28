# H3 integer log-staircase seed-shift audit

Date: 2026-11-28

## 0. Verdict

The parameterized identity

```text
sum_(r<q) D_r(t) log(1+t)^r = t^M mod t^(M+q+3),
deg D_r<M                                             (0.1)
```

has an elementary propagation mechanism that was not used in the preceding
audit.  A single integral seed at width `s`, if it vanishes farther than the
minimum required order, proves whole intervals of `q` and every subsequent
`M`.

Three explicit seeds prove (0.1) for

```text
4<=q<=23 and every M>=q.                              (0.2)
```

In particular, the requested theorem for `q=4` and every `M>=4` is proved.
The construction uses literal ordinary derivatives after an integral
binomial transform; no Hasse derivative or divided-power lattice is used.

```text
INTEGER_SEED_SHIFT_LEMMA:                            PROVED
Q4_ALL_M_INTEGER_LOG_HPADE_IDENTITY:                 PROVED
Q4_TO_Q23_ALL_M_INTEGER_LOG_HPADE_IDENTITY:          PROVED
ORDINARY_DERIVATIVE_INTEGER_CERTIFICATE:             PROVED
ORDINARY_CERTIFICATE_LOG_HEIGHT_LINEAR_IN_M:          PROVED
ALL_Q_PARAMETERIZED_INTEGER_STAIRCASE:               OPEN
ALL_Q_SUBCRITICAL_ORDINARY_CERTIFICATE_HEIGHT:        OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Seed-shift lemma

Suppose that, for integers `s>=1` and `N>s`, there are polynomials
`E_0,...,E_(s-1)` in `Z[t]`, all of degree less than `s`, such that

```text
sum_(r<s) E_r(t) log(1+t)^r = t^s mod t^N.           (1.1)
```

For every `M>=s`, put

```text
D_r^(M)(t)=t^(M-s) E_r(t)  (r<s),
D_r^(M)(t)=0               (s<=r<q).                 (1.2)
```

Then `D_r^(M)` is integral, has degree less than `M`, and

```text
sum_(r<q) D_r^(M)(t) log(1+t)^r
 =t^M mod t^(M+N-s).                                 (1.3)
```

Consequently (1.1) proves the target (0.1) simultaneously for every

```text
s<=q<=N-s-3, M>=q.                                   (1.4)
```

This is a genuine varying-order propagation: multiplication by `t^(M-s)`
raises both the endpoint and truncation orders.  It is stronger here than
the fixed-`T` right-shift monotonicity of the previous audit.

## 2. The `s=4` seed

Let `z=log(1+t)` and

```text
E_0= 240t^2-1866t^3,
E_1=-480t+1218t^2+892t^3,
E_2= 240+612t+324t^2-162t^3,
E_3= 36-18t^2+12t^3.                                (2.1)
```

Exact rational Taylor arithmetic gives

```text
E_0+E_1 z+E_2 z^2+E_3 z^3=t^4 mod t^14.             (2.2)
```

The seed-shift lemma gives order `M+10`.  In particular, for `q=4`,

```text
D_r(t)=t^(M-4)E_r(t)
```

proves the required identity modulo `t^(M+7)` for every `M>=4`.  The same
seed alone covers `4<=q<=7`.

## 3. The `s=5` seed

The stronger coverage comes from

```text
E_0= -92820t^2-420630t^3-35560t^4,
E_1= 185640t+423990t^2+141220t^3+8329t^4,
E_2= -92820-3780t+118350t^2+13684t^3-307t^4,
E_3= 420+10380t+8514t^2-2580t^3-69t^4,
E_4= -2340-216t+3132t^2+984t^3+6t^4.               (3.1)
```

Exact arithmetic proves

```text
sum_(r=0)^4 E_r(t)log(1+t)^r=t^5 mod t^21.          (3.2)
```

Here `N-s-3=13`.  Thus `D_r=t^(M-5)E_r` for `r<5`, with all subsequent
`D_r` zero, proves (0.1) for every `5<=q<=13` and `M>=q`.  Together with
(2.2), this proves (0.2).

The coefficients in (2.1) and (3.1) were found by exact HNF/LLL lattice
reduction, but the displayed rational Taylor identities are standalone
proof certificates; their validity does not depend on the search method.

## 4. The `s=6` seed

One more finite seed substantially extends the proved interval:

```text
E_0=-82249046880t^2+60190093740t^3
    +141576162490t^4+98815620t^5,
E_1=73922388540t-19828910430t^2-155546135430t^3
    -62133898965t^4-26866043t^5,
E_2=8326658340+6033518820t-22578634260t^2
    -8299571760t^3+11946307870t^4+2880324t^5,
E_3=-1106849520-1477086240t-3556333980t^2
    -4482771480t^3-1299854490t^4-144648t^5,
E_4=210916440+208904400t-309346200t^2
    -227221200t^3+80001900t^4+2880t^5,
E_5=-28036800-74160000t-74250000t^2
    -30780000t^3-2655000t^4.                         (4.1)
```

Exact Taylor arithmetic gives

```text
sum_(r=0)^5 E_r(t)log(1+t)^r=t^6 mod t^32.          (4.2)
```

Since `32-6-3=23`, this seed proves (0.1) for every `6<=q<=23` and
`M>=q`.  Equations (2.2), (3.2), and (4.2) together prove (0.2).

## 5. Return to literal ordinary derivatives

Let

```text
f(x)=sum_k a_k binom(x,k),
b_(n,r)=Delta^n f^(r)(0).                            (5.1)
```

As proved in the Newton--log audit,

```text
b_(n,r)=sum_(u>=r) a_(n+u)[t^u]log(1+t)^r.          (5.2)
```

If `E_r=sum_(k=0)^(s-1)e_(k,r)t^k`, the shifted seed therefore gives the
literal functional

```text
a_M=sum_(r<s)sum_(k=0)^(s-1)
          e_(k,r) Delta^(M-s+k) f^(r)(0).           (5.3)
```

Since

```text
f(M)=sum_(j=0)^(M-1)(-1)^(M-1-j)binom(M,j)f(j)+a_M,(5.4)
```

the coefficient of the ordinary jet `f^(r)(j)` is explicitly

```text
c_(j,r)=1_(r=0)(-1)^(M-1-j)binom(M,j)
 +sum_(0<=k<s, M-s+k>=j)
    e_(k,r)(-1)^(M-s+k-j)binom(M-s+k,j).             (5.5)
```

Every number in (5.5) is an integer.  Equations (5.3)--(5.5) use ordinary
derivatives `f^(r)` themselves.  There is no division by `r!`, so the proof
preserves the literal ordinary-jet lattice at every prime, including `2`.

## 6. Coefficient height

The logarithmic-polynomial certificates have uniform height

```text
max |e_(k,r)| = 1866    for the s=4 seed,
max |e_(k,r)| = 423990  for the s=5 seed,
max |e_(k,r)| = 155546135430 for the s=6 seed.       (6.1)
```

For a seed `E`, expansion of forward differences and (4.4) gives

```text
sum_(j,r)|c_(j,r)|
 <=2^M-1+2^(M-s) sum_(k,r)|e_(k,r)|2^k.             (6.2)
```

For (2.1), the weighted sum is `33116`, hence

```text
||c||_infty <=33132*2^(M-4)-1.                      (6.3)
```

For (3.1), the weighted sum is `8423956`, hence

```text
||c||_infty <=8423988*2^(M-5)-1.                    (6.4)
```

For (4.1), the weighted sum is `5994444048900`, hence

```text
||c||_infty <=5994444048964*2^(M-6)-1.              (6.5)
```

Thus the literal ordinary-derivative certificate has

```text
log ||c||_infty <= M log 2+O(1).                    (6.6)
```

This is exponentially smaller than the generic determinant bound in its
logarithmic exponent (`O(M)` here versus `O(T^2 log(M+T))` there).  Whether
linear logarithmic height is subcritical in the final Schanuel budget still
depends on the surrounding archimedean gain and is not asserted here.

## 7. Remaining all-`q` problem

The seed lemma classifies a concrete sufficient route.  If one can produce
seeds `(s,N_s)` with

```text
sum_(r<s)E_(s,r)log(1+t)^r=t^s mod t^(N_s),
E_(s,r) in Z[t], deg E_(s,r)<s,
N_s-s-3 -> infinity,                                (7.1)
```

whose coverage intervals `[s,N_s-s-3]` overlap, then all `q>=4` follow.
The three proved intervals are `[4,7]`, `[5,13]`, and `[6,23]`.  Exact finite experiments
show further long integral seeds, but no parameter formula or divisibility
proof for every `s` is presently available.  Therefore this report does not
claim the all-`q` theorem.

## 8. Reproduction

Run

```powershell
python computations/check_t4_h3_integer_log_staircase_seed_shift.py
```
