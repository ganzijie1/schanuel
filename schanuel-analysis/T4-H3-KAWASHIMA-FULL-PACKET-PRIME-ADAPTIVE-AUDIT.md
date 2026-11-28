# Kawashima full packet and prime-adaptive saturation

Date: 2026-11-28

Source: Kawashima, *Pade approximations for products of functions*,
arXiv:2511.10057, Proposition 3.8 and Corollary 3.9.

```text
FULL_PACKET_SPANS_PADE_SPACE_FOR_S_GE_4:             PROVED
FIRST_N_TAYLOR_CONDITIONS_HAVE_RANK_N:               PROVED_BY_ODE_INITIAL_VALUES
FULL_PACKET_SPANS_ANCHORED_SPACE_FOR_S_GE_4:         PROVED
FULL_PACKET_ENDPOINT_GRADE_ONE_FOR_ALL_S:            PROVED
ROW_DENOMINATOR_PRIMES_ARE_AT_MOST_S:                PROVED
LOCAL_P_GRADE_INDEX_RECURRENCE:                      EXACT
CONSECUTIVE_Q_SIMPLE_POLE_TRANSITION:                VERIFIED_SMALL_S
TRANSITION_DENOMINATORS_SUPPORTED_ON_QPLUS1:         VERIFIED_SMALL_S__ALL_S_OPEN
PRIME_ADAPTIVE_SUBQUADRATIC_BEZOUT_HEIGHT:           OPEN
LOG_HEIGHT_LITTLE_O_S2:                              NOT_PROVED
```

This audit separates an algebraic success from the remaining metric
failure.  A finite-width packet need not have grade one, but the full
Kawashima staircase always does.  No subquadratic height bound follows.

## 1. The full staircase packet

Put

```text
N=floor(s^2/2),    q=n+1,    1<=q<=s,    1<=k<=s.
```

Let `P_(q,k)=(P_0,...,P_(s-1))` be Corollary 3.9 with `m=1`,
`r=s`, and `omega=0`.  Its degree profile is

```text
deg P_j<=q       (j<k),
deg P_j<=q-1     (j>=k),                              (1.1)
```

and Proposition 3.8 gives the exact remainder order

```text
ord sum_j P_j(t)log(1+t)^j=sq+k-1.                   (1.2)
```

Multiply by `t^(s-q)`.  The resulting vector `S_(q,k)` has every
coefficient degree at most `s`, with exact remainder order

```text
rho(q,k)=q(s-1)+s+k-1.                               (1.3)
```

The degree-`s` coefficients are boundary channels.  A legal anchored
combination must kill channels `j=1,...,s-1`; channel zero becomes the
coefficient of `t^s` moved to the endpoint coordinate.

## 2. An all-s spanning theorem

First we justify the dimension used below; row counting alone would not do
so.  Put `x=log(1+t)`, so `t=e^x-1`.  The change of basis

```text
Q(t), deg Q<=s  <-->  Q(e^x-1) in span{e^(hx):0<=h<=s}
```

is invertible (it is the ordinary binomial change of basis).  Consequently
the space of all logarithmic forms with `deg P_j<=s` is identified with

```text
E_s=span_Q {x^j e^(hx):0<=h<=s, 0<=j<s}.             (2.1)
```

It has dimension `D=s(s+1)` and is exactly the solution space of the
constant-coefficient equation

```text
L_s F=0,       L_s=product_(h=0)^s (d/dx-h)^s.       (2.2)
```

The initial-value map

```text
F |--> (F(0),F'(0),...,F^(D-1)(0))                   (2.3)
```

is an isomorphism: injectivity is uniqueness for the monic order-`D` ODE,
and both sides have dimension `D`.  Projection onto the first `N`
coordinates is therefore surjective.  Since `t=x+O(x^2)`, order at zero is
unchanged by the substitution, and the first `N` Taylor conditions in `t`
have rank exactly `N`.  Thus their kernel `W_N` has dimension `D-N`.

For fixed `q`, the orders in (1.3) form the interval

```text
I_q=[q(s-1)+s, q(s-1)+2s-1].                         (2.4)
```

The final point of `I_q` is the first point of `I_(q+1)`.  Therefore

```text
union_(q=1)^s I_q=[2s-1,s(s+1)-1].                   (2.5)
```

For `s>=4`, `N>=2s-1`.  Choose one Kawashima row for each exact order

```text
N,N+1,...,s(s+1)-1.                                  (2.6)
```

These rows are linearly independent: in any nontrivial linear combination,
the row having the least exact remainder order cannot be cancelled by rows
of strictly larger order.  Their number is

```text
s(s+1)-N,                                            (2.7)
```

which is exactly `dim W_N` by (2.1)--(2.3).  Hence the rows of the full
`q,k` packet having order at least `N` span the entire Pade space `W_N`.

The independence of the `s-1` boundary equations is also explicit rather
than assumed.  For `q=s`, the rows with `k=2,...,s` have nonzero degree-`s`
coefficient in channel `j=k-1` and zero degree-`s` coefficients in all
channels `j>=k`; this is the exact degree statement in Corollary 3.9 (and
also follows immediately from its partial fractions).  Their boundary
matrix on channels `j=1,...,s-1` is triangular with nonzero diagonal.
All these rows have order at least `s^2+1>N`.  Hence the boundary map on
`W_N` has rank `s-1`.  Its kernel is the complete rational anchored space,
of dimension

```text
s(s+1)-N-(s-1)=s^2+1-N.                              (2.8)
```

This is a spanning theorem, not a finite-dimensional extrapolation.

For `s=2,3`, the endpoint grade is checked directly.  For every `s>=4`,
the full packet spans the complete anchored rational space.  More
explicitly, the all-`s` integral solvability theorem recorded in
`SCHANUEL-TOOLCHAIN-READINESS.md`, Section 476, supplies integral
polynomials `D_j(t)` of degree less than `s` such that

```text
sum_(j=0)^(s-1) D_j(t)log(1+t)^j-t^s=O(t^N).        (2.9)
```

Thus `(D_0-t^s,D_1,...,D_(s-1))` belongs to `W_N`, has zero illegal
degree-`s` boundary channels, and has endpoint coordinate `-1`.  Since the
packet spans `W_N` over `Q`, this vector lies in the saturated integer
lattice of its boundary-legal rational span.  Consequently:

```text
endpoint(L_full_packet)=Z                            (2.10)
```

Here `L_full_packet` means the intersection of that rational span with the
ambient integer coefficient lattice, exactly as in the Smith checker.  No
claim is made that the unsaturated `Z`-span of denominator-cleared raw rows
already has endpoint grade one.

for every `s`.

The theorem explains the earlier radius-one data.  Residual grades such as
`5,21,7` are truncation artifacts; they are not obstructions in the full
Kawashima staircase.

## 3. Exact local p-adic grade recurrence

Let `W_Q` be the rational anchored space generated by any chosen packet
`Q` of `(q,k)` rows, and put

```text
L_Q=W_Q intersect Z^(s^2+1).
```

For a prime `p`, define

```text
endpoint(L_Q tensor Z_p)=p^e_p(Q) Z_p.               (3.1)
```

Choose primitive integer equations

```text
C_Q x=0,       C_Q=(C_(Q,0) | c_Q),                  (3.2)
```

where the final coordinate is the endpoint.  If `I_p(M)` denotes the
`p`-adic valuation of the full column-lattice index, then

```text
e_p(Q)=I_p(C_(Q,0))-I_p(C_(Q,0),c_Q).                (3.3)
```

Upon adjoining a block `B`, recompute only the equations lost when
`W_Q` grows to `W_(Q union B)`.  The exact update is

```text
e_p(Q union B)-e_p(Q)
 =[I_p(C_(Q union B,0))-I_p(C_(Q,0))]
 -[I_p(C_(Q union B,0),c)-I_p(C_(Q,0),c)].           (3.4)
```

It is nonpositive because endpoint ideals can only enlarge.  Equation
(3.4) is the local Smith/Bezout recurrence used by the checker.  It avoids
constructing global Bezout coefficients and can be evaluated prime by
prime using modular HNF/SNF.

For the full packet, (2.10) is equivalent to

```text
e_p(Q_full)=0 for every p.                            (3.5)
```

## 4. Which primes can occur

The partial-fraction denominator in Corollary 3.9 is built from

```text
h-h'       (0<=h,h'<=q),
j!         (0<=j<s).
```

For `q<=s`, every prime in a row denominator is therefore at most `s`.
Thus a prime-adaptive construction has only the finite set

```text
p<=s                                                   (4.1)
```

to process.  This is useful, but it is not a height estimate.

There is further finite evidence for a nearest-neighbour recurrence.  If
`S_q(t)` is the square matrix whose rows are `S_(q,k)`, exact computations
give

```text
S_(q+1)(t) S_q(t)^(-1)=t^(-1)(U_q+tV_q),             (4.2)
```

and all denominators of `U_q,V_q` are supported on primes dividing `q+1`.
The checker verifies (4.2) for `s<=4`.  An all-`s` proof of the denominator
support in (4.2) has not been completed here, so it is not used in the
grade-one theorem.

## 5. Why grade one does not settle height

The proof of (2.10) passes through rational spanning and saturation.  It
does not bound an integral change-of-basis matrix.  There are two distinct
costs:

1. local saturation may require large `p`-adic Bezout coefficients even
   though the final exponent (3.5) is zero;
2. gluing the local certificates can enlarge the Archimedean coefficients
   by the product of their moduli.

The number of relevant primes is only `pi(s)`, but their valuations and the
condition numbers of the marked minors are not bounded by that count.
Generic HNF, Cramer, or triangular remainder elimination gives at best a
supercritical bound; it does not yield

```text
log H=o(s^2).                                        (5.1)
```

A successful prime-adaptive theorem must control a **short** local Bezout
lift at every `p` and prove that the total logarithmic gluing cost is
`o(s^2)`.  Equations (3.3)-(3.4) only control the ideal, not the size of its
generators.

## 6. Reproduction

```powershell
python computations/check_t4_h3_kawashima_full_packet_prime_adaptive.py
```

The low-memory checker verifies finite instances of the ODE jet rank, order
coverage, exact full-packet dimensions
and grade one at small sizes, denominator prime support, endpoint-ideal
monotonicity on the available finite data, and the finite adjacent-transition
observation.  The local index formula (3.3) is an exact lattice identity, not
an empirical claim delegated to these samples.  No LLL or unbounded packet
search is used.
