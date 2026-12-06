# The radial normal symbol is a Koszul contraction

## 1. Derivations lower the normal filtration

Let `G=G_a^m x G_m^m`, let `U subset W_sm` be the smooth open support of
note 158, and let `I` be its ideal sheaf in `G`.  For every derivation `R`,

```text
R(I^s) subset I^(s-1),       s>=1.              (1.1)
```

Indeed, this follows immediately by applying Leibniz's rule to a product of
`s` elements of `I`.

The image of `R` in the normal bundle is the section

```text
nu_R=R mod T_U in H^0(U,N_(U/G)).               (1.2)
```

### THEOREM 1.1 -- RADIAL-NORMAL-SYMBOL

Under the regular-embedding identification

```text
gr_I O_G = Sym_OU(I/I^2),                       (1.3)
```

the degree-minus-one symbol induced by `R` is contraction, equivalently
directional differentiation, by `nu_R`:

```text
sigma(R)=iota_(nu_R): Sym^s(I/I^2)
             -> Sym^(s-1)(I/I^2).              (1.4)
```

### Proof

Choose regular normal parameters `u_1,...,u_(m+1)` for `U` in `G`.
Modulo `I`, write

```text
R(u_a)=nu_a.
```

For a homogeneous normal monomial,

```text
R(u_1^e_1...u_(m+1)^e_(m+1))
 =sum_a e_a nu_a u_1^e_1...u_a^(e_a-1)...
       mod I^s.                                 (1.5)
```

This is exactly contraction by the normal vector with coordinates `nu_a`.
The description is independent of the chosen regular parameters.

## 2. The symbol Koszul complex

Let `E=I/I^2`.  The section `nu_R in E^vee` gives the Koszul contraction

```text
(Lambda^bullet E, iota_(nu_R)).                 (2.1)
```

### COROLLARY 2.1

The complex (2.1) is exact on the open set where `nu_R` is nonzero.  All
its homology is supported on the tangency locus

```text
T_R(U)={u in U:R(u) in T_uU}.                   (2.2)
```

### Proof

Where one coordinate `nu_a` is a unit, exterior multiplication by the dual
basis vector divided by `nu_a` is an explicit contracting homotopy.

## 3. Ax--Schanuel makes the tangency locus proper

### THEOREM 3.1

For the minimal-counterexample support, `nu_R` is not identically zero.
Consequently

```text
dim T_R(U)<=m-2.                                (3.1)
```

### Proof

If `nu_R` vanished identically, `R` would be tangent to the dense smooth
open set `U`.  The ideal of its closure `W` would then be `R`-stable, so
`W` would be an `R`-stable algebraic variety containing `(c,exp(c))`.
But `dim W=m-1`, contradicting the lower bound `m+1` of Theorem 1.1 in
note 157.  Hence the zero locus (2.2) is proper in the irreducible
`(m-1)`-fold `U`, proving (3.1).

The radial saturation of `T_R(U)` has dimension at most `m-1`; if it is
algebraic and `R`-stable, note 157 excludes it whenever it contains the
counterexample point.

## 4. Multiple dilation centers

The dilation pullbacks satisfy

```text
R phi_k=phi_k R.                                (4.1)
```

Therefore the normal symbol at `[k]W` is the transport of the same
contraction construction.  A finite center packet gives a direct sum of
Koszul symbols, one on each transported normal bundle.  No new
positive-normal-degree symbol homology can appear away from the union of
their tangency loci.

## 5. Refined comparison theorem still required

The actual radial jet map consists of the iterates

```text
P -> (phi_k(R^jP) mod I(W))_(k,j).              (5.1)
```

Theorem 1.1 computes its normal principal symbol, but a list of iterates is
not automatically the full exterior Koszul complex.  The source rectangle,
the relations among successive iterates, and the terminal anchor dual must
be organized into a filtered resolution.

### TARGET RADIAL-REES-KOSZUL COMPARISON

Construct a filtered complex resolving (5.1) whose associated graded on
`U` is a sum of the contraction complexes (2.1), with the finite source
cutoff represented by the standard rectangle Koszul complex.  Prove that:

1. the comparison morphism is a quasi-isomorphism off the tangency loci;
2. all terminal homology is therefore supported on the zero section over
   those loci;
3. the canonical-module/Gorenstein dual sends the anchor to the terminal
   socle class.

Items 1--2, combined with Theorem 3.1 and note 157, remove the geometric
obstruction branch.  Item 3 gives anchor separation and feeds directly into
the height theorem of note 45.

## 6. Relation to the computed model

For the rank-two log-product system, the four residue states are an explicit
free presentation of the filtered Rees comparison.  Notes 144--150 prove
the local Koszul and boundary exactness, while notes 151--156 identify the
remaining terminal socle map with a Jacobi endpoint minor.  Thus that model
verifies every symbol-level assertion above; its unproved global filtered
comparison is exactly the special case of `RADIAL-REES-KOSZUL COMPARISON`.
