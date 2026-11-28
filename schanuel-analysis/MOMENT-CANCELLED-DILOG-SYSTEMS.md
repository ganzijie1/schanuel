# Moment-cancelled dilogarithm systems

Linear combinations of exact dilogarithm identities can cancel initial power
moments.  This genuinely lowers the arithmetic denominator cost, unlike a
mere change of scale.  The first systematic search in the positive-power
five-term family nevertheless fails because the union of singularity sets
shrinks the available conformal radius even faster.

## 1. Denominator saving from moment cancellation

Let

```text
F_s(x)=sum_{n>=1} T_n*x^n/n^s,
T_n=sum_j c_j*a_j^n,
```

where the `a_j` are integers and the `c_j` have fixed rational denominators.
Suppose

```text
T_1=...=T_K=0,  T_(K+1) != 0.
```

For a prime `p` outside a fixed finite set, Fermat reduction gives

```text
T_(kp) = T_k (mod p).
```

If `p>N/(K+1)`, every multiple `kp<=N` has `k<=K`, so at least one power of
`p` cancels from every denominator `(kp)^s`.  If `p<=N/(K+1)`, no such saving
is guaranteed because `n=(K+1)p` has numerator nonzero modulo `p` for all but
finitely many `p`.  Prime powers with `p<=sqrt(N)` contribute only `o(N)` to
the logarithm.  The prime number theorem therefore gives the denominator
upper exponent

```text
b_s <= (s-1)+1/(K+1).
```

For `s=1` the matching lower bound from `n=(K+1)p` makes this exact.  For
`s=2` the upper bound is what the arithmetic-holonomy theorem needs; proving
equality would additionally require controlling generalized Wieferich
congruences and is unnecessary here.

Thus the natural filtration `1,xF_2'(x),F_2(x)` may use the types

```text
(0, 1/(K+1), 1+1/(K+1)).
```

Its CDT rearrangement cost is

```text
tau_K = [3/(K+1)+5*(1+1/(K+1))]/9
      = 5/9+8/[9(K+1)].
```

This decreases from `13/9` at `K=0` to `5/9` as `K` grows.  Moment
cancellation is therefore a real arithmetic improvement.

## 2. Exact combinations of five-term identities

Let `I_(a,b)(t)` be the normalized five-term G-function from
`FIVE-TERM-DILOG-NOGO.md`, so that

```text
I_(a,b)(1)=log(2)log(3).
```

For `K+1` selected identities, rational weights are determined by

```text
sum_i w_i=1,
sum_i w_i*T_(i,n)=0,  1<=n<=K.
```

The resulting function still takes the target value at `t=1` and has its
first `K` moments zero.  All duplicate dilogarithm arguments are combined
before singularities are computed.

## 3. Search result

An exhaustive exact search over the pool

```text
1<=a,b<=4
```

tested every nonsingular system of two, three, and four identities, giving
respectively `K=1,2,3`.  For each system the computation:

1. solves the moment equations over `Q`;
2. combines equal dilogarithm arguments exactly;
3. computes the least geometric scaling denominator;
4. removes cancelled singularities;
5. minimizes Hempel's bound over every surviving puncture pair.

The best upper bounds found were

```text
K=1: 9*I_(1,1)-8*I_(2,1),   tau=1,
     R <= 0.563337, log(R)-tau < -1.5738;

K=2: (63/4)*I_(1,1)-17*I_(2,1)+(9/4)*I_(2,2),
     tau=23/27,
     R <= 0.203655, log(R)-tau < -2.4431;

K=3: best pair upper bound R <= 0.121580,
     tau=7/9,
     log(R)-tau < -2.8849.
```

The quoted `R` values are deliberately loose Hempel upper bounds; exact
Agard radii are no larger.  Thus every tested moment-cancelled combination is
rigorously incapable of satisfying `log R>tau_K`.

## 4. Interpretation

The arithmetic idea works, but this five-term basis is geometrically
inefficient.  Each extra identity introduces rational arguments with new
denominators; after common scaling, the union contains very close punctures.
A viable use of moment cancellation must keep a fixed or tightly controlled
singularity set while varying coefficient vectors.  Natural places to look
are:

- functional relations within one fixed Bloch-group configuration;
- rational pullbacks sharing the same critical-value set;
- higher-rank pooled G-functions where moment conditions are imposed across
  solutions of one differential module rather than across unrelated modules.

The companion script `computations/moment_cancelled_dilog_search.py` performs
the exact search and can enlarge the exponent pool or cancellation order.
