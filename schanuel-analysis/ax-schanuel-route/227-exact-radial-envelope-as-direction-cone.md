# The full radial envelope is the scalar direction cone times the torus

## 1. The additive direction cone

Let `K_0` be the number field of definition of the irreducible
counterexample locus `W subset G_a^m x G_m^m`, and put

```text
X=ZariskiClosure(pi_x(W)),
C=ZariskiClosure({u x: u in G_m, x in X}).                  (1.1)
```

Thus `C` is the affine scalar cone over the projective direction image of
`X`.  It is defined over `K_0` and its homogeneous ideal is preserved by
the additive Euler field.

### THEOREM 1.1 -- EXACT RADIAL ENVELOPE

After base change to `C`,

```text
E_R(W)=C x G_m^m.                                           (1.2)
```

In particular,

```text
dim E_R(W)=m+dim C.                                         (1.3)
```

### Proof

First, `C x G_m^m` contains `W`.  Its ideal is the extension of the
homogeneous ideal `I(C)` and is preserved by

```text
R=sum_i x_i(partial_(x_i)+y_i partial_(y_i)),               (1.4)
```

because the `y` part acts trivially on `I(C)` and the additive Euler field
preserves every homogeneous ideal.  Since `E_R(W)` is the smallest closed
`R`-invariant set containing `W`, this gives

```text
E_R(W) subset C x G_m^m.                                   (1.5)
```

For the reverse inclusion, take a complex point `(x,y)` of `W` whose
coordinates `x_1,...,x_m` are linearly independent over `Q`.  Such points
are Zariski dense: otherwise the irreducible variety `X` would be covered
by the countable collection of rational hyperplanes; over the uncountable
field `C`, one of them would contain `X`, contradicting the independent
generic point `c`.

The radial trajectory through `(x,y)` is

```text
u -> (u x, y exp((u-1)x)).                                  (1.6)
```

Multiplication by the constant torus point `y exp(-x)` does not affect its
Zariski closure.  The exponential-polynomial argument of Theorem 1.1 in
note 186 therefore gives

```text
ZariskiClosure(trajectory through (x,y))=L_x x G_m^m.       (1.7)
```

Every element of `I_R(infinity)` vanishes along (1.6), since all its radial
Taylor coefficients vanish on `W`.  Hence (1.7) lies in `E_R(W)`.  Taking
the union over the dense set of independent `x` and then its closure gives

```text
C x G_m^m subset E_R(W).                                   (1.8)
```

Together with (1.5), this proves (1.2), and (1.3) follows. QED.

## 2. Classification of the two envelope branches

Let `D` be the projective closure of the scalar directions represented by
`X`.  Then `C` is the affine cone over `D` and, away from the zero vertex,

```text
dim C=dim D+1.                                              (2.1)
```

Therefore:

```text
dim E_R(W)=m+1  <=>  D is one point,
dim E_R(W)>=m+2 <=>  dim D>=1.                              (2.2)
```

The minimal branch of note 186 is precisely the case of one algebraic
direction.  The former higher-envelope branch is not an unspecified extra
normal component: it is exactly a positive-dimensional algebraic family of
additive directions.

## 3. Coordinate-ring decomposition

The envelope coordinate ring has the explicit tensor form

```text
K_0[E_R(W)]
 =K_0[C] tensor K_0[y_1^+-,...,y_m^+-].                    (3.1)
```

For the distinguished complex direction `[c] in D(C)`, restriction to the
single orbit closure is the quotient

```text
K_0[C] tensor K_0[y^+-]
 -> C[L_c] tensor C[y^+-].                                  (3.2)
```

Its kernel consists exactly of sections whose additive coefficient
polynomials vanish on `L_c`.  These are the automatic zero modes that can
occur in the higher-envelope branch but not in the minimal branch.

The kernel in (3.2) is generally not defined over a number field: the line
`L_c` need not be algebraic over `K_0`.  Thus simply quotienting by the
single complex orbit closure destroys the arithmetic lattice needed for a
number-field product formula.  This is the precise arithmetic obstruction
left by the positive-dimensional direction variety `D`.

## 4. Revised high-envelope target

The next geometric step is relative over `D`, not over an unknown radial
support.  One must construct the terminal conormal/Plucker class as a
rational section on `D` and prove one of:

1. its divisor and height over `K_0(D)` are controlled strongly enough to
   specialize at `[c]` without losing the analytic gain; or
2. its vanishing at `[c]` forces a proper algebraic subvariety of `D`
   containing the generic direction of `W`, which is impossible; or
3. a relative Ax--Schanuel statement identifies a lower-dimensional weakly
   special direction family before specialization.

The generic Spencer contraction of note 223 now applies to the relative
normal directions of the line fibres inside `C`.  Note 226 remains relevant
for finite stabilization, but Theorem 1.1 removes ambiguity about the
global support on which that stabilization must be studied.

