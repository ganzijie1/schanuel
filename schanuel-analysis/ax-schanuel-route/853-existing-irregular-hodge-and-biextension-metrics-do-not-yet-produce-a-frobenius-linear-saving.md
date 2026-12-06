# Existing irregular-Hodge and biextension metrics do not yet produce a Frobenius-linear saving

## Status

- **LITERATURE AUDIT:** irregular Hodge theory applies to exponential twists
  and to Airy moments, and twistor Fourier--Laplace theory supplies harmonic
  metrics.  Biextension metrics can have logarithmic growth along a complex
  degeneration.
- **BARRIER:** none of the cited theorems identifies that degeneration
  parameter with the fixed-fibre arithmetic Frobenius depth `T` used here.
  On the bounded cofactor grid their metric corrections are `O(1)` in `T`.
- **TARGET:** construct a new arithmetic/complex comparison in which a
  genuine degeneration parameter satisfies `-log|s_T|~T` while its global
  height cost is strictly smaller than the resulting biextension height.

## 1. What irregular Hodge theory supplies

Sabbah--Yu prove strictness for projective push-forward of exponentially
twisted mixed Hodge modules and identify the irregular Hodge filtration of a
rescaled Gauss--Manin system with the Harder--Narasimhan filtration of its
Kontsevich bundle:

- C. Sabbah and J.-D. Yu, *On the irregular Hodge filtration of
  exponentially twisted mixed Hodge modules*, arXiv:1406.1339.

For Airy moments, Sabbah--Yu construct arithmetic/exponential Hodge
structures and compute the irregular Hodge numbers; the nonzero Hodge
numbers have multiplicity one:

- C. Sabbah and J.-D. Yu, *Hodge properties of Airy moments*,
  arXiv:2112.13405.

These results justify the existence and purity statements used for the
Airy realization.  They do not give a norm estimate for a rational selector
of the `2/3` crystalline Smith direction.  A filtration or a
Harder--Narasimhan degree on a rescaling bundle is not by itself an adelic
trivialization of the fixed-fibre Fitting quotient in Note 851.

## 2. What the harmonic metric supplies

Sabbah's Fourier--Laplace/twistor construction gives the exponential twist
of a harmonic metric explicitly.  If the untwisted metric is `h`, twisting
by the exponential coordinate `t` replaces it by

\[
 {}^Fh=e^{2\operatorname{Re}t}h.                          \tag{2.1}
\]

See C. Sabbah, *Fourier--Laplace transform of a variation of polarized
complex Hodge structure*, arXiv:math/0408294, Section 2.

The algebraic centres of Notes 773, 805, 846, and 850 stay in a fixed compact
set at every archimedean embedding.  Therefore

\[
 |\operatorname{Re}t|=O(1)                               \tag{2.2}
\]

uniformly in the Frobenius depth.  Equation (2.1) contributes only `O(1)` to
the logarithmic metric ledger, not `-epsilon T`.

## 3. What biextension heights supply

Brosnan--Pearlstein prove that for an admissible biextension variation over
a punctured disk the height has asymptotic form

\[
 h(s)=-\mu\log|s|+O(1),                                  \tag{3.1}
\]

where `mu` is computed from the `(-2)` component of the nilpotent operator;
they also prove positivity properties of the asymptotic height pairing:

- P. Brosnan and G. Pearlstein, *Jumps in the Archimedean height*,
  arXiv:1701.05527, especially Theorems 68, 76, and 155.

Formula (3.1) is potentially of the correct linear shape only if one has a
family `s=s_T` satisfying

\[
 -\log|s_T|\asymp T.                                     \tag{3.2}
\]

The current Airy construction keeps the complex fibre fixed while iterating
Frobenius at one finite place.  It supplies no complex nilpotent orbit with
parameter (3.2).  Thus (3.1) cannot presently be entered in the `T`-ledger.

## 4. Why an artificial degeneration is not automatically useful

Suppose algebraic centres are forced toward a boundary divisor at rate
`|s_T|=exp(-cT)`.  Their logarithmic Weil height is then generally at least
of order `cT` after denominators and other conjugates are included.  The
product formula is exactly the mechanism enforcing this compensation.

Hence a usable degeneration must prove a strict inequality

\[
 \mu c>
 \text{height slope of }s_T
 +\frac16\log q+	ext{comparison slopes}.                \tag{4.1}
\]

Positivity of `mu` alone is insufficient.  The cusp calculations in Notes
395--396 are a concrete example: apparent Green contraction is exactly
cancelled by the integral leading coefficient.

## 5. Revised geometric opportunity

The literature suggests one precise, still open construction rather than a
black-box citation:

1. compactify the marked relative Airy normal function of Note 809 in a
   one-parameter semistable family;
2. compute its nilpotent `N_(-2)` and hence the exact coefficient `mu` in
   (3.1);
3. couple the degeneration parameter to the theta/Katz multilevel tower by
   an algebraic map, not by choosing unrelated small complex numbers; and
4. compare `mu` with the integral cusp width and all finite denominators.

Only an explicit strict inequality in step 4 would repair the `1/6` wall.
Existing irregular-Hodge strictness, Airy Hodge numbers, and existence of a
harmonic metric establish the ambient structures but do not prove that
inequality.

