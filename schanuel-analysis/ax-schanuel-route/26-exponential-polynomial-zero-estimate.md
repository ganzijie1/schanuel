# A zero estimate for rectangular auxiliary sections

## 1. Exponential-polynomial sections

Let

```text
F(z)=sum_(nu in S) P_nu(z) exp(nu dot z),
z in C^m,
```

where `S` is a finite subset of `Z^m`, the `P_nu` are polynomials of total
degree at most `D`, and not all are zero. Put `B=|S|`.

This is the restriction to the exponential graph of a Laurent polynomial
section on `Ga^m x Gm^m`. A rectangular Cartier or slope construction must
eventually produce such a section with algebraic coefficients.

## 2. Directional zero estimate

### THEOREM 2.1

For every point `z_0` there is a direction `v` such that

```text
t |-> F(z_0+t v)
```

is nonzero and has vanishing order at `t=0` at most

```text
B(D+1)-1.
```

Consequently the total jet of `F` at `z_0` of order less than `B(D+1)` is
nonzero.

### Proof

Choose `v` outside the finite union of hyperplanes

```text
(nu-rho) dot v=0,  nu!=rho,
```

and outside the proper algebraic set of directions on which the restriction
of `F` is identically zero. Then the frequencies

```text
lambda_nu=nu dot v
```

are distinct, and

```text
F(z_0+t v)=sum_nu Q_nu(t) exp(lambda_nu t)
```

with `deg Q_nu<=D`. This function satisfies the constant-coefficient
differential equation

```text
prod_nu (d/dt-lambda_nu)^(D+1) f=0
```

of order `B(D+1)`. A solution whose first `B(D+1)` derivatives vanish at a
point is identically zero, contrary to the choice of `v`. QED.

### COROLLARY 2.2 (Zariski-density zero estimate)

No nonzero Laurent polynomial on `Ga^m x Gm^m` vanishes identically on the
complex exponential graph. More quantitatively, its first nonzero
directional jet has the bound in Theorem 2.1.

## 3. Compatibility with divided-power jets

The initial-jet matrix for the univariate basis

```text
t^j exp(lambda_nu t),  0<=j<=D,
```

is a confluent Vandermonde matrix. Replacing ordinary derivatives by Hasse
divided powers removes the factorial content exactly, as proved in
`18-divided-power-q-jets.md` and checked by
`check-multidilation-vandermonde.py`.

Thus the zero estimate does not require denominators from jet normalization.
This completes the nonvanishing clause of `RECTANGULAR-SLOPE` for any
auxiliary object which is genuinely a nonzero Laurent polynomial section.

## 4. What it does not prove

The theorem supplies no small-value estimate. A section obtained by lifting
a mod-p Cartier kernel may have coefficients of height comparable to its
finite divisibility, and its first nonzero jet may be as large as the full
bound `B(D+1)-1`.

It also does not apply directly to a kernel vector whose coefficients are
rational functions on `W`; those coefficients must first be incorporated as
algebraic sections on a fixed model, with their poles and heights recorded.

## 5. TARGET RECTANGULAR-KERNEL

Construct a nonzero integral Laurent polynomial section `F_(p,n)` such that:

1. its Cartier-coordinate evaluations have at least the required mod-p
   rank defect after quotienting the characteristic-zero ideal of `W`;
2. its coefficient height, including the lift from the residue kernel, is
   strictly smaller than its finite-place and multicenter analytic gains;
3. the first nonzero jet guaranteed by Theorem 2.1 occurs inside the range
   controlled by the two-radius interpolation estimate;
4. the construction is compatible for enough primes or is assembled into
   one adelic determinant line.

Theorem 2.1 proves that clause 3 has a finite explicit search range. Clauses
1, 2, and 4 remain the arithmetic core.
