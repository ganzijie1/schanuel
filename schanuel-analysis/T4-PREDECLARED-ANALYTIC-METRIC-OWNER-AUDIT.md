# Predeclared analytic metric owner for the derivative-orbit Wronskian

Date: 2026-11-28

## 0. Verdict

A complex evaluation point chosen after inspecting the zero set is unnecessary.
There are several canonical, predeclared analytic metrics in which the
derivative-orbit Wronskian is both nonzero and Roy-small.  The cleanest is the
Hardy norm on a fixed circle centred at the arithmetic point zero:

```text
g(z)=W_n(f)(z),
||g||_(H2(R))^2=(1/2pi) integral_0^(2pi)|g(Re^(it))|^2 dt.
```

If `ord_0 f=nu` and `n<=nu+1`, then

```text
q=ord_0 g=n(nu-n+1),
[z^q]g=(-1)^(n(n-1)/2)(I/nu!)^n
        product_(j<n) j!(nu)_j,       I=f^(nu)(0) in Z\{0}.       (0.1)
```

Parseval, Bergman orthogonality and Jensen therefore give fixed-point lower
bounds without selecting any `z_*`.  On the other hand, Cauchy gives the
Roy-small upper bound on the same predeclared circle.

This does **not** close the selected-prime product formula.  Formula (0.1) is
the same `I^n` power collapse as the low-jet determinant.  At the first
Cauchy boundary its exact lower-bound cost is

```text
n nu log(nu/R)=nU(1+o(1)),                            (0.2)
```

so it consumes the complete `nU` Wronskian gain.  If one forgets (0.1) and
uses only the fact that `g^(q)(0)` is a nonzero integer, the cost is worse:

```text
q log(q/R)=(43/23+o(1)) nU.                          (0.3)
```

A whole-plane Fock norm initially appears to save half a factorial.  But to
deduce an `exp(-nU)` Fock upper bound from Roy smallness only on the disk of
radius `R`, its Gaussian parameter must satisfy `tau R^2 >= nU` at exponent
level.  The resulting coefficient cost is again exactly `nU`, not
`o(nU)`.  Fixed sampling grids and reproducing-kernel exterior norms either
have the ambient order `N^(3+o(1))`, or encode the still unknown finite to
analytic Pluecker ratio in the dual norm of the finite functional.

```text
PREDECLARED HARDY/Bergman/JENSEN OWNER:          CONSTRUCTED
POST-HOC NONZERO POINT z_* NEEDED:               NO
ROY-SMALL UPPER BOUND IN THAT METRIC:            PROVED
ARITHMETIC LOWER BOUND AT ZERO:                  PROVED
EXACT LOWER OWNER:                               I^n POWER COLLAPSE
EXACT HARDY/MAHLER COST AT CAUCHY BOUNDARY:      nU(1+o(1))
COARSE INTEGER-DERIVATIVE COST:                  (43/23)nU(1+o(1))
LOCALIZED FOCK COST:                             nU(1+o(1))
FIXED-GRID AMBIENT INVERSE COST:                 N^(3+o(1))
FINITE A_fin PLUECKER RATIO:                     STILL OPEN
NEW STRICT PRODUCT-FORMULA SURPLUS:              NONE
SCHANUEL PROVED:                                 FALSE
```

## 1. Hardy, Bergman and Mahler metrics

Write `g(z)=sum_(k>=q) a_k z^k`.  On every predeclared circle contained in
the Roy disk, Parseval gives the exact identity

```text
||g||_(H2(R))^2=sum_(k>=q)|a_k|^2 R^(2k)
                >=|a_q|^2 R^(2q).                 (1.1)
```

The normalized Bergman norm on the disk gives

```text
||g||_(A2(R))^2=sum_(k>=q)|a_k|^2 R^(2k)/(k+1)
                >=|a_q|^2 R^(2q)/(q+1).            (1.2)
```

Jensen's formula, with the zero of order `q` removed, gives the geometric
mean or Mahler bound

```text
exp((1/2pi) integral log|g(Re^(it))|dt)
 >= |a_q|R^q.                                      (1.3)
```

Thus all three metrics use the same arithmetic normalization.  The
Wronskian Cauchy estimate from the analytic-top-exterior audit supplies

```text
||g||_(H2(R)), ||g||_(A2(R)), M_R(g)
 <= exp(-nU+O(n^2 log n+n^2|log rho|))             (1.4)
```

on a fixed inner circle/disk.  This is a genuine predeclared metric owner:
nonvanishing follows from (0.1), not from choosing a point away from the
zeros.

To prove (0.1), put `f(z)=a z^nu+O(z^(nu+1))`, where `a=I/nu!`.  The least
degree term in the Hankel determinant is the determinant of the falling
factorials `(nu)_(i+j)`.  Factoring rows and evaluating the resulting
Vandermonde determinant gives

```text
ord_0 W_n(f)=n(nu-n+1),
a_q=(-1)^(n(n-1)/2)a^n product_(j<n)j!(nu)_j.       (1.5)
```

All derivatives of `g=H_(P,n)(z,e^z)` at zero are integers because
`H_(P,n)` is integral and `D^kH_(P,n)(0,1)` is integral.  Therefore one
could replace (1.5) by `|a_q|>=1/q!`; doing so creates the strictly worse
cost (0.3).

## 2. Exact active-scale ledger

Use the active exponents

```text
n=N^(rho+o(1)),       rho=3/5,
U=N^(u+o(1)),         u=27/20,
R=N^(s+o(1)),         s=33/50.                       (2.1)
```

At the first Cauchy-integrality boundary,

```text
nu log(nu/R)=U(1+o(1)),
nu=N^(u+o(1))/((u-s)log N).                          (2.2)
```

Substitution of the exact coefficient (1.5) into (1.1)--(1.3), using
`n=o(nu)`, gives

```text
-log(|a_q|R^q)
 =n log(nu!)-sum_(j<n)log(j!)-sum_(j<n)log((nu)_j)-q log R
 =n nu log(nu/R)-n nu+O(n^2 log nu)
 =nU(1+o(1)).                                       (2.3)
```

This is not an artefact of the norm.  It is the `n`-th power of the single
integer inequality for `I`.  The Bergman factor `sqrt(q+1)` is lower order,
and Jensen has exactly the same leading term.

Using only `|g^(q)(0)|>=1` replaces (2.3) by

```text
log(q!)-q log R
 =(rho+u-s)/(u-s) nU(1+o(1))
 =(43/23)nU(1+o(1)).                                (2.4)
```

Hence neither form has the required `o(nU)` transition cost.  Formula
(2.3) is sharp enough to reach equality, but not a strict contradiction.

## 3. Why a Fock norm does not recover a surplus

For the normalized Fock norm

```text
||g||_(F_tau)^2=(tau/pi) integral_C |g(z)|^2
                                      exp(-tau|z|^2)dA(z),
```

monomials are orthogonal and

```text
||z^k||_(F_tau)^2=k!/tau^k.                         (3.1)
```

Thus (1.5) gives

```text
||g||_(F_tau)>=|a_q| sqrt(q!/tau^q).                (3.2)
```

But Roy controls `g` only for `|z|<=R`.  Outside that disk the available
bound is the ordinary exponential-polynomial growth bound.  To make the
uncontrolled tail at most `exp(-nU+o(nU))`, even before its polynomial and
frequency growth is charged, it is necessary at exponent level that

```text
tau R^2 >= nU,       tau=N^(beta+o(1)),
beta>=rho+u-2s=63/100.                              (3.3)
```

Combining (1.5), (2.2), (3.1) and the least permissible exponent in (3.3)
gives

```text
-log(|a_q|sqrt(q!/tau^q))/(nU)
 -> [u-(rho+u)/2+(rho+u-2s)/2]/(u-s)=1.             (3.4)
```

The apparent half-factorial saving is exactly repaid by Gaussian
localization.  Taking smaller `tau` invalidates the Roy-small upper bound;
taking larger `tau` only worsens the arithmetic lower bound.

There is also a structural warning.  Coefficient recovery for
`sum_s h_s(z)e^(sz)` is a multiple interpolation problem with multiplicity
about `nA` at `nB` nearby frequency nodes.  Fock interpolation requires
separation of disks whose radius grows like the square root of multiplicity;
see Borichev--Hartmann--Kellay--Massaneda,
[Geometric conditions for multiple sampling and interpolation in the Fock
space](https://arxiv.org/abs/1508.03932), Theorem 1.3.  The active growing
multiplicities do not give a free uniformly conditioned inverse frame.

## 4. Fixed grids and exterior reproducing kernels

Let `V=span(f,f',...,f^(n-1))` in a predeclared RKHS.  Its analytic exterior
norm is

```text
||f wedge ... wedge f^(n-1)||^2=det(<f^(i),f^(j)>). (4.1)
```

In an orthonormal row basis, Cauchy--Binet rewrites (4.1) as the sum of the
squares of **analytic** row minors.  It is nonzero and Roy-small.  This is a
useful coordinate-free replacement for choosing `z_*`.

It does not automatically contain the finite two-channel minor.  If
`ell_fin` is the wedge functional defining `det A_fin`, then every Hilbert
norm satisfies

```text
|ell_fin(v)| <= ||ell_fin||_(dual) ||v||.            (4.2)
```

Consequently, inserting the finite coordinate into the exterior RKHS norm
requires a bound for `||ell_fin||_(dual)`.  That dual norm is precisely the
finite-to-analytic Pluecker/metric transition which is currently open.  If
the finite coordinate is declared orthonormal by definition, (4.2) makes
the norm at least `|det A_fin|`; if it is downweighted by its selected-prime
factor, the same weight removes the finite gain.

A finite fixed sampling grid has the same issue.  Fewer than the effective
order

```text
M_H<=(nB+1)(nA+1)=N^(3+o(1))                        (4.3)
```

samples cannot be a uniqueness set uniformly: a nonzero member of the
ambient exponential-polynomial space can vanish on all of them.  A full
norming grid pays an inverse-frame cost governed by this order, which is
supercritical relative to `nU=N^(39/20+o(1))`.  Multiple sampling results
do not change the arithmetic normalization or the multiplicity count.

## 5. Rational-scalar obstruction

There is a simple test which prevents an overclaim.  If the analytic and
finite determinants were literally the same rational scalar
`Delta in Z\{0}` and `p^d | Delta`, then

```text
|Delta|_infinity>=p^d.                               (5.1)
```

It cannot simultaneously have ordinary complex absolute value
`exp(-nU+o(nU))`.  A Hermitian metric can make its norm small only by a
comparison scale whose logarithm contains at least `d log p+nU-o(nU)`.
Therefore the Wronskian and `det A_fin` can be two coordinates of one
abstract exterior line only through a nontrivial comparison period.  A
choice of Hardy, Bergman, Fock or reproducing-kernel metric does not
construct that period and cannot prove it has subcritical height.

This identifies the surviving target more narrowly:

```text
PredeclaredPeriodComparison:
  construct before seeing P a rational/adelic determinant line and a
  comparison period whose complex realization is the Hardy exterior owner,
  whose selected-prime realization is the literal two-channel A_fin owner,
  and whose total comparison height is strictly below nU.
```

The present audit proves that radial scalar norms of `W_n`, origin
coefficient extraction, full ambient sampling, and Gaussian localization do
not supply this theorem.

## 6. Reproduction

Run

```powershell
python computations/check_t4_predeclared_analytic_metric_owner.py
```

The checker verifies the exact Wronskian leading coefficient on several
independent examples, Hardy and Bergman coefficient identities,
Cauchy--Binet exterior expansion, the fixed-grid nullspace obstruction, and
the exact active ratios `43/23`, `1`, and `N^3` versus `N^(39/20)`.
