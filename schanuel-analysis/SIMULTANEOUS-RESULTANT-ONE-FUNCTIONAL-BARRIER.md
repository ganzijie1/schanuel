# Simultaneous resultant one-functional barrier

## 1. Coefficient-lattice formulation

Let

```text
A_1(U),...,A_r(U) in Z[U],   deg A_i < r,
```

be linearly independent structured resultants from
`LOW-TRDEG-RESULTANT-OBJECT.md`.  Write their coefficient vectors as the rows
of an integer matrix `C`.  Then

```text
det C in Z \ {0},
```

so `|det C|>=1` supplies an exact arithmetic lower bound without invoking a
single-logarithm transcendence measure.

Let `x=log 2`.  Multiplication on the right by the Taylor-translation matrix
at `x` changes the columns from monomial coefficients to normalized Taylor
values:

```text
B_(i,j)=A_i^(j)(x)/j!,   0<=j<r.
```

The translation matrix is unipotent, hence

```text
det B=det C.                                     (1)
```

This is the cleanest finite-lattice realization of the proposed simultaneous
resultant argument.

## 2. Only one column is Roy-small

The individual norm construction proves

```text
|A_i(x)| <= exp(-N^u+O_G(N^h polylog N)).       (2)
```

Thus the first column of `B` is small.  It gives no corresponding estimate
for `A_i^(j)(x)`, `j>=1`.  Differentiating a curve norm differentiates the
local algebraic branches and introduces ordinary partial derivatives of the
auxiliary polynomial.  Roy's controlled derivatives are instead the
exponential vector-field jets

```text
D=partial_Z+W partial_W.
```

The algebraic branch of `G(U,V)=0` agrees with `exp(V)=3` only at the selected
point, not as a varying exponential curve.  Therefore the higher Taylor
columns cannot silently be declared Roy-small.

## 3. Determinant budget

Hadamard's inequality applied to the columns of `(1)` gives

```text
1 <= |det B|
   <= ||B_col(0)||_2 * product_(j=1)^(r-1)||B_col(j)||_2.   (3)
```

If the polynomial logarithmic height is `H` and the degree is `r`, elementary
Taylor bounds at fixed `x` give

```text
log ||B_col(j)||_2 <= O(H+r log r).
```

Combining this with `(2)` leaves the cost

```text
r(H+r log r).
```

At the Roy scales `r about N^t_0` and `H about N^h`, its leading exponent is
again

```text
N^(t_0+h),
```

which is supercritical throughout the admissible parameter region by
`ROY-PARAMETER-RESULTANT-BARRIER.md`.

Taking more than `r` small resultants does not change this conclusion by
itself.  It gives more candidate rows, but all are small under the same
rank-one evaluation functional `ev_x`.  Without a quantitative theorem that
selects a basis with exceptionally small complementary minors, oversampling
does not create additional small columns or singular directions.

## 4. Exact escape conditions

A simultaneous resultant lattice can close the two-logarithm case only if it
provides at least one of the following genuinely new inputs:

1. **many small functionals:** control a positive proportion of the Taylor
   columns, or other independent functionals, by Roy jets;
2. **minor compression:** prove that the complementary `(r-1)`-column minors
   have total logarithmic size `O(H+r polylog r)` rather than `O(rH)`;
3. **structured low rank:** show that the relevant resultants occupy a
   subspace of rank `o(N^(u-h))` while retaining enough nonvanishing data;
4. **non-determinantal maximum principle:** lower-bound the simultaneous ideal
   with maximum-type degree and height cost.

The first option requires a jet-compatible algebraic norm or a certified
exponential-branch deformation.  The second is the precise quotient-slope
statement that the existing RH HN library does not currently prove.

## 5. Verdict

The family of individual curve resultants is a valid corrected arithmetic
object, but merely collecting many of them in one coefficient lattice does
not amortize the height.  The obstruction is rank one at the functional
level, parallel to the rank-one selected-branch obstruction in
`FINITE-RANK-SELECTOR-AMORTIZATION-BARRIER.md`.
