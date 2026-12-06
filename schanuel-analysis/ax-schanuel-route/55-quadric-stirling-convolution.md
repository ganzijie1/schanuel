# Quadric Stirling convolution and the modular interface

## 1. Purpose

This note removes the numerical exponentials from the one-center normality
problem.  Under the hypothetical algebraicity of

```text
a = log(2) log(3),
```

the remaining `N=1` anchor problem is a universal filtered-linear-algebra
problem on the quadratic cone

```text
z_1 z_2 = a t^2.
```

The reduction is exact.  The conjectural part is isolated as a finite
Stirling-convolution determinant.  This also gives a precise verdict on
modular forms: ordinary modular special values do not match the problem,
while a Jacobi/theta determinant could be useful if it proves this named
normality statement.

## 2. Centering the frequency variables

Fix one dilation center, `k=1`, and let

```text
c_1 = log(2),       c_2 = a/c_1.
```

On the radial pullback use

```text
w = exp(tau)-1,     s = c_1,
```

temporarily treating `s` as the angular Laurent variable.  Then

```text
x_1 = s(1+w),                 y_1/2 = exp(sw),
x_2 = a(1+w)/s,               y_2/3 = exp(aw/s).
```

If `P` has Laurent degree at most `L` in each `y` variable, put

```text
Q = y_1^L y_2^L P.
```

Multiplication by `y_1^L y_2^L` is a unit in the pulled-back completed
Laurent-series ring.  It therefore gives an invertible lower-triangular
change of all truncated radial jet conditions.  Expand `Q` in the centered
basis

```text
x_1^i x_2^j (y_1/2-1)^U (y_2/3-1)^V,
0 <= i,j <= L,       0 <= U,V <= 2L.
```

### THEOREM 2.1 -- CENTERED-PULLBACK

Up to the nonzero scalar attached to a basis element, its pullback is

```text
a^j s^(i-j) (1+w)^(i+j)
    (exp(sw)-1)^U (exp(aw/s)-1)^V.                 (2.1)
```

Moreover the rational anchor `o=(0,0,1,1)` is the functional

```text
A(i,j,U,V) = 0                              if i+j>0,
A(0,0,U,V) = (-1/2)^U (-2/3)^V.             (2.2)
```

Both assertions follow by direct substitution.  Thus the special constants
`2` and `3` survive only in the elementary anchor weights (2.2), not in the
jet matrix.

## 3. The exact Stirling matrix

Write `S(p,U)` for a Stirling number of the second kind.  The identity

```text
(exp(z)-1)^U = U! sum_{p>=U} S(p,U) z^p/p!
```

gives the following coefficient formula.

### THEOREM 3.1 -- STIRLING-CONVOLUTION FORMULA

For the basis element `(i,j,U,V)`, the coefficient of `w^q s^n` in
(2.1) is

```text
sum  binom(i+j, q-p-r)
     U! S(p,U)/p!  *  V! S(r,V)/r!  *  a^(j+r),   (3.1)
```

where the sum is over

```text
p>=U, r>=V, p+r<=q, q-p-r<=i+j,
n=i-j+p-r.
```

This is an exact formula over `Q(a)`.  In particular, if `a` is nonzero,
rescaling rows and columns removes it from every rank question.  Hence the
one-center normality problem is independent of the alleged algebraic value
of `log(2)log(3)`.

The independent checker

```text
tools/check-logproduct-centered-stirling.py
```

constructs (3.1), constructs the original radial matrix separately, and
compares ranks over a prime field.  It verifies:

```text
L   T=M-1 rank / columns   anchor gain   T=M rank
1       27 / 36                1          36
2      208 / 225               1         225
3      761 / 784               1         784

M=(L+1)(2L+1).
```

These finite cases are evidence only; they are not promoted to a theorem for
arbitrary `L`.

## 4. The quadratic-cone model

Set

```text
t=w,        z_1=sw,        z_2=aw/s.
```

Then

```text
z_1 z_2 = a t^2.                                  (4.1)
```

Multiplication by `t^L` clears every angular Laurent power because
`|i-j|<=L`.  If `d=i-j`, the resulting regular germ on (4.1) is, up to a
nonzero power of `a`,

```text
t^(L-|d|) z_1^max(d,0) z_2^max(-d,0)
(1+t)^(i+j) (exp(z_1)-1)^U (exp(z_2)-1)^V.         (4.2)
```

Its initial homogeneous form is

```text
t^(L-|d|) z_1^(max(d,0)+U) z_2^(max(-d,0)+V),     (4.3)
```

of cone degree `L+U+V`.  Formula (4.3) explains both the long rank zig-zag
and why a naive tensor product of two one-variable perfect systems is
incorrect: many pairs `(i,j)` have the same difference `d`, and are separated
only by higher terms of `(1+t)^(i+j)`.

The double cover

```text
z_1=xi^2,       z_2=a eta^2,       t=xi eta
```

turns every coefficient row into an even binary-form coefficient.  Thus the
normality determinant can equivalently be sought in the graded local ring of
the node or in its even binary-form cover.

## 5. A solved one-coordinate model

The analogous one-coordinate family is

```text
s^i(1+t)^i(exp(st)-1)^U,
0<=i<=L, 0<=U<=2L.
```

### THEOREM 5.1 -- ONE-COORDINATE STAIRCASE

This family has full jet rank by order `T=2L+1`.  An initial set of pivot
rows is

```text
(q,n)=(U,U+i),       0<=U<=2L, 0<=i<=L.
```

### Proof

Put `z=st` and multiply by `t^L`.  The germ becomes

```text
z^i t^(L-i)(1+t)^i(exp(z)-1)^U.
```

Its unique lowest monomial is

```text
t^(L-i) z^(i+U),
```

with coefficient one.  These monomials are distinct for all `(i,U)`.
After `z=st` they give exactly the displayed pivot rows.  Ordering by total
degree and then by the `z` exponent makes the coefficient matrix triangular
with diagonal one.  This proves the claim.

The two-coordinate obstruction is therefore not exponential
transcendence.  It is the collision of these two staircases modulo the node
relation (4.1).

## 6. The remaining theorem

Let `J_L(T)` be the matrix (3.1) with `0<=q<T`, and let `A_L` be (2.2).

### TARGET QUADRIC-STIRLING-NORMALITY

For every `L>=1`, with `M=(L+1)(2L+1)`,

```text
rank J_L(M) = M^2,
rank [J_L(M-1); A_L] = rank J_L(M-1)+1.            (6.1)
```

The first equality is the exact one-center normality theorem.  The second
says that the deepest nonzero jet kernel is not trapped in the rational
anchor hyperplane.

A promising proof route is a graded free resolution over

```text
Q[z_1,z_2,t]/(z_1z_2-a t^2).
```

The observed periodic deficiencies after degrees `2L+1, 2(2L+1), ...`
are compatible with the two-periodic resolutions of modules over a
hypersurface.  The required result should be formulated as a determinant or
matrix factorization, not as generic Hermite--Pade normality.

### REDUCTION 6.2

`QUADRIC-STIRLING-NORMALITY` proves the `N=1` boundary-anchor statement used
in notes 53--54.  To close the global transcendence contradiction one still
needs either:

1. a fixed sufficiently large `N` analogue with the same quadratic slope;
2. a product/convolution theorem propagating (6.1) to finitely many dilation
   centers; or
3. a sharpened height ledger showing that one center already supplies more
   analytic gain than arithmetic cost.

## 7. Can modular forms prove the target?

There are two legitimate interfaces and one invalid shortcut.

### BARRIER 7.1 -- NO DIRECT MODULAR SPECIALIZATION

The node (4.1) has no natural modular parameter, Hecke orbit, or CM point.
Embedding `2^k` and `3^k` into unrelated values of `j`, `E_4`, or `E_6`
adds uncontrolled periods rather than removing the anchor obstruction.
Modular Ax--Schanuel classifies modular functional relations; it does not
manufacture a modular relation between `log(2)` and `log(3)`.

### TARGET 7.2 -- JACOBI-DETERMINANT CERTIFICATE

Package the rows (3.1) into a bivariate generating determinant.  If that
determinant is a coefficient, specialization, or degeneration of a Jacobi
form or theta kernel, use its transformation law and product expansion to
prove that it is nonzero.  This is plausible because Jacobi forms carry both
a modular variable and an elliptic lattice variable, matching a convolution
better than ordinary modular forms do.  It is useful only if the construction
returns exactly (6.1); a visual resemblance to a theta series is insufficient.

### TARGET 7.3 -- MODULAR SLOPE MODEL

Independently, the Nesterenko--Ramanujan arithmetic-foliation method remains
a model for the height and two-radius part of the proof.  This is the role
identified in note 46.  It can improve the arithmetic-section theorem even
if no modular form appears in the determinant of (6.1).

## 8. Decision

Keep the quadratic-cone/Stirling problem as the main line.  Test Jacobi or
theta machinery against the explicit determinant (6.1), and reject it unless
it yields a genuine nonvanishing certificate.  Ordinary modular forms remain
valuable as a model for zero estimates and arithmetic slopes, but there is no
current direct modular-special-value route to the irrationality of
`log(2)log(3)`.
