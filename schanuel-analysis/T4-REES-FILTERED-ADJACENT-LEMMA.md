# T4: Rees-strict filtered adjacent cancellation

## 1. Adjacent complexes

Work first over a DVR `O`, with fraction field `K`.  Let `F,W` be finite
free filtered `O`-modules, let `C=O e_0 subset W` be a primitive filtered
direct summand, and put `W^+=W/C`.  For an integral Macaulay map

```text
A:F -> W
```

write `B=pi A:F->W^+`.  Assume that `A_K` and `B_K` are onto.  The two-term
complexes

```text
K_A=[F -> W],             K_B=[F -> W^+]              (1)
```

are related by identity on `F` and projection on the targets.  Their long
exact homology sequence is

```text
0 -> ker A -> ker B -> C -> coker A -> coker B -> 0. (2)
```

Thus the certificate lattice is

```text
Q=(ker B)/(ker A) subset C,                            (3)
```

and

```text
length_O(C/Q)=length_O(coker A)-length_O(coker B).     (4)
```

Equation (4) is the local adjacent determinantal valuation.  The problem is
not to prove cancellation in the Grothendieck group, where (2) already does
it, but to exhibit a filtered presentation in which the two large cokernel
lengths cancel before they are separately estimated.

## 2. Rees strictness

For a finite increasing filtration `F_i M`, use the extended Rees module

```text
Rees(M)=sum_i F_i M z^i subset M[z,z^(-1)].            (5)
```

A filtered map `f:M->N` is strict exactly when

```text
f(F_i M)=f(M) intersect F_i N                         (6)
```

for every `i`.  Equivalently, its Rees image is `z`-saturated:

```text
(im Rees(f):z^infinity)=im Rees(f),                   (7)
```

or `coker Rees(f)` has no `z`-torsion.  This is a
fraction-free condition.  It can be checked by a Groebner basis for the Rees
image, by equality of filtered Fitting ideals with their initial ideals, or
by unit-pivot elimination which never divides by a coefficient parameter.

Strictness is needed for both `A` and `B`.  Strictness of only one map does
not identify the filtrations on the adjacent cokernels in (4).

## 3. Common-bulk sufficient conditions

Let `D_struct in O` be a fixed structural divisor.  The following conditions
are sufficient after localizing at `D_struct`.

1. **Pure boundary.**  `C` is a filtered direct summand supported in one
   boundary grade `i_0`; projection `W->W^+` is strict.
2. **Rees strictness.**  `Rees(A)` and `Rees(B)` have `z`-saturated images.
3. **Common bulk reduction.**  There are common filtered unimodular source
   operations and compatible filtered unimodular target operations for which
   every associated-graded map has the form

   ```text
   gr_i(A) = [ I_(U_i)   * ; 0  a_i ],
   gr_i(B) = [ I_(U_i)   * ; 0  b_i ],                (8)
   ```

   where the same identity block `I_(U_i)` occurs in both maps, and the
   residual blocks `a_i,b_i` vanish outside a fixed endpoint set `Sigma`.

Condition 3 is stronger than equality of generic ranks.  The operations must
be common: reducing `A` and `B` independently can hide a large transition
matrix in the primitive Pluecker ratio.

The conditions are directly verifiable without enumerating maximal minors.
One may certify (8) by an explicit filtered chain contraction, or show that
the initial modules of the two Rees images contain the same free summand and
that their residual Fitting support is confined to `Sigma`.

An equivalent practical certificate is iterative common Schur elimination.
At filtration level `i`, exhibit compatible decompositions for which

```text
A_i=[ U_i  X_i ; Y_i  A_i^partial ],
B_i=[ U_i  X'_i; Y'_i B_i^partial ],                 (8a)
```

with the displayed `U_i` the same unimodular block in both maps.  Eliminate
`U_i` by the same pivot order.  Its integral Schur complements are the next
filtered pair.  If this continues through every `i notin Sigma`, and the
Rees images pass the saturation test (7), Conditions 2--3 hold.  Thus a
verification needs only unit-rank certificates for the bulk blocks and
Smith data for the residual endpoint pair; it never enumerates Pluecker
coordinates.

For computational algebra, the definitive check is the module-colon equality
in (7), equivalently injectivity of multiplication by `z` on each Rees
cokernel.  Saturation of the relevant Fitting ideals and equality of the
specialized ranks at `z=0` are useful diagnostics for this check, but the top
Fitting ideal alone is not a substitute for module saturation when lower
cokernel strata are present.

## 4. Filtered adjacent cancellation lemma

**Lemma.**  Under Conditions 1--3, simultaneous filtered elimination cancels
the common bulk of the adjacent pair `(K_A,K_B)`.  Over
`O[D_struct^(-1)]`, its based determinant-line comparison is represented by

```text
E_boundary plus
  direct_sum_(i notin Sigma) [U_i --1--> U_i],        (9)
```

where `E_boundary` is the residual adjacent pair assembled only from `C` and
the blocks `a_i,b_i` with `i in Sigma`.  Its long exact sequence contains an
explicit boundary certificate map `Q_boundary -> C`.  In particular:

```text
length_O(C/Q)
 =length_O(coker a_boundary)-length_O(coker b_boundary)
 =length_O(C/Q_boundary).                             (10)
```

at every prime not dividing `D_struct`.  More generally, before localization
the difference between the two sides is supported on `D_struct`; its length
is bounded by the Smith exponents of the transition and endpoint blocks,
not by `sum_i rank U_i` times their entry height.

**Proof.**  Condition 3 splits the associated-graded adjacent pair into the
displayed residual pair and identical unit complexes.  Each unit complex has
the canonical integral contraction `1`, so its determinant line is
canonically trivial.  Conditions 1--2 imply that specialization of the Rees
complexes at `z=0` and `z=1` preserves the image, kernel, and cokernel
filtrations.  Finite induction on the filtration then lifts every graded unit
pivot and removes its lower-filtration entries by simultaneous integral row
and column operations.  This leaves the residual adjacent pair
`E_boundary`, with no hidden `z`-torsion extension.  Applying (2)--(4) to
that residual pair gives (10).  If a transition is invertible only after
inverting `D_struct`, the same argument localizes; its integral cone is
`D_struct`-primary and is charged once as an endpoint transition.  No bulk
determinant is taken.  `square`

The ordinary comparison cone of `K_A->K_B` is, of course, quasi-isomorphic
to the free line `C`.  The index `C/Q` is not torsion homology of that
unbased cone.  It is the based determinant-line torsion of this
quasi-isomorphism, equivalently the lattice index in the long exact sequence
(2).  Formula (10) keeps this distinction explicit.

The lemma is dimension-free: the ranks of the `U_i` may grow like the Hilbert
function `Theta(T^d)`, but contractible identity blocks contribute neither
length nor determinant-line norm.

## 5. Determinant-line and primitive-Pluecker consequence

The short exact sequence of complexes underlying (2) gives a canonical
determinant-line isomorphism

```text
det K_A tensor (det K_B)^(-1) = det C.                (11)
```

Passing to saturated homology identifies its nontrivial lattice factor with
`Q subset C`.  In matrix coordinates this is exactly

```text
covol(Q)
 =||pl_prim(B)||_2/||pl_prim(A)||_2.                 (12)
```

Under the common-bulk reduction, every summand
`[U_i --1--> U_i]` has determinant norm one at all places.  Therefore

```text
log covol(Q)=log ||det E_boundary||_adelic
              + error(D_struct),                     (13)
```

with the sign/orientation determined by (11).  At finite places the error is
the endpoint Smith length.  At infinity it is the norm of the same boundary
comparison and the common filtered changes of basis cancel between `A` and
`B`.  Estimating the two large Gram determinants separately would destroy
this cancellation and is not licensed by the lemma.

If the endpoint complex has `O(1)` or controlled orbit--jet rank and its
entries have structural logarithmic height `H_endpoint`, (13) gives

```text
|log covol(Q)| <= O(H_endpoint+log |D_struct|),        (14)
```

with no multiplier `rank R_T^sat`.

## 6. Orbit--jet specialization: the exact verification target

For the arbitrary-dimensional saturated relation ring of
`T4-HIGHER-DIMENSION-CERTIFICATE-QUOTIENT.md`, filter source and target by
additive degree.  The concrete T4 task is now:

1. construct common unit pivots for `A=[B;c]` and `B` on every interior
   additive-degree layer;
2. prove the two Rees images are `z`-saturated;
3. identify `Sigma` with the constant certificate grade, the top additive
   layer, and the already bounded orbit/jet truncation bands;
4. bound the nonunit transition determinants by the existing factorial,
   spectral, and orbit structural ledger.

A practical sufficient certificate is a filtered chain homotopy `h` on the
common bulk satisfying

```text
d h+h d=1-pi_boundary,                                (15)
```

with integral coefficients after one localization at `D_struct`, and with
`h` preserving the Rees filtration.  Formula (15) simultaneously proves
the common identity blocks, strictness on the bulk, and the absence of bulk
homology.  Only the commutator of `h` with the finite orbit/jet truncations
then enters `E_boundary`.

## 7. What has and has not been proved

The abstract Rees-strict adjacent cancellation lemma, including its local
length and determinant-line consequences, is proved above.  It provides a
checkable sufficient condition for arbitrary relation dimension and target
rank one.

The orbit--jet Macaulay map has not yet been shown to satisfy Conditions
1--3.  In particular, generic rank, equality of Hilbert polynomials, or
normality of an unrelated generic Hankel Rees algebra does not imply the
required `z`-saturation after orbit specialization.  No curve cutting is
used, and no Schanuel conclusion is asserted.
