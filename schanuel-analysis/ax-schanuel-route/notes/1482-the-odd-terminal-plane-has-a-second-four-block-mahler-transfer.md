# The odd terminal plane has a second four-block Mahler transfer

## 1. Result

Let `D=2d+1>=3` and

\[
 N=(d+1)(d+2).
\]

Note 1477 constructed one exact-order-`N` vector from the difference of the
two balanced blocks.  Here we construct a second vector from four consecutive
blocks, prove the two vectors independent for every `d`, and audit the
saturated rank-two first-jet lattice.

Note 1480 proves that the top graded dimension is at most `2`; the two
independent vectors constructed here give the matching lower bound and
therefore span the whole terminal kernel over `Q`.  Their integral span need
not be saturated: its indices for `D=3,5,7,9` are `2,3,288,400`.

Neither saturation nor passage to Hasse coordinates creates a numerator
prime above `D`.  Thus both Smith directions retain the large-prime
factorial denominator.

## 2. The first direction

For

\[
 Q_{s,m}(t)=\prod_{k=0}^{s}(t-k)^m,
\]

write `R_(s,m)` for the inverse formal Laplace transform of `1/Q_(s,m)`.
The first vector is

\[
 A_d=e^{dw}R_{d,d+2}-e^{(d+1)w}R_{d+1,d+1}.              \tag{2.1}
\]

It has exact order `N`.  After normalizing each remainder to leading
derivative one, its order-`N` raw jet has only

\[
 (p=0,p=1)=\left(-{N\over2},-1\right).                   \tag{2.2}
\]

## 3. The second direction

The outer blocks `s=d-1,d+2` both have dimension

\[
 d(d+3)=N-2,
\]

the `j=1` square drop in the odd Ferrers profile
`N-j(j+1)`.  Put

\[
 Q_- =Q_{d-1,d+3},\quad Q_1=Q_{d,d+2},\quad
 Q_2=Q_{d+1,d+1},\quad Q_+=Q_{d+2,d}.                    \tag{3.1}
\]

Define

\[
\begin{aligned}
P_1(t)&=t^2-dt+v_1,\\
P_2(t)&=t^2-(d+1)t+v_2,\\
v_1&={d(3d^3+18d^2+33d+10)\over12},\\
v_2&={d(3d^3+18d^2+33d+14)\over12}.
\end{aligned}                                             \tag{3.2}
\]

Let `U_-,V_1,V_2,U_+` be the inverse Laplace transforms of

\[
 {1\over Q_-},\quad {P_1\over Q_1},\quad
 {P_2\over Q_2},\quad {1\over Q_+}.                      \tag{3.3}
\]

All four have leading order `N-3` and leading derivative one.  Set

\[
 B_d=e^{(d-1)w}U_- -3e^{dw}V_1
       +3e^{(d+1)w}V_2-e^{(d+2)w}U_+.                   \tag{3.4}
\]

The coefficients `(1,-3,3,-1)` are the third finite difference.

To prove the cancellations, let `a_s,b_s` denote the next two normalized
Laurent coefficients.  For the outer endpoints use their actual values and
choose the central values by linear interpolation:

\[
 a_1={2a_-+a_+\over3},\quad a_2={a_-+2a_+\over3},
 \qquad
 b_1={2b_-+b_+\over3},\quad b_2={b_-+2b_+\over3}.         \tag{3.5}
\]

Expanding `P_i/Q_i` at infinity gives exactly (3.2).  The third difference
annihilates constants, linear functions, and quadratics.  Formula (3.5)
therefore kills every mixed jet through total degree `N-1`.  At degree `N`,
the `p=3,q=N-3` component is

\[
 (d-1)^3-3d^3+3(d+1)^3-(d+2)^3=-6.                     \tag{3.6}
\]

Thus `B_d` has exact order `N` for every `d`.

The complete normalized order-`N` raw jet of `B_d` is supported at
`p=0,2,3`:

\[
 \left(
 {d(d+1)(d+2)(d+3)(d^2+3d+1)\over4},
 -3d(d+3),-6
 \right).                                                \tag{3.7}
\]

Since `A_d` has a nonzero `p=1` component while `B_d` has none, and `B_d`
has a nonzero `p=3` component while `A_d` has none, they are independent.
By Note 1480 they form a rational basis of the terminal plane.

## 4. Raw and Hasse contents

Let `lambda_A,lambda_B` be the primitive integral scaling factors.  All
partial-fraction denominators in (2.1) and (3.3) use root differences and
factorials at most `d+2`, together with `2,3`; hence both scales are
`D`-smooth.

The raw content of direction `A` is `lambda_A`.  By (3.7), the raw content
of direction `B` divides `6 lambda_B`.  Both are `D`-smooth.

After Hasse normalization, their exact rational contents simplify to

\[
 c_A={\lambda_A\over2(N-1)!},
 \qquad
 c_B={\lambda_B d(d+3)\over4(N-2)!}.                     \tag{4.1}
\]

Indeed `N-1=d^2+3d+1` and `N-2=d(d+3)`, so the apparently dangerous factor
in the first component of (3.7) cancels factorial factors rather than
remaining in the reduced numerator.  Therefore the reduced numerators of
both `c_A,c_B` are `D`-smooth.

After factoring these contents, the two Hasse columns have the fixed shape

\[
A=(-1,-2,0,0)^t,\qquad B=(1,0,-6,-4)^t.                \tag{4.2}
\]

Thus for their explicit sublattice the first rational determinantal content
is `gcd_Q(c_A,c_B)`, while the second is

\[
 2c_Ac_B.                                                 \tag{4.3}
\]

Let `I_d` be the index of this explicit sublattice in its saturation.  On
saturation the top determinantal content is divided by `I_d`; the first
content can only divide the old first content.  Division cannot introduce a
new numerator prime.  Hence both rational Smith invariants of the saturated
terminal plane have reduced numerator supported on primes at most `D`.

The same argument applies before Hasse normalization.  This is an all-`d`
prime-support statement; no formula for `I_d` is required.

## 5. Exact checks

The checker constructs both partial-fraction vectors, saturates their
two-dimensional integer span through the dual HNF, verifies full terminal
nullity two and next-level full rank, and computes raw and rational Hasse
determinantal divisors.

| `D` | `N` | explicit index | raw Smith invariants | Hasse invariants |
|---:|---:|---:|---|---|
| 3 | 6 | 2 | `(2,72)` | `(1/120,1)` |
| 5 | 12 | 3 | `(864,62208)` | `(1/92400,1/70)` |
| 7 | 20 | 288 | `(4478976,8062156800000)` | `(1/27159132000,225/238238)` |
| 9 | 30 | 400 | `(1289945088000000,41794220851200000000)` | `(1/6854370837946632,25/156321174009)` |

Every displayed raw invariant and every reduced Hasse numerator is
`D`-smooth.

## 6. Ferrers alternant interface

The proposed block-alternant determinant

\[
 \prod_s(\text{internal confluent factor})
 \prod_{s<t}(t-s)^{\min(r_s,r_t)}                         \tag{6.1}
\]

would, once proved for the exact Ferrers-selected rows and columns, give the
nonzero complementary minor needed for the full grlex initial ideal and its
integral stability away from primes at most `D`.  Dimension matching plus
the lower Ferrers relations would then make it sufficient.  The product
shape alone is not yet a proof: one must verify the precise exponent after
Ferrers truncation and that no omitted Schur/confluent factor vanishes.

In this interface, `A_d` is the odd `j=0` balanced-boundary relation and
`B_d` is the `j=1` four-block relation.  Higher `j` alternants govern lower
Ferrers layers, not additional terminal directions.  Note 1480 gives the
rational upper bound on top multiplicity, and the present two-vector proof
attains it; (6.1) would strengthen the integral initial-ideal refinement.
