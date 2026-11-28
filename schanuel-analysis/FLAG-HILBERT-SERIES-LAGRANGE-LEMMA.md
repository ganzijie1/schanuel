# Flag Hilbert series and Lagrange inversion

## 1. Weighted excursion form

Aggregate the two coefficient exponents at additive degree `A-i` into
`t_i`. For `n=A+1`, a degree-`2n` monomial belongs to the nested-tail flag
space exactly when

```text
t_i >= 0,
sum_i t_i = 2n,
sum_(i<k) t_i >= 2k       for 1<=k<n.
```

For fixed `t_i`, there are `t_i+1` ways to split the exponent between the two
spectral coefficient blocks. Hence the flag dimension is

```text
c_n = sum product_i (t_i+1)                              (1)
```

over these excursions. In path language the increments are `t_i-2`, have
minimum `-2`, stay nonnegative, and return to zero.

## 2. Algebraic generating function

The weighted kernel equation for (1), equivalently Lagrange inversion, gives

```text
C(z) = sum_(n>=0) c_n z^n,
C = (1+z C^2)^2/(1-z C^2),                              (2)
```

with the indexing convention `c_0=1`. Expanding (2) also gives the useful
recursive specification

```text
C = 1 + 2 z C^2 + z C^3 + z^2 C^4.                     (3)
```

Put `y=x C(x^2)`. Then (2) is equivalent to

```text
x = y(1-y^2)/(1+y^2)^2.                                 (4)
```

Thus the dimensions are the odd coefficients of the compositional inverse
of the rational function in (4).

## 3. Closed coefficient formula

Lagrange inversion applied to

```text
y=x (1+y^2)^2/(1-y^2)
```

gives, for `n>=1`,

```text
c_n = 1/(2n+1) [u^n] (1+u)^(4n+2) (1-u)^(-(2n+1))
    = 1/(2n+1) sum_(j=0)^n
        binom(4n+2,j) binom(3n-j,n-j).                  (5)
```

For additive bound `A`, the required dimension is `c_(A+1)`. The sequence is

```text
3, 22, 211, 2306, 27230, 338444, ...
```

`computations/nested_tail_flag_count.py` independently evaluates both the
flag inequalities and (5), and checks equality through the direct-computation
range.

## 4. Consequence for the proof architecture

Equation (3) partitions the target basis into four recursive classes. This is
the right shape for a planar-network or straightening proof: two binary
classes, one ternary class, and one degree-two quaternary class. A construction
of determinant combinations obeying the same disjoint recursion proves the
uniform lower bound without enumerating all monomials.

The dominant critical point of (4) is

```text
y_0=sqrt(2)-1,       x_0=1/4.
```

Therefore `c_n` has the standard square-root asymptotic form
`constant * 16^n n^(-3/2)`. Brute-force span enumeration is consequently the
wrong asymptotic proof method; the recursive or network construction is
essential.

The general kernel-method framework for such excursions is Banderier and
Flajolet, *Basic analytic combinatorics of directed lattice paths*, TCS 281
(2002), 37--80:

https://lipn.univ-paris13.fr/~banderier/Papers/tcs_banderier_flajolet_2002.pdf
