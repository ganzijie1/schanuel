# A single G-function whose value is `log(2)log(3)`

The quadratic logarithm product can be linearized into dilogarithm values and
then packaged as one rational G-function value.  This creates a direct bridge
to arithmetic holonomy, although the first radius audit gives a rigorous
obstruction to the standard template.

## 1. Weight-two linearization

Euler's reflection identity gives

```text
log(r)log(1-r)=zeta(2)-Li_2(r)-Li_2(1-r).
```

At `r=1/2` and `r=1/4`,

```text
log(1/2)log(1/2)=log^2(2),
log(1/4)log(3/4)=4log^2(2)-2log(2)log(3).
```

Eliminating `log^2(2)` and using `zeta(2)=-2Li_2(-1)` gives the exact identity

```text
log(2)log(3)
 = -3Li_2(-1)-4Li_2(1/2)+(1/2)Li_2(1/4)+(1/2)Li_2(3/4).
```

Among the positive rational `{2,3}`-unit solutions of `r+(1-r)=1`, primitive
reduction followed by the Catalan--Mihailescu theorem gives only

```text
1/9, 1/4, 1/3, 1/2, 2/3, 3/4, 8/9.
```

Modulo the symmetry `r<->1-r`, their logarithm products span four displayed
quadratic forms. Solving the exact linear system shows that every expression
of `log(2)log(3)` through these reflection products has total coefficient
`3/2` in front of `zeta(2)`. The choice using only `1/2` and `1/4` minimizes
the largest positive dilogarithm argument and hence the nearest positive
singularity within this finite S-unit family.

## 2. The G-function

Define

```text
G(t)=-3Li_2(-t)-4Li_2(t/2)+(1/2)Li_2(t/4)
     +(1/2)Li_2(3t/4).
```

Then `G(1)=log(2)log(3)`.  To remove all geometric coefficient denominators,
put `H(x)=G(4x)`.  Its target point is `x=1/4`, and

```text
H(x)=sum_{n>=1} A_n*x^n/n^2,
A_n=(1+3^n-8*2^n-6*(-4)^n)/2 in Z.
```

The finite singularities are exactly

```text
-1/4, 1/3, 1/2, 1.
```

Numerical evaluation at 80 digits verifies the identity to the working
precision; the identity itself follows algebraically from the reflection
formula and is not numerical evidence.

## 3. Exact denominator exponent

The first `N` coefficients have a common denominator dividing
`lcm(1,...,N)^2`. Conversely, for every prime `p>=5`, Fermat's theorem gives

```text
A_p = 6 (mod p).
```

Thus the reduced denominator of the `p`-th coefficient contains `p^2`.
The prime number theorem therefore proves

```text
lim_N log D_N/N = 2.
```

This is an exact exponent, not a crude denominator estimate.

The differential module has the natural filtration

```text
1, xH'(x), H(x)
```

with denominator types `0,1,2`.  In the CDT rearrangement formula this gives

```text
tau(0,1,2)=(1*0+3*1+5*2)/3^2=13/9.
```

## 4. Universal-cover radius obstruction

Any admissible continuation domain must avoid the two nearest genuine
singularities `-1/4` and `1/3`.  Removing the other singularities can only
increase its universal-cover conformal radius.  Hempel's sharp twice-punctured
plane estimate, with

```text
C_H=Gamma(1/4)^4/(4*pi^2)=4.37687923045...,
```

gives the deliberately loose upper bound

```text
R <= 2*(1/4)*(C_H+log(1+(1/3)/(1/4)))
  = 2.6120885454...,
log R <= 0.9601... < 13/9.
```

The standard arithmetic-holonomy condition `log R>tau` is therefore
impossible for this G-function, even on the full universal cover and before
the farther singularities are imposed.  The script
`computations/dilog_gfunction_linearization.py` checks the exact coefficients,
finite denominator rates, prime noncancellation, identity, and numerical
margin.

## 5. Consequence

The linearization is exact and useful: it converts the nonlinear product into
one G-function connection value with a rank-three denominator filtration.
However, the nearest negative singularity forces too small an analytic radius.
A successful dilogarithmic route must therefore find a functional identity
with a better singularity/denominator ratio, or pool several G-functions in a
way that reduces the effective denominator rearrangement below the Hempel
ceiling. Ordinary rescaling cannot help, since it changes the geometric
coefficient denominator and conformal radius by the same amount.
