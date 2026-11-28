# Half-rate Hermite core: the depth-one primorial theorem

Date: 2026-11-28

## 0. Verdict

For the literal origin-jet matrix

```text
J_s(a,B)[k,(i,j)]=(k)_i j^(k-i),
0<=k<s, 0<=i<=a, 0<=j<=B,
```

put

```text
H_s(a,B)=det(J_s J_s^t)/Delta_s(a,B)^2,
Q_d(a,B)=H_(d+1)(a,B)/H_d(a,B).
```

The general half-rate target

```text
2(d+1)<=(a+1)(B+1)  ==>  Q_d(a,B)>=1              (0.1)
```

remains open.  This audit proves its complete derivative-depth-one case:

```text
DepthOneHalfRateTheorem:
  Q_d(1,B)>=1 for every 0<=d<=B.                   (0.2)
```

The proof uses the two disjoint one-layer windows, the exact ordinary Hahn
multipliers, and a genuinely arithmetic gain.  If

```text
m_d(B)=d!/g_d(1,B),
g_d(a,B)=Delta_(d+1)(a,B)/Delta_d(a,B),            (0.3)
```

then

```text
Q_d(1,B)
 >=m_d(B)^2 (Q_d(0,B)+Q_(d-1)(0,B)),               (0.4)
product_(p prime,p<=d) p  divides m_d(B).           (0.5)
```

The primorial in (0.5) beats the terminal Hahn energy loss in (0.4).
This explains a feature visible in the higher-depth split experiments: a
near-square child multiplier may be much smaller than one, but its integral
window coefficient can be large enough to compensate it.

Exact bounded searches found no counterexample to (0.1), but they are
evidence only.  The theorem (0.2) is a rigorous induction base, not a proof
of the active half-rate core, whose depth is
`a=N^(15/20+o(1))`.

```text
DEPTH_ONE_HALF_RATE_HERMITE_MONOTONICITY:           PROVED
TWO_SINGLE_LAYER_INTEGER_SQUARE_CERTIFICATE:        PROVED
PRIMORIAL_DIVIDES_DEPTH_ONE_WINDOW_INDEX:           PROVED
PRIMORIAL_DOMINATES_TERMINAL_HAHN_LOSS:             PROVED
HALF_RATE_COUNTEREXAMPLE_IN_AUDITED_PACKETS:         NONE_FOUND
GENERAL_HALF_RATE_HERMITE_CORE_MONOTONICITY:         OPEN
ACTIVE_INTRINSIC_SCHUR_SMITH_BOUND:                  OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. The two one-layer windows

Assume `1<=d<=B`.  The half-rate condition for `a=1` is exactly `d<=B`.
Use the two disjoint derivative windows

```text
W_0={0},  W_1={1}.                                  (1.1)
```

Both ordinary-value child packets have full row rank: their degrees are
`d` and `d-1`, respectively, on the `B+1` nodes.  The disjoint-window
Schur--Smith inequality gives

```text
Q_d(1,B)>=m_0^2 Q_d(0,B)+m_1^2 Q_(d-1)(0,B),       (1.2)
```

where

```text
m_0=g_d(0,B)/g_d(1,B),
m_1=d g_(d-1)(0,B)/g_d(1,B).                       (1.3)
```

For consecutive ordinary values and degrees at most `B`,

```text
g_e(0,B)=e!.                                        (1.4)
```

Hence `m_0=m_1=m_d(B)=d!/g_d(1,B)`, proving (0.4).
For `d=0`, the assertion is immediate from the norm of the constant row, so
the rest of the proof assumes `d>=1`.

## 2. Why every prime at most d divides the window index

Let `b_j(x)=binom(x,j)`.  Since `d<=B`, a rational polynomial of degree at
most `d` is integral at `0,...,B` if and only if it has an expansion

```text
f=sum_(j=0)^d a_j b_j,  a_j in Z.                  (2.1)
```

The same statement applies to `f'`, whose degree is at most `d-1`.  The
derivative in the binomial basis is

```text
b_j'=sum_(k=0)^(j-1) (-1)^(j-k-1)/(j-k) b_k.       (2.2)
```

Choose a degree-`d` element of the depth-one integral-jet lattice with
leading coefficient `1/g_d(1,B)`.  Since the leading coefficient of `b_d`
is `1/d!`, its top binomial coefficient is

```text
a_d=d!/g_d(1,B)=m_d(B).                             (2.3)
```

Let `p<=d` be prime.  In the coefficient of `b_(d-p)` in `f'`, formula
(2.2) has the term `a_d/p`.  Every other term has denominator
`1,...,p-1`, hence is `p`-adically integral.  Since `f'` is integer-valued,
its `b_(d-p)` coefficient is an integer.  Therefore `p|a_d`.  This proves

```text
P_d:=product_(p prime,p<=d) p | m_d(B).             (2.4)
```

No unproved formula for the full characteristic ideal is used here.

## 3. Primorial versus the Hahn endpoint

The ordinary Hahn formula is increasing in the number of nodes `B+1`.
Consequently (0.4) and `B>=d` give

```text
Q_d(1,B)
 >=P_d^2 Q_(d-1)(0,d)
 =P_d^2 2d/binom(2d-2,d-1).                        (3.1)
```

The omitted nonnegative term `P_d^2 Q_d(0,d)` is not needed.

Write `theta(x)=sum_(p<=x) log p`, so `P_d=exp(theta(d))`.  The explicit
Rosser--Schoenfeld estimate

```text
theta(x)>0.75x for x>=36                            (3.2)
```

and `binom(2d-2,d-1)<=4^(d-1)` imply, for `d>=36`,

```text
P_d^2 2d/binom(2d-2,d-1)
 >2d exp(1.5d)/4^(d-1)>1.                          (3.3)
```

For `1<=d<36`, (3.1) is checked exactly over the integers.  The retained
single-term lower bound has minimum `2`, at `d=1` (retaining both terms in
(0.4) gives `5/2`).  This completes the
proof of (0.2).

The explicit prime estimate is from J. Barkley Rosser and Lowell
Schoenfeld, *Approximate formulas for some functions of prime numbers*,
Illinois J. Math. 6 (1962), 64--94,
DOI `10.1215/ijm/1255631807`.

## 4. Higher-depth split diagnostic

For a general half-rate packet, splitting the derivative layers into two
contiguous windows gives an exact certificate only when both child packets
have full row rank.  If the windows are `[0,c-1]` and `[c,a]`, the conditions
are

```text
d+1<=c(B+1),
d-c+1<=(a+1-c)(B+1).                                (4.1)
```

When they hold, the proven multiwindow theorem gives

```text
Q_d(a,B)>=m_0^2 Q_d(c-1,B)
            +m_1^2 Q_(d-c)(a-c,B).                 (4.2)
```

Exact examples show that either child `Q` can be below one, sometimes by a
large factor.  Therefore an induction that discards the integer squares is
invalid.  The next viable theorem must propagate the weighted state

```text
(g_child/g_parent)^2 Q_child,                       (4.3)
```

or prove that the sum in (4.2) is at least one.  The depth-one proof is the
first nontrivial instance: both integer coefficients coincide and contain
the primorial.

For the active half-rate core, `a/B=N^(3/20+o(1))`, so balanced two-window
splits satisfy (4.1) away from rounding endpoints.  What is missing is a
higher-derivative analogue of the prime-divisibility argument (2.2), not
Archimedean Hahn asymptotics alone.

## 5. Exact evidence and scope

The checker examines half-rate boundary points and their two preceding
degrees in the asymmetric packets

```text
(a,B)=(0,8),(1,6),(2,5),(3,5),(4,4),(5,4),
      (6,3),(8,3),(10,2),(12,2).                   (5.1)
```

No multiplier below one occurs.  This search is deliberately bounded and
memory-conscious.  It proves no universal statement beyond the symbolic
depth-one theorem.

Thus the useful output is:

1. a complete half-rate theorem at derivative depth one;
2. an exact prime-by-prime mechanism for the compensating Smith index;
3. a weighted two-window induction target for higher depth.

The general half-rate conjecture and the active Schanuel gate remain open.

## 6. Reproduction

Run

```powershell
python computations/check_t4_half_rate_hermite_core_depth_one_primorial.py
```

The checker uses exact integer and rational arithmetic.  It verifies the
literal `J`, `Delta`, `H`, and `Q`; the two-window certificate; prime
divisibility of the literal window index; the finite part of (3.1); selected
higher-depth half-rate packets; and all status markers.
