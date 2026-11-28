# Roy quantifier and parameter closure for the Schanuel assembly

Date: 2026-11-25

## 1. Purpose

This note separates the outer Roy quantifiers from the three remaining
structural suppliers.  It proves that no uniformity in `ell`, in the
relation prime, or over a moduli space of relation models is required.
It does not assert that T2 or the common endpoint change `U_N` is closed.

## 2. One fixed admissible tuple

Use

```text
t_0=6/5,  t_1=3/5,  s_0=32/25,  s_1=33/50,  u=27/20. (2.1)
```

Then

```text
max(1,t_0,2t_1)=6/5 < 32/25=min(s_0,2s_1),
max(s_0,s_1+t_1)=32/25 < 27/20
  < 7/5=(1+t_0+t_1)/2.                                (2.2)
```

The three strict margins are respectively `2/25`, `7/100`, and `1/20`.
Thus floors, ceilings and fixed additive endpoint halos are absorbed after
one threshold.  For the multiplier/evaluation auxiliary exponent take
`e=49/40<u`.

## 3. Correct quantifier order

For a fixed positive integer `ell` and a fixed `Q`-linearly independent
tuple `y=(y_1,...,y_ell)`, put `alpha_i=exp(y_i)`.  Under the contrary
assumption

```text
trdeg_Q Q(y,alpha)<ell,                                (3.1)
```

the evaluation map from the polynomial coordinate ring to `C` has a prime
kernel `p`.  Fix this `p`, a finite based free resolution used by T4, and all
constants attached to it.  They may depend on `(ell,y,p)` but not on `N`.

The required order is

```text
for every fixed ell and y:
  assume (3.1) and fix p;
  choose the single tuple (2.1);
  choose one threshold N_0(ell,y,p);
  for every integer N>=N_0:
    obtain the Waldschmidt polynomial P_N;
    form the same CommonRoyCertificate(p,N);
    derive the negative net-exponent contradiction.
```

Roy's equivalence needs only one admissible tuple for each fixed `ell`.
It does not require one threshold uniform in all `ell` or all relation
primes.

## 4. Waldschmidt input on the same integer sequence

Roy Section 5 applies Waldschmidt's theorem with

```text
Delta=N,
r=1+(sum_i |y_i|)N^s_1,
T_0=N^t_0,
T_1=N^t_1,
U=2N^u.                                               (4.1)
```

For every sufficiently large integer `N` this gives a nonzero
`P_N in Z[X_0,X_1]` with the required partial degrees and height `<=exp(N)`.
Cauchy's inequality gives the full `ell`-node Roy-box estimate
`exp(-N^u)`.  Hence Gate C uses the same `N`, not a subsequence and not a
second auxiliary polynomial.

## 5. Integer windows and common threshold

Set, with any fixed consistent floor/ceiling convention,

```text
A_N=floor(N^t_0),  B_N=floor(N^t_1),
K_N=floor(N^s_0),  M_N=floor(N^s_1),
E_N=floor(N^e).                                      (5.1)
```

The margins in (2.2) imply, after a threshold,

```text
A_N+B_N+O_p(1)<K_N,
B_N^2 polylog(N)=o(N^u),
E_N+ell*A_N+B_N=o(N^u),
A_N polylog(N)=o(N^u).                               (5.2)
```

Every constant number of thresholds supplied by the fixed-prime T4 theorem,
the T3 finite-place theorem, raw evaluation, and the eventual T2 theorem can
therefore be replaced by their maximum.  This is legitimate only when each
supplier is an all-sufficiently-large-`N` theorem.  Finite scans in `B` and
subsequence asymptotics do not meet this condition.

## 6. Net exponent after the structural suppliers

The already proved raw costs have exponents

```text
1, e=49/40, t_0=6/5, 2t_1=6/5,
```

all strictly below `u=27/20`.  The remaining common-object cost is

```text
H_change(N)
 =log ||U_N||_(1->1)+log ||U_N^(-1)||_(1->1).        (6.1)
```

Conditional on

```text
H_change(N)=o(N^u),                                  (6.2)
```

and on the global all-parameter T2 norm/transversality theorem for the same
stabilized endpoint,
the CommonRoyCertificate ledger gives

```text
0 <= -N^u+o(N^u),                                    (6.3)
```

for every sufficiently large integer `N`, a contradiction.  Thus the outer
quantifier passage and the selected numerical parameter tuple introduce no
additional conjectural input after the structural suppliers are proved.

## 7. Exact remaining boundary

This audit closes only the parameter and quantifier compatibility of Gates
A, C and the final fixed-`ell` passage in J.  It leaves open:

1. `WeightedTerminalEstimate(N)` on the actual stabilized endpoint and its
   positive Gram.  The local terminal rank and polynomial weighted Pluecker
   bound are now closed for every `B>=5`; what remains is the exact global
   embedding/pullback, cap-to-bottom energy and primitive integral normalization;
2. the augmented based chain equivalence `U_N` with (6.2);
3. the literal type-level identification that these two theorems act on the
   same `Q_N,a_N` in the CommonRoyCertificate.

Once these are supplied, no uniform-in-`ell` limit or new Waldschmidt theorem
is required.  Roy Section 5 then converts the contradiction for arbitrary
fixed `ell` into Schanuel's conjecture.

## 8. Checker

`computations/schanuel_roy_quantifier_parameter_check.py` verifies (2.2),
the four displayed cost exponents, the floor-stable exponent comparisons,
and the exact list of structural suppliers which remain open.
