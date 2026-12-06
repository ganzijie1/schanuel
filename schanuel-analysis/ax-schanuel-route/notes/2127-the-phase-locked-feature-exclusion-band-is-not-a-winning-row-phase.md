# Note 2127. The phase-locked feature exclusion band is not a winning row phase

## 1. Question tested

Note 2115 found that a locally optimal Cauchy--Binet feature set at the
second literal scale omits almost every feature in the density band

\[
 0.40\lesssim u\lesssim0.64.                                  \tag{1.1}
\]

This suggests a tempting direct construction: use the same band as the
negative interval of the exact two-jump (e+\pi) row kernel, while keeping
the reflection-compatible core that supplies the proved (2^{g^2})
content.  The test here determines whether that identification is valid.

At the first literal Catalan scale

\[
 (n,L,b,q,g)=(48,59,7,4,4),                                  \tag{1.2}
\]

the tail sign is (+,-,+), with row-dependent interfaces
((M_1(r),M_2(r))).  Four core phases were combined with sixteen nonlinear
tail laws: a locked (0.40,0.64) band, linear/quadratic/square-root fans,
parallel translations, widening and narrowing bands, four step laws, two
quadratic bows, and a sinusoidal shift.  Thus 64 exact determinants were
tested.

## 2. Certified result

Every determinant is nonzero at 1536-bit Arb precision.  The minimum
charged energy is attained by the constant locked band with core
((0.4,0.6)):

\[
 \boxed{E_{\min}=6.18190064103827280109\ldots>0.}              \tag{2.1}
\]

Its raw real-place contribution is

\[
 E_{\rm raw}=4.23555623261614554252\ldots.                    \tag{2.2}
\]

The next three records are the same locked tail with the other core
choices, at energies

\[
 6.2854672979\ldots,quad6.2996768971\ldots,quad
 6.3041116678\ldots.                                          \tag{2.3}
\]

Allowing the right interface to jump from (0.64) toward (0.90), or to
fan nonlinearly, only increases the energy.  There were no unresolved ball
determinants.

## 3. Interpretation

The exclusion band in Note 2115 lives in the *feature measure* optimizing

\[
 \log|\det U_{:,A}|+\log|\det H_{A,:}|.                       \tag{3.1}
\]

It is not the negative band of the original row kernel.  The two objects
are dual but not interchangeable: feature omission is selected after the
Cauchy--Binet expansion and already incorporates both the beta alternant
and the signed row minor.  Hard-coding the observed omission interval back
into every row double-counts the saddle response and destroys rather than
improves real cancellation.

This is a finite, structured no-go, not a rejection of the exact mixed
kernel route.  It removes a specific inference from Note 2115.  The live
analytic target is now sharper: derive the Euler--Lagrange equation of the
*coupled paired-minor action* first, and recover the row phase from its
dual variable.  The observed feature band may serve as boundary data for
that equation, but not as the phase itself.

## 4. Reproduction

Run

```text
python tools/explore-note2127-phase-locked-nonlinear-tails.py --bits 1536
python tools/check-note2127-phase-locked-nonlinear-tails.py
```

