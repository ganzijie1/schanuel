# Direct Hermite--Pade forms for `log(2)log(3)`

This note tests a type-II system that targets the indispensable quadratic
case directly, without polarizing into three logarithm squares.

## 1. A common-variable realization

Set

```text
f_1(z)=log(1+1/z),
f_2(z)=log(1+2/z),
f_3(z)=f_1(z)f_2(z).
```

Then

```text
f_1(1)=log(2),  f_2(1)=log(3),  f_3(1)=log(2)log(3).
```

Their Laurent coefficients at infinity are rational and explicit:

```text
[z^-k]f_1=(-1)^(k+1)/k,
[z^-k]f_2=(-1)^(k+1)2^k/k,
[z^-k]f_3=sum_{i=1}^{k-1}[z^-i]f_1 [z^-(k-i)]f_2.
```

For contact orders `(d_1,d_2,d_3)`, let `d=d_1+d_2+d_3` and solve for a
degree-`d` polynomial `Q` such that the first `d_j` negative Laurent
coefficients of `Qf_j` vanish. This is a square homogeneous rational system
with a one-dimensional kernel in every tested case. The script
`computations/direct_logproduct_pade.py` clears each row exactly and computes
the primitive integer kernel with FLINT.

## 2. Equal-contact result

For `(d_1,d_2,d_3)=(2n,2n,2n)`, write

```text
R_n=Q_n(1)log(2)log(3)-P_{3,n}(1).
```

Exact arithmetic through `n=15` gives the following representative rates:

| `n` | `log|R_n|/n` | `log D_n/n` | `log|D_nR_n|/n` |
|---:|---:|---:|---:|
| 1 | -1.239 | 2.197 | 0.958 |
| 5 | 11.375 | 3.177 | 14.553 |
| 10 | 23.543 | 4.558 | 28.102 |
| 15 | 39.309 | 5.108 | 44.418 |

Here `D_n=den(P_{3,n}(1))`. The form fails before denominator clearing: its
absolute value grows rapidly at the target point.

An exhaustive finite search over all positive product contact profiles with
total degree `6,9,12,15,18,21,24,30` also found no negative cleared-remainder
logarithm. At degree 30 the best tested profile was `(13,16,1)`, with
`log|D R|=56.842`. This is finite-order evidence, not an asymptotic theorem,
but it rules out the most direct type-II ansatz as presently normalized.

## 3. Audit of the November 2026 holonomy manuscript

The repository `literature/log-products-irrationality` contains an unreviewed
manuscript and exact/Arb computations for Lysov-type forms. It must not be
treated as established literature:

1. its Hexagon identifier `2611.00703` conflicts with an unrelated arXiv
   article under that identifier;
2. the manuscript explicitly reports substantial AI authorship and no human
   expert review;
3. its main theorems assume the still-unrefereed CDT arithmetic holonomy
   theorem, and some results inherit a stated irreducibility assumption.

The formulas nevertheless provide independently checkable diagnostics. For
the symmetric product

```text
theta_q=log(1+1/q)log(1-1/q),
```

the exact quartic recurrence yields the Koebe analytic budget

```text
L(q)=log(4*y_2(q)).
```

The denominator type in that construction has limiting cost `6`. Direct Arb
root isolation gives

| `q` | `L(q)` | `L(q)-6` |
|---:|---:|---:|
| 2 | 0.188252 | -5.811748 |
| 3 | 1.456232 | -4.543768 |
| 21 | 5.992627 | -0.007373 |
| 22 | 6.090103 | 0.090103 |

Thus the construction is near its threshold at `q=21`, but extremely far
from `q=2,3`. The manuscript's more elaborate degree-eight map reaches
`q=22`; it reports a still-negative margin at `q=21`. Even if every claimed
certificate is accepted, this does not approach the two small parameters
needed for

```text
theta_2=log^2(2)-log(2)log(3),
theta_3=2log^2(2)-3log(2)log(3)+log^2(3).
```

Moreover, separate irrationality or four-term independence statements for
`theta_2` and `theta_3` would not by themselves imply the irrationality of
`log(2)log(3)`; a joint six-dimensional statement or a direct pure-product
form would still be required.

## 4. Consequence for the main program

The direct quadratic test now has two independently failed Padé templates:

1. three-point polarization of `log^2(1-1/Z)` pays excessive interpolation
   height;
2. the common-variable type-II system above has insufficient analytic decay
   at `z=1` for every tested contact allocation.

The next viable construction must alter the potential-theoretic problem, not
only its contact orders. Plausible mechanisms are a genuine Angelesco/Nikishin
vector-equilibrium system with a tailored contour, a Rhin--Viola factorial
symmetry that supplies an exponential common divisor, or an arithmetic
holonomy theorem on a branched domain that treats the asymmetric supports
`[-1,0]` and `[-2,0]` jointly.
