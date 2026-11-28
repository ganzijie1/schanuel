# RH full-corpus semantic census, batch 18: adelic self-duality and strong approximation

Date: 2026-11-26

## Scope

This batch reads all six modules in `src/Lib/Adelic/Adeles`:

```text
AdditiveCharacter.lean       495
Basic.lean                  1215
IdeleModulus.lean            599
LocalFactors.lean            470
SemilocalProducts.lean       437
StrongApproximation.lean     766
```

The batch contains 3,982 physical UTF-8/LF lines.  Cumulative coverage is
`94/803` modules and `56,885/477,124` lines.  This directory is complete, but
`full_census=false`; Gate I and Schanuel remain open.

## 1. The standard character gives an exact self-dual owner

The finite additive character is obtained by descending
`exp(2*pi*i*Trace)` through finite adeles modulo the integral adeles.  It is
continuous, root-of-unity valued and trivial on the integral subring.  Its
multiplicative pairing is nondegenerate:

```text
psi_f(t*a)=psi_f(t*b) for every finite adele t  =>  a=b.
```

After adding the archimedean factor, the diagonal image of a totally complex
number field is exactly its own annihilator in the adele ring.  The same
construction is lifted to vectors and matrices.  Rational adelic points are
a discrete, cocompact lattice of covolume one, so compact adelic constraints
have only finitely many rational realizations.

## 2. Idempotent support and strong approximation localize tests

For a set `S` of finite places, `idem S` is one on `S` and zero elsewhere.
The character remains nondegenerate after restricting one factor to a
nonempty `S`: if every test supported on `S` annihilates a rational scalar,
that scalar is zero.  Fourier duality then proves the dense-range statement

```text
E + idem(S) * A_E  is dense in A_E.
```

Thus prescribed local data can be approached at `S` while a single global
field element controls the complement.  This is the relevant replacement
for choosing unrelated local representatives.

## 3. Semilocal retraction preserves measure and involution

Projection from finite adeles to the product of completions at a finite set
has an extension-by-zero section.  Their composite is multiplication by
`idem S`.  The integral semilocal ring is exactly the image of the integral
finite adeles, and the restricted Haar measure pushes forward to the local
product Haar measure times the declared discriminant volume.  When `S` is
stable under conjugation, projection and extension commute with `star`.

This supplies a typed local/global owner: support, integral structure,
measure normalization and conjugation all survive the same retraction.

## 4. Product formula converts local denominator cost to height

The idele module is continuous, invariant under complex conjugation and is
one on every principal idele.  On a semilocal product, the generalized index
is the inverse product of local norms.  For a nonzero `S`-integer, the square
root of that index is bounded by the product of its archimedean absolute
values.  Hence local denominator volume is charged to an actual global
height by the product formula, rather than by an external norm estimate.

## 5. Transfer to Common--Roy

The finite endpoint group `(Z/4 x Z/2)^5` and its complete character table
now satisfy the finite nondegeneracy analogue: all finite tests have common
kernel exactly `ker R`.  The new transfer target `RoyAdelicCharacterCompiler`
is more specific:

```text
choose a number field E, a star-stable finite place set S and conductor;
identify the five mod-four endpoint blocks with residue/local data at S;
send the ten active characters to restrictions of one adelic character;
intertwine PeriodFinite, lowering, conjugation and the Common--Roy glue;
use strong approximation to preserve the actual exponential labels;
prove that the semilocal index and projection denominators are paid once;
return the same global object to RoyTestedCompressionHeight.
```

No such label-preserving map exists yet.  In particular, finite Fourier
nondegeneracy does not produce a theta kernel or a centrally fixed lift line,
and strong approximation cannot be invoked before the residue/conductor map
has been constructed.

## 6. Supplier boundary

```text
RH FINITE ADELE CHARACTER NONDEGENERACY                  CLOSED
RH E IS ITS OWN ADELIC ANNIHILATOR                       CLOSED
RH S-SUPPORTED STRONG APPROXIMATION                      CLOSED
RH SEMILOCAL MEASURE/STAR RETRACTION                     CLOSED
RH LOCAL INDEX -> ARCHIMEDEAN HEIGHT PRODUCT FORMULA      CLOSED
COMMONROY RoyAdelicCharacterCompiler                     OPEN
COMMONROY LABEL-PRESERVING RESIDUE/CONDUCTOR MAP          OPEN
G1 / CRC-1 / GATE I / SCHANUEL                            OPEN
```

## Reproduction

```text
python computations/rh_full_corpus_adelic_self_duality_census_batch18.py
```
