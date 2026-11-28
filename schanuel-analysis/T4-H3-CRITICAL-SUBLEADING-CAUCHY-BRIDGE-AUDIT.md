# T4-H3 critical subleading Cauchy-bridge audit

## Scope and conclusion

This note compares the subleading terms after the leading critical identity

\[
G_*=\frac34\log 3-\log 2=0.1308120359411369\ldots
\]

for the full Christoffel quantity \(\sqrt{K_s}\) and for a jet residual built from a discretized equilibrium multiplicity profile.  It does **not** replace the full Christoffel partition function by an initial-segment minor.

The present conclusion is negative but useful: equality of the \(s^2\) rates does not close the Cauchy bridge.  The full Christoffel data are consistent with a bounded, oscillatory correction through \(s=20\).  For the corrected no-hole quantization, all computed jet corrections through \(s=24\) have the unfavorable sign and an \(s\log s\)-sized magnitude.  This strongly indicates failure of this particular critical bridge.  The only rigorous general jet control is still an unsigned \(O(s\log s)\) window, so this is not yet an asymptotic impossibility theorem.

## Full Christoffel evidence

Write

\[
C_K(s)=\log\sqrt{K_s}-G_*s^2.
\]

The values below use the high-precision full Gram/Christoffel computation from the partition-ratio audit, including all Cauchy--Binet minors.

| \(s\) | \(C_K(s)\) |
|---:|---:|
| 8 | -2.4304122792 |
| 10 | -2.4983557361 |
| 12 | -2.3737926780 |
| 13 | -2.7658929911 |
| 14 | -1.7914443366 |
| 15 | -1.4568088544 |
| 16 | -1.2139580900 |
| 17 | -1.0729070701 |
| 18 | -1.2946634254 |
| 19 | -1.8349973356 |
| 20 | -1.2533352080 |

Thus no \(s\log s\) growth is visible at these sizes.  This is finite-scale evidence only.  Non-initial minors dominate even at small size, so the initial-segment saddle cannot prove a boundary free-energy expansion for the full partition function.

## A provable discrete boundary term

On a saturated edge, consecutive roots at distances \(1,\ldots,L\) from the distinguished endpoint contribute

\[
\sum_{j=1}^{L}\log(j/s)=\log L!-L\log s.
\]

Putting \(a_s=L/s\), Stirling's formula gives the explicit boundary expansion

\[
\log L!-L\log s
=s\int_0^{a_s}\log t\,dt
\frac12\log s+\frac12\log(2\pi a_s)+O(L^{-1}).
\]

Since the equilibrium roots have multiplicity \(s\), this single saturated logarithmic endpoint produces the rigorous term

\[
\frac12s\log s+O(s).
\]

For a quantization whose cumulative discrepancy from the equilibrium measure is uniformly bounded, summation by parts after truncating the logarithmic singularity at scale \(1/s\) gives

\[
\sum_j\log|x-x_j|-s\int\log|x-t|\,d\mu(t)=O(\log s).
\]

Multiplication by root multiplicity \(s\) gives \(O(s\log s)\).  For derivatives of order at most \(s-1\), elementary coefficient counting adds at most another \(O(s\log s)\).  Consequently the currently justified jet statement has only the form

\[
-\log\rho_s=G_*s^2+O(s\log s),
\]

not a signed expansion.

## Corrected quantization and numerical sign

Weak convergence or bounded discrepancy alone is insufficient for this jet problem.  A naive cumulative rounding can leave one empty lattice site inside the saturated edge.  The high derivative at that hole then dominates and can destroy the intended \(s^2\) rate, despite convergence to the correct continuous density.

The checker now uses a corrected construction.  Every lattice site in the theoretical saturated bands is mandatory, and an \(O(s^2)\) monotone dynamic program assigns the remaining equilibrium quantiles to distinct free-band sites.  Thus the construction has neither collisions nor saturated-band holes.  Taylor coefficients and jet ratios are exact rational numbers before high-precision logarithmic summation.

For all three sub-grid phases \(\tau=1/4,1/2,3/4\), and every tested \(8\le s\le24\),

\[
C_\rho(s)=-\log\rho_s-G_*s^2<0.
\]

At common even sizes the resulting bridge corrections are:

| phase | \(s=12\) | \(s=14\) | \(s=16\) | \(s=18\) | \(s=20\) |
|---:|---:|---:|---:|---:|---:|
| \(1/4\) | 8.385 | 13.917 | 20.866 | 27.280 | 33.369 |
| \(1/2\) | 9.073 | 12.891 | 21.215 | 22.718 | 24.632 |
| \(3/4\) | 26.105 | 30.967 | 35.099 | 38.782 | 52.650 |

Every entry is \(C_K-C_\rho=\log(\sqrt{K_s}\rho_s)\), so positive values mean failure, not closure.

A deliberately low-parameter fit \(C_\rho=a\,s\log s+b\,s\), separated by parity, gives \(a\) between about \(-1.05\) and \(-1.67\) for phases \(1/4,1/2\); phase \(3/4\) has stronger even/odd oscillation.  Four-parameter fits are ill-conditioned on this short range.  Accordingly, the report records only the robust negative sign and scale as a numerical conjecture, not a universal coefficient.

## Bridge sign

Let

\[
C_\rho(s)=-\log\rho_s-G_*s^2.
\]

Then

\[
\log(\sqrt{K_s}\rho_s)=C_K(s)-C_\rho(s).
\]

The observed bounded-looking \(C_K\) does not help unless one proves a favorable signed lower bound for \(C_\rho\).  In the corrected profile the computed sign is the opposite: the derivative contribution consumes an apparent \(s\log s\) margin, and \(C_K-C_\rho\) grows positively.  Thus this profile is not presently a viable strict Cauchy bridge.  Turning the numerical diagnosis into a theorem requires (i) a signed discrete jet expansion and (ii) a full-minor Christoffel boundary free-energy bound.

## Evidence markers

```text
EQUILIBRIUM_PROFILE_JET_RESIDUAL_EXACT_RATIONAL:     IMPLEMENTED
CHRISTOFFEL_MINUS_GSTAR_S2_HIGH_PRECISION:           VERIFIED_TO_S20
CORRECTED_QUANTIZATION_NUMERICS:                     VERIFIED_TO_S24
CORRECTED_QUANTIZATION_ASYMPTOTICS:                  UNRESOLVED
SUBLEADING_STRICT_CAUCHY_MARGIN:                     NOT_PROVED
FULL_MINOR_BOUNDARY_FREE_ENERGY_EXPANSION:           OPEN
SCHANUEL_PROVED:                                     FALSE
```
