# Double-cover tensor factorization of the amplitude blocks

## 1. The exact separated special fibre

Use the double cover

```text
t=xy,       z=x/y.                                (1.1)
```

Define the odd formal coordinate

```text
kappa(x)^2=2 tanh(x^2/2),
kappa(x)=x+O(x^5).                                (1.2)
```

For the tanh-normalized column `(e,r,k,ell)`, take amplitude order zero and
multiply by the common regularizing factor `t^L`.  Up to the displayed
nonzero scalar, it becomes

```text
2^(r-k-ell)
x^(L+r+e) kappa(x)^(2k)
y^(L+r-e) kappa(y)^(2ell).                       (1.3)
```

### THEOREM 1.1 -- KAPPA TENSOR KERNEL

The special-fibre matrix `A_0` is a restriction of the Kronecker product of
two identical one-variable coefficient matrices

```text
K(p,k;I)=[x^I] x^p kappa(x)^(2k).                (1.4)
```

The restrictions are only:

```text
p=L+r+e,       p'=L+r-e,
-L<=e<=L,      0<=r<=L-|e|,                     (1.5)
```

on columns, and the selected terminal staircase on coefficient rows.

### Proof

At amplitude order zero the column before the common factor is

```text
2^r z^e t^r tanh(tz/2)^k tanh(t/(2z))^ell.
```

Substitute (1.1), multiply by `(xy)^L`, and use (1.2).  This gives (1.3),
which separates into an `x` factor and a `y` factor.  Coefficient extraction
therefore factors as (1.4) in the two variables.

## 2. Collision labels are cover degree and weight

Put as before

```text
w=r+k+ell,       m=e+k-ell.                      (2.1)
```

The leading powers in (1.3) are

```text
I_0=L+w+m,       J_0=L+w-m.                      (2.2)
```

A terminal row `(q,n)` extracts the cover monomial

```text
I=L+q+n,       J=L+q-n.                          (2.3)
```

Thus `(w,m)` is exactly half the total cover degree and the cover
Hamiltonian weight.  Columns collide precisely when they have the same
leading pair `(I_0,J_0)`.

## 3. The common mod-four shift

Since

```text
kappa(x)=x u(x^4),       u(0)=1,                 (3.1)
```

one-variable coefficients in (1.4) occur only at

```text
I=I_0+4a,       J=J_0+4b.                        (3.2)
```

At amplitude order `h`, multiplication by `t^h=(xy)^h` changes this to

```text
I=I_0+h+4a,       J=J_0+h+4b.                    (3.3)
```

Equivalently,

```text
I-I_0 = J-J_0 = h mod 4.                         (3.4)
```

### COROLLARY 3.1 -- GEOMETRIC FOUR-RESIDUE LAW

The four states of note 127 are the four possible common residues of the
two cover-exponent shifts.  Amplitude order advances both lattice
coordinates diagonally, while the two kappa kernels advance them
independently by multiples of four.

Reducing (3.4) modulo two gives the parity selection law of note 132.

## 4. One-variable coefficient kernel

Write

```text
u(x^4)^(2k)=sum_(a>=0) v_a(k)x^(4a).             (4.1)
```

Then the matrix entry at amplitude order `h` is, apart from the explicit
amplitude coefficient and powers of two,

```text
v_a(k)v_b(ell),                                  (4.2)

a=(I-I_0-h)/4,
b=(J-J_0-h)/4.                                   (4.3)
```

This is the tensor form behind the collision determinant of note 126.  Its
3-adic unit theorem proves every local clipped-Ferrers minor, while the
selected terminal staircase determines how these tensor blocks overlap.

## 5. Refined global target

### TARGET TENSOR-STAIRCASE RESOLUTION

Resolve the restricted tensor map (1.4) on the source polygon (1.5) and the
terminal row staircase (2.3) by:

1. the two one-variable kappa triangular complexes;
2. diagonal cover shifts `(I,J)->(I+h,J+h)` for amplitude orders;
3. the two rectangle Koszul relations at the source boundary;
4. Gorenstein reflection across `(I,J)=(2L,2L)`.

In this formulation the desired `phi,psi` comparison is a statement about
the boundary of a two-dimensional lattice complex.  The maps `A=x^2`,
`B=xy`, `C=y^2` in the Veronese matrix factorization are respectively the
elementary horizontal-pair, diagonal, and vertical-pair shifts on the
double cover.

The tensor factorization and residue law are proved here.  Exactness of the
restricted global staircase remains the all-degree step.

