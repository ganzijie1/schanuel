# Basepoint-free Plucker height decomposition: conditional stratum theorem

## 1. Uniform curve Macaulay map

Fix the hypothetical irreducible curve `X=V(G)` and the optimized growing
orbit packet

```text
q_(m,k)(P)=D^kP(mU+V,3*2^m).
```

The qualitative multiplicity theorem says that, for every nonzero
bidegree-`(A,B)` polynomial `P`, these sections have no common affine zero.
This does **not** automatically make one fixed maximal-degree projective
Macaulay map onto for all `P`: lower-actual-degree polynomials acquire common
zeros at the homogenizing boundary. On a fixed projectively basepoint-free
degree stratum, the two-section Koszul argument of
`UNIFORM-RANK-KERNEL-BUNDLE-LEMMA.md` supplies a cutoff `E=D+O_G(1)` for
which the bounded Macaulay map is onto. After choosing bases, its matrix

```text
M(P)=[c(P);B(P)]
```

has row rank `r`, and `B(P)` has rank `r-1`, on that stratum. The entries of
both matrices depend linearly on the coefficients of `P`.

Across all polynomials of degree at most `A`, exact model matrices instead
obey a nested degree filtration; see
`DEGREE-FILTRATION-RANK-STRATA.md`. The argument below applies only where the
uniform-rank statements have actually been established.

## 2. Two basepoint-free Plucker morphisms

The primitive maximal minors define morphisms on coefficient projective
space

```text
Phi_A : P(L_(A,B)) -> P(wedge^r source),
Phi_B : P(L_(A,B)) -> P(wedge^(r-1) source).
```

Because every entry is linear in `P`,

```text
Phi_A^* O(1)=O(r),
Phi_B^* O(1)=O(r-1).                            (1)
```

On a constant-rank stratum, uniform full rank is exactly the assertion that the two systems of maximal
minors have no common projective basepoint.  Thus isolated gcd degenerations
of the type in `PROLONGATION-BASE-LOCUS-BARRIER.md` have been removed by the
full growing packet and the curve multiplier cutoff.

## 3. Exact cancellation of coefficient height

For a coefficient point over a number field, functorial height gives

```text
h(Phi_A(P))=r h(P)+O(h(Phi_A)),
h(Phi_B(P))=(r-1)h(P)+O(h(Phi_B)).              (2)
```

Therefore the logarithmic primitive-Plucker quotient satisfies

```text
log covol Q(P)
 = -h(P)+O(h(Phi_A)+h(Phi_B)+archimedean norms). (3)
```

For a polynomial one-parameter arc, the statement is exact at the level of
degrees: a primitive arc of projective degree `h` pulls the two Plucker line
bundles back with degrees `rh` and `(r-1)h`, so their primitive degree defect
is `-h`.  There are no correction divisors because the morphisms are
basepoint-free.

Conditionally on this basepoint-free extension, this proves that the original coefficient height cannot be multiplied by
`A`, `AB/K`, or any target rank after the growing orbit has removed every
basepoint.  It enters with the favorable sign.

## 4. The remaining determinant-line anomaly

Bounding each minor separately gives only

```text
h(Phi_A),h(Phi_B)
 <= O(r(h_entry+log r)),                        (4)
```

where `r=O_G(A)` and

```text
h_entry=O(N+K log(A+B)+(AB/K)B)=N^(kappa+o(1)).
```

The product exponent `t_0+kappa` is unusable.  Formula (3) shows precisely
what remains to prove:

```text
h(Phi_B)-h(Phi_A)
 <= O_G(h_entry+A polylog N),                   (DLA)
```

in the metric/primitive sense relevant to the certificate quotient.  This is
an adjacent determinant-line cancellation, not a new Nullstellensatz.

The exact column-oversampling monotonicity in
`CERTIFICATE-QUOTIENT-MONOTONICITY.md` allows `(DLA)` to be proved for any
convenient minimal packet and then transferred to the full Roy family.

## 5. Relation to the RH toolchain

The RH lattice formalism already supplies additivity of covolume degree for
a saturated quotient and short vectors in rank one.  The missing input is a
metric comparison for the adjacent determinant lines of this specific
basepoint-free curve Macaulay complex.  A suitable formulation is a bound on
the Arakelov degree of the determinant-of-cohomology of the two-term Koszul
complex after cancelling its coefficient-projective line bundle classes via
(1).

Proving the filtered globalization and `(DLA)` with exponent below `u` would combine with (3), monotonicity,
and the Roy-small lower bound to give the required contradiction under
`G(log2,log3)=0`.

## 6. Finite exact checks

`computations/curve_oversampling_scan.py` works in the model ring
`Z[U,V]/(V^2-U-1)` with multiplier basis `{1,V}`.  It exhausts every
primitive coefficient vector in `{-1,0,1}` modulo sign for `(A,B)=(1,1)` and
`(2,1)`, using three nodes and respectively two and three jets.  All 404
polynomials have full certificate rank.  The largest log covolume is
`-0.549306...`, attained by `P=1`.

Random higher-degree polynomials and origin-filtered polynomials with
vanishing order as high as one below the coefficient dimension also have
negative log covolume in the tested ranges.  These calculations support the
sign predicted by (3), but do not bound the structural anomaly `(DLA)`.
