# Small-prime confluent-block audit

Date: 2026-11-28

## 0. Verdict

For the remaining primes `p<s`, ordinary reduction modulo `p` has a rigid
rank saturation: both the old jet matrix and the endpoint-augmented matrix
have rank `min(N,p^2)`.  Consequently a Lucas-style rank jump modulo `p`
cannot detect primitive failure; higher `p`-adic determinantal valuations
are essential.

Two constructive `p`-adic results are proved:

1. a same-residue confluent block gives an endpoint-`1` certificate over
   `Z_(p)` through order `L s`, where
   `L=min(p-1,floor(s/p))`;
2. a one-centre Taylor expansion, combined with the largest Smith exponent,
   gives an explicit upper bound for `v_p(d_s(N))`.

Neither result yields a uniform positive `c` with primitive order `c s^2`,
because the bound degenerates at `p=2`.  No infinite quadratic primitive
subsequence is claimed.

```text
MOD_P_OLD_JET_RANK_MIN_N_P2:                         PROVED
MOD_P_ENDPOINT_AUGMENTATION_NO_RANK_JUMP:            PROVED
SAME_RESIDUE_BLOCK_PRIMITIVE_P_LOCAL_CERTIFICATE:    PROVED
P_LOCAL_NONOBSTRUCTION_THROUGH_LS:                   PROVED
TAYLOR_SMITH_ENDPOINT_VALUATION_BOUND:               PROVED
UNIFORM_POSITIVE_C_QUADRATIC_PRIMITIVE_ORDER:        OPEN
INFINITE_QUADRATIC_PRIMITIVE_SUBSEQUENCE:             OPEN
GLOBAL_PRIMITIVE_CERTIFICATE_SUBCRITICAL_HEIGHT:      OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Exact rank modulo `p`

Let

```text
J[h;(j,r)]=(h)_r j^(h-r),
0<=h<N, 0<=j,r<s.                                   (1.1)
```

Assume `p<s`.  Modulo `p`, columns with `r>=p` vanish because every product
of `r` consecutive integers contains a multiple of `p`.  Nodes with the
same residue modulo `p` give identical remaining columns.  Hence

```text
rank_Fp J <=p^2.                                     (1.2)
```

Conversely, retain nodes `0,...,p-1` and derivative orders `0,...,p-1`.
Their square confluent Vandermonde determinant is a unit modulo `p`.  Its
first `min(N,p^2)` rows are independent.  Therefore

```text
rank_Fp J=min(N,p^2).                                (1.3)
```

The endpoint node `s` has the same residue as an old node in
`0,...,p-1`, so its value column is already one of the old columns modulo
`p`.  Thus

```text
rank_Fp(J|e_s)=rank_Fp J=min(N,p^2).                 (1.4)
```

This is a negative result for a tempting method: primitive failure at the
first obstructed order cannot be proved by an augmented rank jump modulo
`p`.  The computed first obstructions at `s=4,...,10` all occur while the
two ranks in (1.4) remain equal.

## 2. Same-residue confluent block

Put

```text
L=min(p-1,floor(s/p))                                (2.1)
```

and choose the old nodes

```text
x_l=s-lp, 1<=l<=L.                                  (2.2)
```

For a polynomial `f`, set `g(y)=f(s-py)`.  Hermite interpolation at the
integer nodes `1,...,L`, each with multiplicity `s`, gives

```text
g(0)=sum_(l=1)^L sum_(r=0)^(s-1) u_(l,r) g^(r)(l)
for deg g<Ls.                                       (2.3)
```

Use normalized derivative data `g^(r)(l)/r!`.  The inverse confluent
Vandermonde has denominators made only from `l` and differences `l-l'`.
Since `L<p`, all those denominators are `p`-adic units.  Returning to `f`,

```text
g^(r)(l)=(-p)^r f^(r)(s-lp),                        (2.4)
```

and

```text
v_p(p^r/r!)=r-v_p(r!)>=0.                           (2.5)
```

Thus every coefficient in the resulting ordinary-derivative formula lies
in `Z_(p)`, and the endpoint coefficient is exactly one.  Consequently

```text
v_p(d_s(N))=0 for N<=s min(p-1,floor(s/p)).          (2.6)
```

This is a primitive local certificate, not a cleared-denominator multiple.
For fixed odd `p` and large `s`, it gives order `(p-1)s`.  It does not by
itself give quadratic order because `L<p`, and at `p=2` it gives only `s`.

## 3. Taylor--Smith valuation bound

Let

```text
a=floor(log_p s), j=s-p^a.                          (3.1)
```

Then `j` is an old node.  In exponential coordinates,

```text
e^(sz)=e^(jz) sum_(r>=0)(p^(ar)/r!)z^r.             (3.2)
```

The terms `r<s` are a `Z_(p)`-linear combination of old ordinary-derivative
columns.  For rows below `N`, the remaining tail is coordinatewise divisible
by `p^K`, where

```text
K=K_p(s,N)=min_(s<=r<N)(a r-v_p(r!)).                (3.3)
```

Legendre's formula makes this a digit-sum expression:

```text
a r-v_p(r!)
 =((a(p-1)-1)r+digit_sum_p(r))/(p-1).                (3.4)
```

The minimum cannot in general be replaced by its value at `r=s`: crossing
a higher power of `p` can create a local drop.  Formula (3.4) is the exact
Lucas--Kummer combinatorics of the one-centre tail.

Let `E_p(s,N)` be the `p`-valuation of the largest nonzero Smith invariant
of the old `N` by `s^2` jet matrix.  It is the exponent of the `p`-primary
cokernel, so `p^E Z_p^N` lies in the old column lattice.  From (3.2)--(3.3),

```text
v_p(d_s(N)) <=max(0,E_p(s,N)-K_p(s,N)).              (3.5)
```

Formula (3.5) is a computable combinatorial upper bound.  In particular,
`E_p(s,N)<=K_p(s,N)` is a sufficient primitive criterion at `p`.
Finite Smith computations show that this criterion proves several of the
larger small primes harmless, but is too weak for `p=2,3` near the observed
quadratic primitive orders.

## 4. Coefficient height

The block certificate (2.3) can be written with the standard cardinal
Hermite polynomials.  Their numerators and denominators are products of at
most `Ls` integers of size `O(Ls)`.  After the scaling (2.4), a crude bound is

```text
log H_p=O(Ls log(Ls)+s log p).                       (4.1)
```

This is the height of a `p`-local rational certificate whose denominators
are prime to `p`.  It is not a global integer certificate.  Combining local
certificates by Smith/Hermite normal form gives a generic determinant bound,
but no `o(N_active)` global height estimate follows.  The distinction is
essential: local endpoint coefficient one proves absence of a `p`-factor,
whereas clearing denominators at all other primes would change the global
endpoint multiplier.

## 5. Consequences and remaining target

Together with the previous large-prime theorem, the finite-place problem is
now partitioned as follows:

```text
p>=s: no obstruction by a unit full confluent determinant;
p<s, N<=Ls: no obstruction by the same-residue block;
p<s, larger N: higher p-adic Smith valuations are required. (5.1)
```

The exact rank formula (1.4) rules out a proof based only on Lucas/Kummer
rank modulo `p`.  A quadratic theorem needs a genuinely higher-level
`p`-ordering or a multilevel version of the block construction that controls
ordinary derivative factorials, especially at `p=2`.

No counterexample to a uniform quadratic primitive lower bound was found,
but the present results do not prove one or an infinite quadratic
subsequence.

## 6. Reproduction

Run

```powershell
python computations/check_t4_h3_small_prime_confluent_block.py
```
