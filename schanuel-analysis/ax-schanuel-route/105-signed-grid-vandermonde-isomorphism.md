# The signed-grid Vandermonde isomorphism

## 1. The full frequency rectangle

Let

```text
A_L={-L,-L+1,...,L},       B=2L+1,               (1.1)
R_L=Q[a,b]_(deg_a<=2L, deg_b<=2L).               (1.2)
```

Both `R_L` and the space of functions on `A_L^2` have dimension `B^2`.

### THEOREM 1.1 -- GRID-VANDERMONDE-ISOMORPHISM

The evaluation map

```text
ev_L:R_L -> Q^(A_L^2),       P -> (P(x,y))_(x,y), (1.3)
```

is an isomorphism.

### Proof

In the monomial and point bases its matrix is

```text
V_L tensor V_L,                                  (1.4)
V_L=(x^u)_(x in A_L, 0<=u<=2L).
```

The nodes in `A_L` are distinct, so the Vandermonde determinant of `V_L`
is nonzero.  Hence (1.4) is invertible.  Equivalently, tensor products of
the one-variable Lagrange polynomials give all point indicators.

## 2. Exact signed-orbit splitting

Let `rho` act on polynomials by

```text
(rho P)(a,b)=P(-a,-b),                           (2.1)
```

and on grid functions by simultaneous reflection of the argument.  The map
`ev_L` intertwines these involutions.  Write `R_L^+` and `R_L^-` for the
two polynomial eigenspaces.

### COROLLARY 2.1 -- SIGNED-GRID BLOCK REGULARITY

Evaluation induces isomorphisms from `R_L^+` and `R_L^-` onto the even and
odd signed-orbit function spaces.  Their dimensions are

```text
dim R_L^+=(B^2+1)/2,       dim R_L^-=(B^2-1)/2.  (2.2)
```

The extra even dimension is the fixed grid point `(0,0)`.

### Proof

Restrict the equivariant isomorphism of Theorem 1.1 to the two eigenspaces.
Every nonfixed grid orbit contributes one dimension to each sign, while the
origin contributes only to the even sign.  This proves (2.2).

In the monomial basis, `R_L^+` consists of `a^u b^v` with `u+v` even and
`R_L^-` of those with `u+v` odd.  Thus this splitting is exactly the
homogeneous parity appearing in notes 102--104.

## 3. Coupling to the amplitude weight

For an amplitude weight `e=i-j`, the source involution has the additional
factor `(-1)^e`.  Therefore the global `epsilon` block pairs that amplitude
weight with the frequency-polynomial eigenspace

```text
rho-frequency sign = epsilon*(-1)^e.             (3.1)
```

Corollary 2.1 proves that none of these frequency layers has an intrinsic
rank defect.  The Krawtchouk transform, central reflection, and passage to
signed grid orbits are all invertible on the complete frequency rectangle.

## 4. The narrowed saturation gate

After Theorem 2.1 of note 104 and Corollary 2.1 here, a terminal rank loss
could only come from the shared radial-order filtration: the Newton depths
`r` force different amplitude columns to enter at different orders, while
the selected central angular rows expose only a staircase of homogeneous
frequency degrees.

### SUPERSEDED TARGET STAIRCASE-ALLOCATION-REGULARITY

Prove that this staircase is a lower-set shelling of the two signed
frequency rectangles.  At every Newton depth, the newly exposed monomials
must form a basis of the corresponding quotient of `R_L^+` or `R_L^-`.

This naive lower-set formulation omits reduction of frequency powers above
degree `2L`.  Note 106 shows computationally that the unreduced leading graph
does not even have a perfect matching for `L=1`, and replaces this target by
`JACOBI-PATH-STAIRCASE-REGULARITY` in the finite frequency quotient.  The
Vandermonde isomorphism proved above remains valid and supplies the spectral
diagonalization of that quotient.
