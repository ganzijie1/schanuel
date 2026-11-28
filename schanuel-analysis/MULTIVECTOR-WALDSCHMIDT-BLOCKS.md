# A multivector Waldschmidt construction with transverse mode blocks

## 1. Strengthening the Siegel-box lemma

Waldschmidt's Lemma 3.3 starts with complex numbers

```text
u_(i,j), 1<=i<=nu, 1<=j<=mu,
sum_i |u_(i,j)| <= exp(U),
```

and partitions integer coefficient vectors of height `exp(S)` according to
the approximate values of the `mu` complex linear forms.  The number of
boxes in the published proof is at most

```text
B_box=(sqrt(2) exp(S+U+V)+1)^(2mu).              (1)
```

The original argument uses two points in one box and obtains one nonzero
integer difference vector.  The same proof gives many independent vectors.

### Multivector box lemma

Put `X=floor(exp(S))`.  There are at least

```text
q >= nu-ceil(log(B_box)/log(X+1))                 (2)
```

linearly independent vectors `xi_1,...,xi_q in Z^nu` satisfying, up to an
inessential absolute factor in the bounds,

```text
||xi_h||_infinity <= exp(S),
max_j |sum_i u_(i,j) xi_(h,i)| <= exp(-V).        (3)
```

Proof: partition `{0,...,X}^nu` into the boxes used by Waldschmidt.  One box
contains at least `(X+1)^nu/B_box` points.  The intersection of an affine
real `d`-plane with `{0,...,X}^nu` has at most `(X+1)^d` integer points:
some projection onto `d` coordinate axes is injective on its direction
space.  Hence the selected box has affine dimension at least the right side
of `(2)`.  Differences from one base point give the required independent
integer vectors, and being in the same box gives `(3)`.

Thus the numerical hypothesis in Lemma 3.3 does much more than guarantee a
single point: it controls a whole initial segment of successive minima.

Primary source for the original one-vector lemma and its box count:

M. Waldschmidt, *Transcendance et exponentielles en plusieurs variables*,
Invent. Math. 63 (1981), Lemma 3.3 and Theorem 3.1:

https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/PPN356556735_0063__0_0.pdf

## 2. Dimension supplied by Theorem 3.1

Repeat Waldschmidt's proof of Theorem 3.1 but retain the independent
differences from `(2)`.  In one analytic variable the number of derivative
conditions is

```text
mu=O(U_target/log(R/r)),
```

and the logarithm of `(1)` is `O(U_target^2/log(R/r))`.  With coefficient
height parameter `Delta`, the resulting short-polynomial space has dimension

```text
dim(short space)
 >= L-O(U_target^2/(Delta log(R/r))).             (4)
```

For the fixed-radius-ratio specialization used in Roy's Theorem 3 this is

```text
L-O(U_target^2/Delta).                            (5)
```

Every displayed basis vector corresponds to an integer polynomial of height
`exp(Delta+O(1))` whose associated exponential polynomial has disk norm
`exp(-U_target+O(1))`.  Formula `(5)` is an exponent-level statement; the
absolute constant can be read from `(1)` and the choice
`T=ceil(4U_target/log(R/r))` in the published proof.

At Roy scale,

```text
L=N^(t0+t1)=N^1.7,
U_target=N^u=N^1.3,
Delta=N,
```

so `(5)` gives

```text
dim(short space) >= N^1.7-O(N^1.6).               (6)
```

This is an asymptotically full-dimensional collection, not merely one
auxiliary polynomial.

## 3. Disjoint transverse W-mode blocks

The general Theorem 3.1 permits any chosen finite family of analytic
functions.  Restrict the monomials `Z^i W^j` to one interval `I` of `J`
consecutive `W`-degrees.  The number of coefficient variables is

```text
L_I asymp A J,  A=N^t0.
```

The same construction works provided

```text
Delta A J >> U_target^2.                          (7)
```

Choose

```text
J=N^b,  b>2u-1-t0.                                (8)
```

Then each block contains

```text
A J-O(U_target^2/Delta)
```

independent disk-small integer polynomials supported entirely on that block.
The total range `0<=j<=B=N^t1` contains

```text
N^(t1-b)                                           (9)
```

disjoint blocks.

Such a `b<t1` exists exactly because

```text
2u < 1+t0+t1,                                     (10)
```

which is Roy's upper parameter inequality.  For the standard parameters one
may take

```text
b=0.4+epsilon,
number of blocks=N^(0.1-epsilon).
```

Summing the dimensions over all blocks yields an asymptotically full
coefficient-space family of small polynomials, now with certified disjoint
transverse spectral support.  This is stronger than taking arbitrary
independent vectors from `(6)`.

## 4. What this supplies and what remains

The block construction supplies the missing raw material for controlling
`J=W partial_W`: many independent small auxiliary functions with separated
sets of `J`-eigenvalues.  It also matches the RH lattice toolkit exactly:
the bounds concern successive minima and a filtered direct sum of spectral
blocks, rather than one shortest vector.

It does not yet give a Schanuel contradiction.  The next theorem must turn
the almost-full short lattice in each block into a bounded operator that
recovers `J`-jets, or an equivalent block determinant, while keeping the
exceptional codimension

```text
O(N^(2u-1))
```

from being multiplied by the full curve-certificate height.  This is now a
specific quotient-slope problem rather than an unsupported request for many
auxiliary polynomials.
