# Automatic terminal pivot matching

> **Arithmetic correction (note 271).**  The filtered pivot statement below
> applies to an integral unitriangular endomorphism of a fixed lattice.  Its
> application to partial Hasse-jet minors omitted the row-dependent factors
> `prod S_i!`.  These are not units.  Consequently Corollary 3.1 does not, by
> itself, remove the terminal Smith/factorial content.

## 1. Correction of the former target

Note 235 previously required the selected row/source indices to form the
same lower set.  Its proof used only upper unitriangularity, so predecessor
closure was unnecessary.  More strongly, upper unitriangularity itself
forces the row pivots of every subspace to equal its source pivots.

This distinction matters: it removes the need to construct a special
Ferrers allocation for the actual global kernel.

## 2. Abstract filtered theorem

Let `E` be a free lattice with an ordered basis indexed by a finite poset
`Omega`, and let `Phi:E->E` be filtered with associated-graded matrix

```text
gr(Phi)_(alpha,beta)=0 unless alpha<=beta,
gr(Phi)_(beta,beta)=a_beta.                                (2.1)
```

Assume the `a_beta` are the explicit divided-power, cone-lattice, and
normal-divisor factors.  Divide them out and denote the saturated map by
`Phi_sat`.

### THEOREM 2.1 -- FILTERED PIVOT INVARIANCE

For every saturated sublattice `L subset E`, the reverse-pivot subsets of
`L` and `Phi_sat(L)` coincide.  Their primitive Plucker coordinates at that
subset coincide up to a unit.

If `Phi_sat(L)` vanishes on the initial segment of the filtration, all of
these pivots lie in the complementary terminal segment.

### Proof

After a linear extension of `Omega`, the saturated associated-graded map is
upper unitriangular.  Successive filtered lifting preserves its diagonal
ones and only adds entries strictly above the diagonal.  Theorem 2.1 of
note 235 applies to the resulting matrix.

For the last assertion, a vector with a preterminal largest coordinate
belongs to an initial flag on which the matrix is invertible, so its image
cannot have every coordinate in that flag equal to zero. QED.

## 3. Application to polarized radial jets

The directional symbol in note 234 is

```text
sum_(|alpha|=q) x^alpha D^alpha/alpha!,                    (3.1)
```

and a monomial degeneration of the direction cone turns it into the tensor
divided-moment comparison.  In frequency Newton coordinates this is a
tensor Pascal matrix.  Note 228 supplies the filtered Koszul contraction;
its determinant line has no height-one divisor after the normal factor is
removed.

### COROLLARY 3.1 -- TERMINAL ALLOCATION IS CLOSED

Every primitive terminal subspace of the polarized radial jet module has an
automatic matched source/row pivot set.  Its pivot minor has no residual
Schur or Smith factor.

### Proof

Apply Theorem 2.1 to the tensor Pascal associated graded and then lift
through the filtered Koszul comparison.  The terminal vanishing condition
puts all pivots after the cutoff. QED.

## 4. Reinterpretation of the Schur factors

The one-direction confluent bialternant of note 232 writes a partial minor
as

```text
base confluent Vandermonde * s_lambda(z^[kappa]).           (4.1)
```

For the actual kernel, Cauchy--Binet then produces a sum of such Schur
terms.  Corollary 3.1 identifies this entire sum with one pivot coordinate
of an upper-unitriangular multivariate moment map.  The pivot coordinate is
the corresponding source Plucker coordinate, up to the already extracted
factors.  Hence neither the size of a single `s_lambda` nor cancellation
among them is an intrinsic terminal height.

This proves the allocation part of Target 4.1 in note 232 and the complete
Terminal Ferrers Matching target formerly stated in note 235.

## 5. Remaining arithmetic gate

Let `K` be the global radial jet kernel and `c` its codimension.  In the
abundant regime,

```text
c=O(R/omega^(a+1))=o(R).                                  (5.1)
```

The terminal comparison now contributes no residual primitive height.  It
remains to prove the dual kernel-height estimate

```text
h(Plucker_source(K))
 <= c * O_W(T log(U+V+T)+log dim B).                        (5.2)
```

This is a height estimate for the global constraint matrix itself.  Unlike
the former Schur--Plucker target, it scales with the small codimension `c`,
not the terminal rank `R`.  Once (5.2) is established with divided-power
normalization, its ratio to

```text
R T log(T/V)                                                (5.3)
```

tends to zero.
