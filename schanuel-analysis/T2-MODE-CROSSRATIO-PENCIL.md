# The mode cross-ratio has an exact five-quadratic pencil

> **失效通知（2026-11-25）**：本文件原使用
> `S_(e-2)^(-1)[Delta_e^(-1)Delta_(e+1)]S_e` 作为一步 mode 传递。
> 与原始局部线性系统 `D_(j+1) X D_j^(-1)` 对照后，真实 incoming
> mode `e` 到 `e-2` 的传递应使用
> `S_(e-2)^(-1)[Delta_(e-2)^(-1)Delta_(e-1)]S_e`。因此下述五二次
> pencil、谱半径、移动二平面和两步符号结论目前只描述错位辅助族，
> **不得用于 T2 真实链**。保留本文件是为了记录可复现的索引失败证书；
> 修正版结论必须从 raw local solve 重新推导。

Date: 2026-11-25

## 1. Difference-ratio normal form

After the color gauge, put

```text
H(m)_(ik)=C_(ik)m^(rho_i-gamma_k),
Delta_e=H(e+1)-H(e).
```

The consecutive-mode cross-ratio is not an unrelated rational matrix:

```text
K_e=Delta_e^(-1)Delta_(e+1).                         (1)
```

Thus consecutive unit-mode products telescope.  The real chain moves by
two modes and contains the frame change, however, so (1) does not telescope
the required product.  In the right weight coordinates its mode-only part is

```text
M_e=S_(e-2)^(-1)K_eS_e.                              (2)
```

## 2. Inverse-free generalized pencil

There is no need to invert a generic symbolic `10 x 10` matrix.  The
characteristic numerator of (2) is exactly

```text
P_e(x)=det(x Delta_e S_(e-2)-Delta_(e+1)S_e).         (3)
```

Fraction-free elimination gives

```text
1492992 P_e(x)=q_0 q_1 q_2 q_3 q_4,

q_0=x^2+10x+1,

q_1=(6e^2+6e+1)x^2
    +2(12e^2+24e+11)x+(6e^2+18e+13),

q_2=(2e+1)(e^2+e+1)x^2
    -2(e+1)(2e^2+4e-1)x+(2e+3)(e^2+3e+3),

q_3=(e-2)^2(2e^2+2e+1)x^2
    -2(2e^4-9e^2-14e-26)x+e^2(2e^2+6e+5),

q_4=(e-2)(2e+1)(3e^2+3e+2)x^2
    -4(3e^4+6e^3-4e^2-15e-19)x
    +e(2e+3)(3e^2+9e+8).                            (4)
```

This is an exact parameter-dependent spectral certificate.  In particular,
if `a_i,c_i` are the leading and constant coefficients in (4), then

```text
det M_e=product_i(c_i/a_i)>0                         (5)
```

for every integer `e>=3`.  Formula (5) is also a polynomial-height reciprocal
certificate: all factors are explicit positive integer polynomials, and the
only endpoint zeros in the leading coefficient are the visible total factor
`(e-2)^3`.

## 3. Exact boundary of ordinary positivity

The discriminants are

```text
disc(q_0)=96,
disc(q_1)=432(e+1)^4,
disc(q_2)=-4(15e^4+60e^3+84e^2+48e+8),
disc(q_3)=-16(3e^6+10e^5+15e^4-52e^3-161e^2-182e-169),
disc(q_4)=-4(63e^6+198e^5+219e^4-456e^3
             -1968e^2-2376e-1444).                 (6)
```

After substituting `e=t+3`, the three polynomials behind the negative signs
have strictly positive coefficients.  Hence `q_2,q_3,q_4` have nonreal
conjugate roots for `e>=3`.  Their root moduli are below `4`; both roots of
`q_1` are negative and have modulus below `6`.  The unique eigenvalue of
maximum modulus is therefore

```text
-5-2sqrt(6),                                        (7)
```

the large root of `q_0`.

Consequently `M_e` cannot preserve a proper closed pointed convex cone: a
cone-preserving real linear map must have its spectral radius as a
nonnegative real eigenvalue, whereas (7) is negative.  This rules out an
ordinary one-step positive-cone or totally-positive proof in every gauge,
not just in the raw sign pattern.  A viable positivity argument must instead
use a two-step operator, a projective signed cone, or an exterior-power
orientation tailored to the cap orbit.

There is concrete evidence that the first alternative is real rather than
formal.  Put

```text
F_(j,e)=diag(((j+1)/j)^w)M_e,
P_(j,e)=F_(j+1,e-2)F_(j,e).                          (8)
```

For the exact sample set `(j,e)=(2,6),(2,8),(3,10)`, all 100 entries of
`P_(j,e)` are nonzero and its sign matrix is the same outer product

```text
left =(-,+,+,-,+,-,+,-,-,-),
right=(+,+,+,+,+,+,+,+,+,-).                        (9)
```

Thus fixed left and right diagonal sign gauges make every sampled two-step
matrix entrywise strictly positive.  Wider exact diagnostics through
`2<=j`, `6<=e<=18` show the same pattern, and the dominant eigenvalue becomes
positive.  This is not yet a theorem: the left and right signs in (9) differ,
so (9) alone is a positive map between two orthants, not an invariant cone
that can automatically be iterated.  More decisively, the determinant chain
propagates four-planes and then two-planes, so the relevant maps are the
compounds `C_4(P)` and `C_2(P)`, not `P` itself.  At `(j,e)=(2,6)`, after the
entry sign normalization, the 2025 second minors split as 904 positive and
1121 negative, and explicit fourth minors also have both signs.  Thus the
full matrix is neither totally nonnegative nor sign-regular in the required
orders; Gantmacher--Krein, ordinary variation diminution and the standard
positive Grassmannian do not close the chain.

The surviving finite task is narrower: prove a parameter-dependent cone only
for the actual cap-generated `wedge^4/wedge^2` orbit, together with strict
positivity of the bottom dual pairing; alternatively exhibit a positroid or
plabic chart in which that actual orbit and its transition are subtraction-
free.  Birkhoff--Hopf contraction becomes available only after such compatible
exterior cones have been constructed.  No such claim is used in the current
determinant proof ledger.  See `T2-LITERATURE-POSITIVE-CONE.md` for theorem-by-
theorem hypothesis matching and exact minor witnesses.

## 4. Why the five quadratics do not yet split the chain

The constant factor `q_0` defines a two-plane

```text
E_e=ker(M_e^2+10M_e+I).
```

It is a genuinely moving spectral subbundle.  Exact checks at `e=4,6` give

```text
dim E_4=dim E_6=2,
E_4 intersect E_6=0.
```

Moreover, after the actual color dilation `D_(3/2)`, the image
`D_(3/2)M_6E_6` fails the `E_4` quadratic by rank two.  Thus the fixed
quadratic is not a transported two-state summand of the chain.  This agrees
with the previously proved scalar common commutant and prevents replacing
the recurrence by five independent fixed two-state recurrences.

The useful output is narrower but rigorous: (1)--(5) give the exact
additive-difference representation, all spectral factors, orientation, and
reciprocal height of each mode step; (6)--(7) identify the precise failure of
one-step cone positivity.  The remaining global nonvanishing problem is the
action of the alternating color dilation and these moving spectral bundles
on the special cap-generated Grassmannian orbit.

## 5. Reproducer

`computations/t2_mode_crossratio_pencil.py` verifies the full symbolic
factorization (3)--(4), the discriminants, the spectral-radius bounds, the
determinant formula, the moving-bundle obstruction, and three exact instances
of the two-step sign pattern (9).  The only large symbolic operation is the
fraction-free determinant of the structured linear pencil; no generic
symbolic inverse in the parameter is formed.
