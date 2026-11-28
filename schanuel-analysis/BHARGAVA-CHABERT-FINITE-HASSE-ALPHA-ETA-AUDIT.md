# Bhargava--Chabert removed orderings versus finite Hasse lattices

Date: 2026-11-27

## 0. Verdict

Bhargava's removed-ordering algebra gives a rigorous lower comparison for the
finite consecutive-node Hasse lattice, but it is not the same lattice.  For
`S_B={0,...,B-1}`, `r=q-1`, and `V=Z_p`, there is a strict sandwich

```text
Int^{\{r\}}(S_B,V)_{<=T} subset H_B^q(T)
                          subset Int^(r)(S_B,V)_{<=T}.       (0.1)
```

Consequently the removed-ordering characteristic exponent is a lower bound
for the exact Hasse exponent.  The latter is nevertheless already given
exactly by consecutive determinantal divisors of the confluent Hasse matrix.
This produces an exact formula for the endpoint residual `eta`, while the
removed-ordering theory supplies useful one-sided bounds, not an equality.

An expanded exact scan also changes the earlier finite picture.  There are
half-rank adjacent diagonal pairs with positive residual at both ends.  The
first one in the scan order used here is

```text
(q,B,T,p)=(20,6,57,2)  ->  (21,6,58,2),
eta:          1        ->        2.                  (0.2)
```

This proves occurrence, not infinite occurrence.  More importantly, direct
calculation on the terminal characteristic quotients shows that ordinary
differentiation in the reverse lowering direction

```text
(21,6,58,2) -> (20,6,57,2)                           (0.3)
```

induces the **zero map**.  Thus positive `eta` at both vertices does not prove
strict marked transport and does not close REMBT `RE-2`.

```text
REMOVED_ORDERING_TO_HASSE_INCLUSION:                 PROVED
HASSE_TO_ORDINARY_DERIVATIVE_INCLUSION:              PROVED
BHARGAVA_EXPONENT_EQUALS_HASSE_ALPHA:                FALSE
HASSE_ALPHA_DETERMINANTAL_DIVISOR_FORMULA:            PROVED
HALFRANK_POSITIVE_DIAGONAL_PAIR_EXISTS:               PROVED
POSITIVE_DIAGONAL_PAIRS_OCCUR_INFINITELY_OFTEN:       OPEN
PAIR_20_21_DERIVATIVE_TERMINAL_MAP:                   ZERO
PAIR_20_21_RE2_STRICT_TRANSPORT:                      FALSE
SATURATED_LAYER_EXCHANGE_LOG_BOUND:                   OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Three different integer-valued polynomial lattices

Put

```text
H_B^q(T)={f in Q_p[X]: deg(f)<=T,
          f^[i](a) in Z_p for a in S_B and 0<=i<q},   (1.1)
```

where `f^[i]` is the `i`-th Hasse derivative.  The two comparison rings are

```text
Int^{\{r\}}(S_B,Z_p)
 = {f: every divided difference Phi^i(f)(a_0,...,a_i) is integral,
       0<=i<=r},                                      (1.2)

Int^(r)(S_B,Z_p)
 = {f: f^(i)(a) is integral for a in S_B, 0<=i<=r}.  (1.3)
```

Bhargava introduced `r`-removed `p`-orderings and the corresponding regular
bases in [JAMS 2009](https://doi.org/10.1090/S0894-0347-09-00638-9).
Chabert's [regular-bases survey](https://www.lamfa.u-picardie.fr/chabert/graz.survey.pdf)
states both the removed-ordering basis theorem and the general characteristic
exponent formula.  Johnson's
[CIRM account](https://doi.org/10.5802/acirm.31) explains the divided-difference
integrality interpretation.

### Theorem 1.1 (strict comparison sandwich)

For `r=q-1`, (0.1) holds.

### Proof

If all divided differences through order `r` are integral, specialize every
argument of the order-`i` divided difference to the same node `a`.  The result
is `f^[i](a)`, proving the first inclusion.  If the Hasse jets are integral,
then

```text
f^(i)(a)=i! f^[i](a) in Z_p,                          (1.4)
```

proving the second inclusion.  QED.

The first inclusion is generally strict because `H_B^q(T)` tests only
repeated-point divided differences, while `Int^{\{r\}}` also tests mixed-node
ones.  For example over `Z_2`, on `{0,2}`,

```text
f(X)=(-X^3+3X^2)/4                                   (1.5)
```

has integral values and first Hasse jets at both nodes, but
`f[0,2]=1/2` is not integral.

## 2. Characteristic exponents and exact `alpha_H`

Let `H_{B,q}(m)` be the `m` by `qB` matrix

```text
H_{B,q}(m)[n;(a,i)]=binom(n,i)a^(n-i),
0<=n<m, 0<=a<B, 0<=i<q.                              (2.1)
```

Write `Delta_{B,q,p}(m)` for the `p`-valuation of its rank-`m`
determinantal divisor, equivalently the sum of the valuations of its Smith
factors; set `Delta(0)=0`.  Duality between the jet column lattice and the
polynomial lattice gives the exact formula

```text
alpha_H(q,B,T,p)
 = Delta_{B,q,p}(T+1)-Delta_{B,q,p}(T).              (2.2)
```

Here `alpha_H` is defined by the leading-coefficient ideal

```text
lc(H_B^q(T))=p^(-alpha_H(q,B,T,p)) Z_p.              (2.3)
```

If `w_B^{\{q-1\}}(T)` denotes the removed-ordering exponent and `alpha_O`
the ordinary-derivative exponent, Theorem 1.1 reverses inclusions on leading
coefficient ideals and yields

```text
w_B^{\{q-1\}}(T) <= alpha_H(q,B,T,p)
                  <= alpha_O(q,B,T,p).               (2.4)
```

The existing Hasse/ordinary column conversion sharpens the right side to

```text
0 <= alpha_O-alpha_H <= v_p((q-1)!).                 (2.5)
```

The lower inequality is often strict.  Exact examples are

```text
(B,q,T,p)       w_B^{\{q-1\}}(T)      alpha_H
(3,4,8,2)               1                 3
(4,4,13,3)              2                 3
(7,8,16,2)              1                 4.          (2.6)
```

Thus a removed-ordering formula cannot simply replace the Hasse Smith
calculation.

Since `S_B subset Z_p`, restriction gives a further explicit lower bound

```text
w_{Z_p}^{\{r\}}(T) <= w_B^{\{r\}}(T) <= alpha_H.     (2.7)
```

Johnson's formula is

```text
w_{Z_p}^{\{r\}}(T)
 = sum_(k=1)^ell floor(T/p^k)-r ell,
where r p^ell <= T < r p^(ell+1).                    (2.8)
```

The value is zero when `T<r`.  This is a closed, inexpensive lower bound for
`alpha_H`, but it carries no exact finite-endpoint information by itself.

More generally, in Chabert's preregular setting let
`gamma_0<gamma_1<...` be the relevant distance levels and let
`q_gamma` be the number of residue classes at level `gamma`.  If `ell` is
chosen by

```text
r q_(gamma_ell) <= T < r q_(gamma_(ell+1)),           (2.9)
```

then the removed-ordering formula is

```text
w_S^{\{r\}}(T)
 =T gamma_0
  +sum_(k=1)^ell floor(T/q_(gamma_k))(gamma_k-gamma_(k-1))
  -r gamma_ell.                                      (2.10)
```

Formula (2.8) is its `Z_p` specialization.  Whenever (2.10) applies to a
comparison set containing `S_B`, restriction again turns it into a certified
lower bound for `alpha_H`.  It does not recover the mixed-versus-repeated
divided-difference information lost in Theorem 1.1, so it does not turn
(2.4) into equality.

## 3. Exact endpoint residual and removed-ordering bounds

For the old node set `S_B` and augmented set `S_(B+1)`, define

```text
g_H(q,B,T,p)=alpha_H(q,B,T,p)-alpha_H(q,B+1,T,p),    (3.1)

b(B,T,p)=v_p(floor(T/B)!/floor(T/(B+1))!),           (3.2)

eta(q,B,T,p)=max(0,g_H(q,B,T,p)-b(B,T,p)).           (3.3)
```

Substitution of (2.2) gives the exact finite formula

```text
eta=max(0,
 Delta_{B,q,p}(T+1)-Delta_{B,q,p}(T)
-Delta_{B+1,q,p}(T+1)+Delta_{B+1,q,p}(T)
-b(B,T,p)).                                          (3.4)
```

The sandwich gives valid, but generally non-sharp, endpoint bounds

```text
w_B^{\{r\}}(T)-alpha_O(q,B+1,T,p) <= g_H
 <= alpha_O(q,B,T,p)-w_{B+1}^{\{r\}}(T).             (3.5)
```

One must not subtract the two lower bounds in (2.4): inequalities for two
vertices do not control their difference.  Formula (3.5) deliberately pairs
a lower bound at one endpoint with an upper bound at the other.  Applying
`max(0, .-b)` converts it into corresponding bounds for `eta`.

This is the precise contribution of removed orderings to the exchange
problem: certified brackets and cheap screens.  Exact `eta` still belongs to
the confluent Hasse determinantal divisor.

## 4. Positive half-rank diagonal pairs

The exact DVR saturation calculation gives

```text
q=20, B=6, T=57, p=2:
alpha_old=16, alpha_aug=15, g_H=1, b=0, eta=1;

q=21, B=6, T=58, p=2:
alpha_old=16, alpha_aug=14, g_H=2, b=0, eta=2.        (4.1)
```

Both satisfy the active half-rank inequalities

```text
20 >= 2 ceil(57/6)=20,
21 >= 2 ceil(58/6)=20.                               (4.2)
```

Other exact pairs occur for the same `B=6,p=2`, for example at
`q=22->23,T=61`, `q=26->27,T=69`, `q=34->35,T=85`, and
`q=39->40,T=112`.  This disproves any inference from the earlier `q<=10`
screen that positive diagonal pairs eventually cannot occur.

It does **not** prove infinitely many pairs.  Neither the removed-ordering
sandwich nor the present finite computations give a recurrence or periodicity
theorem for the Hasse determinantal-divisor increments.  Infinite occurrence
therefore remains open.

## 5. Direct derivative action on the terminal mark

For an endpoint set `E`, let

```text
Lambda_E(q,T)=lc(H_E^q(T))=p^(-alpha_E(q,T))Z_p.     (5.1)
```

The terminal endpoint mark is the cyclic characteristic quotient

```text
M(q,B,T)=Lambda_{S_B}(q,T)/Lambda_{S_(B+1)}(q,T),    (5.2)
```

whose length is `g_H`.  Ordinary differentiation gives compatible maps on
both numerator and denominator:

```text
D:M(q+1,B,T+1)->M(q,B,T),
lc(Df)=(T+1)lc(f).                                   (5.3)
```

If `alpha_s^-` and `alpha_t^-` are the source and target old-node exponents,
then, relative to their canonical old-node generators, the scalar has
valuation

```text
v_p(T+1)+alpha_t^- - alpha_s^-.                      (5.4)
```

For (0.3), `T+1=58` and (4.1) gives

```text
source: Lambda_- =2^-16 Z_2, Lambda_+=2^-14 Z_2,
target: Lambda_- =2^-16 Z_2, Lambda_+=2^-15 Z_2.     (5.5)
```

Therefore

```text
D(2^-16)=58*2^-16=29*2^-15 in Lambda_+(target).      (5.6)
```

The entire source numerator maps into the target denominator, so

```text
D:M(21,6,58)->M(20,6,57) is zero.                    (5.7)
```

Equivalently, (5.4) has valuation `1`, while the target mark has length `1`.
This is a direct quotient calculation, not an inference from `eta`.  Because
the baseline is zero at both vertices, the same conclusion applies to the
displayed residual marks.  The pair (0.2) is therefore an availability
counterexample to a no-pair claim, but a negative RE-2 certificate for the
ordinary derivative.

## 6. What remains for RE-2 and the exchange bound

To prove infinitely many strict diagonal transports one now needs more than
positive residuals.  A successful theorem must simultaneously provide:

1. infinitely many positive terminal quotients;
2. an exact scalar formula for the chosen lowering operator on those
   quotients; and
3. unit, nonzero action after the baseline and relation quotients.

The removed-ordering theory addresses the first item only through lower
bounds, and those bounds do not survive endpoint subtraction sharply.  The
missing structural result is a recurrence, automaton, or periodicity theorem
for the confluent Hasse determinantal divisors together with the induced
lowering scalar.  Likewise, (3.4) makes `SaturatedLayerExchange` completely
finite and exact, but does not prove its logarithmic upper bound.
