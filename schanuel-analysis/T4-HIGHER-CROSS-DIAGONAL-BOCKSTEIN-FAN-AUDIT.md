# Higher cross-diagonal Bockstein fan: exact coordinates and the fourth-layer obstruction

Date: 2026-11-28

## 0. Verdict

Put

```text
y=e^z-1,   v=z/y=log(1+y)/y,   u=1-v,
w=yv/u,    t=w-2.                                      (0.1)
```

For the literal ordinary-derivative endpoint lattice, assume `M>=q` and
consider `T=M+q+h`.  The maximal finite differences on the `h+2` adjacent
total-order diagonals are

```text
R_j=y^(M-1+j)v^j(v-1)^(q-1-j),   0<=j<=h+1.          (0.2)
```

They are integral old-column combinations provided `h+1<=q-1`.  After a
harmless sign, they have the common factor

```text
B=y^(M-1)u^(q-1),       (-1)^(q-1-j)R_j=B w^j.       (0.3)
```

The same-diagonal remainder of endpoint `i` is

```text
Tail_i=y^(M+i)v^i u^(q-1-i)=B y w^i.                 (0.4)
```

Thus the entire higher-fan problem is the unique truncated interpolation

```text
y w^i = P_(i,h)(w) mod y^(h+2),   deg P_(i,h)<=h+1. (0.5)
```

The logarithmic coordinate is

```text
t=y/3-y^2/9+8y^3/135-31y^4/810+O(y^5),             (0.6)
y=3t+3t^2+(6/5)t^3+(3/10)t^4+O(t^5).               (0.7)
```

Consequently the fan contracts every endpoint over `Z_2` for `h=0,1,2`.
At `h=3`, endpoint `i=0` has the unique coefficient `3/10` on `t^4`, so
the maximal-difference fan is not `Z_2`-saturated.  This is a strict no-go
for this fan, not for the literal endpoint lattice: direct Smith checks at
`h=3` remain odd and demand an additional family of non-maximal differences.

```text
HIGHER_FAN_COMMON_FACTOR_COORDINATE:                PROVED
LOGARITHMIC_CAUCHY_REVERSION_MATRIX:                PROVED
H1_MAXIMAL_FAN_INTEGRAL_CONTRACTION:                PROVED
H2_MAXIMAL_FAN_2LOCAL_CONTRACTION:                  PROVED
H3_MAXIMAL_FAN_2LOCAL_CONTRACTION:                  FALSE
H3_LITERAL_ENDPOINT_ODDNESS:                        COMPUTATIONALLY_VERIFIED
GENERAL_THREEFOLD_REDUNDANCY_ODDNESS_THEOREM:       OPEN
SCHANUEL_PROVED:                                    FALSE
```

## 1. Literal old-column support

Expanding `(v-1)^(q-1-j)` in (0.2) uses derivative powers
`j,...,q-1`.  On the total-order diagonal `M-1+j`, their node powers are
`M-1+j-r`.  Under `M>=q` these all lie in `[0,M-1]`, so each `R_j` is an
integer binomial combination of literal old columns `y^k z^r`.  This is
before any localization.

The finite-difference column transform is integral unimodular.  The
ordinary-jet row factors are common to the old and augmented systems.
Therefore a relation with coefficients in `Z_(2)` among (0.2)--(0.4) is a
relation in the localization of the literal ordinary-derivative lattice;
no Hasse or divided-power lattice is substituted.

## 2. Coordinate matrix

Let

```text
y(t)=sum_(m>=1) a_m t^m.                            (2.1)
```

The coefficients are the Lagrange-reversion, or logarithmic Cauchy,
coefficients of `t(y)=yv/u-2`:

```text
a_m=(1/m)[Y^(m-1)](Y/t(Y))^m.                      (2.2)
```

Since `w=2+t`, the coefficient matrix in the `t`-power fan basis is

```text
c_(i,r)=sum_(m=1)^r a_m binom(i,r-m)2^(i-r+m),      (2.3)
```

where a binomial coefficient outside `0<=r-m<=i` is zero.  Formula (2.3)
is triangular in the Bockstein layer `r`; converting from powers of `t` to
powers of `w` is the integral unitriangular translation `t=w-2`.

The first four inverse coefficients and endpoint coordinates are

```text
a_1=3,       a_2=3,       a_3=6/5,       a_4=3/10,

c_(i,1)=3*2^i,
c_(i,2)=3*2^i+3*i*2^(i-1),
c_(i,3)=(6/5)2^i+3*i*2^(i-1)+3*binom(i,2)2^(i-2).
                                                               (2.4)
```

All entries through `r=3` lie in `Z_(2)`.  Hence, if `q>=4`, the four
adjacent diagonals `R_0,...,R_3` prove endpoint oddness through

```text
T=M+q+2.                                             (2.5)
```

For `h=1`, only `r<=2` occurs and all coefficients are ordinary integers;
the fan gives an integral contraction.  For `h=2`, the denominator 5 is
allowed in `Z_(2)`, so it gives a 2-local contraction.

## 3. The fourth-layer obstruction

At `h=3`, five fan columns `R_0,...,R_4` are available when `q>=5`.
For endpoint `i=0`, (0.5) is simply

```text
y=3t+3t^2+(6/5)t^3+(3/10)t^4 mod t^5.              (3.1)
```

Because `t` has nonzero rational linear coefficient, this truncated
coordinate expression is unique.  Translation between the bases
`1,t,...,t^4` and `1,w,...,w^4` is unimodular over `Z_2`.  The coefficient
`3/10` has valuation `-1`; therefore no `Z_2` combination of these five
maximal-difference fan columns represents `Tail_0`.

Equivalently, the tempting assertion `t in Z_2[[y]]` is false: the
coefficient `-31/810` in (0.6) already has valuation `-1`.  Thus the
formal-parameter argument cannot be iterated without adding new columns.

This obstruction is mechanism-specific.  Literal Smith computations for
`4<=q<=7`, `q<=M<=q+2`, and `h=3` give zero 2-adic endpoint gain.  Those
examples prove that lower finite differences supply a missing fourth-layer
carry.  Identifying that second fan is the next structural task.

## 4. Relation to the first fan

For `h=0`, (2.3) gives `c_(i,1)=3*2^i`.  In the signed `R_j` basis this is
exactly the earlier identity

```text
R_1+2R_0 = (-1)^(q-2)z^(M+q-1)/(3*2^(q-1))
            mod z^(M+q).                            (4.1)
```

Thus the factor 3 is the inverse derivative of the coordinate
`t=y/3+O(y^2)`.  The denominator 5 at the third layer is harmless at the
prime 2, while the factor 2 in `a_4=3/10` precisely marks the first failure
of the single-fan contraction.

## 5. Reproduction

Run

```powershell
python computations/check_t4_higher_cross_diagonal_bockstein_fan.py
```

