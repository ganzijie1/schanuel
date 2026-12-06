# The first Bockstein page exactly explains 103 and 109

## Status

`THEOREM` for the ordinary characteristic-`p` row recurrence.
`EXACT CERTIFICATE` for all level-five sheet pairs at `p=103,109`.
`TARGET` for uniform higher-Bockstein transversality.

## 1. The simultaneous rank drops are structural

For the target curve, direct point counts give

\[
 a_{103}=12,\qquad a_{109}=-14.                                   \tag{1.1}
\]

Both reductions are good and ordinary.  Since `p` does not divide `2Q` for
`Q=5`, the division fibres are etale; each individual twelve-dimensional
sheet remains full rank in the checks.  Thus the simultaneous rank drop of
all two-sheet pairs is neither a torsion collision nor supersingularity.

Let `D` be the invariant derivation on the reduced elliptic curve.  At an
ordinary prime its restricted-power relation is

\[
 D^p=a_pD,                                                         \tag{1.2}
\]

with the scalar understood modulo `p` in the chosen invariant differential
normalization.  Since the step-six rows increase derivative order by six,
(1.2) gives

\[
 R_{i+t_p}=a_pR_i\pmod p,
 \qquad
 t_p=\frac{p-1}{\gcd(6,p-1)}.                                     \tag{1.3}
\]

At the two observed primes,

\[
 t_{103}=17,\qquad t_{109}=18.                                    \tag{1.4}
\]

For every tested starting weight and sheet pair the exact row relations are

\[
 R_{i+17}=12R_i\pmod {103},
 \qquad
 R_{i+18}=-14R_i\pmod {109}.                                      \tag{1.5}
\]

Hence a 24-row matrix has ranks exactly 17 and 18.  The vanishing modular
determinants in Note 483 are the expected step-six Kummer periodicity, not an
unclassified exceptional prime.

## 2. First Bockstein saturation

Replace every repeated row by its first divided lift

\[
 \widetilde R_{i+t_p}=\frac{R_{i+t_p}-\widetilde a_pR_i}{p},       \tag{2.1}
\]

where `a_p tilde` is the fixed integral lift used by the recurrence.  This is
the first Hasse/Bockstein page associated with (1.3), rather than the illegal
operation of dividing every ordinary derivative by a factorial.

Exact computation for `K=6,48` and all three pairs of level-five sheets
shows that every matrix obtained from (2.1) has rank 24 modulo its prime.
Consequently the local Smith profiles are

\[
 p=103:\ (0^{17},1^7),
 \qquad
 p=109:\ (0^{18},1^6),                                            \tag{2.2}
\]

and

\[
 v_{103}(\det C)=7,
 \qquad
 v_{109}(\det C)=6.                                                \tag{2.3}
\]

These values equal exactly

\[
 E_p=\sum_{c\bmod t_p}{L_c\choose2},                              \tag{2.4}
\]

where `L_c` is the number of rows in the periodic class.  Thus the intended
Kummer term is present and the residual loss

\[
 \delta_p=v_p(\det C)-E_p                                         \tag{2.5}
\]

is zero in all twelve tests.

## 3. What the normalization means

The raw polynomials `R_m=wp^(2m)` differ from completed coefficients by
weight-dependent factorials.  Mechanical row division by `(k-1)!` is not an
integral lattice isomorphism once `k>=p`.  The correct comparison is the
period-class Hasse/Bockstein filtration (2.1).  In that filtration the raw
`p`-content in (2.3) is genuine but already accounted for by the Kummer main
term; after factoring that expected graded volume, the residual determinant
is a unit.

The reappearance of nonzero raw determinants for primes above the weight
window also follows from (1.3): once `t_p>=n`, no periodic row repeats inside
the `n` rows.  The phenomenon is unrelated to Bernoulli irregularity:
`103` has an irregular pair, while `109` is regular in the relevant range,
yet both obey the same derivation recurrence.

## 4. The remaining uniform theorem

For longer periodic classes, recursively form Hasse differences along each
class.  If their associated-graded rows are full rank, the Smith exponents in
a class of length `L_c` are

\[
 0,1,\ldots,L_c-1,                                                 \tag{4.1}
\]

and (2.4) follows.  The exact arithmetic target is therefore

### TARGET 4.1 (higher-Bockstein transversality)

Uniformly in the prime level `Q`, the weight window, and every good prime,
prove that the primitive two-vertical-sheet evaluation remains full rank on
all associated-graded Hasse/Bockstein pages, apart from an aggregate residual
whose weighted sum is `o(n^2 log n)`.

Potential failures include a supersingular first nonzero page, exceptional
`p^2` lifts of (1.2), Bernoulli congruences, and extra evaluation Fitting
factors.  The main Kummer content itself has size `Theta(n^2 log n)` and must
not be put into the error term.  Only

\[
 \sum_p\delta_p\log p                                             \tag{4.2}
\]

is required to be lower order.

