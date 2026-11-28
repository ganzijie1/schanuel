# A logarithm-square polarization route

The product `log(2)log(3)` can be converted into a linear-independence problem
for squares of three logarithms belonging to the same one-variable Padé
system. This avoids products at distinct points, but a first attempt to combine
the three separate approximations still fails quantitatively.

## 1. An exact three-point identity

Put `x=log(2)` and `y=log(3)`. The three `{2,3}`-smooth consecutive ratios
give

```text
L_1=log(1/2)=-x,
L_2=log(2/3)=x-y,
L_3=log(8/9)=3*x-2*y.
```

A direct calculation gives

```text
4*x*y=5*L_1^2+4*L_2^2-L_3^2.
```

Moreover

```text
L_1=log(1-1/2),
L_2=log(1-1/3),
L_3=log(1-1/9).
```

Thus all three squares are values at the integer points `Z=2,3,9` of the
single function `log^2(1-1/Z)`. If

```text
1, log^2(1/2), log^2(2/3), log^2(8/9)
```

were linearly independent over `Q`, then `log(2)log(3)` would be irrational.

## 2. Kawashima's Rodrigues approximants

For `m=2`, Appendix 10 of Kawashima's 2026 paper uses

```text
R_n=(n!)^(-2)*(z^n*(z-1)^n*d^n/dz^n)^2.
```

Its formal adjoint applied to `t^ell`, `ell=0,1,2`, produces a polynomial
`P_{n,ell}` of degree `2n+ell`. The moment functional for
`f(Z)=log^2(1-1/Z)` is explicit:

```text
f(Z)=sum_{k>=0} mu_k/Z^(k+1),
mu_0=0,
mu_k=2*H_k/(k+1)  for k>=1.
```

Consequently

```text
Q_{n,ell}(Z)=Phi_f((P_{n,ell}(Z)-P_{n,ell}(t))/(Z-t))
```

is rational and

```text
P_{n,ell}(Z)*f(Z)-Q_{n,ell}(Z)
```

vanishes to the prescribed Padé order at infinity. The script
`computations/kawashima_logsquare_pade.py` implements these formulas over exact
rationals, without symbolic differentiation.

## 3. Separate approximations: current diagnostic

For orders around `n=40--60`, the observed exponential rates for the `ell=0`
column are approximately

| `Z` | `log|P_n(Z)|/n` | `log|P_n(Z)f(Z)-Q_n(Z)|/n` |
|---:|---:|---:|
| 2 | 3.95 | -2.08 |
| 3 | 5.02 | -2.64 |
| 9 | 7.5 | about -3.9 |

The exact coefficient denominators have rate close to `2`, as predicted by
the two harmonic-denominator layers. These numbers are diagnostics, not
asymptotic proofs.

At these observed rates, if one separately approximates the three values and clears the
three main denominators. The error coming from the first value contains the
other two main factors and has the rough exponent

```text
-2.08+5.02+7.5 > 0.
```

It grows instead of decaying. In the same rate model, allowing different
orders `n_i` would require
simultaneously

```text
d_i*n_i > sum_{j!=i} g_j*n_j,
```

where `d_i` are the positive remainder-decay rates and `g_i` the main-factor
growth rates. The observed values have every `d_i<g_i`; summing the three
inequalities after setting `x_i=g_i*n_i` rules out a positive solution in this
empirical asymptotic model.

Kawashima notes that the Poincare-type recurrence asymptotics of these new
approximants remain to be determined. Therefore the calculation above is not
an asymptotic no-go theorem. It shows that naive equal-order external clearing
fails through order 40 and identifies the inequalities that a rigorous
unequal-order analysis would have to reverse. In any event, the existing
one-point determinant theorem alone does not prove the required joint linear
independence. The missing object is a genuine
three-point Rodrigues ideal or a holonomy theorem that treats the three
evaluations before their main denominators are multiplied.

## 4. Research target

A successful version should construct one approximation matrix for

```text
1, f(2), f(3), f(9),       f(Z)=log^2(1-1/Z),
```

with a common main denominator and a nonzero determinant. Its arithmetic cost
must be compared with the joint Green-function or vector-equilibrium decay,
not with the product of three separate denominators. This is a concrete
multi-point Hermite-Padé problem and is strictly narrower than Schanuel's full
conjecture, while still settling the indispensable `log(2)log(3)` test if
solved.

## 5. Exact-coefficient interpolation experiment

There is a natural way to avoid multiplying the three separate main
coefficients. For each order `n`, choose an integer vector

```text
c=(c_0,c_1,c_2)
```

in the exact kernel of

```text
sum_l c_l(P_{n,l}(2)-P_{n,l}(3))=0,
sum_l c_l(P_{n,l}(2)-P_{n,l}(9))=0.
```

Then `P=sum_l c_l P_{n,l}` has a common value `C` at all three points, and

```text
L_n=C*(5*f(2)+4*f(3)-f(9))
    -(5*Q(2)+4*Q(3)-Q(9))
```

is one rational linear form in `4*log(2)*log(3)`. The script
`computations/logsquare_interpolation.py` constructs the primitive kernel
vector and performs all coefficient and denominator operations exactly.

The observed rates through order 100 are

```text
log|L_n|/n                 about  10.5,
log|S-Q_n/C_n|/n           about  -6.0,
log den(Q_n/C_n)/n         about  18.4,
log(den(Q_n/C_n)*error)/n  about  12.35,
```

where `S=4*log(2)*log(3)`. Thus the normalized rational approximations do
converge, but much too slowly relative to their reduced denominators. The
integer-cleared linear forms grow rather than tend to zero.

This is not an artefact of an unsaturated three-column kernel. An independent
calculation formed the saturated integer kernel using exact integer normal
forms, applied lattice reduction, and allowed columns `ell=0,...,11`. At
orders 5 through 40 the shortest coefficient rate remained about `12.6`, and
the best cleared-form rate remained positive, between roughly `11.4` and
`12.1`. These finite-order data are a strong obstruction to this interpolation
ansatz, but they are not an asymptotic no-go theorem.

## 6. A single exact remainder integral

The moment functional has the real integral representation

```text
Phi(g)=integral_0^1 2*log(t/(1-t))*g(t) dt,
```

because its moments are

```text
integral_0^1 2*t^k*log(t/(1-t)) dt = 2*H_k/(k+1).
```

For any polynomial `P` whose values at `2,3,9` all equal `C`, the combined
remainder therefore has the exact form

```text
C*S-Q
 = integral_0^1 2*log(t/(1-t))*P(t)*W(t) dt,

W(t)=5/(2-t)+4/(3-t)-1/(9-t)
    =-(8*t^2-99*t+201)/((t-9)(t-3)(t-2)).
```

Here `W(t)>0` for `0<=t<=1`. This formula reduces both nonvanishing and
asymptotic decay to one signed integral. A genuinely new multipoint
construction must make this integral decay faster without paying the observed
exponential interpolation height. The existing three-column Rodrigues family
does not do so.
