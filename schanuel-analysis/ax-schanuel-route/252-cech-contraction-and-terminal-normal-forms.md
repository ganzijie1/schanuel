# Cech contraction and the terminal Noether normal form

## 1. Correction to the terminal description

The terminal normal socle on the blowup of note 251 is rank one only in
the active normal direction. It is still tensored with the tangent/global
section state space. Therefore the phrase in Theorem 5.1 of note 251 that
all tangent and Cech critical classes are eliminated must be read only for
the nonterminal normal complex. At the terminal order a residual global
section module remains and must be controlled explicitly.

This note supplies that control.

## 2. Cech homological perturbation away from the terminal order

Let `U_1,...,U_c` be the fixed standard blowup cover. On every nonempty
intersection `U_I`, choose the first chart index `i(I)` and use the unit
normal contraction `h_I` of note 251. Let `d_K` be the normal Koszul
differential and `delta` the sum of the Cech, tangent, bracket, and
lower-PBW differentials.

### THEOREM 2.1 -- BOUNDED TOTAL CONTRACTION

On the nonterminal relative normal complex, the total differential

```text
d=d_K+delta                                                  (2.1)
```

has the contracting homotopy

```text
H=h sum_(q>=0)(-delta h)^q,                                 (2.2)
```

where the sum is finite in the combined Cech/PBW filtration. A column of
`H` has logarithmic height

```text
O_X(U log(U+2)+V log(V+2)+T).                              (2.3)
```

### Proof

On each affine intersection, `d_K h+h d_K=1`. Order the double complex
first by Cech degree and then by the strict lower-PBW filtration used in
note 250. Every occurrence of `delta h` raises this finite filtration, so
the perturbation series terminates. Its path length is bounded by the
number `c` of charts plus `O_X(U+V+T)` PBW steps. All branching numbers
are fixed. The Noether column bound of note 249 and the exceptional-pole
bound of note 251 give (2.3). The standard perturbation identity proves
`dH+Hd=1`. QED.

Thus no nonterminal Cech cohomology or codimension-two torsion survives;
the contraction is explicit and has the required one-column height.

## 3. The terminal residual module

Removing the outgoing active-normal arrow at order `T-1` leaves

```text
Soc_T tensor R_(U,V),                                      (3.1)
```

where `Soc_T` is the rank-one normal socle and `R_(U,V)` is the relevant
global section module on the fixed blowup. For sufficiently large source
degrees, Serre vanishing removes higher cohomology. The finitely many
smaller degrees are absorbed into the fixed constant.

Choose a multigraded term order for the fixed homogeneous coordinate
module of `X_tilde` and one reduced Groebner basis after clearing a fixed
integer. Let `M_(U,V)` be its standard monomials in the source box.

### THEOREM 3.1 -- BOUNDED TERMINAL ROW-ECHELON BASIS

The restriction row image in degree `(U,V)` has a saturated row-echelon
basis whose pivot columns are the complementary leading monomials and
whose nonpivot coefficients have logarithmic height

```text
O_X(U log(U+2)+V log(V+2)).                                (3.2)
```

The quotient is freely represented by `M_(U,V)`. The same holds for the
dual module entering the opposite Gorenstein flag.

### Proof

The fixed Groebner basis reduces every nonstandard source monomial to a
linear combination of smaller monomials. Leading coefficients are units
after one fixed vertical localization; restoring that divisor contributes
linearly in `U+V`. Each reduction strictly decreases the term order and
can be organized through the fixed finite Noether module of note 249.
A path has length `O_X(U+V)`, fixed branching, and fixed edge height, so
each resulting coefficient satisfies (3.2).

The reduced relations have distinct leading monomials with coefficient
one. They therefore form an integral row-echelon basis and their image is
a direct summand; in particular it is saturated. Standard monomials give
the quotient basis. Applying the fixed dual presentation
`Hom_B(A,B)` proves the opposite assertion. QED.

This is stronger than a determinant estimate: it constructs the actual
bounded rows used to reduce one anchor vector.

## 4. Attaching the anchor flag

Reduce each divided anchor row `ell_s` first by the nonterminal
contraction of Theorem 2.1 and then by the terminal Groebner rows of
Theorem 3.1. Tangential Newton/Pascal comparison preserves the reverse
pivot by note 237. What remains is the one active normal/Jacobi string.

### REDUCTION 4.1 -- BOUNDED FIRST-SURVIVAL REDUCTION

Assume the reduced diagonal anchor flag is integrally identified with the
rank-two consecutive Jacobi string tensored with the tangent Newton
residual, with comparison height
`O_X(U log(U+2)+V log(V+2)+T)`. If `S` is the first anchor order whose reduced row is nonzero, its
primitive residual vector and the primitive opposite vector have height

```text
O_X(U log(U+2)+V log(V+2)+T+log(S+1)).                    (4.1)
```

### Proof

Theorem 2.1 performs every nonterminal elimination with cost (2.3).
Theorem 3.1 reduces the remaining tangent/global-section coordinates by
a unit-pivot row-echelon basis with cost (3.2), without taking a maximal
minor. Note 237 shows that the tensor Newton change does not alter the
primitive reverse pivot. The terminal consecutive Jacobi comparison of
notes 193 and 221--225 adds `O(log(S+1))` after its explicit factorial
gauge. Finally, note 248 pairs the selected residual vector primitively
with its opposite line at every finite prime. Summing these columnwise
costs proves (4.1). QED.

## 5. Closure of the pointed-height target

### CONDITIONAL COROLLARY 5.1

Assuming the diagonal-anchor/tensor-Jacobi identification in Reduction
4.1, the audit condition at the end of note 251 holds after replacing its
overly short terminal description by decomposition (3.1). Consequently
the Bounded Global Opposite-Pivot Realization of note 248 is proved.

### CONDITIONAL COROLLARY 5.2

Under the same identification, the pointed-height estimates required in notes 244 and 247 hold
unconditionally within the preceding envelope reductions. Their product-
formula arguments exclude the noncharacteristic branch and the additive-
cylinder branch of the minimal envelope.

## 6. Remaining audit boundary

The proof uses two structural identifications that must be checked against
the original auxiliary source rather than only the abstract blowup model:

1. the multigraded source box maps to the chosen homogeneous Noether
   module without adding a degree-dependent localization outside the fixed
   divisor; and
2. after the nonterminal contraction, the actual diagonal anchor residual
   admits the integral block-Jacobi observability decomposition stated as
   Target 4.1 of note 253.

The first follows from the fixed Noether model. The second is not proved
by the earlier comparison notes: note 253 isolates it as the remaining
integral block-observability theorem. Thus this note closes the abstract
saturation problem but not yet the entire Schanuel proof.
