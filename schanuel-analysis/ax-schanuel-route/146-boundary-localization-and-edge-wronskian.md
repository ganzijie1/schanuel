# Boundary localization of the finite A3 complex

## 1. The three amplitude edges

In the double-cover amplitude coordinates of note 141, the source polygon
is

```text
0<=d_x,d_y<=2L,       d_x+d_y>=2L.              (1.1)
```

Its three edges are

```text
E_x: d_x=2L,
E_y: d_y=2L,
E_0: d_x+d_y=2L  (equivalently r=0).            (1.2)
```

They are respectively the positive angular boundary, negative angular
boundary, and the bottom radial boundary.

## 2. Interior gauge triviality

Use the exact global coordinates of note 129:

```text
R=t(2+t),       U=z(1+t),       V=(1+t)/z,
UV=1+R.                                         (2.1)
```

In the positive and negative chambers the complete amplitude factors are
exactly

```text
U^e R^r       or       V^(-e)R^r.               (2.2)
```

The change (2.1) is a filtered formal automorphism.  Hence, before imposing
the finite inequalities (1.1), the amplitude deformation is chain-
conjugate to a monomial module.  Its comparison cone is contractible.

### PROPOSITION 2.1 -- AMPLITUDE-TRANSLATION BOUNDARY SUPPORT

For the amplitude semigroup translation complex, the comparison homology is
supported on the three boundary ideals in (1.2).  Equivalently, after
localizing away from all three edges, its deformation is null-homotopic.

### Proof

On either angular chamber, conjugate by (2.1); multiplication by the two
amplitude generators becomes ordinary monomial translation.  The infinite
translation complex is the tensor product of two exact one-step Koszul
complexes.  The homotopy translates once in the negative lattice direction.
It remains inside the module precisely when all three inequalities in
(1.1) are strict.  Failure of the homotopy is therefore supported where one
inequality is an equality, namely (1.2).  The two chamber homotopies agree
on their overlap because `UV=1+R`.  This proves the support statement.

To transfer this proposition to the complete spectral-terminal complex one
must prove that the tanh/Bernstein chain equivalence carries this translation
homotopy to the selected row quotient.  The exact first-Bockstein
calculations of note 145 verify that compatibility at the first
differential: at `L=3,4` the strict-interior restriction has rank zero and
the boundary union has full rank in every residue block.  Compatibility at
all higher differentials remains a target.

## 3. A unimodular coordinate-edge basis

On `E_x`, write `e=L-r`, `0<=r<=L`.  The amplitude polynomial is

```text
B_r(t)=(1+t)^(L-r)(2+t)^r.                      (3.1)
```

The reflected edge `E_y` has the same family.

### THEOREM 3.1 -- EDGE WRONSKIAN UNIT

The square coefficient matrix

```text
([t^h]B_r(t))_(0<=h,r<=L)                       (3.2)
```

has determinant

```text
(-1)^(L(L+1)/2).                                (3.3)
```

In particular it is unimodular over the integers and over every 3-adic
extension.

### Proof

Factor the common unit `(1+t)^L` and put

```text
y=(2+t)/(1+t),       y-2=-t/(1+t).              (3.4)
```

Replacing `y^r` by `(y-2)^r` is unitriangular.  Composition with (3.4)
sends `(y-2)^r` to

```text
(-1)^r t^r(1+t)^(-r),                           (3.5)
```

whose jet matrix is triangular with diagonal `(-1)^r`.  Multiplication by
the common unit is also triangular with diagonal one.  Multiplying the
diagonal entries proves (3.3).

### COROLLARY 3.2 -- NO PURE-AMPLITUDE EDGE CYCLE

On either coordinate edge, amplitude order alone pairs all `L+1` boundary
generators with the first `L+1` edge jets.  Any surviving periodic string
must therefore involve the spectral Bernstein/Koszul truncation; it cannot
be caused by a singular amplitude Wronskian.

## 4. Reduced terminal problem

Subject to the higher chain-compatibility just stated, Proposition 2.1 and
Corollary 3.2 reduce full terminal nonvanishing to:

1. the two coordinate-edge spectral complexes, which are exchanged by
   `U<->V`;
2. the bottom edge `E_0`, where `r=0` and the angular characters remain;
3. the three corner compatibility maps, controlled by the `mu_4`
   Gorenstein pairing of note 144.

All three are one-dimensional finite-chain problems.  The candidate edge
operators are the Hahn/Jacobi operators of notes 128--130; the Stieltjes
pairing of note 138 supplies their positive real form.  The next required
step is to identify their exact boundary conditions with the terminal quota
comb and exclude zero from each finite spectrum.
