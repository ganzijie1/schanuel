# Finite theta and interpolation towers cannot retain the R-jet

## Status

`MONODROMY-INVARIANT NO-GO / HIGHER-JET BASELINE MULTIPLICITY / STRONG ESCAPE HYPOTHESES IDENTIFIED`.

Let `R` denote the scalar residual whose vanishing is the desired
exponential collision.  In the Heisenberg normal form used in Notes 589 and
593, a branch change acts locally by

\[
                             z'\longmapsto z'+b x'.        \tag{0.1}
\]

The question is whether more theta levels, higher jets, or an interpolation
determinant can turn the second-order contact at `R=0` into a single-valued
arithmetic zero.

## 1. The local finite-jet obstruction

Suppose a finite-jet scalar `I` is invariant under (0.1) and has an extra
first-order vanishing on the locus `z'=0`.  On the open set `x' ne 0`, the
parameter `b` moves `z'` to every value.  Invariance then forces the same
vanishing for every `z'`, not only for `z'=0`.  Hence the extra factor is a
structural baseline of the invariant system.  It is removed by primitive
source saturation or Smith normalization; it is not a gain attached to
`R=0`.

Higher jets only add higher Wronskians and osculation conditions.  They do not
alter this orbit argument.

## 2. Theta levels and determinants

At every finite theta level, analytic continuation acts through a finite
projective representation.  Maximal minors, norms, Fitting ideals, and
determinants therefore have monodromy-stable zero and pole divisors.  A
divisor defined by `R=0` is not stable under the branch translation unless
the residual already descends to the quotient.

Reducing a theta tower modulo a level `N` merely identifies the translation
parameter modulo `N`; taking the norm pushes the zero locus down to the union
of all translated residual divisors.  An inverse limit of compatible levels
is a pro-etale framing, not a finite arithmetic determinant over a fixed
number field.

Derived pushforward does not change this conclusion.  `det Rf_*` and Fitting
supports see K-theory rank jumps; the off-diagonal Heisenberg extension is
gauge-trivial in the determinant line.  An irregular exponential kernel can
retain `R` only if its phase or vanishing-cycle divisor has already descended
as a fixed arithmetic divisor.

## 3. The exact escape hypotheses

There are two coherent ways an enhanced construction could work, but both
add the missing arithmetic object rather than merely increasing the level.

### 3.1 Polarized abelian realization

One would need a number-field-defined polarized abelian or semi-abelian
scheme with integral lattice `Lambda` such that the cocycle

\[
                              \tau V\wedge m                              \tag{3.1}
\]

is an actual period in `Lambda`.  A primitive branch section `sigma` would
have to descend over the number field and satisfy

\[
                              \nabla\sigma=uR\nu,
                              \qquad u\ne0,                  \tag{3.2}
\]

with a nonzero second fundamental form in the `R'` direction.  Only then
could a theta/Kummer coordinate retain the desired two-node contact.  A
full squared-Vandermonde gain would additionally require a number-field
defined even Hasse-jet projector.

### 3.2 Arithmetic irregular kernel

Alternatively one needs a number-field-defined holonomic or irregular kernel
with the inverse branch cocycle built in, proper/noncharacteristic pushforward,
and a scalar determinant-line return whose local equation is a unit times
`R`.  Betti, de Rham, and p-adic integral realizations must be compatible,
including Stokes/Frobenius data, and one still needs height, denominator, and
source-Pluecker saturation estimates.

In both templates the hard statement is the descent of `R` itself.  Theta
levels or jet order only operate after that descent has been supplied.

## 4. Verdict

`PROVED`: finite monodromy-equivariant theta, jet, Pluecker, Wronskian, and
derived determinant constructions cannot isolate the non-invariant divisor
`R=0`.

`PROVED`: any apparent higher multiplicity caused by (0.1) is a baseline
orbit multiplicity and is cancelled by primitive saturation.

`OPEN`: construct one of the two arithmetic descent objects in Section 3;
that construction is a new theorem at essentially the same difficulty as
the missing Schanuel specialization.

