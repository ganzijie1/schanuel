# What Cartesian Birkhoff interpolation does and does not prove

## 1. The applicable classical theorem

Let `Z` be a `(p,q)`-rectangular Cartesian set of nodes, let `A` be a lower
set of derivative orders, and let `S` be a lower monomial set.  Theorem 3.4
of Marius Crainic and Nicolae Crainic proves:

```text
(Z,A,S) is regular  <=>  S=A^(p,q),             (1.1)
```

where `A^(p,q)` is obtained by replacing each point of `A` with a
`(p+1) by (q+1)` node rectangle in the lower-set blow-up construction.

This theorem explains the tensor Hermite blocks already used on the first
Cartier page.  It also shows exactly what would be sufficient for the
missing-edge problem: after all ramification and row changes, the terminal
row set would have to be identified with the blow-up of the shifted
amplitude rectangle

```text
R(L-1,L).                                       (1.2)
```

## 2. Why it cannot yet be cited as the proof

Before the A3/Cartier associated-graded passage, the actual terminal rows
are indexed by radial order and angular character:

```text
0<=q<Q_L,       -L-q<=n<=L+q,                  (2.1)
```

with the central-depth deletions and final parity quota.  In Appell
coordinates this is a slanted total-order lower set, not the rectangular
blow-up `R(L-1,L)^(2L,2L)`.  Their cardinalities and exterior boundaries
are different.

The first Cartier page separates the four ramification residues and turns
the standard pivots into a blow-up-type set; note 142 proves that page.
Passing back to characteristic zero requires precisely the higher A3
Bockstein/incidence comparison that remains open.  Therefore (1.1) cannot
be applied before that comparison without circular reasoning.

### BARRIER DIRECT CARTESIAN-HERMITE CITATION

The transformed frequency nodes are Cartesian, but the finite row lower
set is not yet the blow-up required by the regularity theorem.  Cartesian
nodes alone do not imply regularity for a lacunary multivariate Birkhoff
scheme.

## 3. Pólya conditions are not sufficient here

The multivariate Pólya inequalities count interpolation conditions inside
every lower subset.  Crainic--Crainic prove that they characterize almost
regularity for generic node configurations in the relevant uniform setup,
and derive stronger necessary inequalities for rectangular nodes.
They also give fixed rectangular-node examples satisfying the counting
conditions but failing regularity.

Our nodes are the special consecutive integers `0,...,2L`, not generic
indeterminates.  Hence verifying every Pólya inequality would be useful as
a Hall-type necessary condition, but would still not prove the required
determinant is nonzero at these nodes.

The standard coordinatewise multivariate Hermite theorem likewise treats
a full rectangular derivative packet at every grid point.  The terminal
scheme is coupled by total radial order and is lacunary after the angular
projection, so that theorem proves the full tensor blocks but not the
terminal truncation.

## 4. Correct import into the present route

The literature supplies three rigorous components:

1. complete tensor Hermite blocks on a Cartesian node grid are regular;
2. lower derivative sets are regular on their exact rectangular blow-ups;
3. Pólya lower-set inequalities are necessary for every proposed finite
   terminal row set.

It does not supply `MISSING-EDGE RECTANGLE SATURATION`.  The new statement
needed here is:

### TARGET A3-DEFORMED BLOW-UP REGULARITY

Prove that the characteristic-zero terminal lower set is a filtered
deformation of the four-residue blow-up on the first Cartier page and that
every higher Bockstein boundary pairs within the terminal quota.  Then the
unit covariance of note 168 transports the Cartesian regular determinant
to the actual Appell matrix.

Equivalently, prove the coupled lower-set unisolvence of note 170.  This
formulation makes the additional content beyond classical Cartesian
Hermite interpolation explicit.

## 5. Consequence for proof strategy

The useful next calculation is not another generic rank test.  It is an
all-degree lower-set comparison between:

```text
four-residue blow-up standard monomials
                 and
terminal (q,n) staircase plus parity quota.     (5.1)
```

Note 142 proves containment on the first page.  Notes 143--148 prove local
exactness of the higher residue arrows.  The remaining global theorem must
show that no higher arrow exits the selected lower set without its paired
terminal row.
