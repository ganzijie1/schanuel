# Sylvester forms for the proper checkerboard

## 1. Two Cartesian components and the saturation warning

Use amplitude coordinates `x=i`, `y=j`, with

```text
2<=i<=L,       0<=j<=L,       i-j=epsilon mod 2.             (1.1)
```

For fixed `epsilon`, this is the disjoint union of two Cartesian grids.  If
`A,B` are the root polynomials of the even and odd `i`-sets, and `C,D` are
the corresponding `j`-root polynomials (paired according to `epsilon`), its
affine ideal is

```text
(A,C) intersect (B,D)=(A,C)(B,D).                            (1.2)
```

The equality follows because `A` and `B` are coprime.  It must not be
homogenized term by term: the two projective component ideals meet at
infinity, so the homogeneous product is not saturated.  The checkerboard
Rees ideal is

```text
[(A^h,C^h)(B^h,D^h):t^infinity]
  =(A^h,C^h) intersect (B^h,D^h).                            (1.3)
```

Thus the missing generators are precisely projective Sylvester forms.  This
explains why the naive three-generator affine Hilbert--Burch matrix did not
settle the comparison in note 215.

The quasi-tower theorem of Dong--Wang--Zhang--Li does not apply here:
quasi-tower layer sizes must be strictly decreasing, whereas both natural
checkerboard layerings have repeated widths.  Its Newton bases are useful
analogies, not a proof of (1.3).

## 2. Explicit degree `L-1` Sylvester forms

Put

```text
s=i-j,       r=i+j,       d=L-1.                              (2.1)
```

For the odd checkerboard define

```text
G_0^1=product_(q=3,5,...,2L-1)(r-q),                         (2.2)
```

and, for `1<=h<L/2`,

```text
G_h^1=
 product_(q=2h+3,2h+5,...,2L-1-2h)(r-q)
 product_(q=-2h+3,-2h+5,...,2h-1)(s-q)
 [2h r+(L-2h)s-L(2h+1)].                                    (2.3)
```

When `L` is even and `h=L/2`, replace (2.3) by the second product
alone.  Empty products are one.

For the even checkerboard, for `0<=h<(L-1)/2`, put

```text
G_h^0=
 product_(q=2h+4,2h+6,...,2L-2-2h)(r-q)
 product_(q=-2h+2,-2h+4,...,2h)(s-q)
 [(2h+1)r+(L-2h-1)s-L(2h+2)].                               (2.4)
```

When `L` is odd and `h=(L-1)/2`, use the second product alone.

### THEOREM 2.1 -- PROPER-CHECKERBOARD TOP SYMBOL BASIS

All polynomials (2.2)--(2.4) vanish on their indicated checkerboard.  Their
top homogeneous parts form bases of the degree-`d` initial ideal spaces:

```text
epsilon=1:
 r^d,
 s^(2h-1) r^(L-2h-1)[2h r+(L-2h)s];                         (2.5)

epsilon=0:
 s^(2h) r^(L-2h-2)[(2h+1)r+(L-2h-1)s],                     (2.6)
```

with the limiting pure `s^d` terms specified above.

### Proof

In (2.3), the first product kills every point in the central `r` band and
the second kills every point in the central `s` band.  The rectangle in
`(i,j)` becomes a diamond in `(s,r)`.  Outside those two bands only the two
boundary points remain; direct substitution makes the displayed linear
factor zero at both.  The same diamond argument proves (2.4), while (2.2)
is immediate.  Counting factors gives degree `L-1` and taking top parts
gives (2.5)--(2.6).

Their leading `s`-exponents are distinct: `0,1,3,5,...` in (2.5) and
`0,2,4,...` in (2.6).  Hence they are independent.  The Hilbert function
of Theorem 2.1 in note 215 says that the degree-`d` ideal dimension is
exactly `L-m_epsilon`, equal to the displayed count.  They are therefore
bases. QED.

## 3. The top multiplication determinant

Let `W_epsilon` denote the space in Theorem 2.1 and consider

```text
mu_epsilon: K[s,r]_1 tensor W_epsilon -> K[s,r]_L.           (3.1)
```

### THEOREM 3.1 -- MAXIMAL TOP MULTIPLICATION

The map (3.1) has maximal rank for every `L` and both parities.  For
`L=2k+1`, both maps are square.  In the pivot-normalized bases above,

```text
abs(det mu_0)=1,
det mu_1=(-1)^(k+1) [binom(2k,k)/4^k]^2 !=0.                 (3.2)
```

For `L=2k`, `mu_0` is injective and `mu_1` is surjective with a
one-dimensional kernel.

### Proof

Equations (2.5)--(2.6) make the multiplication matrices block bidiagonal.
For odd `L`, the only nonunit pivots in the odd checkerboard are

```text
c_h=(2k-2h+1)/(2h),       1<=h<=k.                           (3.3)
```

Elimination gives the signed square of their product.  Since

```text
product_(h=1)^k c_h
 =(1*3*...*(2k-1))/(2*4*...*2k)
 =binom(2k,k)/4^k,                                          (3.4)
```

this proves (3.2).  The even-checkerboard pivots are units.  For even `L`,
the same bidiagonal matrix ends with respectively one unused target row or
one column relation; all preceding pivots are nonzero, proving the stated
ranks. QED.

The central-binomial factor in (3.2) is the exact Hahn/Jacobi endpoint
factor anticipated in notes 169 and 195.  No qualitative interlacing
argument is needed at this local stage.

## 4. Exact graded Betti tables

Write `m=m_epsilon` as in note 215.  Theorem 3.1 and the Hilbert numerator
there give the minimal resolution of the associated graded checkerboard
ideal.

For odd `L` (`m=(L-1)/2`):

```text
0 -> S(-L-1)^m -> S(-L+1)^(L-m) -> I_epsilon ->0.           (4.1)
```

For even `L`, if `m=L/2-1`:

```text
0 -> S(-L) direct_sum S(-L-1)^m
  -> S(-L+1)^(L-m) -> I_epsilon ->0,                         (4.2)
```

whereas if `m=L/2`:

```text
0 -> S(-L-1)^m
  -> S(-L+1)^(L-m) direct_sum S(-L) -> I_epsilon ->0.        (4.3)
```

Indeed all degree-`L-1` ideal elements are minimal generators.  The
cokernel and kernel of (3.1) give the possible degree-`L` generator and
syzygy, and the Hilbert numerator forces the remaining shifts.  This proves
the sharper Betti prediction that note 215 deliberately left conditional.

## 5. What remains for the second-block comparison

The scripts

```text
tools/analyze-checkerboard-rees-saturation.py
tools/analyze-checkerboard-top-multiplication.py
```

compute respectively the projective intersection and (3.1); the latter
agrees with (3.2) through `L=11` over the rationals.

The local amplitude obstruction is now explicit: its only nonunit scalar is
the nonzero endpoint factor (3.2), and all resolution shifts are known.
This still does not by itself prove `PROPER-RECTANGLE SECOND-BLOCK
COMPARISON`.  The remaining task is to lift (2.2)--(2.4) to a homogeneous
Hilbert--Burch matrix and verify that its entries commute with the two
canonical frequency divisions by `P_B(u)` and `P_B(v)`.  Because these
summands do not overlap below `2B`, this is now a pair of one-chart chain
identities rather than an unknown Betti or regularity problem.
