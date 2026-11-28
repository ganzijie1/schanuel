# T4 growing adelic logarithm Pade-obstruction audit

Date: 2026-11-27

## 0. Verdict

Let

```text
d=3^n-1,
L_T=lcm(1,...,T-1),
m=d^T/gcd(d^T,L_T^A),
k_p=v_p(m)=max(0,Tv_p(d)-A floor(log_p(T-1))).        (0.1)
```

Suppose a rational number `x=U/V`, in lowest terms and with
`gcd(V,m)=1`, satisfies

```text
v_p(x-log_p(1+d))>=k_p       for every p|m.            (0.2)
```

Then, uniformly for `A>=2`, `T->infinity`, and `n->infinity`,

```text
log H(x) >= (1/2-o(1)) T log d
          = (1/2-o(1)) T n log 3,                     (0.3)
H(x)=max(|U|,|V|).                                    (0.4)
```

This is an elementary aggregate adelic logarithm bound obtained from the
diagonal Pade approximants to `log(1+X)` and the ordinary product formula
for a nonzero integer.  It proves the needed form of the open interface in
`T4-GROWING-LEVEL-CONORMAL-COMPRESSION-AUDIT.md`:

```text
sum_(p|m) k_p log p
 <= 2 log H(x)+o(Tn).                                 (0.5)
```

For the actual growing truncated-log character, every same-order integral
lift `b` gives such an `x=b_1/b_0` with `H(x)<=H(b)`.  Consequently

```text
log H(b) >= (1/2-o(1))Tn log3.                        (0.6)
```

Using the Hankel rigidity from the preceding audit would only strengthen
the contradiction.  Equation (0.6) already proves that the requested
`log H=o(Tn)` same-character compression is impossible.

This is a negative result for this proposed conormal supplier, not a proof
of Schanuel.  The large quotient still exists; it cannot be represented in
the same labelled coordinates with subcritical height by multiplying its
character by a unit and adding coordinatewise multiples of its modulus.

```text
GROWING ADELIC LOG APPROXIMATION BOUND:          PROVED BY PADE
BOUND CONSTANT AT LEADING SCALE:                2
RATIONAL LOG HEIGHT LOWER BOUND:                (1/2-o(1))Tn log3
SAME-CHARACTER ROW HEIGHT LOWER BOUND:          (1/2-o(1))Tn log3
SAME-ORDER o(Tn) CONORMAL COMPRESSION:           IMPOSSIBLE
ABSTRACT LARGE CYCLIC QUOTIENT STILL EXISTS:    TRUE
ACTUAL SHORT-BODY SURVIVAL:                     OPEN
SCHANUEL PROVED:                                FALSE
```

## 1. Integral diagonal Pade pair

For `s>=1`, define

```text
Q_s(X)=sum_(j=0)^s binom(s,j)binom(2s-j,s)X^j.         (1.1)
```

Let `P_s` be the degree-`s` Taylor truncation of
`Q_s(X)log(1+X)`.  Explicitly,

```text
[X^r]P_s
 =sum_(j=0)^(r-1) binom(s,j)binom(2s-j,s)
                    (-1)^(r-j+1)/(r-j),  1<=r<=s.     (1.2)
```

The diagonal Pade identity is

```text
Q_s(X)log(1+X)-P_s(X)=O(X^(2s+1)),                    (1.3)
```

and the coefficient of `X^(2s+1)` is nonzero.  Every coefficient
denominator of `P_s` divides

```text
Lambda_s=lcm(1,...,s).                                (1.4)
```

Hence

```text
Ptilde_s=Lambda_s P_s,      Qtilde_s=Lambda_s Q_s      (1.5)
```

are integral polynomials.  The standard elementary bound
`Lambda_s<=4^s`, together with

```text
binom(s,j)binom(2s-j,s)<=8^s,                         (1.6)
```

gives, for every integer `d>=2`,

```text
max(|Ptilde_s(d)|,|Qtilde_s(d)|)
 <=(s+1)^2 32^s d^s.                                 (1.7)
```

Consecutive Pade pairs have nonzero cross determinant.  More precisely,

```text
P_s Q_(s+1)-P_(s+1)Q_s
 =-2 X^(2s+1)/(s+1).                                  (1.8)
```

Indeed, put `R_s=Q_s log(1+X)-P_s`.  Then

```text
P_s Q_(s+1)-P_(s+1)Q_s
 =-R_s Q_(s+1)+R_(s+1)Q_s.                            (1.9)
```

The first term on the right starts in degree `2s+1`, with coefficient
`-[X^(2s+1)]R_s Q_(s+1)(0)!=0`, whereas the second starts in degree
`2s+3`.  The left side has degree at most `2s+1`, proving nonvanishing
without an appeal to normality.  Comparing the leading coefficient gives
the displayed constant in (1.8).  Thus at every `d!=0`, a rational number
cannot equal both consecutive approximants.  This normalization is the
`X -> -X` form of Rivoal, *Convergents and irrationality measures of
logarithms*, Rev. Mat. Iberoam. 23 (2007), Lemma 1, equations (2.1)--(2.4).

## 2. Simultaneous p-adic contact

Fix `p|d`, put `a=v_p(d)`, and expand the left side of (1.3) beyond its
contact order.  For every `r>s`, its coefficient is

```text
c_r=sum_(j=0)^s q_j(-1)^(r-j+1)/(r-j),
q_j=binom(s,j)binom(2s-j,s).                           (2.0)
```

Since `1<=r-j<=r`, every summand, and hence `c_r`, has p-adic valuation
at least `-floor(log_p r)`.  Therefore the term `c_r d^r` has valuation
at least `ra-floor(log_p r)`.  This lower bound is nondecreasing in `r`:
it rises by `a`, except when `r+1` is a power of `p`, where it rises by
`a-1>=0`; it also tends to infinity.  Thus the infinite p-adic tail
converges, and its ultrametric valuation is bounded by its first possible
degree:

```text
v_p(Q_s(d)log_p(1+d)-P_s(d))
 >=(2s+1)a-floor(log_p(2s+1)).                        (2.1)
```

Scaling by `Lambda_s` can only increase the valuation.

Take

```text
s=ceil(T/2)+1,        S in {s,s+1}.                   (2.2)
```

Then `T+3<=2S+1<=T+6`.  For `T>=9`, if `p<T`, write
`e=floor(log_p(T-1))>=1`.  Since `2S+1<2(T-1)<=p(T-1)`,
and because `A>=2`,

```text
floor(log_p(2S+1))<=e+1<=Ae.                          (2.3)
```

If `p>=T`, then `e=0` and `2S+1<=T+6<p^2` for `T>=9`, so its denominator
loss is at most one, while `(2S+1-T)a>=3` absorbs it.  The finitely many
values `T<9` can be checked directly and are irrelevant to the active
asymptotic.  Therefore, for every `p|m`,

```text
v_p(Qtilde_S(d)log_p(1+d)-Ptilde_S(d))>=k_p.           (2.4)
```

This is simultaneous in all prime divisors of `d`; no fixed-prime theorem
is being iterated.

## 3. Product-formula obstruction

For `S=s,s+1`, form the integer

```text
I_S=Qtilde_S(d)U-Ptilde_S(d)V.                         (3.1)
```

Because `V` is a unit at every `p|m`, equations (0.2) and (2.4) imply

```text
v_p(I_S)>=k_p,       hence m|I_S.                      (3.2)
```

By (1.8), at least one of `I_s,I_(s+1)` is nonzero.  Choose such an `S`.
Then (3.2), the integer product formula, and (1.7) give

```text
m<=|I_S|
 <=2H(x)(S+1)^2 32^S d^S.                             (3.3)
```

Taking logarithms,

```text
log H(x)
 >=log m-S log d-S log32-O(log S).                    (3.4)
```

From the exact gcd ledger already proved,

```text
log m=T log d-O(A omega(d)log T)
     =Tn log3-o(Tn),                                  (3.5)
```

while `S=T/2+O(1)` and `S log32+O(log S)=O(T)=o(Tn)`.
Substitution into (3.4) proves (0.3).  Rearranging gives (0.5).

For a same-character integral row lift `b`, its first coordinate is a unit
modulo `m` and, after reducing the fraction,

```text
x=b_1/b_0,       H(x)<=max(|b_0|,|b_1|)<=H(b).        (3.6)
```

The projective truncated-log congruence supplies (0.2).  Equations
(0.3) and (3.6) prove (0.6), so `log H(b)=o(Tn)` is impossible.

There is a separate, stronger conditional ledger.  If one assumes
`log H(b)=o(Tn)`, then eventually `2H(b)^2<m`, so the Hankel-minor rigidity
from the preceding audit applies and gives

```text
H(x)^A<=H(b),       hence
log H(b)>=(A/2-o(A))Tn log3.                           (3.7)
```

The direction in (3.7) is important: the `A` multiplies the rational
height lower bound; it is not a divisor.  This conditional strengthening
is not needed for (0.6).

At the active scale

```text
n=Theta(log N),  A=N^(6/5+o(1)),  T=N^(27/20+o(1)),
(A log T)/T=N^(-3/20+o(1))log N=o(1).                 (3.8)
```

Thus the gcd loss `O(An log T)` is `o(Tn)`, while the Pade coefficient
cost `O(T)` is `o(Tn)` because `n->infinity`; all displayed `o(Tn)` terms
are uniform on the stated active scale.

## 4. Applicability audit of existing theorems

The elementary Pade argument is needed because the standard named theorems
do not directly cover the moving aggregate in (0.2).

### 4.1 Ridout and the Subspace Theorem

Ridout's p-adic Roth theorem and the `S`-adic Subspace Theorem require
algebraic target points or algebraic coefficients, and a fixed finite set
of places in their standard forms.  Here the logarithmic targets are not
algebraic inputs furnished to those theorems, and both the target and
`S={p:p|3^n-1}` move with `n`.  These theorems therefore do not apply to
(0.2).  Replacing the logarithms by their finite residues would make the
linear forms algebraic but dependent on the requested precision, which is
exactly the assertion to be proved and gives no uniform Subspace-Theorem
input.

### 4.2 Bugeaud--Laurent and Yu

Bugeaud--Laurent bounds concern a fixed prime and the p-adic distance
between powers of fixed algebraic numbers, equivalently two p-adic
logarithms under multiplicative-independence hypotheses.  Our form contains
a rational constant and one logarithm, and must be summed over every moving
prime divisor of `3^n-1`.  Yu's more general logarithmic-form estimates
still have constants depending on the chosen prime, algebraic inputs,
number field, and number of logarithms.  Applying either theorem one prime
at a time does not yield a uniform aggregate constant `o(A)`.

### 4.3 Palojarvi--Seppala

Palojarvi--Seppala, *A p-adic lower bound for a linear form in logarithms*
(arXiv:2107.00971), Theorem 2.1, does allow an integer constant term.  Put
`a_p=v_p(d)` and specialize its one-logarithm parameter to `alpha_1=d`.
Its necessary positivity condition becomes exactly

```text
f=p^(2a_p)/(6 exp(1.03883)d)>1.                       (4.1)
```

At most one `p|d` can satisfy (4.1): two such primary factors would already
have total logarithm greater than `log d`.  Even for that possible dominant
prime, the asymptotic height exponent is

```text
2a_p log p /
 (2a_p log p-log d-log(6 exp(1.03883))),              (4.2)
```

which diverges at the threshold.  Its corollaries add stronger hypotheses
and do not repair the missing coverage of the other moving primes.  Thus it
cannot produce the aggregate estimate (0.5).

### 4.4 Kawashima

Kawashima, *Linear independence of values of logarithms revisited*
(arXiv:1904.01737), Theorem 2.4, treats powers of one p-adic logarithm, but
requires `delta_p(alpha)>0`.  The preceding audit computed, for
`alpha=3^n-1` and dimension `A+1`,

```text
delta_p(alpha)
 <n log3-A(A+1)(1+log2)<0.                            (4.3)
```

Thus its explicit positivity hypothesis fails at the active scale for
every relevant prime.

These failures are conditions failures, not evidence against the desired
bound.  The Pade construction above supplies the missing uniform aggregate
argument directly and with leading constant two.

## 5. Consequence for the Schanuel route

The interface `GrowingAdelicLogApproximation` is now closed negatively for
the proposed compression:

```text
GrowingAdelicLogApproximation:                      PROVED
same-projective-character o(Tn) lift:               IMPOSSIBLE
```

Therefore the large top-Smith quotient cannot be made product-formula
profitable merely by changing its generator inside the same cyclic
character.  A viable replacement must change at least one structural
ingredient: use a different quotient not projectively equivalent to the
truncated-log row, obtain cancellation against another same-object factor,
or avoid paying the labelled conormal height as an independent term.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_growing_adelic_log_pade_obstruction.py
```

The checker verifies the explicit Pade contact through order `2s`, the
nonzero next coefficient, denominator clearing, consecutive monomial cross
determinants, exact divisibility of the cross integers for actual growing
truncated-log rows, the archimedean bound, and the active exponent ledger.
