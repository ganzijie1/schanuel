# Filtered-seed multiplication uniform Smith theorem

Date: 2026-11-28

## 0. Theorem

Put

```text
P_dag(Z,W)=
 -4W^2Z^3+6W^2Z^2+15W^2Z-9W^2
 -10WZ^3-15WZ^2-12W
 +Z^3+3Z^2+15Z+21,

Q_r=Z^r P_dag,                   r>=0,
L=partial_Z+W partial_W,
S_1P=P(Z+1,2W).
```

Let

```text
a_k=L^kQ_r,       b_k=S_1L^kQ_r,       0<=k<=2,
```

and use the exact coefficient lattice

```text
Lambda_r=direct_sum_(j=0)^2 Z[Z]_(<=r+3) W^j
```

with basis ordered first by `j=0,1,2`, then by increasing `Z` degree.
Write

```text
A_r=(a_0,a_1,a_2),       B_r=(b_0,b_1,b_2),
M_r=(A_r | B_r).                                          (0.1)
```

Then for every integer `r>=0`,

```text
Smith(A_r)=(1,1,1),
Smith(B_r)=(1,1,2),
Smith(M_r)=(1,1,1,1,1,2).                               (0.2)
```

In particular the old-node lattice is primitive.  The last new-node column
is even; put

```text
c_r=b_2/2 in Lambda_r.                                  (0.3)
```

The class of `c_r` in the relative node-adjunction quotient has exact order
two.  It is detected for every `r` by the same terminal character

```text
chi_r(P)=coefficient of Z^0 W^1 in P, modulo 2.          (0.4)
```

Moreover

```text
(D^hP_dag)(0,1)=0, 0<=h<6,
(D^hQ_r)(0,1)=0,   0<=h<r+6.                           (0.5)
```

Thus filtered good marked templates exist at every origin-filter depth:
take `r>=T-6`.  This closes the algebraic template-existence half of the
previous congruence-escape gate.  It does not prove that the actual Roy-small
lattice hits the residue of `Q_r`, nor the same-map metric/rank condition or
H12 window supply.

```text
FILTERED_SEED_MULTIPLICATION_UNIFORM_IN_R: PROVED
OLD_BLOCK_PRIMITIVE_ALL_R: PROVED
NEW_BLOCK_SMITH_ALL_R: (1,1,2)
FULL_RELATIVE_ORBIT_SMITH_ALL_R: (1,1,1,1,1,2)
HALF_COLUMN_MARK_NONZERO_ALL_R: PROVED
FIXED_TERMINAL_CHARACTER_ALL_R: COEFFICIENT_OF_W_MOD2
FILTERED_MARKED_TEMPLATE_ALL_DEPTHS: PROVED
FILTERED_MARKED_MOD16_CYLINDER_ALL_DEPTHS: PROVED
ROY_SMALL_LATTICE_HITS_TEMPLATE_RESIDUE: OPEN
SAME_MAP_INTEGRAL_METRIC_RANK_RELATIVE_EDGE: OPEN
H12_UNIFORM_WINDOW_SELECTED_RELATIVE_EDGE_SUPPLY: OPEN
SCHANUEL_PROVED: FALSE
```

## 1. Exact block formulas

Write

```text
P_dag=p_0(Z)+p_1(Z)W+p_2(Z)W^2,

p_0=Z^3+3Z^2+15Z+21,
p_1=-10Z^3-15Z^2-12,
p_2=-4Z^3+6Z^2+15Z-9.                                (1.1)
```

On the `W^j` block, `L` is `partial_Z+j`.  If
`f_(r,j)=Z^r p_j`, the six columns in that block are

```text
(partial_Z+j)^k f_(r,j)(Z),
2^j (partial_Z+j)^k f_(r,j)(Z+1),       0<=k<=2.      (1.2)
```

Multiplication by `Z` obeys the banded Pascal recurrence

```text
L(ZQ)=ZLQ+Q,
L^2(ZQ)=ZL^2Q+2LQ,                                   (1.3)
```

and after `S_1` the same recurrence has `Z+1` in place of `Z`.
Formula (1.3) explains the observed banded matrices, but Smith invariance is
not a formal consequence of the recurrence alone.  The proof uses
primitivity of each block and separation of the two node ideals.

## 2. The old block is primitive for every `r`

It is enough to prove rank three modulo every prime.  Suppose over `F_p`

```text
x_0a_0+x_1a_1+x_2a_2=0.                               (2.1)
```

On the `W^j` block this says

```text
[x_0+x_1(partial_Z+j)+x_2(partial_Z+j)^2] f_(r,j)=0. (2.2)
```

If `p` is neither `2` nor `5`, all three leading coefficients

```text
lead(p_0)=1,       lead(p_1)=-10,       lead(p_2)=-4
```

are nonzero.  Comparing the highest coefficient in (2.2) for `j=0,1,2`
gives

```text
x_0+jx_1+j^2x_2=0,       j=0,1,2.                    (2.3)
```

The Vandermonde determinant is `2`, so all `x_i` vanish.

For `p=5`, use the highest nonzero terms

```text
p_0=Z^3+...,
p_1=3 mod 5,
p_2=Z^3+... mod 5.
```

They again give (2.3), now in the order `j=0,1,2`, and the same
Vandermonde is invertible.

For `p=2`,

```text
p_0=(Z+1)^3,
p_1=Z^2,
p_2=Z+1.                                               (2.4)
```

The highest terms in the `j=0` and `j=1` blocks give

```text
x_0=0,       x_1=x_2.                                 (2.5)
```

In characteristic two, `partial_Z^2=0` on polynomials.  Substitution in the
`j=0` equation for `f_(r,2)=Z^r(Z+1)` leaves

```text
x_1 partial_Z[Z^r(Z+1)]=0.                            (2.6)
```

The derivative equals `Z^r` when `r` is even and `Z^(r-1)` when `r` is odd,
so it never vanishes.  Hence `x_1=x_2=0`.

Thus `A_r` has rank three modulo every prime.  Equivalently the gcd of its
maximal minors is one, proving

```text
Smith(A_r)=(1,1,1).                                   (2.7)
```

This also proves that the old raw lattice equals its saturation in its
rational span.

## 3. The new block has exactly one factor two

Translation `Z -> Z+1` is unimodular on the bounded coefficient lattice.
The other part of `S_1` scales the `W^j` block by `2^j`.  Hence for every odd
prime it is invertible, and Section 2 gives rank three modulo that prime.

Modulo two only the `W^0` block remains.  There

```text
f_(r,0)=Z^r(Z+1)^3,
partial_Z^2 f_(r,0)=0.                                (3.1)
```

The polynomial and its first derivative are nonzero and have different
degrees, so `B_r` has rank exactly two modulo two.

The third column is coefficientwise even.  Indeed, on `W^0` it is a second
ordinary derivative, whose coefficients contain `n(n-1)`; on every
`W^j`, `j>=1`, the factor `2^j` supplies a factor two.  Therefore (0.3) is
integral.

After division by two, the `W^1` block modulo two is

```text
[(partial_Z+1)^2 Z^(r+2)](Z+1)
  =(Z+1)^(r+2),                                        (3.2)
```

because `partial_Z^2=0` and `2 partial_Z=0` in characteristic two.  The
first two new columns have no `W^1` block modulo two.  Thus `c_r` is
independent of them.  Equivalently the new three-column wedge has exact
2-adic valuation one, proving

```text
Smith(B_r)=(1,1,2).                                   (3.3)
```

Equation (3.2) has constant coefficient one.  This is the source of the
fixed character (0.4).

## 4. Separation of the two nodes for `r>=8`

Every old column is divisible, block by block, by

```text
Z^(r-2),                                               (4.1)
```

because at most two `Z` derivatives are taken.  Every new column, and also
`c_r`, is divisible by

```text
(Z+1)^(r-2).                                          (4.2)
```

The monic polynomials in (4.1)--(4.2) are comaximal over `Z`, over every
finite field, and over `Z/4Z`; their ideal intersection is their product.
Every block of every column has degree at most `r+3`, whereas

```text
deg[Z^(r-2)(Z+1)^(r-2)]=2r-4>r+3       for r>=8.      (4.3)
```

Consequently the old and new spans have zero intersection over every
`F_p`.  For odd `p`, Sections 2--3 give dimensions `3+3`, so `M_r` has rank
six.  For `p=2`, the raw dimensions are `3+2`, so it has rank five.  Hence
the first five Smith factors are one and the sixth is a power of two.

To determine that power, replace the even last column `b_2` by its half
`c_r` and reduce modulo two.  Section 3 gives three independent new vectors

```text
b_0, b_1, c_r.
```

The same ideal-separation argument makes their span disjoint from the
three-dimensional old span.  Thus

```text
a_0 wedge a_1 wedge a_2 wedge b_0 wedge b_1 wedge c_r
  !=0 mod 2.                                          (4.4)
```

The original six-column wedge therefore has exact valuation one.  This
proves (0.2) for every `r>=8`.

## 5. The eight bounded cases

The degree separation (4.3) is not available for `0<=r<8`.  These are a
fixed finite prefix, not an extrapolation.  Exact integer Smith reduction in
the declared bases gives

```text
r       Smith(A_r)       Smith(B_r)       Smith(M_r)
0..7    (1,1,1)          (1,1,2)          (1,1,1,1,1,2). (5.1)
```

The checker reconstructs every matrix from (1.1)--(1.2); no floating-point
rank test is used.  Sections 2--4 then prove all remaining infinitely many
values.

## 6. Relative mark and origin depth

Because `A_r` is primitive, quotienting its saturation does not introduce a
hidden old-node class.  Since `M_r` has one nonunit Smith factor, the
relative cokernel is `Z/2`.  The vector `c_r` is integral, `2c_r=b_2` is a
raw new-node boundary, and (4.4), together with the eight exact base cases,
shows that `c_r` is not itself a boundary modulo the old saturation.

The character (0.4) annihilates all raw columns modulo two.  For the old
columns this follows from

```text
p_1=Z^2 mod 2,
```

so none of its first two derivatives has a constant term.  For the new raw
columns it follows from the factor two on `W^1`.  By (3.2),

```text
chi_r(c_r)=1 mod 2.                                   (6.1)
```

Thus it is a single, coefficient-labelled terminal character valid at every
depth.

The construction is stable on a full congruence cylinder.  If an integral
polynomial `P` in the same coefficient box satisfies

```text
P == Q_r mod 16,                                       (6.2)
```

then its six-column orbit matrix is congruent to `M_r` modulo 16.  The
cumulative 2-adic determinantal-divisor valuations of `M_r` are
`(0,0,0,0,0,1)`, all below four, so the minor-by-minor stability argument
preserves its 2-primary Smith form.  Odd-primary factors may change and are
not claimed to be congruence-stable.  The last column remains even, its half changes
from `c_r` by a multiple of eight, and (0.4) still detects it.  The old
three-column block remains primitive at two.  Hence (6.2) is a genuine
marked modulo-16 cylinder contained in the origin-filter kernel modulo 16.

Finally, direct differentiation gives order at least six for
`P_dag(z,exp z)` at zero.  Multiplication by `Z^r` becomes multiplication by
`z^r` on the exponential curve, proving (0.5).  Therefore for every desired
origin depth `T`, the choice

```text
r=max(0,T-6)                                           (6.3)
```

supplies an explicit filtered marked residue template.  The remaining
selection problem is whether the actual Roy-small packet reaches its class
modulo 16 while retaining the same analytic metric and window-uniform owner.

## 7. Reproduction

Run

```powershell
python computations/check_t4_filtered_seed_multiplication_uniform_smith.py
```

The checker verifies the exact formulas, all eight bounded Smith reductions,
the prime-case coefficient identities, evenness and fixed-character mark,
the degree-separation inequality, additional non-proof regression values,
and the report contract.  All matrices have six columns.
