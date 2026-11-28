# Filtered seed versus the actual Roy body

Date: 2026-11-28

## 0. Verdict

The fixed-rank block

```text
E_r=Z^rK_3,       Q_r=Z^rP_dagger
```

is an exact low-height block in an ambient filtered lattice, but it cannot
occur in the active Waldschmidt--Roy body, even after any polynomial
dilation or shrinkage.  There are two independent obstructions.

First, the actual coefficient box and origin depth are

```text
deg_Z P<=A_N=N^(6/5+o(1)),
deg_W P<=B_N=N^(3/5+o(1)),
T_N=Theta(N^(27/20)/log N)=N^(27/20-o(1)).             (0.1)
```

Since `P_dagger` has `Z`-degree three and origin order six, membership in
the coefficient box and in the exact origin filter requires simultaneously

```text
T_N-6 <= r <= A_N-3.                                  (0.2)
```

The interval is eventually empty because

```text
27/20-6/5=3/20>0.                                     (0.3)
```

Second, enlarging the degree box would not repair analytic ownership.  The
actual real nodes are

```text
z_(m,n)=m log 2+n log 3,       0<=m,n<=M_N,
M_N=N^(33/50+o(1)),                                    (0.4)
```

with invariant derivatives through

```text
K_N^jet=N^(32/25+o(1)).                                (0.5)
```

The selected Roy polynomial has coefficient height at most `exp(N)` and
obeys, in the stronger disk formulation,

```text
sup_(|z|<=1+cM_N)|P(z,exp z)| <= exp(-2N^(27/20+o(1))). (0.6)
```

After Cauchy, all declared grid jets are at most
`exp(-N^(27/20+o(1)))`.

The literal target has the opposite behavior.  Already at the fixed node
`z=log 3`,

```text
Q_r(log 3,3)=(log 3)^r P_dagger(log 3,3),
P_dagger(Z,3)=-65Z^3+12Z^2+150Z-96.                   (0.7)
```

The last polynomial is nonzero at `log 3`, since `log 3` is transcendental,
and `log 3>1`.  Thus (0.7) grows rather than becoming Roy-small.

At the largest one-axis node `z=M_N log 2`, the failure is on the full Roy
scale.  For every real `z>=6`,

```text
|P_dagger(z,e^z)| >= z^3 e^(2z),                      (0.8)
```

and hence

```text
log|Q_r(z,e^z)| >= (r+3)log z+2z.                     (0.9)
```

For `r>=T_N-6` and `z=M_N log 2`, the first term in (0.9) is
`Theta(N^(27/20))`, with positive sign.  The required halo has the same
power with negative sign.  Adding `C log N` for an arbitrary fixed
polynomial dilation cannot change this conclusion.

Therefore the explicit block settles only the algebraic marked-template
problem.  It is not a candidate same-owner packet in the actual Roy body.
Any viable congruence escape must use differences produced by the
Waldschmidt affine fibre, or another genuinely Roy-small packet, rather
than literal multiples of the fixed seed.

```text
ACTUAL_ROY_COEFFICIENT_BOX_RECONSTRUCTED:              PROVED
ACTUAL_ROY_NODE_SCALE_RECONSTRUCTED:                   PROVED
ACTUAL_ROY_HALO_RECONSTRUCTED:                         PROVED
FILTER_DEPTH_VERSUS_Z_DEGREE_INTERVAL:                 EMPTY
ACTIVE_DEGREE_GAP_EXPONENT:                            3/20
LOG3_NODE_LITERAL_TARGET_SMALL:                        FALSE
MAX_REAL_NODE_LITERAL_TARGET_SMALL:                    FALSE
POLYNOMIAL_DILATION_REPAIRS_LITERAL_BLOCK:             FALSE
LITERAL_ZR_K3_IS_ACTUAL_ROY_SMALL_OWNER:               FALSE
ALGEBRAIC_FILTERED_MARKED_TEMPLATE_REMAINS_VALID:      TRUE
ACTUAL_ROY_SMALL_PACKET_HITS_TEMPLATE_MOD16:           OPEN
SCHANUEL_PROVED:                                       FALSE
```

## 1. The actual body and active parameters

Let `C_(A_N,B_N)` be the coefficient lattice with monomial basis
`Z^iW^j`, `0<=i<=A_N`, `0<=j<=B_N`.  The active tuple is

```text
(t_0,t_1,s_0,s_1,u)
  =(6/5,3/5,32/25,33/50,27/20).                       (1.1)
```

The convex-body input has coefficient half-width `exp(N)`.  Its analytic
part is the disk constraint (0.6), equivalently the resulting full grid
and invariant-jet halo

```text
|(D^hP)(z_(m,n),exp z_(m,n))|
  <=h! exp(-2N^u)
  <=exp(-N^u),       0<=h<=N^s_0.                    (1.2)
```

The last inequality uses `s_0<u`.  At the origin, the left side is an
integer.  It therefore vanishes through

```text
T_N=Theta(N^u/log N),                                 (1.3)
```

where the logarithm pays for `h!`.  The relevant active comparisons are

```text
t_1<s_1,       s_0<u,       t_0<u.                    (1.4)
```

The first puts all frequency modes inside the node range, the second makes
Cauchy jets small, and the third is exactly the obstruction for the
`Z^r` seed lift.

Polynomial changes in the body mean multiplying any displayed bound by
`N^C`, or shrinking it by `N^C`, for fixed `C`.  They change logarithms by
only `O(log N)` and never change a degree cutoff.

## 2. The empty algebraic feasibility interval

The uniform Smith theorem proves

```text
ord_0 P_dagger(z,e^z)=6,
ord_0 Q_r(z,e^z)=r+6,
deg_Z Q_r=r+3,       deg_W Q_r=2.                     (2.1)
```

The `W` cutoff is harmless because `2<=B_N`.  The other two requirements
are exactly (0.2).  More generally, a fixed seed of origin order `s` and
`Z`-degree `d` can be lifted by `Z^r` inside the active box only if

```text
T_N-s<=r<=A_N-d.                                      (2.2)
```

Thus a necessary asymptotic condition for this entire mechanism is

```text
exponent(T_N)<=exponent(A_N).                         (2.3)
```

It fails here by `3/20`.  Fixed additive constants, logarithmic losses in
`T_N`, and polynomial rescaling of the body do not alter the strict power
gap.  Choosing `r<=A_N-3` preserves the degree box but supplies at most
`A_N+3` origin zeros, far short of `T_N`.  Choosing `r>=T_N-6` supplies the
filter but leaves the coefficient lattice.

## 3. Failure at the actual nodes

Write

```text
P_dagger(Z,W)=p_0(Z)+p_1(Z)W+p_2(Z)W^2,
p_0=Z^3+3Z^2+15Z+21,
p_1=-10Z^3-15Z^2-12,
p_2=-4Z^3+6Z^2+15Z-9.                                (3.1)
```

At `z=log 3`, (0.7) is approximately `-2.91275`, and `log 3>1`.
Consequently, for every polynomial allowance `N^C`,

```text
|Q_r(log 3,3)| > N^C exp(-N^u)                       (3.2)
```

for all sufficiently large `N` whenever `r` tends to infinity.  Even the
single order-zero halo row rules out the literal target.

The growing-node bound gives the scale-sharp form.  For `z>=6`, direct
estimates from (3.1) give

```text
|p_2(z)|>=2z^3,       |p_1(z)|<=37z^3,
|p_0(z)|<=40z^3.                                      (3.3)
```

Since `e^z>=e^6`,

```text
2e^(2z)-37e^z-40 >= e^(2z),                           (3.4)
```

which proves (0.8) by the reverse triangle inequality.

Take `m=M_N,n=0`.  Then

```text
z=M_N log 2=N^(s_1+o(1)),
log z=s_1 log N+O(1).                                 (3.5)
```

For the minimal filtered choice `r=T_N-6`, equations (0.9), (1.3), and
(3.5) give

```text
log|Q_r(z,e^z)| >= c_T s_1 N^u+o(N^u)                (3.6)
```

for the positive leading constant `c_T` in (1.3).  Increasing `r` only
worsens the bound.  In contrast, membership in any polynomial dilation of
the Roy body requires

```text
log|Q_r(z,e^z)| <= -N^u+O(log N).                     (3.7)
```

Thus the mismatch is a sign reversal at leading power, not a missing
polylogarithmic optimization.

For comparison, at `z=log 2<1` the factor `(log 2)^r` decays only as
`exp(-Theta(N^u/log N))`, still too slowly to meet (3.7).  The two fixed
one-step nodes already show that multiplication by `Z^r` is not a uniform
halo operation; the maximum node upgrades this to the sharp
`Theta(N^u)` failure.

## 4. Exact remaining use of the seed

None of these estimates invalidate the uniform Smith theorem or the
primitive rank-six block as algebraic statements.  They show that the
literal target cannot be the selected auxiliary polynomial and that its
six explicit companion vectors cannot be inserted into the current Roy
body.

The target residue can still serve as a class in the filtered coefficient
quotient if one finds an actual Roy-small polynomial congruent to it.  Such
a polynomial would contain many additional coefficients whose analytic
values cancel the target at all Roy nodes.  Proving existence of that
inhomogeneous cancellation is precisely the unresolved affine covering or
targeted-character problem; it cannot be inferred from the low height of
the residue representative.

