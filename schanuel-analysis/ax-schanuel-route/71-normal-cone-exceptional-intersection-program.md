# From the rank-two cone to general exceptional intersections

## 1. Position in the Ax--Schanuel reduction

For a minimal Schanuel counterexample `c` of arity `n`, note 1 proves that

```text
p=(c,exp(c))
```

is an isolated point of

```text
V intersect Gamma_n,
V=Zcl_Qbar(p),       dim V<n.                      (1.1)
```

Ordinary Ax--Schanuel has therefore already done all of the
positive-dimensional work.  Its remaining affine rational exception cannot
be converted into a homogeneous exception through the origin without an
arithmetic specialization theorem; by Pila's equivalence, doing so in all
arities is Schanuel itself.

The dilation/anchor construction attacks exactly this translation:

```text
isolated algebraic point p
 -> positive-dimensional arithmetic support W
 -> integer dilation packet [k]W
 -> high radial jets plus a rational identity anchor
 -> product-formula contradiction.                (1.2)
```

The local algebra developed in notes 55--70 supplies the anchor-normality
part of (1.2) in the first nontrivial rank-two model.

## 2. What the `A_1` model teaches

For the hypothetical algebraicity of `log(2)log(3)`, the normal cone of the
centered one-center restriction is

```text
z_1z_2=a t^2.                                      (2.1)
```

Four independent structures were needed.

1. **Frequency primary decomposition.**  Distinct exponential frequencies
   give square-free primary blocks; the CRT nilpotent operator of note 69
   removes their semisimple parts exactly.
2. **Exceptional-cone class group.**  The `A_1` cone is the even Veronese
   ring and has one nontrivial order-two reflexive class; this forces the
   odd/even periodic tail law.
3. **Finite source cutoff.**  The rectangle is an Artinian complete
   intersection with an exact Koszul resolution and a perfect Gorenstein
   pairing.
4. **Pointed duality.**  The rational identity is a lowest-weight socle
   functional multiplied by frequency-box units.

None of these facts alone proves normality.  Together they explain why the
boundary relation module is finite, periodic, self-dual, and pointed.

## 3. The general local object

Let `W` be the arithmetic support obtained from an isolated Khovanskii
system as in note 2, and let `I_k` be the ideal imposing radial order at the
dilation image `[k]W`.  Filter the multi-center restriction algebra by the
sum of the radial and normal orders.  Its Rees degeneration has special
fibre

```text
C_W=Spec gr_I(O),                                  (3.1)
```

the relevant normal cone of the exceptional intersection.

Globally, `C_W` need not be toric, a hypersurface, or Gorenstein.  However,
note 158 observes that the minimal-counterexample point is a generic smooth
point of `W`.  On a dense open neighbourhood the ordinary normal cone is
the rank-`m+1` normal vector bundle and hence has a standard Koszul
resolution.  Non-Cohen--Macaulay corrections are confined to a support of
dimension at most `m-2` and contribute a lower-order Hilbert term.  Thus the
following hierarchy is still relevant for boundary extension, but the
leading generic model is the first, regular-embedding case:

```text
hypersurface cone        -> matrix factorization,
complete-intersection cone -> Koszul/Tate resolution,
general Cohen--Macaulay cone -> canonical module and a finite free resolution,
non-Cohen--Macaulay cone -> local-cohomology correction terms.              (3.2)
```

This is the algebraic geometry that an all-arity proof must control.

## 4. General anchor theorem to prove

### TARGET NORMAL-CONE-ANCHOR

For every arithmetic support `W` arising from Khovanskii compression of a
minimal counterexample, construct a filtered resolution of the radial jet
restriction map such that:

1. its associated graded is a resolution over `C_W` tensored with the CRT
   frequency-primary complexes;
2. all higher analytic terms are strictly filtration-lowering
   commutator perturbations, as in note 70;
3. its terminal homology is paired perfectly by the canonical module of
   `C_W` and the frequency Macaulay pairing;
4. the rational identity anchor represents a nonzero terminal dual class;
5. the resolution and pairing are defined over a fixed number field with
   height bounded linearly, up to `T log T`, in the jet parameters.

For the rank-two log-product cone, items 1--3 have explicit models in notes
62--69, and item 4 is reduced to `FREQUENCY-UNIT-STABILITY` in note 60.

## 5. Exceptional-locus alternative

If `NORMAL-CONE-ANCHOR` fails, the support of its terminal local homology
defines a proper subcone of `C_W`.  Pulling that support back through the
Rees family gives a candidate algebraic obstruction invariant under the
radial derivation.

### TARGET HOMOLOGY-TO-D-OBSTRUCTION

Prove the dichotomy

```text
anchor-normal filtered resolution exists,
or
a proper arithmetic R-stable subvariety contains W.                 (5.1)
```

This is the local-algebraic form of the `RELATIVE-D-PROPERTY` target in
note 52.  In the log-product model the second alternative is impossible by
the proved Zariski density of the radial saturation.  In general, the
classification of the second alternative must agree with the rational
subgroup exceptions in Ax--Schanuel.

Note 157 sharpens this requirement.  It is enough to show that the pulled-
back obstruction has dimension at most `m`, where `m` is the arity: ordinary
differential Ax--Schanuel proves that every radial-stable algebraic variety
through a rationally independent exponential point has dimension at least
`m+1`.  Thus rational-subgroup classification is needed only if the
homological obstruction can have larger dimension.  The preferred target
is now to prove that terminal homology is supported on the zero section of
the relative normal cone, which gives the required dimension bound directly.

## 6. Global arithmetic closure

Assume the first alternative of (5.1).  The remaining steps are those
already isolated in notes 42--45:

```text
normal-cone anchor resolution
 -> bounded-height arithmetic auxiliary section
 -> fixed finite dilation packet with T/L -> infinity
 -> two-radius analytic contraction
 -> product-formula contradiction.                (6.1)
```

If instead the second alternative holds, Ax--Schanuel and the radial
obstruction classification must force a proper homogeneous rational
subspace, contradicting minimality.

Thus the proposed all-arity proof has two closing branches:

```text
arithmetic branch: height versus two-radius smallness,
geometric branch:  R-stable obstruction versus Ax--Schanuel exception.
```

## 7. Immediate research order

The correct order is now:

1. finish `WEYL-VERONESE-CHAIN-LIFT` and frequency-unit anchor separation
   for the `A_1` model;
2. formulate `NORMAL-CONE-ANCHOR` for complete-intersection normal cones,
   using Tate rather than hypersurface resolutions;
3. prove `HOMOLOGY-TO-D-OBSTRUCTION` and compare its obstruction with the
   rational subgroup alternative of Ax--Schanuel;
4. insert the resulting pointed Hilbert bound into the existing
   multi-center height/two-radius ledger.

This keeps the rank-two computation as a proved local prototype without
mistaking it for the general Schanuel theorem.
