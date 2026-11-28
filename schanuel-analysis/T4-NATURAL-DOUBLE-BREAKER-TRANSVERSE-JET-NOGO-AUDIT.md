# Natural double breakers and the transverse-jet obstruction

Date: 2026-11-28

## 0. Verdict

Let

```text
delta=partial_Z+X partial_X,
E_(s-1)(Z)=sum_(j=0)^(s-1) Z^j/j!,
M_s=X-E_(s-1)(Z),
O_s=M_s delta^s.                                   (0.1)
```

The two natural ways to remove the one-breaker common factor are:

1. the reflected pair `O_r` and `R O_r R`;
2. the adjacent Taylor pair `O_r` and `O_(r+1)`.

Both fail before any height argument.  If `T>=2r+1`, every output, every
reflection, and every spectral translate satisfies

```text
[Z^k] e^Z partial_X Y(Z,e^Z)=0,  0<=k<r.           (0.2)
```

These are `r` transverse-jet conditions in addition to the defining
longitudinal conditions

```text
[Z^h]Y(Z,e^Z)=0,  0<=h<T.                          (0.3)
```

They are linearly independent on the finite coefficient box whenever

```text
m>r, B>=1,
T<=(m-r)(B+1)+r.                                   (0.4)
```

Consequently both natural double-breaker Toeplitz packets have rank at most

```text
m(B+1)-T-r=d_B-r.                                  (0.5)
```

At the active powers, (0.4) and `T>=2r+1` hold with large power gaps.
Thus neither pair can rationally span the literal global kernel, even if a
special congruence subpacket cancels every factorial denominator.

```text
REFLECTED_PAIR_MULTIPLIER_SCREEN:                   PASSES
ADJACENT_PAIR_MULTIPLIER_SCREEN:                    PASSES
COMMON_TRANSVERSE_JET_ORDER:                        r
TRANSVERSE_ROWS_INDEPENDENT_MOD_LONGITUDINAL_ROWS:  PROVED
REFLECTED_PAIR_FULL_TOEPLITZ_RANK:                  FALSE
ADJACENT_PAIR_FULL_TOEPLITZ_RANK:                   FALSE
FINITE_MIDDLE_ORDER_TAYLOR_FAMILY_FULL_RANK:        FALSE
DOUBLE_BREAKER_RANK_DEFICIT_LOWER_BOUND:            r
REFLECTED_PAIR_RAW_COMMON_DENOMINATOR:               (r-1)!
ADJACENT_PAIR_RAW_COMMON_DENOMINATOR:                r!
SPECIAL_CONTENT_REPAIRS_TRANSVERSE_DEFICIT:          FALSE
SCHANUEL_PROVED:                                     FALSE
```

## 1. The transverse functional

For a coefficient polynomial

```text
Y(Z,X)=sum_(i=0)^(m-1) sum_(b=0)^B y_(i,b) Z^i X^b,
```

put

```text
L_k(Y)=[Z^k] e^Z partial_XY(Z,e^Z)
      =[Z^k] sum_b b Y_b(Z)e^(bZ).                 (1.1)
```

Multiplication by `e^Z` is only a triangular invertible change among the
transverse jets.  It makes the finite matrix transparent: on the monomial
`Z^iX^b`,

```text
L_k(Z^iX^b)=0                         if k<i,
                b^(k-i+1)/(k-i)!     if k>=i.      (1.2)
```

The literal jet rows are

```text
J_h(Z^iX^b)=b^(h-i)/(h-i)!           if h>=i.      (1.3)
```

Row rescaling changes (1.2)--(1.3) into the derivative-normalized matrices
used by the earlier checkers but does not change rank.

## 2. Every natural double-breaker output loses the transverse jets

Let `P` be in the literal source kernel, so

```text
p(Z)=P(Z,e^Z)=O(Z^T).                                (2.1)
```

Restriction of `delta` to the exponential curve is ordinary
differentiation:

```text
(delta^sP)(Z,e^Z)=p^(s)(Z)=O(Z^(T-s)).              (2.2)
```

For `Y=O_sP`, use

```text
M_s(Z,e^Z)=e^Z-E_(s-1)(Z)=O(Z^s),
partial_X M_s=1.                                    (2.3)
```

The product rule gives

```text
partial_XY(Z,e^Z)
 =(delta^sP)(Z,e^Z)
  +M_s(Z,e^Z) partial_X(delta^sP)(Z,e^Z)
 =O(Z^min(s,T-s)).                                  (2.4)
```

Hence `O_r` has transverse order at least `r` when `T>=2r`, and
`O_(r+1)` has transverse order at least `r` when `T>=2r+1`.

Spectral translation replaces `Y` by `X^uY`.  Its transverse derivative on
the curve is a sum of a multiple of `Y(Z,e^Z)=O(Z^T)` and a unit times
`partial_XY(Z,e^Z)`, so (0.2) is preserved.

For a width-`W` reflection,

```text
(R_WY)(Z,X)=X^(W-1)Y(-Z,X^(-1)).                   (2.5)
```

Differentiating (2.5) shows the same two types of terms: one contains the
longitudinal value of `Y`, and the other its transverse derivative, both at
`(-Z,e^(-Z))`.  Thus reflection also preserves transverse order `r`.

This proves (0.2) for both pairs, for every rational source vector.  No
integrality, norm, or genericity hypothesis is involved.

The same calculation gives a broader classification.  For any collection
of Taylor-contact breakers `O_s` whose orders obey

```text
r<=s<=T-r,                                         (2.6)
```

equation (2.4) has order at least `r`.  Therefore an arbitrary finite union
of their outputs, reflections, and spectral translates still satisfies all
`r` equations (0.2).  Adding more middle-order Taylor breakers cannot cure
the deficit.  To escape this particular obstruction, a proposed family must
use an order below `r`, an order above `T-r`, or a genuinely different
coupler whose transverse derivative does not obey (2.4).  That is only an
escape from this no-go, not a sufficient construction.

## 3. Independence at the literal finite boundary

It remains to prove that (0.2) is not secretly implied by (0.3).  Suppose a
linear combination of the first `r` transverse rows belongs to the span of
the first `T` longitudinal rows.  Package their coefficients as polynomials

```text
deg A<T, deg Q<r.                                   (3.1)
```

Testing the alleged row identity on all monomials `Z^iX^b`, with
`0<=i<m` and `b=0,...,B`, gives

```text
A^(i)(b)=-b Q^(i)(b),  0<=i<m.                     (3.2)
```

Equivalently,

```text
A(t)+bQ(t) is divisible by (t-b)^m                 (3.3)
```

for every integer node `b=0,...,B`.  Differentiate (3.3) `r` times.
Because `deg Q<r`,

```text
A^(r)(t) is divisible by
S(t)^(m-r),  S(t)=product_(b=0)^B(t-b).             (3.4)
```

If `A^(r)` is nonzero, then

```text
deg A >=(m-r)(B+1)+r,                              (3.5)
```

contrary to (0.4).  If `A^(r)=0`, then `deg A<r<m`.
Now (3.3) has multiplicity greater than the degree of `A+bQ`, so it is a
polynomial identity.  The nodes `b=0` and `b=1` force first `A=0` and then
`Q=0`.  Therefore there was no nonzero row relation.

The augmented finite matrix `[J_T;L_r]` has exact rank `T+r`, proving
(0.5).  Notice that this is a finite-boundary argument; it does not appeal
to an infinite formal module or to a generic-rank slogan.

## 4. Active exponent check

The active schedules are

```text
r=N^(23/20+o(1)),
m=N^(6/5+o(1)),
B=N^(3/5+o(1)),
T=N^(27/20+o(1)).                                  (4.1)
```

Thus `T/r=N^(1/5+o(1))`, so `T>=2r+1`.  Also `m-r` is asymptotic to `m`,
and

```text
(m-r)(B+1)=N^(9/5+o(1)) >> T.                      (4.2)
```

Condition (0.4) therefore holds.  The forced deficit `r` has power `23/20`.
It is smaller than the one-breaker common-factor deficit, but any positive
deficit rules out the required rational span.

## 5. Denominator and height classification

The integral matrix `delta` introduces no rational denominator.  The raw
coefficient denominator of `M_s` is exactly `(s-1)!`.  Reflection and
spectral translation introduce no new rational coefficient.  Therefore:

```text
reflected pair:  common raw denominator (r-1)!,
adjacent pair:   common raw denominator lcm((r-1)!,r!)=r!.  (5.1)
```

Their logarithms are `Theta(r log r)`, already above a linear-in-`N`
allowance at the active `r`.  A special factorial-content source lattice can
cancel some or all of this denominator on individual outputs, so (5.1) is
not by itself an impossibility theorem.

The transverse obstruction is immune to that cancellation.  Passing to a
congruence sublattice, dividing the content of an integral output, taking
primitive representatives, or saturating the rational output span preserves
all homogeneous linear equations (0.2).  Hence there is no full-rank height
certificate for either natural pair: the construction fails before norms
are compared.

## 6. Reproduction

Run

```powershell
python computations/check_t4_natural_double_breaker_transverse_jet.py
```

The checker verifies the transverse identities, reflection and translation
invariance, augmented-row independence, exact rank deficits on finite
examples, denominator markers, and all active exponent inequalities.
