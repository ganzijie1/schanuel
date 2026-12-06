# What the new ERH proofs can and cannot transfer

## Verified scope of the recent claims

The Alpoge--Claude development proves the Riemann hypothesis and GRH for
Dirichlet L-functions in Lean.  The Lean FRO and Mathlib Initiative certify
that the theorem statement and formal proof are correct; independent
kernels have also accepted both the original and compact developments.
The available classical expositions are still guides to the formal proof,
not complete stand-alone human proofs of every imported formal theorem.

The Axiom Math development proves a different extension, conditional on
three published inputs inserted as explicit Lean axioms.  Its stated scope
includes Dedekind zeta functions of totally real fields, norm-composed
Dirichlet twists, uniform-sign ray-class characters, and CM fields.  It
does not establish ERH for every Hecke character of every number field.

This distinction matters.  The Alpoge--Claude result is an unconditional
formal proof for Dirichlet GRH, but not for general number-field Hecke
characters.  The Axiom result has broader number-field scope but is
conditional on its three declared external inputs.

## The transferable proof skeleton

The closest recent mechanism to our problem has five stages:

\[
\text{arithmetic lift}
\longrightarrow
\text{integral determinant}
\longrightarrow
\begin{cases}
\text{finite-place divisibility},\\
\text{archimedean norm bound},
\end{cases}
\longrightarrow
\text{exact main-term cancellation}
\longrightarrow
\log C+A\geq0.
\]

Here $C$ is an integral cofactor or lattice index and $A$ is a
Hadamard/Gram defect.  The decisive feature is exact cancellation: a fixed
positive proportional mismatch between the finite and archimedean main
terms would swamp the nonnegative remainder.

For our target, the correct determinant line is now canonical:

\[
\log2\log3=-\zeta_{\mathbb Z[1/6]}''(0),
\]

the rank-two $S$-unit regulator.  This is the strongest genuine transfer
from the ERH work.  It replaces a branch-dependent product of logarithm
coordinates by an adelic determinant carrying valuation lattices, product
formula data, and a zeta leading term.

## Transfer matrix

| ERH mechanism | Available analogue for \(\log2\log3\) | Verdict |
|---|---|---|
| Integral determinant line | rank-two $S$-unit regulator | exact |
| Finite local orbit | two-dimensional $p$-adic Kummer translation lattice | exact in $B_{\mathrm{dR}}$ |
| Archimedean period | real regulator $\det(\log|u|_v)$ | exact |
| Theta/weight-changing lift | classical polylogarithm Ext-one tower | fails: ranks $2,0,1,0,\ldots$ |
| Cofactor gain | symmetric/tensor powers of the regulator | fails: primitive cofactor $1$ |
| Orbit compression / inertia | finite Kummer character grid | available only after relation transport |
| Main-term cancellation | common adelic metrized line | not yet constructed |

The two exact rows do not yet meet on one theorem.  The complex regulator
relation and the $B_{\mathrm{dR}}$ Kummer orbit are realizations of the
same motivic objects, but a numerical quadratic relation in one realization
is not known to transport to the other.

## Why the ERH proof does not itself bridge the gap

The ERH determinant starts from arithmetic maps and lattices already
defined over the base field.  It compares norms of the *same determinant*
at all places.  It never has to infer that an accidental complex
polynomial relation is Galois- or Frobenius-stable.

Our missing implication is instead

\[
X_2X_3-q\in\ker(\operatorname{per}_{\mathbb C})
\quad\Longrightarrow\quad
tX_3\in\ker(\operatorname{per}_{\mathbb C}),
\]

or equivalently the first-order coideal stability of Note 357.  This is
precisely the orbit-propagation input which the ERH argument assumes for
free by constructing its determinant arithmetically.  Positivity, spectral
inertia, and prime-sum estimates become useful only after such a common
determinant exists.

## The narrowed live experiment

Three obvious replacements have now been excluded:

1. pure symmetric or tensor amplification has unit cofactor (Note 362);
2. independent classical polylogarithm Ext-one classes lose rank in every
   even weight (Note 364);
3. the complete step-two Heisenberg orbit has pure-Tate determinant and
   normalized residual one (Note 328).

**TARGET.**  Construct a filtered, non-square determinant from the ordered
length-two Kummer extension and an arithmetic operator outside the complex
deck group.  The most concrete choices are syntomic Frobenius on a
polylogarithm sheaf or an Eisenstein/Hecke correspondence on an elliptic
polylogarithm.  It must satisfy all three tests:

\[
\begin{array}{ll}
\text{(i)}&\text{its first Kummer boundary is nonzero;}\\
\text{(ii)}&\text{its finite determinant has a nonunit primitive cofactor;}\\
\text{(iii)}&\text{its archimedean norm has the same leading term.}
\end{array}
\]

Failure of any one test reduces the construction to a route already
eliminated above.  Passing these tests would not yet prove irrationality,
but it would produce the first actual ERH-style relation transporter rather
than another reformulation of the missing period conjecture.
