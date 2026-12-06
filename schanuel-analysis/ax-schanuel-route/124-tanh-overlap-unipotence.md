# Unipotence of the tanh chart overlap

## 1. Fourth-power unit form

Use the Cayley-symmetric cover coordinate of note 123,

```text
kappa(x)=sqrt(2tanh(x^2/2)).                     (1.1)
```

### THEOREM 1.1 -- FOURTH-POWER-UNIT-FORM

There are unique units `u_+,u_- in 1+T K[[T]]` such that

```text
kappa(x)=x u_+(x^4),
kappa^(-1)(x)=x u_-(x^4).                       (1.2)
```

### Proof

The identity `kappa(ix)=i kappa(x)` from note 123 forces every nonzero
Taylor degree of `kappa` to be congruent to one modulo four.  Factoring out
`x` gives the first formula.  The inverse commutes with multiplication by
`i` as well, giving the second.  Both units have constant term one because
the linear terms of `kappa` and its inverse are one.

## 2. Unitriangular transition on the rectangle

The lower-to-upper overlap on the Veronese cover is

```text
G(x,y)=(kappa(x),kappa^(-1)(y)).                 (2.1)
```

Therefore

```text
G(x^i y^j)
 =x^i y^j u_+(x^4)^i u_-(y^4)^j.               (2.2)
```

### THEOREM 2.1 -- MOD-FOUR-UNITRIANGULAR-OVERLAP

Order the monomial basis by total degree and then arbitrarily inside each
degree.  On

```text
A_L=K[[x,y]]/(x^(L+1),y^(L+1)),                 (2.3)
```

the matrix of `G` is upper unitriangular.  More precisely, it is block
diagonal with respect to `(i mod 4,j mod 4)`, and every off-diagonal term
raises total degree by a positive multiple of four.  Its determinant is
one.

### Proof

Expand the two units in (2.2).  Every resulting monomial has exponent

```text
(i+4a,j+4b),       a,b>=0,                      (2.4)
```

and the term `a=b=0` has coefficient one.  Reduction modulo the rectangle
ideal only deletes terms; it cannot change the diagonal.  This proves all
claims.

## 3. Koszul and homology descent

The rectangle ideal is unchanged by the transition:

```text
(kappa(x)^(L+1))=(x^(L+1)),
(kappa^(-1)(y)^(L+1))=(y^(L+1)),                (3.1)
```

because the extra factors are units.  Rescale the two Koszul generators by
those units.  This gives the chain lift of note 123 with a unitriangular
matrix in every homological degree.

### COROLLARY 3.1 -- OVERLAP-PIVOTS-ARE-UNITS

On every filtration-stable subquotient and on its homology, the tanh chart
transition is an automorphism with associated graded identity.  In
particular, all overlap pivots in the finite terminal cone complex are
nonzero.  The chart-overlap part of
`CHAMBER-OVERLAP-NEVILLE-MAP` from note 121 is therefore closed.

This does not prove finite-source saturation by itself.  It removes the
possibility that a lower/upper cancellation on `e=0` destroys a locally
nonzero chamber determinant.  The remaining unpointed gate is local:
construct the selected-row-to-falling-factorial comparison on one tanh
cone chart, equivalently the simplex LGV minor of note 122.

## 4. Refined target

### CLOSED ONE-CHART-SIMPLEX-LGV

On one sign chamber, identify the terminal selected row quotient with the
falling-factorial coefficient space of

```text
X_sigma^kY_sigma^l.                              (4.1)
```

Prove that the comparison is filtered triangular with diagonal equal to
the positive simplex path weights (2.2) of note 122.  The reflected chart
then follows by symmetry, and Corollary 3.1 glues the two results without a
new determinant.

This local target is closed by Theorem 5.1 of note 126.  Because different
collision labels can request the same physical terminal row, local
nonvanishing does not alone prove the global square determinant.  The
remaining target is `FOUR-RESIDUE-TERMINAL-AUTOMATON` in note 127.
