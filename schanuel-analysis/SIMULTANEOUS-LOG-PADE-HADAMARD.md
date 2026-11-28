# A simultaneous-log Pade route to `log(2)log(3)`

## 1. Source audit and a consistent root-endpoint variant

The logarithmic example on page 190 of the Hata/Hermite--Pade survey uses

```text
phi(t)=t(t-1/2)(t-1/3)
```

and the kernel

```text
6^(3n) phi(t)^(2n)/(t-1)^(3n).
```

The displayed second path is `1/3 -> 1/4`, but its logarithmic part is
`log(9/8)`, not the printed `log(3/4)`.  This is an actual inconsistency, not
an OCR artifact: the PDF page and a 12x rendering both show exponent `3n` in
the two denominators and lower endpoint `1/3` in the second integral.

There is a simpler consistent variant using two roots of `phi`:

```text
E_2,n = 6^(3n) integral_0^(1/2) phi(t)^(2n)/(t-1)^(3n) dt,
E_u,n = 6^(3n) integral_0^(1/3) phi(t)^(2n)/(t-1)^(3n) dt.
```

Put `u=t-1` and

```text
P(u)=6 phi(1+u)=6u^3+13u^2+9u+2.
```

If

```text
a_n = 6^n [u^(3n-1)] P(u)^(2n),
```

termwise integration gives rational numbers `b_2,n,b_u,n` with

```text
E_2,n = -a_n log(2)-b_2,n,
E_u,n =  a_n(log(2)-log(3))-b_u,n.
```

Consequently

```text
h_2,n=-b_2,n              -> a_n log(2),
h_3,n=-(b_2,n+b_u,n)      -> a_n log(3),
```

with a common integer main sequence.  This is an exact construction; it does
not depend on deciding what correction the printed example intended.

## 2. Rigorous denominator bound

Set

```text
F(u)=6P(u)^2/u^3
    =216u^3+936u^2+1662u+1548+798/u+216/u^2+24/u^3.
```

For every positive exponent `k`, the coefficient of `u^k` in `F` is
divisible by `6^k`.  Therefore the coefficient of `u^k` in `F(u)^n` is also
divisible by `6^k`: in every contributing monomial, the sum of the positive
exponents is at least its net exponent.

In the rational part of either endpoint integral, the integration exponent
lies between `-3n+1` and `3n+1`.  At `u=-1/2` or `u=-2/3`, the preceding
divisibility cancels every positive power of 2 or 3 except for a bounded
factor.  The remaining integration denominator divides
`lcm(1,...,3n+1)`.  Thus

```text
den(h_2,n), den(h_3,n) | 6 lcm(1,...,3n+1).
```

Both logarithm companions have denominator type at most `3`.  Exact common
denominators through `n=300` approach type `3` from both sides, as expected
from the prime number theorem.  By contrast, retaining the printed `1/4`
endpoint gives numerical type about

```text
3 + 3 log(2) + 2 log(3) = 7.27666...,
```

so the root-endpoint choice removes a genuine fixed-prime cost.

## 3. Common recurrence and exact analytic rates

The three sequences `a_n,b_2,n,b_u,n` satisfy one order-three recurrence
with polynomial coefficients of degree eight.  It was guessed modulo large
primes and then verified exactly on every generated term.  Its characteristic
polynomial at infinity is

```text
81 r^3-396456 r^2-16848 r-128.
```

The same cubic arises without guessing.  The critical equation of `F` is

```text
18u^3+13u^2-9u-6=0,
```

and eliminating `u` between this equation and `r=F(u)` gives

```text
81r^3-396456r^2-16848r-128=0.
```

Its three real roots are

```text
r_0 = 4894.5610147346706...,
r_1 =   -0.03258937588924808...,
r_2 =   -0.00990684026406529....
```

Laplace's method is especially transparent here.  The positive saddle gives
the growth of `a_n`; the two integration intervals have maximal absolute
phase `|r_1|`.  Hence

```text
lim |a_n|^(1/n)                         = |r_0|,
limsup max(|E_2,n|,|E_u,n|)^(1/n)       = |r_1|,
|r_0/r_1|                               = 150188.853918786...,
log|r_0/r_1|                            = 11.9196488072949....
```

The numerical ratio `a_n/a_(n-1)` and the exact recurrence independently
confirm the dominant root.

## 4. The conditional Hadamard function

Define rational G-functions

```text
A(z)  = sum a_n z^n,
H_2(z)= sum h_2,n z^n,
H_3(z)= sum h_3,n z^n.
```

If `c=log(2)log(3)` is rational, then

```text
G_c(z)=H_2 star H_3-c(A star A)
```

has rational coefficients of denominator type at most `6`.  Writing

```text
H_i=log(i) A+R_i
```

coefficientwise shows that the `r_0^2` mode cancels and the new dominant
mode is at most `r_0 r_1`.  This is true recessiveness, not cancellation of a
meromorphic pole.  Perez--Marco's local monodromy formula for Hadamard
products gives the corresponding local interpretation: the diagonal
convolution of the two dominant local monodromies vanishes under the assumed
period relation.

Let `alpha_i=1/r_i`.  The finite singularities of the common recurrence have
the cubic

```text
128 alpha^3+16848 alpha^2+396456 alpha-81=0,
```

with

```text
alpha_0 =   0.0002043084143786506...,
alpha_1 = -30.6848466014940...,
alpha_2 = -100.940357706920....
```

The diagonal Hadamard points `alpha_i^2` are Galois conjugate.  Since `G_c`
has rational coefficients, cancellation at `alpha_0^2` propagates to the
three diagonal conjugates.  The remaining cross products are

```text
beta_01 =   -0.006269172354603366...,
beta_02 =   -0.02062296442991471...,
beta_12 = 3097.3393921367847....
```

Their primitive polynomial is

```text
16384z^3-50746368z^2-1364688z-6561.
```

Thus the conditional function has an enormous relative continuation gap,
but its nearest absolute remaining singularity is still close to zero.

## 5. Two coordinate audits and the present obstruction

The diagonal squares have primitive polynomial

```text
S(z)=-16384z^3+182362368z^2-157180089312z+6561.
```

The rational polynomial

```text
Y(z)=1-S(z)/S(0)
    =32z(512z^2-5698824z+4911877791)/6561
```

sends all three cancelled diagonal points to `1` and sends the cross points
to approximately

```text
-150189.9463, -494070.5610, -1.18246498307e11.
```

This looks ideal analytically, but the local inverse at zero begins with

```text
z(Y)=(729/17464454368)Y+...
```

and therefore introduces a very large fixed-prime denominator cost.  The
coordinate has merely converted the absolute coefficient growth into an
arithmetic height; it has not made it disappear.

Conversely, the polynomial

```text
1-B(z)/B(0),
```

where `B` is the cross-product cubic, sends all three genuine punctures to
one point and has derivative `-208` at zero.  Its inverse already costs
`208^n`, while the resulting once-punctured geometry has conformal radius at
most the standard value `4`.  This direction also loses the budget.

Therefore the new construction is not yet an irrationality proof.  It solves
the common-main-sequence problem and gives an unusually large exact
overconvergence ratio, but a successful arithmetic-holonomy application must
still do one of the following:

1. descend `G_c` through a ramified quotient without paying the full inverse
   coordinate height;
2. construct a low-type comparison module directly on the three-cross-point
   orbifold;
3. use a multivalent Bost--Charles map whose gain survives all finite-place
   costs.

The companion script `computations/simultaneous_log_pade.py` reproduces the
coefficients, exact recurrence checks, denominator tables, critical values,
and analytic gap.

## 6. Simple Veronese pullbacks fail the full-domain screen

A tempting response to the type `6` cost is

```text
G_c(z) -> G_c(z^d).
```

This lowers the coefficient denominator type to `6/d`.  The three genuine
cross singularities become all `d`-th roots of the three `beta` values, so
the complete domain has `3d` punctures.  For the two-function module
`1,G_c(z^d)`, the rearranged denominator cost is

```text
tau_d=4.5/d.
```

An exact two-puncture screen becomes inconclusive near `d=8`, but that is
misleading because it ignores almost all punctures.  Non-certified Liouville
FEM on the complete domain gives, on a refined mesh,

```text
d     punctures       R          log(R)-tau_d
8        24        0.70256        -0.91552
10       30        0.75787        -0.72724
12       36        0.79800        -0.60065
16       48        0.85053        -0.44314
```

The radius approaches one from below while the positive arithmetic threshold
approaches one from above.  This is not a rigorous no-go theorem, but the
stable negative sign across coarse and refined meshes rules out spending
effort on a certificate for the unmodified Veronese family.  The companion
script `computations/simultaneous_log_veronese_fem.py` reproduces this screen.
