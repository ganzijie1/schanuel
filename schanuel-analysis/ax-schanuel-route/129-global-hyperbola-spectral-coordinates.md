# Global hyperbola coordinates for the tanh terminal kernel

## 1. The coordinate change

Put

```text
R=t(2+t),       U=z(1+t),       V=(1+t)/z.       (1.1)
```

Then

```text
UV=(1+t)^2=1+R.                                (1.2)
```

Thus the positive and negative angular charts are the two Laurent charts of
the same smooth affine hyperbola

```text
H: UV=1+R.                                      (1.3)
```

The inverse at `t=0` is formal and unique:

```text
t=sqrt(1+R)-1,
z=U/sqrt(1+R)=sqrt(1+R)/V.                     (1.4)
```

Define

```text
a(R)=t/(1+t)=1-(1+R)^(-1/2).                   (1.5)
```

Using (1.2),

```text
tz=a(R)U,       t/z=a(R)V.                     (1.6)
```

This is an exact identity, not only an associated-graded statement.

## 2. Global column normal form

After the Hahn-to-tanh triangular spectral change of note 120, a positive
chamber column `e>=0` is, up to the fixed nonzero normalization constants,

```text
U^e R^r tanh(a(R)U/2)^k tanh(a(R)V/2)^ell.     (2.1)
```

For `e<=0` it is

```text
V^(-e) R^r tanh(a(R)U/2)^k tanh(a(R)V/2)^ell.  (2.2)
```

Indeed, the amplitude factor in note 120 is

```text
z^e t^r(1+t)^|e|(2+t)^r.
```

For `e>=0` this equals `U^e R^r`; for `e<=0` it equals
`V^(-e)R^r`.  Equation (1.6) gives the two tanh factors.

### THEOREM 2.1 -- GLOBAL HYPERBOLA NORMAL FORM

The two angular chambers and both tanh spectral packets are restrictions of
one global kernel on `H`.  The apparent overlap factor `(1+t)^2` of note 121
is exactly the hyperbola transition `UV=1+R`.

In particular, the angular label `e` is a Laurent/Fourier weight on the
hyperbola, rather than a chart-dependent auxiliary index.

## 3. Associated graded toric kernel

At `R=0`,

```text
a(R)=R/2-3R^2/8+5R^3/16-35R^4/128+... .       (3.1)
```

Therefore

```text
tanh(a(R)U/2)=RU/4+O(R^2),
tanh(a(R)V/2)=RV/4+O(R^2).                     (3.2)
```

The leading monomial of (2.1) is

```text
4^(-k-ell) R^(r+k+ell) U^(e+k)V^ell.           (3.3)
```

Using `UV=1+R`, its Laurent weight and radial order are

```text
w=r+k+ell,       m=e+k-ell,                    (3.4)
```

exactly the collision labels used in notes 126--127.  Hence those labels
are the two toric spectral quantum numbers of the hyperbola degeneration.

## 4. Spectral consequence

The involution

```text
(U,V,e,k,ell) <-> (V,U,-e,ell,k)               (4.1)
```

is now global.  The Euler operator

```text
J=U d/dU-V d/dV                                (4.2)
```

has eigenvalue `m` on the leading monomial (3.3).  Radial order is measured
by the `R`-adic number operator.  The terminal matrix is therefore a
filtered perturbation of a joint `(R-adic,J)` spectral decomposition.

This identifies the correct first operator for the relative spectral route
of note 128.  A second, tridiagonal operator must couple neighboring radial
orders.  Its expected finite-dimensional eigenbasis is Hahn/dual Hahn; the
four amplitude residues of note 127 give its internal four-state fibre.

## 5. Refined comparison target

### TARGET HYPERBOLA BLOCK-JACOBI

Express the cutoff-two terminal map in the coordinates `(R,U,V)` and order
the source by `(w,m)` and coupled `sl_2` type.  Prove that:

1. `J` diagonalizes the angular part exactly;
2. after quotienting by the rectangle, the radial operator is block
   tridiagonal with block size at most four;
3. the `d=1,2,3` off-diagonal blocks equal the parity
   Koszul--Veronese maps;
4. no terminal quota block has zero eigenvalue.

The theorem above proves the coordinate and joint-leading-symbol parts of
items 1--2.  The bounded block-tridiagonal assertion and item 3 remain to be
checked against the exact terminal matrix.

