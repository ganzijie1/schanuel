# AFREC actual-image first arrow and its exact Rees obstruction

Date: 2026-11-26

## 1. Verdict

Replacing the impossible complete principal-Borel target by the literal
actual image does give a canonical and integral first arrow.  It also gives
an exact adjacent-image sequence, so the common unfiltered determinant-line
bulk cancels without choosing a principal-Borel cellular resolution.

This replacement does **not** prove AFREC.  The actual image is generally a
linear sublattice with coefficient relations, not a coordinate span of the
accessible Borel monomials.  Its induced Rees module is `z`-saturated in the
ambient Rees module, but the actual source need not map onto it degree by
degree.  The hidden-lowering modules give the exact strictness criterion, but
their uniform vanishing is false.  The remaining first-arrow construction is
therefore a controlled multilevel enlargement which kills those modules in a
declared common basis.  This is a smaller, directly checkable task than a
cellular lift to the full principal-Borel complex.

In particular, the lattice-path polymatroid quadratic Groebner results apply
to the complete flag-monomial target, but they cannot yet be applied to the
actual image: a coordinate/polymatroid identification is false already for a
small literal orbit packet.  The later leading-matrix audit also gives a
literal nonzero hidden-lowering class, so uniform vanishing of the modules
below is false; the viable replacement is controlled filtered source
enlargement.

## 2. Literal degree-zero map and actual image

Fix the actual Roy object and its declared integral bases.  Let

```text
Phi_N^0:S_N^0 -> T_N^PB                                      (2.1)
```

be the degree-zero coefficient map which sends a formal actual orbit-minor
chart to its coefficient vector in the allowed flag-monomial lattice.  No
formal independent-slot or enlarged-node chart is added.  Define

```text
A_N       = im_Z(Phi_N^0),
A_N^prim  = (A_N tensor Q) intersect T_N^PB.                  (2.2)
```

Since every subgroup of a finite free abelian group is free, `A_N` and
`ker(Phi_N^0)` are free and

```text
0 -> ker(Phi_N^0) -> S_N^0 -> A_N -> 0                       (2.3)
```

is an integral free presentation.  It splits abstractly as abelian groups,
but not in a canonical, filtered, or height-controlled basis.  If `r` is the
rational rank, then

```text
D_N^img=[A_N^prim:A_N]
```

is the gcd of the nonzero `r x r` minors after primitive ambient coordinates
are chosen.  Localizing at `D_N^img` makes `A_N=A_N^prim`, but no available
bound shows `log D_N^img=o(N^u)`.  Thus Smith/Hermite freeness is a structural
first arrow, not the AFREC metric estimate.

The quotient `T_N^PB/A_N` is canonical but may have torsion.  The quotient by
`A_N^prim` is torsion-free but discards the actual finite index.  Neither is
equivalent to simply deleting the Borel monomials not hit individually.

## 3. Exact induced-Rees theorem

Use any finite increasing filtrations `S_h` and `T_h` for which (2.1) is
filtered.  Give `A_N` the induced filtration

```text
A_h^ind=A_N intersect T_h.                                  (3.1)
```

For an increasing filtered lattice `L`, write

```text
R(L)=direct_sum_h L_h z^h subset L[z].                       (3.2)
```

Then there is an identity inside `T_N^PB[z]`,

```text
R(A_N^ind)=R(T_N^PB) intersect A_N[z].                       (3.3)
```

Consequently `R(A_N^ind)` is `z`-saturated in the ambient Rees module: if
`x` belongs to `R(T_N^PB)` and `z x` belongs to `R(A_N^ind)`, then `x`
already belongs to `R(A_N^ind)`.

However, the Rees map from the actual source has degree-`h` image
`Phi_N^0(S_h)`, which can be smaller than (3.1).  Define the hidden-lowering
module

```text
Delta_(N,h)=(A_N intersect T_h)/Phi_N^0(S_h).                 (3.4)
```

There is an exact graded quotient

```text
R(A_N^ind)/im R(Phi_N^0)
    = direct_sum_h Delta_(N,h) z^h.                           (3.5)
```

It is `z`-power torsion because every unfiltered preimage enters at some
later finite filtration level.  Hence

```text
R(Phi_N^0) is onto R(A_N^ind)
  <=> Delta_(N,h)=0 for every h
  <=> Phi_N^0 is filtered-strict onto its actual image.       (3.6)
```

This is the correct partial-target first-arrow criterion.  Passing from the
complete Borel module to the actual image removes the impossible generator,
but it does not make (3.6) automatic.

A two-column unit example already isolates the issue.  Let

```text
Phi:Z^2 -> Z^2,  columns (1,1),(0,1),
S_0=0, S_1=Z^2,  T_0=Z(1,0), T_1=Z^2.                       (3.7)
```

The unfiltered image is all of `Z^2`, so it is free, primitive, and has no
Smith defect.  Nevertheless `Delta_0=Z(1,0)`: subtracting the two degree-one
columns creates a degree-zero vector not lifted in degree zero.  Thus even a
unimodular actual image does not imply Rees strictness.

## 4. The actual image is not a monomial support target

There is a literal small-packet counterexample to replacing `A_N` by the
coordinate span of all Borel monomials occurring in its vectors.  Take

```text
A=1, B=1, nodes m=0,1, two invariant jets,
U=V^2-1, Z=mU+V, W=3*2^m.                                  (4.1)
```

In coefficient variables `(a0,a1,a2,a3)`, the `4 x 8` curve-output matrix is

```text
[a0+3a2, a1+3a3, a1+3a2+3a3, 3a3,
 a0+6a2, a1+6a3, a1+6a2+6a3, 6a3]
[0, a1+3a3, 0, 3a3, a1+6a3, a1+6a3, 6a3, 6a3]
[a1+3a3, a0+3a2, 3a3, a1+3a2+3a3,
 a1+6a3, a0+6a2, 6a3, a1+6a2+6a3]
[0,0,0,0,0,a1+6a3,0,6a3].                                  (4.2)
```

The 53 nonzero maximal minors lie in the 22-dimensional flag-monomial
coordinate space characterized by

```text
degree=4,  exponent(a1)+exponent(a3)>=2.                     (4.3)
```

Exact rational row reduction gives

```text
rank(span of actual minors)=18,
number of flag coordinates occurring in that span=22.        (4.4)
```

A rank-18 coordinate subspace has exactly 18 active coordinate axes, not
22.  Therefore this actual image is not a coordinate subspace and cannot be
obtained by deleting inaccessible flag monomials.  In particular its basis
is not the base set of a lattice-path polymatroid.  Schweig's symmetric-
exchange Groebner basis, and the stronger pruned lattice-path results, become
available only after a new theorem identifies an appropriate associated
graded actual image with such a coordinate base ring.  Support similarity is
insufficient.

## 5. Adjacent actual-image cancellation

Now return to the same fixed-Roy endpoint

```text
M=[c;B]:S -> C direct_sum R,   B=pi M,   C=Z*1.              (5.1)
```

Put `A_M=im M` and `A_B=im B`.  Projection gives the canonical exact
sequence

```text
0 -> A_M intersect C -> A_M -> A_B -> 0.                    (5.2)
```

Indeed the last arrow is onto by the definition of `A_B`, and its kernel is
literally the displayed intersection.  When the rank jump is one, write
`A_M intersect C=a Z*1`.  Since `A_B` is free, (5.2) splits abstractly and
gives the determinant-line identity

```text
det(A_M) = (a Z*1) tensor det(A_B),                           (5.3)
```

canonically up to sign.  This is the desired common-bulk cancellation at the
unfiltered actual-image level; no complete principal-Borel resolution is
needed for (5.3).

The identity is not a bound.  For

```text
M_n=[[1,0],[p,p^n]],   B_n=[p,p^n],                          (5.4)
```

one has `A_M intersect C=p^(n-1) Z*1`.  Thus the returned boundary index can
grow arbitrarily even though (5.2)--(5.3) hold exactly.

With induced filtrations, the Rees version of (5.2) is exact on the right
precisely when projection is strict:

```text
pi(A_M intersect F_h(C direct_sum R))=A_B intersect F_h R
for every h.                                                  (5.5)
```

Together with (3.6) for `M` and `B`, (5.5) is the smallest remaining
source-side AFREC arrow.  It is a finite collection of lattice-intersection
equalities for each cutoff, rather than a surjection onto an impossible full
Borel cellular target.

## 6. Corrected reduced next theorem

The old request `Delta^M_(N,h)=Delta^B_(N,h)=0` for the natural individual-
chart source filtrations is false already in the first literal packet.  For
the actual Roy box and selected `p_N`, replace those sources by controlled
multilevel enlargements and prove in declared common bases:

```text
(i)   the enlarged sources present both induced actual-image Rees modules;
(ii)  the enlargement and lowering generators are simultaneous for M and B;
(iii) the adjacent projection equalities (5.5);
(iv)  common finite and Archimedean bulk cancels before estimates;
(v)   log|a_N D_N| plus returned chart height is o(N^u).
```

Items (i)--(iii) give the corrected actual-image Rees-strict adjacent arrow.
Items (iv)--(v) are the independent common-bulk and subcritical-return
estimate.  Finite multilevel termination is proved elsewhere, but no current
result supplies this package uniformly in `N`.

## 7. Status

```text
ACTUAL-IMAGE INTEGRAL FIRST ARROW                  PROVED
FREE TWO-TERM ACTUAL-IMAGE PRESENTATION            PROVED
INDUCED ACTUAL-IMAGE REES EMBEDDING z-SATURATED    PROVED
SOURCE-TO-ACTUAL-IMAGE STRICTNESS CRITERION         PROVED
ADJACENT ACTUAL-IMAGE EXACT SEQUENCE                PROVED
ACTUAL IMAGE = DELETED-MONOMIAL/POLYMATROID TARGET FALSE IN SMALL PACKET
UNIFORM ROY HIDDEN-LOWERING VANISHING               FALSE
CONTROLLED MULTILEVEL SOURCE ENLARGEMENT             OPEN
SIMULTANEOUS ADJACENT REES STRICTNESS                OPEN
COMMON-BULK / SUBCRITICAL PRIMITIVE RETURN           OPEN
FINITE-CUTOFF FREA                                  OPEN
SCHANUEL                                            NOT CLAIMED
```

## 8. Checker

Run

```text
python computations/check_afrec_actual_image_rees_first_arrow.py
```

The checker uses exact integer polynomial arithmetic and rational row
reduction on at most `53 x 22` matrices.  It reconstructs (4.2), verifies
(4.3)--(4.4), checks the hidden-lowering example (3.7), and checks the
adjacent boundary index in (5.4).  It does not assert the uniform open
statements in Section 6.
