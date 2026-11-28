# Explicit multiplicity polynomial for the corner Christoffel upper bound

Date: 2026-11-28

## 0. Result

Let `A_s` have columns indexed by `(j,r)`, `0<=j,r<s`, with

```text
A_s[h,(j,r)] = (h)_r j^(h-r),       0<=h<N=floor(s^2/2),
```

and let `a` be the corner column `(s-1,s-1)`.  If

```text
q_s=||P_ker(A_s)e_corner||_2^2,
```

then the explicit polynomial below proves

```text
q_s <= exp(-0.2 s^2+O(s log s)).                     (0.1)
```

In particular there is an absolute `c>0` such that

```text
q_s <= exp(-c s^2+o(s^2)).
```

No numerical observation is used in the proof.  The decimal constant `0.2`
comes from a conservative analytic potential gap of `1/10`.

```text
CORNER_EXPLICIT_DUAL_POLYNOMIAL:                     PROVED
CORNER_LOG_POTENTIAL_GAP_AT_LEAST_ONE_TENTH:         PROVED
CORNER_Q_UPPER_BOUND_EXP_MINUS_POINT_TWO_S2:         PROVED
CORNER_WEIGHT_PHASE_ASYMPTOTIC:                      OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Dual extremal formula

Put `C=A_s` with the corner column removed.  The Schur-complement identity
from the previous audit gives

```text
q_s = 1/(1+u_s),
u_s = a^t(CC^t)^(-1)a
    = max_(deg p<N) |p^(s-1)(s-1)|^2
        / sum_((j,r)!=(s-1,s-1)) |p^(r)(j)|^2.       (1.1)
```

Thus an explicit polynomial whose corner derivative dominates all other
sampled jets gives an upper bound for `q_s`.

## 2. A density with a strict corner potential gap

Define the symmetric density

```text
alpha(x)=1,      x in [0,1/10] union [9/10,1],
alpha(x)=3/8,    x in (1/10,9/10).
```

It has mass `1/2`.  Put

```text
U(x)=integral_0^1 alpha(y) log|x-y| dy.
```

The following elementary lemma is the engine of the construction:

```text
U(1)-max_(1/10<=x<=9/10) U(x) > 1/10.               (2.1)
```

Here is a reproducible calculus proof.  Write `alpha=3/8+(5/8)1_B`,
where `B=[0,1/10] union [9/10,1]`.  On `(1/10,9/10)`,

```text
U'(x)=(1/8) log(
 x^8(9/10-x)^5 / ((1-x)^8(x-1/10)^5)).              (2.2)
```

After clearing denominators, the critical-point equation factors as

```text
(2x-1) R_12(x)=0,
```

where Sturm's rule gives exactly one root of `R_12` in each of
`(1/10,1/2)` and `(1/2,9/10)`, related by `x -> 1-x`.  Rational interval
evaluation encloses the first root in

```text
1432805/10^7 < x_* < 143281/10^6.
```

Evaluating the antiderivative `H(t)=t log|t|-t` at the two endpoints,
the midpoint, and this critical interval gives

```text
U(1)-U(x) > 1094/10000 > 1/10
```

at the possible interior maximum, while the endpoint gaps are larger.
The reflection symmetry handles the second noncentral critical point.  The
checker bounds every logarithm by exact rational truncations of the `atanh`
series with an explicit rational remainder, and separately certifies both
endpoints, the midpoint, and the isolated noncentral critical interval.
This proves (2.1).  These finite calculations check the displayed calculus
lemma, not an asymptotic fit.

## 3. Discretizing the density

Choose a set `E_s` of `floor(s/2)` grid sites as follows.  Include every
site in the two boundary blocks corresponding to `B`; in the middle block
use any fixed period-eight word with three selected sites.  Add or remove
`O(1)` middle sites so that the cardinality is exactly `floor(s/2)`, and
always include `s-1`.

The counting function of `E_s` differs by `O(1)` from the integral of
`alpha` on every grid interval.  Abel summation, splitting off the nearest
grid interval to the logarithmic singularity, therefore gives uniformly
for unselected middle sites `i`

```text
(1/s) sum_(j in E_s, j!=i) log(|i-j|/s)
    = U(i/(s-1))+O(log s/s).                         (3.1)
```

The same estimate holds at the endpoint.  Combining (2.1) and (3.1),

```text
sum_(j in E_s\{s-1}) log(s-1-j)
 - sum_(j in E_s) log|i-j|
 >= (1/10)s+O(log s)                                (3.2)
```

for every unselected site.  Changing `O(1)` sites and replacing `s` by
`s-1` only changes the right side by `O(log s)`.

## 4. The multiplicity polynomial

For even `s=2n`, assign multiplicity `s` to the `n-1` sites of
`E_s\{s-1}` and multiplicity `s-1` to `s-1`.  For odd `s=2n+1`, assign
multiplicity `s` to all `n-1` selected sites other than the endpoint,
multiplicity `s-1` to the endpoint, and multiplicity `n` to one additional
middle site outside `E_s`.  In both cases

```text
sum_j m_j=N-1.
```

Set

```text
p_s(x)=product_j (x-j)^(m_j).                        (4.1)
```

It has degree `N-1`, and

```text
|p_s^(s-1)(s-1)|
 =(s-1)! product_(j!=s-1)(s-1-j)^(m_j).             (4.2)
```

At a full-multiplicity site all sampled derivatives vanish.  At an
unselected site `i`, the logarithmic derivative expansion gives, for
`r<s`,

```text
|p_s^(r)(i)| <= |p_s(i)| (N-1)^r.                   (4.3)
```

Indeed `p^(r)(i)/(r!p(i))` is the `r`-th elementary symmetric function of
the multiset of reciprocal root distances, all of absolute value at most
one.  The partially selected site in the odd case obeys the same estimate
after first removing its local zero; the omitted self-interaction costs only
`O(s log s)` in the logarithm.

Raising (3.2) to the multiplicities in (4.1), then using (4.2)--(4.3), gives
uniformly over every non-corner sampled jet

```text
|p_s^(r)(i)| / |p_s^(s-1)(s-1)|
 <= exp(-(1/10)s^2+O(s log s)).                     (4.4)
```

There are fewer than `s^2` terms in the denominator of (1.1).  Consequently

```text
u_s >= exp((1/5)s^2+O(s log s)),
q_s <= exp(-(1/5)s^2+O(s log s)),
```

which is (0.1).

## 5. Scope and remaining work

This closes only the norm side of the corner obstruction.  It does not
control

```text
w_s=a^t(AA^t)^(-1)b_s
```

or its distance to the nearest integer.  In particular, (0.1) alone is not
a Schanuel obstruction: a matching phase lower bound is still required.

## 6. Reproduction

Run

```powershell
python computations/check_t4_h3_corner_explicit_multiplicity.py
```

The checker uses `O(s)` memory.  It checks the critical-point polynomial,
the conservative `1/10` potential margin, the parity-dependent degree
identity, and direct discrete potential gaps for calibration.  The direct
finite-`s` values are diagnostics, not premises of the proof.
