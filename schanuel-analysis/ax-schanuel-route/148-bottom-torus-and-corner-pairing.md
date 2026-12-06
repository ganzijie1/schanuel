# Bottom torus exactness and the two extremal corners

## 1. Bottom edge as a torus character problem

On the bottom edge `E_0` one has `r=0`.  In the global hyperbola coordinates

```text
UV=1+R,                                         (1.1)
```

the special fibre `R=0` is the algebraic torus `UV=1`.  A leading column is

```text
R^(k+ell) U^(e+k)V^ell
 =R^w U^m,                                      (1.2)

w=k+ell,       m=e+k-ell.                       (1.3)
```

Thus the collision labels are exactly radial order and torus character.
The angular Euler operator

```text
J=U d/dU-V d/dV                                (1.4)
```

diagonalizes the character part.

## 2. Normal Ferrers blocks are already units

Fix `(w,m)`.  The allowed spectral pairs `(k,ell)` form the clipped Ferrers
lower set of note 112.  Normal derivatives to the torus fibre give the
tensor tanh coefficient kernel, and diagonal amplitude corrections occur
only in multiples of four.

### THEOREM 2.1 -- BOTTOM-EDGE LOCAL EXACTNESS

Every bottom-edge collision block is nonsingular.  After the row scaling of
note 126, its determinant is `1 mod 3`.

### Proof

For `r=0`, formulas (2.1)--(2.4) of note 126 apply without change.  The pure
tensor block is the Ferrers--Newton interpolation matrix and has scaled
determinant one.  Every nonconstant diagonal amplitude correction carries a
factor `12^(2c)` and is divisible by three.  Theorem 5.1 of note 126
therefore gives the stated unit determinant for every clipped collision
set.

Hence no periodic `A_3` string can be supported in the open bottom edge.
This is an all-degree theorem, not a finite-rank observation.

## 3. Corner identification

The intersections of the three amplitude edges are

```text
E_x intersect E_0: (d_x,d_y)=(2L,0),  e=L,r=0;
E_y intersect E_0: (d_x,d_y)=(0,2L),  e=-L,r=0;
E_x intersect E_y: (d_x,d_y)=(2L,2L), e=0,r=L. (3.1)
```

The first two are the highest and lowest angular characters.  In the
normalization rectangle they are represented by the extremal monomials
`a^(P-1)` and `b^(Q-1)`.  The `mu_4` Gorenstein pairing of note 144 pairs
them with coefficient one after the appropriate residue reflection.

The third corner is the top radial character.  It belongs to both
coordinate-edge Jacobi bases at `r=L`, whose eigenvalue is `L`; it is
therefore nonzero for `L>=1` and cannot support a zero mode.

### COROLLARY 3.1 -- LOCAL BOUNDARY ACYCLICITY

The open coordinate edges, open bottom edge, and all three pairwise corner
intersections have no unpaired local zero mode:

1. coordinate edges use the spectrum `{0,...,L}` of note 147, with their
   `r=0` modes passed to the bottom corners;
2. the bottom edge uses Theorem 2.1;
3. the extremal corners pair by Gorenstein duality, and the top corner has
   eigenvalue `L`.

## 4. Remaining global compatibility

Local acyclicity does not alone prove that the actual terminal row quotient
is the Čech gluing of these three boundary complexes.  The final
finite-source step is now the following precise comparison statement.

### TARGET BOUNDARY-CECH-COMPARISON

Construct a filtered chain map from the actual ramified terminal complex to
the three-edge Čech complex such that:

1. on the strict interior it is the hyperbola-coordinate homotopy of note
   146;
2. on `E_x,E_y` it intertwines the transfer with `J_L`;
3. on `E_0` it is the Ferrers collision basis of Theorem 2.1;
4. on intersections it equals the `mu_4` Gorenstein pairing;
5. its associated-graded diagonal is a 3-adic unit.

If this comparison is established, Corollary 3.1 proves termination of all
ramified Smith strings and hence full terminal nonvanishing for every `L`.
