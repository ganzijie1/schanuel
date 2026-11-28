# Global linear-syzygy theorem in the first curve model

## 1. Setup

Work in

```text
R=Z[U,V]/(V^2-U-1)
```

and let

```text
P(Z,W)=a+bZ+cW+dZW.
```

Use the nodes `m=0,1,2`, orbit values `W=3*2^m`, jet orders `k=0,1`,
and multipliers `{1,V}`. The resulting curve Macaulay matrix has four target
rows and twelve columns. Write it as `[c_0;B]`, where `c_0` is the constant
row and `B` consists of the three nonconstant rows.

## 2. Exact theorem

There are 24 linearly independent global vectors

```text
x_i(a,b,c,d) in Q[a,b,c,d]^12
```

whose coordinates are homogeneous linear forms and which satisfy

```text
B x_i=0.
```

For 23 of them the constant

```text
E_i=c_0 x_i
```

is a nonzero quadratic form. These 23 forms span the full ten-dimensional
space `Sym^2(Q^4)`. Equivalently, their ideal has Groebner basis

```text
a^2, ab, b^2, ac, bc, c^2, ad, bd, cd, d^2,
```

so their common affine zero is only `(0,0,0,0)`.

All `x_i` have a common denominator dividing `3`. After multiplying by `3`,
the absolute values of the integer coefficients in their linear forms are at
most `72`.

## 3. Consequence

For every nonzero integral `P`, at least one `E_i(P)` is nonzero. Choosing
that index and clearing the fixed denominator gives an integral certificate
`x(P)` with

```text
B(P)x(P)=0,       c_0(P)x(P)!=0,
||x(P)||_2 <= 72 sqrt(12) H(P).                         (1)
```

By the dual certificate norm lemma,

```text
covol(Q(P)) <= 72 sqrt(12) H(P),
log covol(Q(P)) <= h(P)+O(1).                           (2)
```

Thus `(APB)` and `(DCN)` are proved for the complete `A=B=1` parameter
family, not merely for sampled polynomials.

One particularly simple chart identity is

```text
(b+3d) q_(0,1) - 3d q_(0,0)
 = b^2+3bc+6bd+9d^2-3ad       in R.
```

The other linear syzygies cover the zero locus of this displayed quadratic.

## 4. Verification

`computations/symbolic_boundary_certificate_a1.py` constructs the symbolic
matrix, solves all coefficient equations for global linear syzygies, verifies
the identities exactly, computes the quadratic span rank `10`, computes the
Groebner basis above, and reports the fixed denominator and coefficient
bound. No floating-point computation is used.

## 5. Asymptotic lesson

The certificate constant is quadratic in the input coefficients while the
certificate vector is only linear. Its possibly large value is harmless:
the adjacent Smith index divides it and cancels in
`covol(Q)<=||x(P)||`. The asymptotic task is to reproduce this degree gap for
arbitrary `(A,B,K,L)`: a boundary row of coefficient degree one (or uniformly
bounded degree), while its nonzero constant may have much larger degree.
